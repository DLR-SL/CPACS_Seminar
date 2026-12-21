import itertools
import math

import numpy as np

from IPython.display import display as _ipython_display
from ipywidgets import HTML
from OCC.Core.BRepPrimAPI import BRepPrimAPI_MakeSphere
from OCC.Display.WebGl import jupyter_renderer as _jupyter_renderer
from OCC.Display.WebGl.jupyter_renderer import JupyterRenderer
from OCC.Extend.ShapeFactory import get_boundingbox
from OCC.Extend.TopologyUtils import discretize_edge, discretize_wire, is_edge
from pythreejs import LineMaterial, LineSegments2, LineSegmentsGeometry


# pythonocc-core 7.9.3 (required by TiGL 3.5.0) passes single shapes to
# BoundingBox._bbox, which expects a list, so JupyterRenderer.Display() fails
# with "TypeError: 'TopoDS_...' object is not iterable". Fixed in later
# pythonocc-core releases; this wrapper accepts both and is harmless there.
_original_bbox = _jupyter_renderer.BoundingBox._bbox


def _bbox(self, objects):
    if not isinstance(objects, (list, tuple)):
        objects = [objects]
    return _original_bbox(self, objects)


_jupyter_renderer.BoundingBox._bbox = _bbox


def display(aircraft):
    """
    displays the fuselages and wings of a CPACS configuration
    using the JupyterRenderer of pythonocc
    """
    
    # create a list of shapes to display
    shapes = []
    for i in range(1, aircraft.get_wing_count()+1):
        wing = aircraft.get_wing(i)
        shapes.append(wing.get_loft().shape())
        mirrored_shape = wing.get_mirrored_loft(None)
        if mirrored_shape is not None:
            shapes.append(mirrored_shape.shape())
    
    for i in range(1, aircraft.get_fuselage_count()+1):
        fuselage = aircraft.get_fuselage(i)
        shapes.append(fuselage.get_loft().shape())
    
    renderer = JupyterRenderer()
    
    for shape in shapes:
        renderer.DisplayShape(
            shape,
            render_edges=True,
            edge_color="black",
            topo_level="Face",
            update=False)
    
    renderer.Display()


class CPACSRenderer(JupyterRenderer):
    """
    JupyterRenderer with a camera that frames the displayed geometry.

    Compared to pythonocc's JupyterRenderer it
      - points the camera at the geometry (perspective view) and sizes the view to it,
      - hides axes and grid by default (they can be switched on in the viewer),
      - shows points as spheres and lines with a given width,
      - can show a legend below the viewer.

    Example:
        renderer = CPACSRenderer()
        renderer.DisplayShape(wing.get_loft().shape(), transparency=True, opacity=0.3)
        renderer.add_points([gp_Pnt(1, 2, 3)], color="red")
        renderer.Display(view="top", legend={"wing": "#b0b0b0", "points": "red"})
    """

    VIEWS = {
        "iso": (-1.0, -1.0, 1.0),
        "top": (0.0, 0.0, 1.0),
        "front": (-1.0, 0.0, 0.0),
        "side": (0.0, -1.0, 0.0),
    }

    def __init__(self, size=(800, 550), **kwargs):
        super().__init__(size=size, **kwargs)
        self._lines = []
        self._render_order = 0  # objects drawn on top: later calls in front of earlier ones

    def _extent(self):
        """bounding box of all shapes added so far: (xmin, ymin, zmin, xmax, ymax, zmax)"""
        xmin = ymin = zmin = math.inf
        xmax = ymax = zmax = -math.inf
        for shape in self._shapes.values():
            bb = get_boundingbox(shape)
            xmin, ymin, zmin = min(xmin, bb[0]), min(ymin, bb[1]), min(zmin, bb[2])
            xmax, ymax, zmax = max(xmax, bb[3]), max(ymax, bb[4]), max(zmax, bb[5])
        return xmin, ymin, zmin, xmax, ymax, zmax

    def _model_size(self):
        xmin, ymin, zmin, xmax, ymax, zmax = self._extent()
        return math.dist((xmin, ymin, zmin), (xmax, ymax, zmax))

    def add_points(self, points, color="red", radius=None, on_top=True):
        """
        show a list of gp_Pnt as spheres (default radius: 0.4 % of the current model size)

        on_top: draw the points in front of all shapes, even if they lie inside of them
        """
        if radius is None:
            radius = 0.004 * self._model_size() if self._shapes else 0.05
        self._render_order += 1
        for pnt in points:
            sphere = BRepPrimAPI_MakeSphere(pnt, radius).Shape()
            # DisplayShape(selectable=False) would not add the mesh to the scene at all
            mesh = self.AddShapeToScene(sphere, color, False, None, None, 1.0, False, 1.0)
            if on_top:
                mesh.material.depthTest = False
                mesh.renderOrder = self._render_order
            self._displayed_non_pickable_objects.add(mesh)

    def add_line(self, shape, color="black", width=3, deflection=0.01, on_top=True):
        """
        show an edge or wire as line with the given width in pixels

        on_top: draw the line in front of all shapes, even if it lies inside of them
        """
        pnts = discretize_edge(shape, deflection) if is_edge(shape) else discretize_wire(shape, deflection)
        segments = [[list(a), list(b)] for a, b in zip(pnts[:-1], pnts[1:])]
        material = LineMaterial(linewidth=width, color=color, depthTest=not on_top)
        line = LineSegments2(LineSegmentsGeometry(positions=segments), material)
        self._render_order += 1
        if on_top:
            line.renderOrder = self._render_order
        self._lines.append(line)

    def Display(self, view="iso", axes=False, grid=False, legend=None):
        """
        show the viewer

        view:   "iso", "top", "front", "side" or a direction vector (x, y, z) from the
                geometry towards the camera
        axes, grid: initial state of the axes and grid
        legend: optional dict {label: color} shown below the viewer
        """
        for line in self._lines:
            self._displayed_non_pickable_objects.add(line)
        super().Display()

        # camera: perspective, looking from `direction` at the center of the bounding box,
        # distance chosen so that the projected bounding box fills the viewer
        xmin, ymin, zmin, xmax, ymax, zmax = self._extent()
        lower, upper = np.array((xmin, ymin, zmin)), np.array((xmax, ymax, zmax))
        center = (lower + upper) / 2
        direction = np.array(self.VIEWS.get(view, view) if isinstance(view, str) else view, dtype=float)
        direction /= np.linalg.norm(direction)
        # looking straight down: flight direction (-x) up, y axis to the right
        up = np.array((-1.0, 0.0, 0.0) if abs(direction[2]) > 0.999 else (0.0, 0.0, 1.0))
        right = np.cross(-direction, up)
        right /= np.linalg.norm(right)
        screen_up = np.cross(right, -direction)
        corners = np.array(list(itertools.product(*zip(lower, upper)))) - center
        half_width = np.abs(corners @ right).max()
        half_height = np.abs(corners @ screen_up).max()
        half_depth = (corners @ direction).max()
        # nearly parallel projection for views along an axis, perspective for oblique views
        fov = 10.0 if np.abs(direction).max() > 0.999 else 30.0
        tan = math.tan(math.radians(fov / 2))
        aspect = self._size[0] / self._size[1]
        distance = 1.1 * max(half_height / tan, half_width / (tan * aspect), 1e-6) + half_depth
        center, up = tuple(map(float, center)), tuple(map(float, up))
        position = tuple(map(float, np.array(center) + direction * distance))

        self._camera.mode = "perspective"
        self._camera.fov = fov
        self._camera.near = distance / 100
        self._camera.far = distance * 10
        self._camera.up = up
        self._camera.zoom = 1.0
        self._camera.position = position
        self._camera_target = center
        self._controller.target = center
        self._view = (position, center, up)
        self._update()

        for control in self._controls:
            if getattr(control, "description", None) == "Axes":
                control.value = axes
            elif getattr(control, "description", None) == "Grid":
                control.value = grid

        if legend:
            items = "".join(
                f'<span style="margin-right:1.5em; white-space:nowrap">'
                f'<span style="display:inline-block; width:0.9em; height:0.9em; background:{color};'
                f' border:1px solid #666; vertical-align:middle; margin-right:0.3em"></span>{label}</span>'
                for label, color in legend.items())
            _ipython_display(HTML(f"<div>{items}</div>"))

    def _reset(self, *args):
        position, center, up = self._view
        self._camera.up = up
        self._camera.position = position
        self._camera.zoom = 1.0
        self._controller.target = center
        self._update()

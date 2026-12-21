from OCC.Display.WebGl import jupyter_renderer as _jupyter_renderer
from OCC.Display.WebGl.jupyter_renderer import JupyterRenderer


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
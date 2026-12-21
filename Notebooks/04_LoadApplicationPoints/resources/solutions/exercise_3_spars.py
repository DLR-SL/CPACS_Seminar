# Solution: collect the faces of all spars and reuse intersect()
from OCC.Extend.TopologyUtils import TopologyExplorer

spar_faces = [face for spar in spars for face in TopologyExplorer(spar.get_spar_geometry()).faces()]
spar_pnts = intersect(edges, spar_faces)
print(f"{len(spar_faces)} spar faces, {len(spar_pnts)} intersection points")

# Result: no intersection points. The reference line runs at xsi = 0.3 ... 0.4 between
# the front and the rear spar (see the top view), so it never crosses a spar.

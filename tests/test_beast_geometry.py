import unittest
import plotly.graph_objects as go
from shapely.geometry import Polygon, LineString
from daniel_world_powers import BEAST_MOTIFS, _engrave_territory, _motif_svg

class BeastGeometryTests(unittest.TestCase):
    def test_shared_motifs_inside_irregular_territory(self):
        ring = [(0,0),(10,0),(10,3),(4,3),(4,10),(0,10),(0,0)]
        region = Polygon(ring)
        for power, strokes in BEAST_MOTIFS.items():
            with self.subTest(power=power):
                fig = go.Figure()
                _engrave_territory(fig,[{"geometry":{"type":"Polygon","coordinates":[ring]}}],power)
                self.assertEqual(len(fig.data),len(strokes))
                for trace in fig.data:
                    self.assertTrue(region.buffer(1e-8).covers(LineString(list(zip(trace.lon,trace.lat)))))
                self.assertEqual(_motif_svg(power,50,50,80,80).count("M"),len(strokes))

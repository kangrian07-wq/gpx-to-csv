import unittest
from gpx_to_csv import parse_points, haversine_m

GPX = """<?xml version="1.0"?>
<gpx version="1.1" xmlns="http://www.topografix.com/GPX/1/1">
 <trk><trkseg>
  <trkpt lat="0.0" lon="0.0"><ele>10</ele><time>2026-01-01T00:00:00Z</time></trkpt>
  <trkpt lat="0.0" lon="1.0"><ele>12</ele><time>2026-01-01T01:00:00Z</time></trkpt>
  <trkpt lat="1.0" lon="1.0"><ele>15</ele></trkpt>
 </trkseg></trk>
</gpx>
"""
class TestGpx(unittest.TestCase):
    def test_points_and_fields(self):
        rows = parse_points(GPX)
        self.assertEqual(len(rows), 3)
        self.assertEqual(rows[0]["ele"], "10")
        self.assertEqual(rows[0]["distance_m"], 0.0)
    def test_distance_accumulates(self):
        rows = parse_points(GPX)
        # One degree at the equator is about 111.2 km.
        self.assertAlmostEqual(rows[1]["distance_m"], 111195, delta=100)
        self.assertGreater(rows[2]["distance_m"], rows[1]["distance_m"])
    def test_haversine_zero(self):
        self.assertEqual(haversine_m(1, 2, 1, 2), 0.0)

if __name__ == "__main__":
    unittest.main()

# gpx-to-csv

Convert a GPX track (from a watch, Strava, OsmAnd, ...) to CSV:
`lat, lon, ele, time, distance_m`, where distance is cumulative
haversine meters from the start. Namespace-agnostic, zero dependencies.

## Try it in 1 minute

```bash
git clone https://github.com/kangrian07-wq/gpx-to-csv
cd gpx-to-csv
python3 gpx_to_csv.py examples/morning-run.gpx
python3 gpx_to_csv.py activity.gpx -o track.csv
```

## Tests

```bash
python3 -m unittest -v
```

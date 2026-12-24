#!/usr/bin/env python3
"""Convert a GPX track to CSV with cumulative distance.

Exports from watches and phone apps bury your route in XML. This flattens
every track point to latitude, longitude, elevation, time, and running
distance in meters (haversine). Standard library only.
"""
import argparse, csv, math, sys
import xml.etree.ElementTree as ET

def local(tag):
    return tag.rsplit("}", 1)[-1]

def haversine_m(lat1, lon1, lat2, lon2):
    r = 6371000.0
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp = math.radians(lat2 - lat1)
    dl = math.radians(lon2 - lon1)
    a = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * r * math.asin(math.sqrt(a))

def parse_points(xml_text):
    root = ET.fromstring(xml_text)
    points = []
    for el in root.iter():
        if local(el.tag) != "trkpt":
            continue
        child = {local(c.tag): (c.text or "").strip() for c in el}
        points.append({
            "lat": float(el.get("lat")), "lon": float(el.get("lon")),
            "ele": child.get("ele", ""), "time": child.get("time", ""),
        })
    total, prev = 0.0, None
    for pt in points:
        if prev is not None:
            total += haversine_m(prev["lat"], prev["lon"], pt["lat"], pt["lon"])
        pt["distance_m"] = round(total, 1)
        prev = pt
    return points

def main(argv=None):
    p = argparse.ArgumentParser(description="Convert GPX track points to CSV.")
    p.add_argument("file", help=".gpx file (or - for stdin)")
    p.add_argument("-o", "--output", help="write CSV here (default: stdout)")
    a = p.parse_args(argv)
    text = sys.stdin.read() if a.file == "-" else open(a.file, encoding="utf-8").read()
    rows = parse_points(text)
    out = open(a.output, "w", encoding="utf-8", newline="") if a.output else sys.stdout
    w = csv.DictWriter(out, fieldnames=["lat","lon","ele","time","distance_m"])
    w.writeheader(); w.writerows(rows)
    if a.output: out.close()
    total = rows[-1]["distance_m"] if rows else 0
    print(f"{len(rows)} points, {total} m total", file=sys.stderr)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())

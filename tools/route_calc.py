#!/usr/bin/env python3
"""CLI A->B flight distance, jet/heli time & fuel calculator using GTA6.fly Leonida dataset."""
import json, math, pathlib, sys

data = json.loads((pathlib.Path(__file__).resolve().parent.parent / "data" / "airfields.json").read_text(encoding="utf-8"))
afs = data["airfields"]
mpu = data["metersPerUnit"]

def find(q):
    ql = q.lower()
    for a in afs:
        if ql in a["slug"] or ql in a["name"].lower():
            return a
    raise SystemExit(f"Unknown airfield: {q}. Choices: " + ", ".join(a["slug"] for a in afs))

if len(sys.argv) < 3:
    print("Usage: python tools/route_calc.py <from> <to>")
    print("Available:", ", ".join(a["slug"] for a in afs))
    raise SystemExit(0)

a, b = find(sys.argv[1]), find(sys.argv[2])
km = math.hypot(b["x"] - a["x"], b["y"] - a["y"]) * mpu / 1000.0
mi = km * 0.621371
jet_s, heli_s = round(km * 1000 / 95), round(km * 1000 / 52)
fuel = min(98, max(4, round(km * 3.8))) if km > 0.01 else 0
print(f"{a['name']} -> {b['name']}")
print(f"Distance: {km:.1f} km ({mi:.1f} mi) | P-996 Jet: {jet_s//60}m {jet_s%60:02d}s | Heli: {heli_s//60}m {heli_s%60:02d}s | Est Fuel: ~{fuel}%")
print(f"Interactive map & video clips: https://gta6.fly/map/#{a['slug']}")

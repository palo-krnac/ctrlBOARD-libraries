#!/usr/bin/env python3
"""Writes the Würth Elektronik packs into index.json: one pack per group of kinds, so that nobody
has to fetch 800 MB of connectors and coils for a handful of capacitors.

  tools/wurth_packs.py index.json <version> <address of the release> <folder with the files>
  tools/wurth_packs.py index.json --regroup      (splits the pack already listed, files as they are)

Every pack carries the licence terms. A kind no group names goes into "Würth Elektronik - other".
"""
import hashlib
import json
import os
import sys

LICENCE = "Würth Elektronik eiSos licence terms (License_Terms_WE_KiCad_library.pdf)"
PAPER = "License_Terms_WE_KiCad_library.pdf"
GROUPS = [
    ("Wurth_Connectors", "Würth Elektronik - connectors", "Connectors and REDCUBE power terminals with 3D models",
     ["Connector", "Redcube"]),
    ("Wurth_Magnetics", "Würth Elektronik - inductors and transformers", "Inductors, transformers, ferrites, baluns and filters with 3D models",
     ["Inductor", "Transformer", "Ferrite", "Balun", "Filter"]),
    ("Wurth_Passives", "Würth Elektronik - capacitors and other passives", "Capacitors, resistors, varistors and crystals with 3D models",
     ["Capacitor", "Resistor", "Varistor", "Crystal"]),
    ("Wurth_Optoelectronics", "Würth Elektronik - LEDs and optoelectronics", "LEDs, IC LEDs, infrared, ultraviolet, lasers, displays, optocouplers and optical sensors with 3D models",
     ["Led", "Icled", "Infrared", "Ultraviolet", "Laser", "Display7segment", "Optocoupler", "Opticalsensor"]),
    ("Wurth_Electromechanical", "Würth Elektronik - switches, shielding and assembly", "Switches, shielding cabinets and assembly parts (spacers, standoffs) with 3D models",
     ["Switch", "Shielding", "Assembly"]),
    ("Wurth_Modules", "Würth Elektronik - power modules, radio and sensors", "MagI³C power modules, radio modules, antennas, sensors and diodes with 3D models",
     ["Magic", "Radio", "Antenna", "Sensor", "Diode"]),
]
OTHER = ("Wurth_Other", "Würth Elektronik - other", "Parts of Würth Elektronik that fit no other pack", [])


def kind_of(name):
    stem = name.rsplit(".", 1)[0]
    return stem[len("Wurth_"):] if stem.startswith("Wurth_") else ""


def main():
    index = sys.argv[1]
    with open(index, encoding="utf-8") as handle:
        data = json.load(handle)
    if sys.argv[2] == "--regroup":
        old = [p for p in data["packs"] if p["id"].startswith("Wurth_")]
        version = old[0]["version"]
        files = {f["name"]: f for p in old for f in p["files"]}.values()
    else:
        version, address, folder = sys.argv[2:5]
        files = []
        for name in sorted(os.listdir(folder)):
            path = os.path.join(folder, name)
            if not os.path.isfile(path):
                continue
            digest = hashlib.sha256()
            with open(path, "rb") as handle:
                for block in iter(lambda: handle.read(1 << 20), b""):
                    digest.update(block)
            files.append({"name": name, "url": f"{address}/{name}", "size": os.path.getsize(path), "sha256": digest.hexdigest()})
    files = sorted(files, key=lambda f: f["name"])
    paper = [f for f in files if f["name"] == PAPER]
    if not paper:
        sys.exit("the licence terms are missing")
    named = {kind for group in GROUPS for kind in group[3]}
    packs = []
    for pack_id, title, description, kinds in GROUPS + [OTHER]:
        mine = [f for f in files if f["name"] != PAPER and (kind_of(f["name"]) in kinds if kinds else kind_of(f["name"]) not in named)]
        if mine:
            packs.append({"id": pack_id, "title": title, "description": description, "license": LICENCE, "version": version, "files": paper + mine})
            print(f"{pack_id}: {len(mine)} files, {sum(f['size'] for f in mine) / 1e6:.1f} MB")
    data["packs"] = sorted([p for p in data["packs"] if not p["id"].startswith("Wurth_")] + packs, key=lambda p: p["title"].lower())
    with open(index, "w", encoding="utf-8") as handle:
        json.dump(data, handle, ensure_ascii=False, indent=1)
        handle.write("\n")


main()

#!/usr/bin/env python3
"""Puts a pack into index.json: its files with their sizes and checksums.

  tools/make_index.py index.json <id> <title> <version> <licence> <description> <address of the release> <folder with the files>

An entry of the same id is replaced; the other packs stay as they are.
"""
import hashlib
import json
import os
import sys

index, pack_id, title, version, licence, description, address, folder = sys.argv[1:9]
files = []
for name in sorted(os.listdir(folder)):
    path = os.path.join(folder, name)
    if not os.path.isfile(path):
        continue
    with open(path, "rb") as handle:
        digest = hashlib.sha256()
        for block in iter(lambda: handle.read(1 << 20), b""):
            digest.update(block)
    files.append({"name": name, "url": f"{address}/{name}", "size": os.path.getsize(path), "sha256": digest.hexdigest()})
if not files:
    sys.exit("no files in " + folder)

with open(index, encoding="utf-8") as handle:
    data = json.load(handle)
entry = {"id": pack_id, "title": title, "description": description, "license": licence, "version": version, "files": files}
data["packs"] = sorted([p for p in data.get("packs", []) if p.get("id") != pack_id] + [entry], key=lambda p: p["title"].lower())
with open(index, "w", encoding="utf-8") as handle:
    json.dump(data, handle, ensure_ascii=False, indent=1)
    handle.write("\n")
print(f"{pack_id} {version}: {len(files)} files, {sum(f['size'] for f in files) / 1e6:.1f} MB")

#!/usr/bin/env python3
"""Write a minimal valid GLB (one triangle) with the stdlib. usage: make_fixture_glb.py out.glb"""
import json, struct, sys
pos = struct.pack("<9f", 0, 0, 0, 1, 0, 0, 0, 1, 0)
doc = {"asset": {"version": "2.0"}, "scenes": [{"nodes": [0]}], "scene": 0, "nodes": [{"mesh": 0}],
       "meshes": [{"primitives": [{"attributes": {"POSITION": 0}}]}],
       "buffers": [{"byteLength": len(pos)}], "bufferViews": [{"buffer": 0, "byteOffset": 0, "byteLength": len(pos)}],
       "accessors": [{"bufferView": 0, "componentType": 5126, "count": 3, "type": "VEC3", "min": [0, 0, 0], "max": [1, 1, 0]}]}
j = json.dumps(doc).encode(); j += b" " * ((4 - len(j) % 4) % 4)
b = pos + b"\0" * ((4 - len(pos) % 4) % 4)
total = 12 + 8 + len(j) + 8 + len(b)
with open(sys.argv[1], "wb") as f:
    f.write(struct.pack("<4sII", b"glTF", 2, total))
    f.write(struct.pack("<I4s", len(j), b"JSON") + j)
    f.write(struct.pack("<I4s", len(b), b"BIN\0") + b)

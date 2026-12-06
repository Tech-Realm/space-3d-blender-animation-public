#!/usr/bin/env python3
"""Print facts about a .glb (stdlib only): meshes, animations, skins, extensionsUsed, bytes.
usage: glb_info.py file.glb [--json]"""
import json, struct, sys

def read(path):
    b = open(path, "rb").read()
    magic, ver, length = struct.unpack_from("<4sII", b, 0)
    if magic != b"glTF":
        raise SystemExit("not a GLB: %s" % path)
    clen, ctype = struct.unpack_from("<I4s", b, 12)
    doc = json.loads(b[20:20 + clen].decode("utf-8"))
    return {"version": ver, "bytes": length, "meshes": len(doc.get("meshes", [])),
            "animations": len(doc.get("animations", [])), "skins": len(doc.get("skins", [])),
            "nodes": len(doc.get("nodes", [])), "extensionsUsed": doc.get("extensionsUsed", [])}

if __name__ == "__main__":
    info = read(sys.argv[1])
    if "--json" in sys.argv:
        print(json.dumps(info))
    else:
        for k, v in info.items():
            print("%s: %s" % (k, v))

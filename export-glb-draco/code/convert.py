"""Run inside Blender: blender -b --factory-startup --python convert.py -- --in FILE|demo --out out.glb [--draco] [--level 0-10]"""
import argparse, os, sys
import bpy

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
p = argparse.ArgumentParser()
p.add_argument("--in", dest="src", required=True)
p.add_argument("--out", required=True)
p.add_argument("--draco", action="store_true")
p.add_argument("--level", type=int, default=6)
a = p.parse_args(argv)

bpy.ops.wm.read_factory_settings(use_empty=True)
src = a.src
ext = os.path.splitext(src)[1].lower()
if src == "demo":
    bpy.ops.mesh.primitive_uv_sphere_add(segments=64, ring_count=32)
elif ext == ".fbx":
    bpy.ops.import_scene.fbx(filepath=src)
elif ext == ".obj":
    bpy.ops.wm.obj_import(filepath=src)
elif ext in (".gltf", ".glb"):
    bpy.ops.import_scene.gltf(filepath=src)
elif ext == ".stl":
    bpy.ops.wm.stl_import(filepath=src)
elif ext == ".blend":
    bpy.ops.wm.open_mainfile(filepath=src)
else:
    raise SystemExit("unsupported input: %s" % ext)

for o in bpy.context.scene.objects:
    if o.type == "MESH":
        o.select_set(True)
        bpy.context.view_layer.objects.active = o
if bpy.context.selected_objects:
    bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)

os.makedirs(os.path.dirname(os.path.abspath(a.out)) or ".", exist_ok=True)
kw = dict(filepath=os.path.abspath(a.out), export_format="GLB")
if a.draco:
    kw.update(export_draco_mesh_compression_enable=True, export_draco_mesh_compression_level=a.level)
bpy.ops.export_scene.gltf(**kw)
print("EXPORTED", a.out)

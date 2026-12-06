"""Run inside Blender: -- --in FILE|demo --out model.stl [--size-mm 80]"""
import argparse, os, sys
import bpy, bmesh

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
p = argparse.ArgumentParser(); p.add_argument("--in", dest="src", required=True); p.add_argument("--out", required=True)
p.add_argument("--size-mm", type=float, default=0); a = p.parse_args(argv)
bpy.ops.wm.read_factory_settings(use_empty=True)
ext = os.path.splitext(a.src)[1].lower()
if a.src == "demo":
    bpy.ops.mesh.primitive_cube_add(size=0.04)
elif ext in (".glb", ".gltf"):
    bpy.ops.import_scene.gltf(filepath=a.src)
elif ext == ".fbx":
    bpy.ops.import_scene.fbx(filepath=a.src)
elif ext == ".obj":
    bpy.ops.wm.obj_import(filepath=a.src)
elif ext == ".stl":
    bpy.ops.wm.stl_import(filepath=a.src)
meshes = [o for o in bpy.context.scene.objects if o.type == "MESH"]
for o in meshes:
    o.select_set(True); bpy.context.view_layer.objects.active = o
if len(meshes) > 1:
    bpy.ops.object.join()
obj = bpy.context.active_object
bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
if a.size_mm:
    longest = max(obj.dimensions) or 1
    s = (a.size_mm / 1000.0) / longest
    obj.scale = (s, s, s)
    bpy.ops.object.transform_apply(scale=True)
bm = bmesh.new(); bm.from_mesh(obj.data)
nm = sum(1 for e in bm.edges if not e.is_manifold)
bm.free()
os.makedirs(os.path.dirname(os.path.abspath(a.out)) or ".", exist_ok=True)
bpy.ops.wm.stl_export(filepath=os.path.abspath(a.out), export_selected_objects=True, global_scale=1000.0)
print("non_manifold_edges: %d" % nm)
print("size_mm: %s" % ", ".join("%.1f" % (d * 1000) for d in obj.dimensions))

"""Run inside Blender: writes a demo FBX (for the FBX -> GLB round-trip check). -- --out file.fbx"""
import os, sys
import bpy
out = sys.argv[sys.argv.index("--") + 1:][1]
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.mesh.primitive_torus_add()
os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
bpy.ops.export_scene.fbx(filepath=os.path.abspath(out))

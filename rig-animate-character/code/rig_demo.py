"""Run inside Blender: blender -b --factory-startup --python rig_demo.py -- --out out/character.glb
Builds a simple body, a 4-bone armature (root, spine, upper arm, forearm), binds with automatic weights,
keys a 24-frame wave and exports an animated skinned GLB."""
import argparse, math, os, sys
import bpy

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
p = argparse.ArgumentParser(); p.add_argument("--out", required=True); a = p.parse_args(argv)
bpy.ops.wm.read_factory_settings(use_empty=True)

# body: a subdivided cylinder (torso) + a horizontal cylinder (arm) joined
bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=0.3, depth=2.0, location=(0, 0, 1.0))
torso = bpy.context.active_object
bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=0.1, depth=1.2, location=(0.9, 0, 1.7), rotation=(0, math.radians(90), 0))
arm = bpy.context.active_object
for o in (torso, arm):
    o.select_set(True)
bpy.context.view_layer.objects.active = torso
bpy.ops.object.join()
body = bpy.context.active_object
bpy.ops.object.mode_set(mode="EDIT")
bpy.ops.mesh.select_all(action="SELECT")
bpy.ops.mesh.subdivide(number_cuts=6)
bpy.ops.object.mode_set(mode="OBJECT")

bpy.ops.object.armature_add(location=(0, 0, 0))
rig = bpy.context.active_object
bpy.ops.object.mode_set(mode="EDIT")
eb = rig.data.edit_bones
root = eb[0]; root.name = "root"; root.head = (0, 0, 0); root.tail = (0, 0, 0.9)
spine = eb.new("spine"); spine.head = (0, 0, 0.9); spine.tail = (0, 0, 1.8); spine.parent = root
upper = eb.new("upper_arm"); upper.head = (0.3, 0, 1.7); upper.tail = (0.9, 0, 1.7); upper.parent = spine
fore = eb.new("forearm"); fore.head = (0.9, 0, 1.7); fore.tail = (1.5, 0, 1.7); fore.parent = upper
bpy.ops.object.mode_set(mode="OBJECT")

body.select_set(True); rig.select_set(True)
bpy.context.view_layer.objects.active = rig
bpy.ops.object.parent_set(type="ARMATURE_AUTO")

bpy.ops.object.mode_set(mode="POSE")
act = bpy.data.actions.new("wave")
rig.animation_data_create(); rig.animation_data.action = act
pb = rig.pose.bones
for f, up, fo in ((1, 0, 0), (7, 35, 50), (13, 10, -30), (19, 35, 50), (24, 0, 0)):
    pb["upper_arm"].rotation_mode = "XYZ"; pb["forearm"].rotation_mode = "XYZ"
    pb["upper_arm"].rotation_euler = (0, math.radians(-up), 0)
    pb["forearm"].rotation_euler = (0, math.radians(-fo), 0)
    pb["upper_arm"].keyframe_insert("rotation_euler", frame=f)
    pb["forearm"].keyframe_insert("rotation_euler", frame=f)
bpy.ops.object.mode_set(mode="OBJECT")
bpy.context.scene.frame_start, bpy.context.scene.frame_end = 1, 24

os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
bpy.ops.object.select_all(action="SELECT")
bpy.ops.export_scene.gltf(filepath=os.path.abspath(a.out), export_format="GLB", export_animations=True, export_skins=True)
print("EXPORTED", a.out)

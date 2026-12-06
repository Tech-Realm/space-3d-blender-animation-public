"""Run inside Blender: blender -b [file.blend] --python render_scene.py -- --out DIR [--frames 1-24] ..."""
import argparse, math, os, sys
import bpy

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
p = argparse.ArgumentParser()
p.add_argument("--out", required=True)
p.add_argument("--frames", default="1")
p.add_argument("--res", default="640x360")
p.add_argument("--engine", default="CYCLES")
p.add_argument("--samples", type=int, default=16)
p.add_argument("--device", default="CPU")
p.add_argument("--use-file", action="store_true")
a = p.parse_args(argv)

scene = bpy.context.scene
if not a.use_file:
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    bpy.ops.mesh.primitive_monkey_add(location=(0, 0, 0))
    obj = bpy.context.active_object
    bpy.ops.object.shade_smooth()
    obj.rotation_euler = (0, 0, 0)
    obj.keyframe_insert("rotation_euler", frame=1)
    obj.rotation_euler = (0, 0, math.radians(360))
    obj.keyframe_insert("rotation_euler", frame=48)
    bpy.ops.mesh.primitive_plane_add(size=10, location=(0, 0, -1.2))
    bpy.ops.object.light_add(type="AREA", location=(3, -3, 4))
    bpy.context.active_object.data.energy = 800
    bpy.ops.object.camera_add(location=(0, -5, 1.2), rotation=(math.radians(80), 0, 0))
    scene.camera = bpy.context.active_object
    world = bpy.data.worlds.new("w")
    world.color = (0.05, 0.05, 0.06)
    scene.world = world
    scene.frame_start, scene.frame_end = 1, 48

engine = a.engine.upper()
if engine.startswith("EEVEE"):
    for cand in ("BLENDER_EEVEE_NEXT", "BLENDER_EEVEE"):
        try:
            scene.render.engine = cand
            break
        except TypeError:
            continue
else:
    scene.render.engine = "CYCLES"
    scene.cycles.samples = a.samples
    scene.cycles.device = "GPU" if a.device.upper() == "GPU" else "CPU"
    if a.device.upper() == "GPU":
        prefs = bpy.context.preferences.addons["cycles"].preferences
        for backend in ("OPTIX", "CUDA", "METAL", "HIP", "ONEAPI"):
            try:
                prefs.compute_device_type = backend
                prefs.get_devices()
                if any(d.type != "CPU" for d in prefs.devices):
                    for d in prefs.devices:
                        d.use = True
                    break
            except TypeError:
                continue

w_, h_ = (int(x) for x in a.res.lower().split("x"))
scene.render.resolution_x, scene.render.resolution_y = w_, h_
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = "PNG"
os.makedirs(a.out, exist_ok=True)
lo, _, hi = a.frames.partition("-")
lo, hi = int(lo), int(hi or lo)
for f in range(lo, hi + 1):
    scene.frame_set(f)
    scene.render.filepath = os.path.join(os.path.abspath(a.out), "frame_%04d.png" % f)
    bpy.ops.render.render(write_still=True)
print("RENDERED %d frame(s) to %s" % (hi - lo + 1, a.out))

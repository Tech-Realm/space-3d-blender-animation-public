# headless-blender-render

Render a Blender scene (or a generated test scene) headless from the command line: frames to PNG with Cycles (CPU/GPU) or Eevee, resolution and sample count as flags.

## Goal

Turn a .blend file (or nothing: a test scene is built) into rendered PNG frames without opening the Blender UI, so an agent can render on a Mac, our own server or a rented GPU.

## Steps

1. Check Blender: `blender --version` (5.x LTS on the Mac via Homebrew).
2. Render: `bash code/render.sh --blend scene.blend --out out --frames 1-24 --res 1920x1080 --engine CYCLES --samples 64` (omit --blend for the built-in test scene).
3. On a GPU box add `--device GPU` (Cycles picks CUDA/OptiX/Metal if available, else stays on CPU).
4. Encode frames if needed: `ffmpeg -framerate 24 -i out/frame_%04d.png -c:v libx264 -pix_fmt yuv420p out.mp4`.
5. Look at real frames (not just exit codes) before calling it done.

## Edge cases

- Eevee needs a GPU/OpenGL context; on headless Linux without a GPU use Cycles CPU.
- Engine id differs across versions (BLENDER_EEVEE vs BLENDER_EEVEE_NEXT); render_scene.py tries both.
- Relative texture paths break when the .blend moves; run `File > External Data > Make Paths Relative` or pack resources first.
- GPU-less VMs cannot run GPU compositors at all (seen with DaVinci Resolve seats); Blender Cycles CPU still works there.

## Don'ts

- Don't judge a render by the exit code alone; open a frame.
- Don't render long sequences on a shared box without a frame range and a time budget.
- Don't commit rendered frames or .blend1 backups to a space (link big media from the host instead).

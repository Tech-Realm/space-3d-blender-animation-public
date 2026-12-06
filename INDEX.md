<!-- lp:generated:start -->
# 3D, Blender & animation (public packs): pack index

Space `3d-blender-animation-public` · category video-media · visibility public-approved · owner waleed

## video-media

### 3d-printing 1.0.0

Prepare a model for 3D printing with headless Blender: apply transforms, report non-manifold edges, set real-world size in mm and export STL.

Goal: A watertight STL at the right physical size that a slicer accepts without repair.

- path: `3d-printing/`
- keys: none
- tools: blender
- tested with: claude-opus-5-5
- checks: L2 test-verified · 1/1 via local-blender · reliability 7/7

### export-glb-draco 1.0.0

Convert FBX/OBJ/GLTF/STL/.blend to a web-ready GLB with optional Draco mesh compression via headless Blender, and inspect the result (meshes, animations, extensions, size) with a stdlib script.

Goal: One command turns whatever 3D file a client or tool hands us into a compact GLB a browser (three.js, model-viewer) can load.

- path: `export-glb-draco/`
- keys: none
- tools: blender, python3
- tested with: claude-opus-5-5
- checks: L2 test-verified · 2/2 via local-blender · reliability 7/7

### headless-blender-render 1.0.0

Render a Blender scene (or a generated test scene) headless from the command line: frames to PNG with Cycles (CPU/GPU) or Eevee, resolution and sample count as flags.

Goal: Turn a .blend file (or nothing: a test scene is built) into rendered PNG frames without opening the Blender UI, so an agent can render on a Mac, our own server or a rented GPU.

- path: `headless-blender-render/`
- keys: VAST_API_KEY
- tools: blender
- tested with: claude-opus-5-5
- checks: L2 test-verified · 2/2 via local-blender · reliability 7/7

### rig-animate-character 1.0.0

Rig a character (armature + automatic weights), keyframe a motion and export an animated, skinned GLB; plus the rigging lessons from our vector-rig work (elbow joints, rotation-invariant joint discs, review at 10-20 fps).

Goal: Produce an animated character file an engine or web viewer can play: mesh bound to an armature, a named action, exported as GLB with skin + animation.

- path: `rig-animate-character/`
- keys: none
- tools: blender, python3
- tested with: claude-opus-5-5
- checks: L2 test-verified · 1/1 via local-blender · reliability 7/7

### threejs-viewer 1.0.0

A no-build three.js GLB viewer (import map + CDN, GLTFLoader + DRACOLoader, orbit controls, auto-fit camera, animation playback) with a Playwright check: model loads, no console errors, no horizontal scroll at 390px.

Goal: Show any GLB (Draco or not, animated or not) on a web page with sane defaults, verified headless.

- path: `threejs-viewer/`
- keys: none
- tools: python3, playwright-python, chromium, network (jsdelivr + gstatic CDNs)
- tested with: claude-opus-5-5
- checks: L2 test-verified · 1/1 via static-local · reliability 7/7
<!-- lp:generated:end -->

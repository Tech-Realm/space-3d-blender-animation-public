# rig-animate-character

Rig a character (armature + automatic weights), keyframe a motion and export an animated, skinned GLB; plus the rigging lessons from our vector-rig work (elbow joints, rotation-invariant joint discs, review at 10-20 fps).

## Goal

Produce an animated character file an engine or web viewer can play: mesh bound to an armature, a named action, exported as GLB with skin + animation.

## Steps

1. Model or import the character mesh (FBX/OBJ/GLB) and apply scale/rotation (Ctrl-A).
2. Add an armature with real joints for every bend the motion needs (neck, waist, shoulders, ELBOWS, wrists, hips, knees, ankles).
3. Parent mesh to armature with automatic weights (`object.parent_set(type='ARMATURE_AUTO')`), then fix weights where limbs collapse.
4. Keyframe the action on the beat if there is music (measure BPM, place key poses on beats).
5. Export GLB with animations: `blender -b --python code/rig_demo.py -- --out out/character.glb` shows the full scripted path on a demo body.
6. Verify with `python3 code/glb_info.py out/character.glb`: skins >= 1, animations >= 1.
7. Review the motion by pulling real frames at 10-20 fps (ffmpeg) or in the three.js viewer, not sparse filmstrips.

## Edge cases

- A limb without an elbow cannot do raised-arm poses: it renders as a plank. Cut limbs at the joint.
- For 2D/vector rigs give both halves of a joint the same disc centred on the pivot; a disc is rotation invariant so no seam opens at any bend.
- Anything drawn behind a moving feature (eye sockets, brow, hairline) must be solid, or the background shows through when the feature moves.
- Verify the rotation sign on a test render first (in some 2D tools positive rotation is clockwise on screen).
- Long arms raised to ~120 degrees turn into horizontal bars across the frame; keep poses asymmetric so two arms don't overlap into one stick.
- Sparse filmstrips alias: a 500 ms strip against a 518 ms swing hides a broken loop.

## Don'ts

- Don't use leaked or unlicensed production rigs/assets; build or license your own character.
- Don't animate flat cut-out thumbnails and call it a rig: nothing bends, it always reads as paper.
- Don't approve a motion from a single still.

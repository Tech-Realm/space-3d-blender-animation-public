# Evidence: export-glb-draco

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check export-glb-draco`.

## Checks

```yaml
checks:
  - name: demo-to-draco-glb
    run: "rm -rf out && blender -b --factory-startup -noaudio --python code/convert.py -- --in demo --out out/demo.glb --draco >/dev/null 2>&1; python3 code/glb_info.py out/demo.glb --json"
    timeout: 300
    expect_regex: "KHR_draco_mesh_compression"
  - name: fbx-roundtrip
    run: "blender -b --factory-startup -noaudio --python code/fbx_demo.py -- --out out/torus.fbx >/dev/null 2>&1 && blender -b --factory-startup -noaudio --python code/convert.py -- --in out/torus.fbx --out out/torus.glb >/dev/null 2>&1; python3 code/glb_info.py out/torus.glb --json"
    timeout: 300
    expect_regex: "\"meshes\": [1-9]"
rubric:
  - "GLB loads in a browser viewer at the right scale and orientation."
  - "File size fits the target (phones: aim for a few MB)."
```

## Version 1.0.0: 7 of 7 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T10:10:32 | local-blender | default | darwin-a8f040c2 | PASS | 5.72 |
| 2026-12-04T17:55:57 | local-blender | default | darwin-a8f040c2 | PASS | 10.77 |
| 2026-12-04T17:56:04 | local-blender | default | darwin-a8f040c2 | PASS | 7.64 |
| 2026-12-04T17:56:13 | local-blender | default | darwin-a8f040c2 | PASS | 8.93 |
| 2026-12-04T18:07:43 | local-blender | default | darwin-a8f040c2 | PASS | 8.63 |
| 2026-12-04T18:07:51 | local-blender | default | darwin-a8f040c2 | PASS | 7.65 |
| 2026-12-04T18:07:58 | local-blender | default | darwin-a8f040c2 | PASS | 7.17 |


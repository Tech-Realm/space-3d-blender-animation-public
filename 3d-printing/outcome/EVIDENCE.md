# Evidence: 3d-printing

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check 3d-printing`.

## Checks

```yaml
checks:
  - name: demo-stl-manifold
    run: "rm -rf out && blender -b --factory-startup -noaudio --python code/export_stl.py -- --in demo --out out/demo.stl --size-mm 40 2>/dev/null | grep -E 'non_manifold_edges|size_mm' && test -s out/demo.stl"
    timeout: 300
    expect_regex: "non_manifold_edges: 0"
rubric:
  - "Slicer shows no errors and the expected size."
```

## Version 1.0.0: 7 of 7 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T10:10:29 | local-blender | default | darwin-a8f040c2 | PASS | 3.15 |
| 2026-12-04T17:55:51 | local-blender | default | darwin-a8f040c2 | PASS | 5.04 |
| 2026-12-04T17:55:53 | local-blender | default | darwin-a8f040c2 | PASS | 2.44 |
| 2026-12-04T17:55:56 | local-blender | default | darwin-a8f040c2 | PASS | 2.12 |
| 2026-12-04T18:07:38 | local-blender | default | darwin-a8f040c2 | PASS | 3.16 |
| 2026-12-04T18:07:40 | local-blender | default | darwin-a8f040c2 | PASS | 2.38 |
| 2026-12-04T18:07:43 | local-blender | default | darwin-a8f040c2 | PASS | 2.73 |


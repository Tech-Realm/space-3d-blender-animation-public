# Evidence: rig-animate-character

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check rig-animate-character`.

## Checks

```yaml
checks:
  - name: export-animated-glb
    run: "rm -rf out && blender -b --factory-startup -noaudio --python code/rig_demo.py -- --out out/character.glb >/dev/null 2>&1; python3 code/glb_info.py out/character.glb --json"
    timeout: 300
    expect_regex: "\"animations\": [1-9].*\"skins\": [1-9]"
rubric:
  - "Every bend the motion needs has a joint (elbows included)."
  - "Motion reviewed at 10-20 fps, no seams or see-through gaps."
  - "Key poses land on beats when there is music."
```

## Version 1.0.0: 7 of 7 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T10:10:32 | local-blender | default | darwin-a8f040c2 | PASS | 1.55 |
| 2026-12-04T17:55:52 | local-blender | default | darwin-a8f040c2 | PASS | 6.09 |
| 2026-12-04T17:55:54 | local-blender | default | darwin-a8f040c2 | PASS | 2.32 |
| 2026-12-04T17:55:57 | local-blender | default | darwin-a8f040c2 | PASS | 2.58 |
| 2026-12-04T18:07:38 | local-blender | default | darwin-a8f040c2 | PASS | 3.8 |
| 2026-12-04T18:07:41 | local-blender | default | darwin-a8f040c2 | PASS | 2.28 |
| 2026-12-04T18:07:43 | local-blender | default | darwin-a8f040c2 | PASS | 2.69 |


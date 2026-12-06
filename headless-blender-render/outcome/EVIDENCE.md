# Evidence: headless-blender-render

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check headless-blender-render`.

## Checks

```yaml
checks:
  - name: blender-present
    run: "blender --version"
    expect_regex: "Blender \\d+\\.\\d+"
  - name: render-one-frame
    run: "rm -rf out && bash code/render.sh --out out --frames 1 --res 320x180 --engine CYCLES --samples 4 && test -s out/frame_0001.png && echo ok"
    timeout: 300
    expect_stdout: "ok"
rubric:
  - "The rendered frame shows the subject lit and in frame (open it)."
  - "Frame count matches the requested range."
```

## Version 1.0.0: 7 of 7 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T10:10:32 | local-blender | default | darwin-a8f040c2 | PASS | 2.38 |
| 2026-12-04T17:55:53 | local-blender | default | darwin-a8f040c2 | PASS | 7.19 |
| 2026-12-04T17:55:57 | local-blender | default | darwin-a8f040c2 | PASS | 3.46 |
| 2026-12-04T17:56:00 | local-blender | default | darwin-a8f040c2 | PASS | 3.15 |
| 2026-12-04T18:07:40 | local-blender | default | darwin-a8f040c2 | PASS | 5.47 |
| 2026-12-04T18:07:44 | local-blender | default | darwin-a8f040c2 | PASS | 3.92 |
| 2026-12-04T18:07:48 | local-blender | default | darwin-a8f040c2 | PASS | 4.3 |


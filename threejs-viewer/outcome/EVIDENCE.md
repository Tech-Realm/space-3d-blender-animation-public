# Evidence: threejs-viewer

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check threejs-viewer`.

## Checks

```yaml
checks:
  - name: viewer-loads-glb
    run: "python3 code/check_viewer.py"
    timeout: 180
    expect_stdout: "viewer ok"
    network: true
rubric:
  - "Model is centred and fully in view on desktop and phone."
  - "Animated models play their first clip."
```

## Version 1.0.0: 7 of 7 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T10:10:35 | static-local | default | darwin-a8f040c2 | PASS | 3.11 |
| 2026-12-04T17:55:53 | static-local | default | darwin-a8f040c2 | PASS | 7.33 |
| 2026-12-04T17:56:00 | static-local | default | darwin-a8f040c2 | PASS | 6.55 |
| 2026-12-04T17:56:14 | static-local | default | darwin-a8f040c2 | PASS | 14.26 |
| 2026-12-04T18:07:45 | static-local | default | darwin-a8f040c2 | PASS | 10.12 |
| 2026-12-04T18:07:51 | static-local | default | darwin-a8f040c2 | PASS | 6.76 |
| 2026-12-04T18:07:59 | static-local | default | darwin-a8f040c2 | PASS | 7.5 |


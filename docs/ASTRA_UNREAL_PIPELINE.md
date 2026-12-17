# Astra ↔ Unreal Asset Contract

The manifest is the single source of truth between Blender and Unreal.

## Pipeline phases

1. **Recon** — read schema, existing scripts, config.
2. **Blender authoring** — generate rig/mesh/anim, export FBX + `manifest.json`.
3. **Validation gate** — `pytest tests/test_manifest_contract.py` must exit 0.
4. **Unreal C++** — components that read the manifest and named sockets.
5. **Integration verification** — sockets, bones, files, build status.

## Coordinate system (default)

| Setting        | Value   |
|----------------|---------|
| Units          | cm      |
| Up axis        | Z       |
| Forward axis   | -Y      |
| Handedness     | left    |

## Required bones / sockets (default character)

| Name            | Purpose        |
|-----------------|----------------|
| `root`          | root bone      |
| `pelvis`        | pelvis bone    |
| `ik_foot_l`     | left foot IK   |
| `ik_foot_r`     | right foot IK  |
| `ik_hand_l`     | left hand IK   |
| `ik_hand_r`     | right hand IK  |
| `waterline`     | water interaction |
| `terrain_probe` | terrain adaptation |

If the user supplies a different naming convention, the C++ must read names from the manifest rather than hard-coding them.

## Invocation rules (codex-sandbox)

- `run_command` is **argv-only**. Never use shell syntax.
- Blender must run with `--background`.
- Generators write only under `pipeline/out/`.
- Long jobs use `pipeline/scripts/detached_run.py` + `check_pid.py`.

## Manifest schema

See `workspaces/astra-unreal/pipeline/manifest.schema.json`.

## Validation

```bash
python -m pytest tests/test_manifest_contract.py -q
```

Checks:

- schema validation
- required sockets present
- exported files exist
- animation ranges sane
- no duplicate socket names

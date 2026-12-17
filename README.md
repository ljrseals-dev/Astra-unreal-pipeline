# Astra Unreal Pipeline

**Astra → Codex → Blender Python** (offline procedural authoring of meshes, armatures, skin weights, and animation clips)  
**Unreal C++** (runtime behavior, IK, terrain adaptation, water interaction, state machines, physics)

This repository is a self-contained workspace template + contract for integrating the Astra asset-authoring agent with [codex-sandbox](https://github.com/ljrseals-dev/codex-sandbox).

## Architecture

```text
Astra/Codex
  └─ Blender Python generators
       ├─ mesh + UV + materials
       ├─ armature + weights
       ├─ animation clips
       └─ manifest.json
            ↓ export/import
Unreal C++
  ├─ skeletal mesh + anim blueprint
  ├─ IK / foot placement
  ├─ terrain adaptation
  ├─ water interaction
  └─ gameplay state machine
```

The **workspace is the handoff boundary**. Blender writes only to `pipeline/out/`; Unreal reads only from `pipeline/out/`.

## Quick layout

```text
workspaces/astra-unreal/
├── pipeline/
│   ├── manifest.schema.json
│   ├── blender/
│   │   ├── generate_character.py
│   │   ├── generate_rig.py
│   │   ├── generate_anim.py
│   │   └── export_fbx.py
│   ├── scripts/
│   │   ├── detached_run.py
│   │   └── check_pid.py
│   └── out/                  # generated .fbx + manifest.json
├── unreal/
│   └── Source/AstraRuntime/
│       ├── AstraCharacter.*
│       ├── AstraIKComponent.*
│       ├── AstraTerrainComponent.*
│       └── AstraWaterComponent.*
└── tests/
    └── test_manifest_contract.py
```

## Handoff contract

See [docs/ASTRA_UNREAL_PIPELINE.md](docs/ASTRA_UNREAL_PIPELINE.md).

Key rules:

1. **Asset manifest** — mesh/armature/animation names, clip ranges, loop flags, frame rate, units.
2. **Skeleton convention** — bone naming, hierarchy, root/pelvis, IK chains, sockets, twist bones.
3. **Export format** — FBX with consistent scale, axis, and root motion rules.
4. **Animation metadata** — locomotion clips, turn-in-place, IK targets, terrain/water tags.
5. **Runtime contract** — Unreal components expect specific bone/socket names from the manifest.
6. **Validation gate** — `pytest tests/test_manifest_contract.py` must pass before Unreal C++ is generated.

## Running inside codex-sandbox

1. Copy `workspaces/astra-unreal/` into a session workspace.
2. Use the `astra_master` prompt profile (`backend/prompts/astra_master.py`).
3. Extend `config/config.example.yaml` with Blender/Unreal paths and raised `command_timeout`.
4. Optional: enable the `browse_url` tool for documentation lookup (domain allow-listed).

Long-running Blender/Unreal jobs should use the detached-job protocol:

```json
["python", "pipeline/scripts/detached_run.py",
 "--log", "pipeline/out/blender.log",
 "--pidfile", "pipeline/out/blender.pid",
 "--", "blender", "--background", "--python", "pipeline/blender/export_fbx.py",
 "--", "--manifest", "pipeline/out/manifest.json", "--out", "pipeline/out"]
```

Then poll with `check_pid.py`.

## License

MIT (or match the parent codex-sandbox license).

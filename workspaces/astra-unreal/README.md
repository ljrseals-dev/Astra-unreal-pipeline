# Astra-Unreal Session Workspace

This is the default session workspace for the Astra asset-authoring agent.

## Directory contract

| Path | Role |
|------|------|
| `pipeline/manifest.schema.json` | JSON Schema for the handoff manifest |
| `pipeline/blender/*.py` | Headless Blender generators (argv-only) |
| `pipeline/scripts/detached_run.py` | Start long jobs outside the agent timeout |
| `pipeline/scripts/check_pid.py` | Poll detached job status + log tail |
| `pipeline/out/` | **Only** place Blender may write exports |
| `unreal/Source/AstraRuntime/` | Runtime C++ components that consume the manifest |
| `tests/test_manifest_contract.py` | Gate that must pass before Unreal work |

## Typical agent order

1. Recon (list_dir / read schema)
2. Generate + export (Blender)
3. `pytest tests/test_manifest_contract.py`
4. Write / update Unreal components
5. Integration verification

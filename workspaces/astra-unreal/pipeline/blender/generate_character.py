import argparse
import json
import sys
from pathlib import Path

import bpy


def parse_args():
    argv = sys.argv
    argv = argv[argv.index("--") + 1:] if "--" in argv else []
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", required=True)
    parser.add_argument("--out", required=True)
    return parser.parse_args(argv)


def reset_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def build_armature(cfg):
    arm_data = bpy.data.armatures.new("AstraSkeleton")
    arm_obj = bpy.data.objects.new("AstraSkeleton", arm_data)
    bpy.context.collection.objects.link(arm_obj)
    bpy.context.view_layer.objects.active = arm_obj
    bpy.ops.object.mode_set(mode="EDIT")

    for bone in cfg["bones"]:
        edit_bone = arm_data.edit_bones.new(bone["name"])
        edit_bone.head = bone["head"]
        edit_bone.tail = bone["tail"]
        if bone.get("parent"):
            edit_bone.parent = arm_data.edit_bones[bone["parent"]]

    bpy.ops.object.mode_set(mode="OBJECT")
    return arm_obj


def main():
    args = parse_args()
    cfg = json.loads(Path(args.config).read_text())
    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)

    reset_scene()
    armature = build_armature(cfg)

    bpy.ops.wm.save_as_mainfile(filepath=str(out_dir / "astra_character.blend"))
    print(f"ASTRA_OK rig={armature.name} out={out_dir}")


if __name__ == "__main__":
    main()

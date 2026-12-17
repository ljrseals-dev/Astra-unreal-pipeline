import json
from pathlib import Path

import jsonschema
import pytest

SCHEMA = json.loads(Path("pipeline/manifest.schema.json").read_text())
MANIFEST_PATH = Path("pipeline/out/manifest.json")


@pytest.fixture(scope="module")
def manifest():
    return json.loads(MANIFEST_PATH.read_text())


def test_manifest_matches_schema(manifest):
    jsonschema.validate(manifest, SCHEMA)


def test_required_sockets_exist(manifest):
    names = {s["name"] for s in manifest["sockets"]}
    assert {"ik_foot_l", "ik_foot_r", "waterline", "terrain_probe"} <= names


def test_exported_files_exist(manifest):
    for mesh in manifest["meshes"]:
        assert Path("pipeline/out", mesh["file"]).exists(), mesh["file"]
    for anim in manifest["animations"]:
        assert Path("pipeline/out", anim["file"]).exists(), anim["file"]


def test_animation_ranges(manifest):
    for anim in manifest["animations"]:
        assert anim["start"] < anim["end"], anim["name"]


def test_no_duplicate_sockets(manifest):
    names = [s["name"] for s in manifest["sockets"]]
    assert len(names) == len(set(names))

# SPDX-License-Identifier: GPL-3.0-only
"""Checks for the interactive hardware-viewer assets, manifest and exports."""
from __future__ import annotations

import json
import struct
from pathlib import Path

from rsl_10s_mkii.model import NODES, NODE_ORDER, PART_NAMES
from rsl_10s_mkii.params import SPEC

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "viewer.json"
MODELS = ROOT / "models"
FINISHES = ("black", "white")


def _glb_json(path: Path) -> dict:
    blob = path.read_bytes()
    assert blob[:4] == b"glTF", f"{path} is not a binary GLB"
    chunk_length = struct.unpack_from("<I", blob, 12)[0]
    return json.loads(blob[20 : 20 + chunk_length])


def test_glbs_contain_all_nodes_and_materials():
    for finish in FINISHES:
        glb = MODELS / f"rsl-10s-mkii-{finish}.glb"
        assert glb.is_file() and glb.stat().st_size > 1_000_000
        doc = _glb_json(glb)
        nodes = {n.get("name"): n for n in doc["nodes"] if n.get("name")}
        root = nodes[f"rsl_10s_mkii_{finish}"]
        assert root.get("extras", {}).get("finish") == finish
        children = [doc["nodes"][i]["name"] for i in root["children"]]
        assert children == list(NODE_ORDER)
        assert set(NODE_ORDER) == set(NODES)
        assert len(NODE_ORDER) == 12
        meshes = doc["meshes"]
        for name in NODE_ORDER:
            node = doc["nodes"][next(i for i, n in enumerate(doc["nodes"]) if n.get("name") == name)]
            mesh = meshes[node["mesh"]]
            assert len(mesh["primitives"]) >= 1, name
        amp = doc["nodes"][next(i for i, n in enumerate(doc["nodes"]) if n.get("name") == "amplifier")]
        assert len(meshes[amp["mesh"]]["primitives"]) >= 12
        front = doc["nodes"][next(i for i, n in enumerate(doc["nodes"]) if n.get("name") == "front_baffle")]
        assert len(meshes[front["mesh"]]["primitives"]) == 2  # body colour + black plugs
        mats = {m["name"] for m in doc["materials"]}
        assert all(name.startswith(f"rsl10s_{finish}_") for name in mats)
        assert len(mats) >= 25
        assert any("grille" in name for name in mats)


def test_finish_materials_differ_between_black_and_white():
    black = _glb_json(MODELS / "rsl-10s-mkii-black.glb")
    white = _glb_json(MODELS / "rsl-10s-mkii-white.glb")
    bm = {m["name"]: m for m in black["materials"]}
    wm = {m["name"]: m for m in white["materials"]}
    assert "rsl10s_black_cabinet_black_vinyl" in bm
    assert "rsl10s_white_cabinet_white_vinyl" in wm
    assert "rsl10s_black_plinth_gloss_black" in bm
    assert "rsl10s_white_plinth_gloss_white" in wm
    assert "rsl10s_black_grille_black_cloth" in bm
    assert "rsl10s_white_grille_heather_gray_cloth" in wm
    # Roughness of the vinyl cabinet and the free colour values should differ.
    def rgb(doc, name):
        return doc["materials"][next(i for i, m in enumerate(doc["materials"]) if m["name"] == name)][
            "pbrMetallicRoughness"
        ]["baseColorFactor"]

    assert sum(rgb(white, "rsl10s_white_cabinet_white_vinyl")[:3]) > 1.8
    assert sum(rgb(black, "rsl10s_black_cabinet_black_vinyl")[:3]) < 0.2
    # Shared parts keep the same names apart from the finish prefix.
    assert any(n.endswith("_amp_gold") for n in bm) and any(n.endswith("_amp_gold") for n in wm)


def test_manifest_covers_finishes_and_nodes():
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    assert manifest["schema"] == "fortney.hardware-viewer/v1"
    controls = {c["id"]: c for c in manifest["controls"]}
    assert set(controls) == {"finish"} | {f"show_{node}" for node in NODE_ORDER}
    finish = controls["finish"]
    assert finish["type"] == "select" and finish["default"] == "black"
    assert {o["value"] for o in finish["options"]} == set(FINISHES)
    for node in NODE_ORDER:
        control = controls[f"show_{node}"]
        assert control["type"] == "checkbox"
        assert control["default"] is (node != "grille")
        assert control["label"] and control["section"]

    layers = manifest["layers"]
    assert len(layers) == len(FINISHES) * len(NODE_ORDER) == 24
    seen = set()
    for layer in layers:
        finish_value = layer["when"]["finish"]
        node = layer["node"]
        assert finish_value in FINISHES and node in NODE_ORDER
        assert layer["glb"] == f"models/rsl-10s-mkii-{finish_value}.glb"
        assert layer["when"] == {"finish": finish_value, f"show_{node}": True}
        assert 0.0 <= layer["explode"] <= 1.0
        seen.add((finish_value, node))
    assert seen == {(f, n) for f in FINISHES for n in NODE_ORDER}
    assert manifest["build"]["outputs"] == ["docs/index.html", "exports/rsl-10s-mkii-viewer.html"]
    assert set(manifest["camera"]["views"]) >= {"rear", "front"}
    assert manifest["explode"]["enabled"] is True


def test_presets_are_valid_control_values():
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    controls = {c["id"]: c for c in manifest["controls"]}
    presets = {p["id"]: p for p in manifest["presets"]}
    assert len(presets) == 9
    for preset in presets.values():
        assert set(preset["controls"]) == set(controls)
        assert preset["controls"]["finish"] in FINISHES
        for cid, value in preset["controls"].items():
            if cid != "finish":
                assert isinstance(value, bool)
    black = presets["rsl-10s-mkii-black"]["controls"]
    assert black["finish"] == "black" and black["show_grille"] is False
    assert all(black[f"show_{n}"] is True for n in NODE_ORDER if n != "grille")
    assert presets["rsl-10s-mkii-white"]["controls"]["finish"] == "white"
    for pid in ("rsl-10s-mkii-grille-black", "rsl-10s-mkii-grille-white"):
        assert presets[pid]["controls"]["show_grille"] is True
    assert presets["rsl-10s-mkii-grille-white"]["controls"]["finish"] == "white"
    assert presets["rsl-10s-mkii-rear"]["view"] == "rear"
    assert presets["rsl-10s-mkii-front"]["view"] == "front"
    opened = presets["rsl-10s-mkii-open-back"]["controls"]
    for hidden in ("rear_panel", "port", "amplifier", "rear_label", "grille"):
        assert opened[f"show_{hidden}"] is False
    assert opened["show_brace"] is True and opened["show_cabinet"] is True
    woofer_only = {k for k, v in presets["rsl-10s-mkii-woofer"]["controls"].items() if v is True}
    assert woofer_only == {"show_woofer"}
    amp_only = {k for k, v in presets["rsl-10s-mkii-amplifier"]["controls"].items() if v is True}
    assert amp_only == {"show_amplifier"}


def test_built_viewer_pages_exist():
    for rel in ("docs/index.html", "exports/rsl-10s-mkii-viewer.html"):
        page = ROOT / rel
        assert page.is_file() and page.stat().st_size > 5_000_000, rel
        text = page.read_text(encoding="utf-8", errors="ignore")
        assert "Speedwoofer 10S MKII" in text
        assert "XDR-400W" in text
        assert "viewer" in text.lower()


def test_exports_cover_both_grille_configurations(base_instances, rsl_instances):
    exports = ROOT / "exports"
    for rel, minimum in (
        ("rsl-10s-mkii.step", 1_000_000),
        ("rsl-10s-mkii-with-grille.step", 1_000_000),
        ("bom.json", 500),
        ("bom-with-grille.json", 500),
        ("metrics.json", 500),
        ("fit/fit-report.json", 100),
        ("fit/clearance-zones.json", 100),
    ):
        path = exports / rel
        assert path.is_file() and path.stat().st_size > minimum, f"missing export {rel}"

    parts = sorted(p.stem for p in (exports / "parts").glob("*.step"))
    assert parts == sorted(PART_NAMES)
    assert len(parts) == 45
    assert {"cabinet-shell", "grille", "amp-plate", "front-wordmark", "port-duct"} <= set(parts)

    base_bom = {row["part_key"]: row for row in json.loads((exports / "bom.json").read_text(encoding="utf-8"))}
    full_bom = {row["part_key"]: row for row in json.loads((exports / "bom-with-grille.json").read_text(encoding="utf-8"))}
    assert set(base_bom) == set(PART_NAMES) - {"grille"}
    assert set(full_bom) == set(PART_NAMES)
    assert base_bom["foot"]["qty"] == 4 and base_bom["driver-screw"]["qty"] == 8
    assert base_bom["amp-screw"]["qty"] == 10 and base_bom["amp-binding-gold"]["qty"] == 4
    assert base_bom["amp-knob"]["qty"] == 3 and base_bom["amp-rca-gold"]["qty"] == 4
    assert base_bom["amp-fuse-screw"]["qty"] == 2
    assert full_bom["grille"]["qty"] == 1
    assert full_bom["grille"]["name"].startswith("Removable full-baffle cloth grille")

    fit = json.loads((exports / "fit" / "fit-report.json").read_text(encoding="utf-8"))
    assert fit["ok"] is True
    assert len(fit["checks"]) == 13
    zones = json.loads((exports / "fit" / "clearance-zones.json").read_text(encoding="utf-8"))
    assert zones["product"] == "rsl-speedwoofer-10s-mkii"
    assert zones["rear_wall_clearance_mm"] == 127.0
    assert zones["envelopes"]["overall_with_grille"]["max"][1] == 417.45

    metrics = json.loads((exports / "metrics.json").read_text(encoding="utf-8"))
    assert metrics["unique_parts"] == 45
    assert set(metrics["finishes"]) == set(FINISHES)
    assert metrics["default_finish"] == "black"
    assert metrics["instances"]["without_grille"] == len(base_instances)
    assert metrics["instances"]["with_grille"] == len(rsl_instances)
    assert len(base_instances) == 95 and len(rsl_instances) == 96
    base_size = metrics["rsl-10s-mkii"]["size_mm"]
    assert [round(v, 2) for v in base_size] == [381.0, 441.45, 393.7]
    grille_size = metrics["with-grille"]["size_mm"]
    assert [round(v, 2) for v in grille_size] == [381.0, 447.45, 393.7]
    assert metrics["rsl-10s-mkii"]["solid_count"] == sum(len(i.body.solids()) for i in base_instances)
    assert metrics["with-grille"]["solid_count"] == sum(len(i.body.solids()) for i in rsl_instances)
    assert metrics["envelopes_mm"]["published_envelope"]["max"] == [381.0, 400.05, 393.7]
    assert SPEC.width_mm == 381.0

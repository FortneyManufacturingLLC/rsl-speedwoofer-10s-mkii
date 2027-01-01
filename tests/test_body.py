# SPDX-License-Identifier: GPL-3.0-only
"""Geometry regression tests for the RSL Speedwoofer 10S MKII reference model."""
from __future__ import annotations

from rsl_10s_mkii.body import NODES, NODE_PART_KEY, build_instances
from rsl_10s_mkii.model import NODE_PART_KEYS, PART_NAMES
from rsl_10s_mkii.params import SPEC


def _bbox(items):
    """Aggregate body bounding boxes without reparenting the shared shapes."""
    boxes = []
    for inst in items:
        bb = inst.body.bounding_box()
        boxes.append(((bb.min.X, bb.min.Y, bb.min.Z), (bb.max.X, bb.max.Y, bb.max.Z)))
    mins = [min(b[0][i] for b in boxes) for i in range(3)]
    maxs = [max(b[1][i] for b in boxes) for i in range(3)]
    return (mins[0], maxs[0], mins[1], maxs[1], mins[2], maxs[2])


def test_instances_cover_all_nodes_in_order(rsl_instances):
    groups = [inst.group for inst in rsl_instances]
    # Instances are emitted in NODES order, repeated per layer.
    assert tuple(dict.fromkeys(groups)) == NODES
    assert set(groups) == set(NODES) == set(NODE_PART_KEY) == set(NODE_PART_KEYS)


def test_every_part_key_is_documented(rsl_instances):
    keys = {inst.part_key for inst in rsl_instances}
    assert keys == set(PART_NAMES)
    for node, expected in NODE_PART_KEYS.items():
        actual = {inst.part_key for inst in rsl_instances if inst.group == node}
        assert actual == set(expected), node


def test_all_bodies_are_valid_solids(rsl_instances):
    for inst in rsl_instances:
        assert inst.body.is_valid, f"{inst.name} ({inst.part_key}) is not valid"
        assert len(inst.body.solids()) >= 1, inst.name


def test_no_grille_build_omits_only_grille(rsl_instances):
    base = build_instances(SPEC, include_grille=False)
    assert len(base) == len(rsl_instances) - 1
    assert "grille" not in {i.group for i in base}
    assert {i.group for i in base} == set(NODES) - {"grille"}


def test_published_cabinet_envelope(base_instances):
    core = [
        i for i in base_instances
        if i.group in ("cabinet", "rear_panel", "feet", "port", "brace")
        or i.part_key == "front-baffle"
    ]
    x0, x1, y0, y1, z0, z1 = _bbox(core)
    assert abs(x0) < 0.01 and abs(x1 - 381.0) < 0.01
    assert abs(y0) < 0.01 and abs(y1 - 400.05) < 0.01
    assert abs(z0) < 0.01 and abs(z1 - 393.7) < 0.01


def test_actual_overall_extents(base_instances, grille_assembly):
    x0, x1, y0, y1, z0, z1 = _bbox(base_instances)
    assert abs(x0) < 0.01 and abs(x1 - 381.0) < 0.01
    assert abs(y0 - (-24.0)) < 0.02  # rubber surround forward of the baffle
    assert abs(y1 - 417.45) < 0.02  # binding-post tips behind the rear panel
    assert abs(z0) < 0.01 and abs(z1 - 393.7) < 0.01
    bb = grille_assembly.bounding_box()
    assert abs(bb.min.Y - (-30.0)) < 0.02
    assert abs(bb.max.Y - 417.45) < 0.02
    assert abs(bb.size.X - 381.0) < 0.01
    assert abs(bb.size.Z - 393.7) < 0.01


def test_cabinet_shell_is_hollow_tube(base_instances):
    cabinet = next(i.body for i in base_instances if i.group == "cabinet")
    bb = cabinet.bounding_box()
    assert abs(bb.size.X - 381.0) < 0.02
    assert abs(bb.size.Y - 374.65) < 0.02
    assert abs(bb.size.Z - 371.7) < 0.02
    # 3/4 in MDF wrap: outer 381 x 371.7 minus the open 342.9 x 333.6 cavity
    expected = (381.0 * 371.7 - 342.9 * 333.6) * 374.65
    assert abs(cabinet.volume - expected) / expected < 0.01


def test_front_baffle_plinth_and_foot_heights(by_group):
    baffle = by_group["front_baffle"][0].body.bounding_box()
    assert abs(baffle.size.X - 381.0) < 0.01
    assert abs(baffle.size.Y - 25.4) < 0.01
    assert abs(baffle.size.Z - 371.7) < 0.01
    assert len(by_group["front_baffle"]) == 5  # baffle + 4 plugs
    for plug in by_group["front_baffle"][1:]:
        assert plug.part_key == "baffle-plug"
        b = plug.body.bounding_box()
        assert abs(b.size.X - 16.5) < 0.01 and abs(b.min.Y + 1.0) < 0.01

    plinth = by_group["plinth"][0].body.bounding_box()
    assert abs(plinth.size.Y - 3.0) < 0.01
    assert abs(plinth.min.Z - 22.0) < 0.01 and abs(plinth.max.Z - 66.0) < 0.01
    assert abs(SPEC.plinth_top_z(SPEC.width_mm / 2.0) - 66.0) < 1e-6
    assert abs(SPEC.plinth_top_z(0.0) - 58.0) < 1e-6

    assert len(by_group["feet"]) == 4
    for foot in by_group["feet"]:
        b = foot.body.bounding_box()
        assert abs(b.min.Z) < 0.01 and abs(b.max.Z - 22.0) < 0.01
        assert abs(b.size.X - 48.0) < 0.01 and abs(b.size.Y - 48.0) < 0.01


def test_driver_assembly_dimensions(by_group):
    woofer = {i.part_key: i.body for i in by_group["woofer"] if i.part_key != "driver-screw"}
    assert len([i for i in by_group["woofer"] if i.part_key == "driver-screw"]) == 8
    frame = woofer["driver-frame"].bounding_box()
    assert abs(frame.size.X - 262.0) < 0.01 and abs(frame.size.Z - 262.0) < 0.01
    assert abs(frame.min.Y - (-8.5)) < 0.01 and abs(frame.max.Y) < 0.01
    surround = woofer["driver-surround"].bounding_box()
    assert abs(surround.size.X - 227.0) < 0.01 and abs(surround.min.Y - (-24.0)) < 0.01
    cap = woofer["driver-dustcap"].bounding_box()
    assert abs(cap.size.X - 106.0) < 0.05 and abs(cap.size.Z - 106.0) < 0.05
    assert abs(cap.size.Y - 15.0) < 0.02
    assert abs(cap.min.Y - (-12.0)) < 0.02
    motor = woofer["driver-motor"].bounding_box()
    assert abs(motor.min.Y - 26.0) < 0.01 and abs(motor.max.Y - 78.0) < 0.01
    badge = woofer["driver-badge"].bounding_box()
    assert abs(badge.size.X - 24.0) < 0.01 and abs(badge.size.Z - 9.0) < 0.01
    assert abs((badge.min.X + badge.max.X) / 2.0 - SPEC.width_mm / 2.0) < 0.01


def test_port_duct_and_rear_panel(by_group):
    port = by_group["port"][0].body.bounding_box()
    assert abs(port.size.X - 320.0) < 0.01  # 300 mouth + 2 x 10 walls
    assert abs(port.size.Y - 90.0) < 0.01
    assert abs(port.min.Y - 291.0) < 0.01 and abs(port.max.Y - 381.0) < 0.01
    assert abs(port.min.Z - 41.05) < 0.01 and abs(port.max.Z - 81.05) < 0.01
    rear = by_group["rear_panel"][0].body.bounding_box()
    assert abs(rear.size.X - 342.9) < 0.01 and abs(rear.size.Y - 19.05) < 0.01


def test_amplifier_plate_and_control_counts(by_group):
    keys = [i.part_key for i in by_group["amplifier"]]
    counts = {k: keys.count(k) for k in set(keys)}
    assert counts["amp-plate"] == 1
    assert counts["amp-screw"] == 10
    assert counts["amp-knob"] == 3 and counts["amp-knob-mark"] == 1
    assert counts["amp-binding-red"] == 2 and counts["amp-binding-black"] == 2
    assert counts["amp-binding-gold"] == 4
    assert counts["amp-rca-white"] == 2 and counts["amp-rca-red"] == 2
    assert counts["amp-rca-gold"] == 4
    assert counts["amp-toggle-base"] == 1 and counts["amp-toggle-lever"] == 1
    assert counts["amp-fuse-screw"] == 2
    assert counts["amp-print"] >= 17
    plate = next(i.body for i in by_group["amplifier"] if i.part_key == "amp-plate").bounding_box()
    assert abs(plate.size.X - 242.0) < 0.01 and abs(plate.size.Z - 188.0) < 0.01
    assert abs(plate.min.Y - 397.85) < 0.01 and abs(plate.max.Y - 400.85) < 0.01
    ax0, ax1, ay0, ay1, az0, az1 = _bbox(by_group["amplifier"])
    assert abs(ay0 - 397.85) < 0.02
    assert abs(ay1 - 417.45) < 0.02  # binding-post tips set the rear extent


def test_grille_is_hollow_and_clears_driver(by_group):
    grille = by_group["grille"][0].body
    bb = grille.bounding_box()
    assert abs(bb.min.X - 4.5) < 0.01 and abs(bb.max.X - 376.5) < 0.01
    assert abs(bb.min.Y - (-30.0)) < 0.01 and abs(bb.max.Y) < 0.01
    assert abs(bb.max.Z - 389.2) < 0.01
    # Hollow: far less material than a solid 372 x 328 x 30 slab would be.
    solid_volume = 372.0 * 320.0 * 30.0
    assert 0.05 * solid_volume < grille.volume < 0.25 * solid_volume
    driver_front = min(
        i.body.bounding_box().min.Y for i in by_group["woofer"]
    )
    assert driver_front > bb.min.Y + SPEC.grille_skin_mm + 2.0


def test_rear_label_size(by_group):
    paper = by_group["rear_label"][0].body.bounding_box()
    assert abs(paper.size.X - 62.0) < 0.01 and abs(paper.size.Z - 41.8) < 0.01
    assert abs(paper.min.Y - 400.05) < 0.01 and abs(paper.max.Y - 400.4) < 0.01
    ink = by_group["rear_label"][1].body.bounding_box()
    assert ink.min.X > paper.min.X and ink.max.X < paper.max.X
    assert ink.min.Z > paper.min.Z and ink.max.Z < paper.max.Z
    assert ink.max.Y < paper.max.Y + 0.2

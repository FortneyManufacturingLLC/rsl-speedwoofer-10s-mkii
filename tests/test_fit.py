# SPDX-License-Identifier: GPL-3.0-only
"""Published-spec, envelope and clearance checks for the Speedwoofer 10S MKII."""
from __future__ import annotations

from rsl_10s_mkii.fit import check_rsl, clearance_zones, envelopes
from rsl_10s_mkii.params import DEFAULT_FINISH, SPEC, VARIANTS

EXPECTED_CHECKS = {
    "published_envelope_15x15.75x15.5in",
    "published_inch_dimensions",
    "four_feet_and_body_height",
    "front_baffle_1in_25.4mm",
    "mdf_panels_3_4in_19.05mm",
    "woofer_10in_cutout_and_flange",
    "driver_assembly_complete",
    "rear_slot_port_and_duct",
    "xdr_400w_amp_plate_and_controls",
    "grille_clears_driver_and_fits_baffle",
    "overall_extents_with_controls",
    "rear_product_label",
    "published_specs_recorded",
}


def test_all_fit_checks_pass(fit_report):
    failed = [c for c in fit_report.checks if not c.ok]
    assert fit_report.ok, failed
    assert {c.name for c in fit_report.checks} == EXPECTED_CHECKS
    assert len(fit_report.checks) == 13


def test_report_to_dict_shape(fit_report):
    payload = fit_report.to_dict()
    assert payload["ok"] is True
    assert payload["case"] == "rsl-speedwoofer-10s-mkii"
    assert len(payload["checks"]) == 13
    assert "overall_no_grille" in payload["envelopes_mm"]
    assert payload["datums_mm"]["published_envelope_wdh_mm"] == [381.0, 400.05, 393.7]
    assert payload["datums_mm"]["driver"]["nominal_in"] == 10.0
    assert payload["datums_mm"]["driver"]["nominal_mm"] == 254.0
    assert payload["datums_mm"]["grille"]["driver_clearance_mm"] == 3.2
    assert payload["datums_mm"]["amplifier"]["controls_beyond_rear_panel_mm"] == 17.4
    assert payload["datums_mm"]["rear_wall_clearance_mm"] == 127.0
    assert set(payload["datums_mm"]["finishes"]) == {"black", "white"}


def test_envelopes():
    env = envelopes(SPEC)
    assert env["published_envelope"]["min"] == [0.0, 0.0, 0.0]
    assert env["published_envelope"]["max"] == [381.0, 400.05, 393.7]
    assert env["overall_no_grille"]["min"] == [0.0, -24.0, 0.0]
    assert env["overall_no_grille"]["max"] == [381.0, 417.45, 393.7]
    assert env["overall_with_grille"]["min"] == [0.0, -30.0, 0.0]
    assert env["overall_with_grille"]["max"] == [381.0, 417.45, 393.7]
    assert env["amp_controls"]["min"] == [69.5, 397.85, 112.0]
    assert env["amp_controls"]["max"] == [311.5, 417.45, 300.0]
    assert env["port_opening"]["min"] == [40.5, 381.0, 41.05]
    assert env["port_opening"]["max"] == [340.5, 400.05, 65.05]
    assert env["grille"]["min"] == [4.5, -30.0, 61.384]
    assert env["grille"]["max"] == [376.5, 0.0, 389.2]
    assert env["rear_wall_clearance"]["min"] == [0.0, 400.05, 0.0]
    assert env["rear_wall_clearance"]["max"] == [381.0, 527.05, 393.7]
    assert env["driver"]["center_xz_mm"] == [190.5, 207.0]
    assert env["driver"]["flange_od_mm"] == 262.0


def test_clearance_zones():
    zones = clearance_zones(SPEC)
    assert set(zones) == {
        "overall_no_grille", "overall_with_grille", "published_envelope",
        "port_opening", "amp_controls", "rear_wall_clearance", "rear_wall_clearance_mm",
    }
    assert zones["rear_wall_clearance_mm"] == 127.0
    assert zones["rear_wall_clearance"]["min"][1] == 400.05
    assert zones["rear_wall_clearance"]["max"][1] == 527.05


def test_published_spec_values():
    assert SPEC.width_mm == 381.0
    assert SPEC.depth_mm == 400.05
    assert SPEC.height_mm == 393.7
    assert SPEC.weight_lb == 40.6
    assert SPEC.woofer_nominal_in == 10.0
    assert SPEC.amp_rms_w == 400 and SPEC.amp_peak_w == 1020
    assert SPEC.crossover_hz == (40.0, 200.0)
    assert SPEC.frequency_response_hz == (22.0, 200.0)
    assert SPEC.room_gain_response_hz == (18.0, 200.0)
    assert SPEC.baffle_thickness_mm == 25.4
    assert SPEC.panel_thickness_mm == 19.05
    assert SPEC.rear_panel_thickness_mm == 19.05
    assert SPEC.rear_wall_clearance_in == 5.0
    assert abs(SPEC.overall_depth_without_grille_mm - 441.45) < 1e-6
    assert abs(SPEC.overall_depth_with_grille_mm - 447.45) < 1e-6


def test_finish_variants():
    assert DEFAULT_FINISH == "black"
    assert set(VARIANTS) == {"black", "white"}
    assert "black" in VARIANTS["black"].grille_color and "black" in VARIANTS["black"].cabinet_color
    assert "heather" in VARIANTS["white"].grille_color and "white" in VARIANTS["white"].cabinet_color
    assert VARIANTS["black"].cabinet_hex != VARIANTS["white"].cabinet_hex
    assert VARIANTS["black"].grille_hex != VARIANTS["white"].grille_hex

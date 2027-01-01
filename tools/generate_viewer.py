# SPDX-License-Identifier: GPL-3.0-only
"""Generate the GLB assets and viewer manifest for the RSL Speedwoofer 10S MKII.

Run from the repository root::

    uv run python tools/generate_viewer.py
    python ../hardware-viewer/tools/build_viewer.py viewer.json

Writes ``models/rsl-10s-mkii-black.glb``, ``models/rsl-10s-mkii-white.glb``
(one toggleable node per layer, multi-primitive meshes so one layer can carry
its own material palette) and ``viewer.json``.  The manifest's ``build.outputs``
point the shared hardware-viewer builder at ``docs/index.html`` and
``exports/rsl-10s-mkii-viewer.html``.
"""
from __future__ import annotations

import argparse
import json
import math
import struct
import tempfile
from pathlib import Path

import numpy as np
from build123d import export_stl
from pygltflib import (
    GLTF2,
    Accessor,
    Asset,
    Attributes,
    Buffer,
    BufferView,
    Material,
    Mesh,
    Node,
    PbrMetallicRoughness,
    Primitive,
    Scene,
)

from rsl_10s_mkii.body import build_instances
from rsl_10s_mkii.model import NODES, NODE_ORDER
from rsl_10s_mkii.params import DEFAULT_FINISH, SPEC, VARIANTS

ROOT = Path(__file__).resolve().parents[1]
MODELS = ROOT / "models"
MANIFEST = ROOT / "viewer.json"

FINISH_ORDER: tuple[str, ...] = ("black", "white")
GLB_PATTERN = "models/rsl-10s-mkii-{finish}.glb"

#: part key -> material family (finish-dependent families resolve per finish)
MATERIAL_FAMILY: dict[str, str] = {
    "cabinet-shell": "cabinet",
    "front-baffle": "cabinet",
    "baffle-plug": "trim_black",
    "plinth": "plinth",
    "front-wordmark": "logo",
    "foot": "rubber",
    "rear-panel": "rear_black",
    "internal-brace": "mdf",
    "port-duct": "port_dark",
    "grille": "grille",
    "driver-frame": "driver_cast",
    "driver-basket": "driver_cast",
    "driver-motor": "driver_steel",
    "driver-surround": "driver_rubber",
    "driver-cone": "driver_cone",
    "driver-dustcap": "driver_cap",
    "driver-screw": "driver_fastener",
    "driver-badge": "driver_badge",
    "driver-badge-mark": "print",
    "amp-plate": "amp_plate",
    "amp-screw": "fastener",
    "amp-knob": "amp_knob",
    "amp-knob-mark": "print",
    "amp-binding-red": "binding_red",
    "amp-binding-black": "trim_black",
    "amp-binding-gold": "gold",
    "amp-rca-white": "rca_white",
    "amp-rca-red": "binding_red",
    "amp-rca-gold": "gold",
    "amp-led": "led",
    "amp-button": "button_black",
    "amp-lfe-switch": "trim_black",
    "amp-toggle-base": "fastener",
    "amp-toggle-lever": "fastener",
    "amp-ground-screw": "fastener",
    "amp-power-switch": "trim_black",
    "amp-power-switch-dot": "print",
    "amp-fuse-strip": "button_black",
    "amp-fuse-drawer": "fuse_red",
    "amp-fuse-screw": "fastener",
    "amp-inlet": "trim_black",
    "amp-inlet-pin": "brass",
    "amp-print": "print",
    "label-paper": "label_paper",
    "label-ink": "label_ink",
}

#: shared material palette: family -> (name suffix, linear RGB, metallic, roughness)
SHARED_MATERIALS: dict[str, tuple[str, tuple[float, float, float], float, float]] = {
    "trim_black": ("trim_black", (0.014, 0.014, 0.016), 0.05, 0.52),
    "rubber": ("rubber", (0.012, 0.012, 0.014), 0.0, 0.88),
    "rear_black": ("rear_black_vinyl", (0.021, 0.022, 0.025), 0.05, 0.66),
    "mdf": ("internal_mdf", (0.27, 0.19, 0.11), 0.0, 0.85),
    "port_dark": ("port_duct_dark", (0.008, 0.008, 0.010), 0.0, 0.86),
    "driver_cast": ("driver_cast_aluminium", (0.052, 0.053, 0.059), 0.48, 0.36),
    "driver_steel": ("driver_motor_steel", (0.070, 0.071, 0.078), 0.55, 0.40),
    "driver_rubber": ("driver_surround_rubber", (0.011, 0.011, 0.013), 0.0, 0.68),
    "driver_cone": ("driver_cone_kevlar", (0.030, 0.031, 0.035), 0.0, 0.52),
    "driver_cap": ("driver_dustcap_dark", (0.185, 0.188, 0.200), 0.68, 0.25),
    "driver_fastener": ("driver_screw_black", (0.065, 0.066, 0.072), 0.72, 0.34),
    "driver_badge": ("driver_badge_plate", (0.010, 0.010, 0.012), 0.10, 0.42),
    "print": ("panel_print_white", (0.74, 0.74, 0.71), 0.0, 0.50),
    "amp_plate": ("amp_plate_black", (0.020, 0.021, 0.024), 0.35, 0.52),
    "fastener": ("amp_fastener_steel", (0.42, 0.43, 0.45), 0.82, 0.30),
    "amp_knob": ("amp_knob_black", (0.018, 0.018, 0.021), 0.08, 0.38),
    "binding_red": ("amp_binding_red", (0.55, 0.022, 0.015), 0.08, 0.34),
    "gold": ("amp_gold", (0.72, 0.47, 0.13), 0.90, 0.26),
    "rca_white": ("amp_rca_white", (0.74, 0.73, 0.68), 0.05, 0.38),
    "led": ("amp_led_green", (0.18, 0.58, 0.42), 0.0, 0.22),
    "button_black": ("amp_button_black", (0.032, 0.033, 0.037), 0.05, 0.44),
    "fuse_red": ("amp_fuse_drawer", (0.40, 0.055, 0.028), 0.05, 0.42),
    "brass": ("amp_inlet_brass", (0.56, 0.55, 0.50), 0.85, 0.30),
    "label_paper": ("rear_label_paper", (0.81, 0.81, 0.77), 0.0, 0.74),
    "label_ink": ("rear_label_ink", (0.012, 0.012, 0.014), 0.0, 0.62),
}

#: finish-dependent palette: family -> {finish: (name suffix, rgb, metallic, roughness)}
FINISH_MATERIALS: dict[str, dict[str, tuple[str, tuple[float, float, float], float, float]]] = {
    "cabinet": {
        "black": ("cabinet_black_vinyl", (0.028, 0.029, 0.033), 0.05, 0.60),
        "white": ("cabinet_white_vinyl", (0.77, 0.76, 0.73), 0.0, 0.58),
    },
    "plinth": {
        "black": ("plinth_gloss_black", (0.007, 0.007, 0.009), 0.05, 0.12),
        "white": ("plinth_gloss_white", (0.84, 0.83, 0.80), 0.0, 0.12),
    },
    "logo": {
        "black": ("logo_silver_gray", (0.34, 0.35, 0.37), 0.25, 0.34),
        "white": ("logo_gray", (0.30, 0.31, 0.33), 0.20, 0.36),
    },
    "grille": {
        "black": ("grille_black_cloth", (0.012, 0.013, 0.016), 0.0, 0.78),
        "white": ("grille_heather_gray_cloth", (0.32, 0.33, 0.34), 0.0, 0.94),
    },
}

# Explode lift per layer (0..1 of the viewer's explode range).
EXPLODE: dict[str, float] = {
    "cabinet": 0.0,
    "rear_panel": 0.45,
    "brace": 0.12,
    "front_baffle": 0.12,
    "plinth": 0.1,
    "front_logo": 0.18,
    "feet": 0.06,
    "woofer": 0.38,
    "grille": 0.9,
    "port": 0.32,
    "amplifier": 0.58,
    "rear_label": 0.52,
}

NODE_CONTROLS: dict[str, tuple[str, str, bool]] = {
    # node: (section, label, default_visible)
    "cabinet": ("Enclosure", "Cabinet - 3/4 in MDF wraparound shell (side/top/bottom)", True),
    "rear_panel": ("Enclosure", "Rear panel - 3/4 in MDF with slot port and amp pocket", True),
    "brace": ("Enclosure", "Internal cross-brace (visible with rear panel hidden)", True),
    "front_baffle": ("Front baffle", "1 in laminated MDF baffle + 4 black corner plugs", True),
    "plinth": ("Front baffle", "High-gloss lower plinth with curved upper lip", True),
    "front_logo": ("Front baffle", "Raised RSL icon + italic Speedwoofer wordmark", True),
    "feet": ("Front baffle", "4 rubber isolator feet (22 mm)", True),
    "woofer": ("Woofer", "10 in cast-frame driver: flange, surround, cone, dust cap, screws, badge", True),
    "grille": ("Grille", "Removable full-baffle cloth grille (30 mm deep)", False),
    "port": ("Rear panel", "Rear-vented Compression Guide slot-port duct (300 x 24 mm mouth)", True),
    "amplifier": ("Rear panel", "XDR-400W amplifier plate + knobs, binding posts, RCA jacks, switches, print", True),
    "rear_label": ("Rear panel", "Rear 10SMK2 product label with barcode and part number", True),
}

FINISH_LABELS: dict[str, tuple[str, str]] = {
    "black": ("Black - black grille", "BLK"),
    "white": ("White - heather gray grille", "WHT"),
}


def _resolve_material(part_key: str, finish: str) -> tuple[str, tuple[float, float, float], float, float]:
    family = MATERIAL_FAMILY[part_key]
    if family in FINISH_MATERIALS:
        suffix, rgb, metallic, roughness = FINISH_MATERIALS[family][finish]
    else:
        suffix, rgb, metallic, roughness = SHARED_MATERIALS[family]
    return f"rsl10s_{finish}_{suffix}", rgb, metallic, roughness


def _tessellate(shapes, linear_mm: float, angular: float):
    """Return (positions Nx3, normals Nx3) in the glTF Y-up metre frame."""
    positions = []
    normals = []
    solids: list = []
    for shape in shapes:
        solid_list = shape.solids()
        solids.extend(solid_list if solid_list else [shape])
    with tempfile.TemporaryDirectory(prefix="rsl-10s-mkii-viewer-") as tmp:
        for index, solid in enumerate(solids):
            stl_path = Path(tmp) / f"shape_{index}.stl"
            export_stl(solid, str(stl_path), tolerance=linear_mm, angular_tolerance=angular)
            blob = stl_path.read_bytes()
            count = struct.unpack_from("<I", blob, 80)[0]
            records = np.frombuffer(
                blob,
                dtype=np.dtype(
                    [("normal", "<f4", (3,)), ("verts", "<f4", (3, 3)), ("attr", "<u2")]
                ),
                count=count,
                offset=84,
            )
            pts = records["verts"].astype(np.float64).reshape(-1, 3)
            nrm = records["normal"].astype(np.float64)
            # model mm (X right seen from front, Y rear, Z up) ->
            # glTF metres (Y up, +Z = front): (X, Z, -Y).
            gpts = np.column_stack([pts[:, 0], pts[:, 2], -pts[:, 1]]) / 1000.0
            gn = np.column_stack([nrm[:, 0], nrm[:, 2], -nrm[:, 1]])
            positions.append(gpts)
            normals.append(np.repeat(gn, 3, axis=0))
    if not positions:
        return np.zeros((0, 3), dtype=np.float32), np.zeros((0, 3), dtype=np.float32)
    pos = np.vstack(positions).astype(np.float32)
    nrm = np.vstack(normals).astype(np.float32)
    nrm = nrm / np.maximum(np.linalg.norm(nrm, axis=1, keepdims=True), 1e-12)
    return pos, nrm.astype(np.float32)


def write_glb(instances, finish: str, path: Path, linear_mm: float, angular: float) -> None:
    """Write one finish's GLB: top-level node per layer, one primitive per material."""
    g = GLTF2()
    blob = bytearray()

    def add_view(data: bytes, target: int) -> int:
        while len(blob) % 4:
            blob.append(0)
        offset = len(blob)
        blob.extend(data)
        g.bufferViews.append(
            BufferView(buffer=0, byteOffset=offset, byteLength=len(data), target=target)
        )
        return len(g.bufferViews) - 1

    node_shapes: dict[str, dict[str, list]] = {name: {} for name in NODE_ORDER}
    for inst in instances:
        if inst.group not in node_shapes:
            raise KeyError(f"instance {inst.name} uses unknown node {inst.group}")
        family = MATERIAL_FAMILY[inst.part_key]
        node_shapes[inst.group].setdefault(family, []).append(inst.body)

    root_children = []
    tri_total = 0
    mat_cache: dict[str, int] = {}
    for node_name in NODE_ORDER:
        families = node_shapes[node_name]
        if not families:
            raise RuntimeError(f"viewer node {node_name} has no geometry")
        primitives = []
        for family in sorted(families):
            # representative part key for this family gives us the material
            part_key = next(k for k, v in MATERIAL_FAMILY.items() if v == family)
            mat_name, rgb, metallic, roughness = _resolve_material(part_key, finish)
            pos, nrm = _tessellate(families[family], linear_mm, angular)
            tri_total += len(pos) // 3
            pv = add_view(pos.tobytes(), 34962)
            nv = add_view(nrm.tobytes(), 34962)
            g.accessors.append(
                Accessor(
                    bufferView=pv, componentType=5126, count=len(pos), type="VEC3",
                    min=[float(v) for v in pos.min(axis=0)],
                    max=[float(v) for v in pos.max(axis=0)],
                )
            )
            g.accessors.append(
                Accessor(bufferView=nv, componentType=5126, count=len(nrm), type="VEC3")
            )
            if mat_name not in mat_cache:
                g.materials.append(
                    Material(
                        name=mat_name,
                        pbrMetallicRoughness=PbrMetallicRoughness(
                            baseColorFactor=[rgb[0], rgb[1], rgb[2], 1.0],
                            metallicFactor=metallic,
                            roughnessFactor=roughness,
                        ),
                        doubleSided=True,
                    )
                )
                mat_cache[mat_name] = len(g.materials) - 1
            primitives.append(
                Primitive(
                    attributes=Attributes(
                        POSITION=len(g.accessors) - 2, NORMAL=len(g.accessors) - 1
                    ),
                    material=mat_cache[mat_name],
                    mode=4,
                )
            )
        g.meshes.append(Mesh(name=f"{node_name}_mesh", primitives=primitives))
        g.nodes.append(Node(name=node_name, mesh=len(g.meshes) - 1))
        root_children.append(len(g.nodes) - 1)

    root_name = f"rsl_10s_mkii_{finish}"
    root_index = len(g.nodes)
    g.nodes.append(
        Node(
            name=root_name,
            children=root_children,
            extras={
                "product": "RSL Speedwoofer 10S MKII",
                "finish": finish,
                "frame": "mm model frame +X right, +Y rear, +Z up -> glTF metres Y-up, +Z front",
            },
        )
    )
    g.scenes.append(Scene(name=root_name, nodes=[root_index]))
    g.scene = 0
    g.assets = [Asset(version="2.0", generator="rsl-10s-mkii tools/generate_viewer.py")]
    g.buffers = [Buffer(byteLength=len(blob))]
    g.set_binary_blob(bytes(blob))
    path.parent.mkdir(parents=True, exist_ok=True)
    g.save_binary(str(path))
    print(
        f"wrote {path.relative_to(ROOT)} ({len(blob) / 1e6:.2f} MB, "
        f"{tri_total} triangles, {len(root_children)} nodes, {len(g.materials)} materials)"
    )


def _manifest() -> dict:
    controls: list[dict] = [
        {
            "id": "finish",
            "type": "select",
            "label": "Finish",
            "section": "Finish",
            "wide": True,
            "default": DEFAULT_FINISH,
            "options": [
                {"value": finish, "label": FINISH_LABELS[finish][0], "code": FINISH_LABELS[finish][1]}
                for finish in FINISH_ORDER
            ],
        }
    ]
    for node in NODES:
        section, label, default = NODE_CONTROLS[node]
        controls.append(
            {
                "id": f"show_{node}",
                "type": "checkbox",
                "label": label,
                "section": section,
                "default": default,
            }
        )

    layers: list[dict] = []
    for finish in FINISH_ORDER:
        for node in NODES:
            layers.append(
                {
                    "id": f"{node}_{finish}",
                    "glb": GLB_PATTERN.format(finish=finish),
                    "node": node,
                    "when": {"finish": finish, f"show_{node}": True},
                    "explode": EXPLODE[node],
                }
            )

    def preset(
        pid: str,
        label: str,
        description: str,
        finish: str,
        visible: set[str],
        view: str = "iso",
    ) -> dict:
        values: dict = {"finish": finish}
        values.update({f"show_{node}": node in visible for node in NODES})
        return {
            "id": pid,
            "label": label,
            "description": description,
            "view": view,
            "controls": values,
        }

    all_nodes = set(NODES)
    grille_off = all_nodes - {"grille"}
    grille_on = all_nodes
    open_back = grille_off - {"rear_panel", "port", "amplifier", "rear_label"}
    presets = [
        preset(
            "rsl-10s-mkii-black",
            "Black - grille off",
            "Black cabinet and plinth, driver visible: overall 381 x 400.05 x 393.7 mm cabinet; "
            "driver surround and rear binding posts extend the overall depth to 441.45 mm.",
            "black", grille_off,
        ),
        preset(
            "rsl-10s-mkii-white",
            "White - grille off",
            "White cabinet and piano-white plinth, heather gray grille shown in the grille preset.",
            "white", grille_off,
        ),
        preset(
            "rsl-10s-mkii-grille-black",
            "Black - grille on",
            "Black cloth grille fitted; the full-baffle grille adds 30 mm at the front (447.45 mm overall depth).",
            "black", grille_on,
        ),
        preset(
            "rsl-10s-mkii-grille-white",
            "White - grille on",
            "White cabinet with the standard heather gray cloth grille fitted.",
            "white", grille_on,
        ),
        preset(
            "rsl-10s-mkii-rear",
            "Rear - amp + slot port",
            "Rear three-quarter view: 242 x 188 mm amplifier plate, knobs, binding posts, RCA jacks, "
            "IEC inlet, 10SMK2 label and the 300 x 24 mm slot port.",
            "black", grille_off, view="rear",
        ),
        preset(
            "rsl-10s-mkii-front",
            "Front - 10 in woofer",
            "Straight-on front view of the 10 in driver, 1 in baffle, gloss plinth and Speedwoofer wordmark.",
            "black", grille_off, view="front",
        ),
        preset(
            "rsl-10s-mkii-open-back",
            "Open back - brace + cavity",
            "Rear panel, port, amplifier and label hidden: wraparound MDF cabinet, internal cross-brace, "
            "driver basket and motor are visible.",
            "black", open_back, view="rear",
        ),
        preset(
            "rsl-10s-mkii-woofer",
            "Woofer only",
            "10 in cast-frame driver assembly alone: flange, 8 screws, surround, cone, dust cap, badge and motor.",
            "black", {"woofer"}, view="front",
        ),
        preset(
            "rsl-10s-mkii-amplifier",
            "XDR-400W amplifier only",
            "Amplifier plate and every control and printed legend, isolated from the cabinet.",
            "black", {"amplifier"}, view="rear",
        ),
    ]

    return {
        "schema": "fortney.hardware-viewer/v1",
        "page": {
            "title": "RSL Speedwoofer 10S MKII - Interactive Reference | FortneyMFG",
            "eyebrow": ["Open reference", "build123d", "CERN-OHL-S-2.0"],
            "kicker": "RSL SPEAKERS / SPEEDWOOFER 10S MKII",
            "heading_html": "RSL Speedwoofer <span>10S MKII</span>",
            "lead_html": (
                "Open reference model of the <strong>RSL Speedwoofer 10S MKII</strong> rear-vented "
                "subwoofer in Python/build123d. RSL's published 381 &times; 400.05 &times; 393.7 mm "
                "cabinet (15 &times; 15-3/4 &times; 15-1/2 in with feet), 10 in cast-frame driver, "
                "1 in baffle, 3/4 in MDF panels, rear slot port and XDR-400W amplifier "
                "(400 W RMS / 1020 W peak) drive the model. Switch <strong>Black / White</strong>, "
                "fit the <strong>grille</strong>, hide the rear panel to see the brace, and drag "
                "<strong>Explode</strong>. Overall depth is 441.45 mm with the grille off and "
                "447.45 mm with it on &mdash; a planning reference, <strong>not for fabrication</strong>."
            ),
            "specs": [
                {"label": "Envelope", "value": "381 &times; 400.05 &times; 393.7 mm"},
                {"label": "Overall depth", "value": "441.45 / 447.45 mm"},
                {"label": "Driver / amp", "value": "10 in &middot; 400 W RMS"},
            ],
            "hints": [
                "Drag to orbit",
                "Scroll to zoom",
                "Toggle layers in the sidebar",
                "Fit the grille or slide Explode",
            ],
            "mark_html": "FortneyMFG <span class=\"sep\">/</span> RSL Speedwoofer 10S MKII",
            "note_html": (
                "<strong>Unofficial community reference</strong> &mdash; not affiliated with, sponsored by or "
                "endorsed by RSL Speakers (Rogersound Labs). The 381 &times; 400.05 &times; 393.7 mm envelope, "
                "40.6 lb weight, 10 in driver, 400 W RMS / 1020 W peak amplifier, 40-200 Hz crossover, "
                "22-200 Hz LFE response, 1 in baffle, 3/4 in MDF panels, rear-vented slot port and "
                "Black/White finishes are RSL's published numbers. Trim radii, driver profile, exact control "
                "and print placement and the internal brace are this repository's reconstruction from RSL's "
                "product page, owner's manual and product photography &mdash; verify before building around "
                "it. Envelopes and the 5 in rear wall-clearance zone live in <code>rsl_10s_mkii.fit</code>; "
                "see <code>docs/PRODUCT_RESEARCH.md</code>."
            ),
            "count_noun": "bodies visible",
            "stage_badge": "RSL Speedwoofer 10S MKII / build123d / open reference",
        },
        "controls": controls,
        "layers": layers,
        "presets": presets,
        "explode": {"enabled": True, "max_mm": 650, "label": "Explode"},
        "camera": {
            "fov": 30,
            "default_view": "iso",
            "views": {
                "rear": {"label": "Rear (amplifier + port)", "theta": 2.72, "phi": 0.26, "zoom": 1.0},
                "front": {"label": "Front (driver)", "theta": 0.0, "phi": 0.15, "zoom": 1.0},
            },
            "view_order": ["iso", "front", "rear", "side", "top"],
            "auto_fit_controls": True,
            "zoom_min_m": 0.05,
            "zoom_max_m": 8.0,
        },
        "build": {
            "outputs": ["docs/index.html", "exports/rsl-10s-mkii-viewer.html"],
        },
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--linear", type=float, default=0.25, help="linear tessellation tolerance (mm)")
    parser.add_argument("--angular", type=float, default=0.40, help="angular tolerance (rad)")
    parser.add_argument("--finish", choices=FINISH_ORDER, action="append", help="limit GLB outputs (repeatable)")
    args = parser.parse_args()

    instances = build_instances(SPEC, include_grille=True)
    finishes = tuple(args.finish) if args.finish else FINISH_ORDER
    for finish in finishes:
        write_glb(
            instances, finish, MODELS / f"rsl-10s-mkii-{finish}.glb",
            linear_mm=args.linear, angular=args.angular,
        )
    MANIFEST.write_text(json.dumps(_manifest(), indent=2) + "\n", encoding="utf-8")
    print(f"wrote {MANIFEST.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

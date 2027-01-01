<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->

# RSL Speedwoofer 10S MKII - open reference CAD

<p align="center">
  <img src="docs/images/rsl-10s-mkii-black-hero.png" alt="RSL Speedwoofer 10S MKII reference model in build123d: black vinyl cabinet, 10 inch cast-frame driver, gloss black plinth with raised Speedwoofer wordmark" width="920">
</p>
<p align="center">
  <img src="docs/images/rsl-10s-mkii-white.png" alt="White Speedwoofer 10S MKII, grille removed: white cabinet and piano-white plinth with the black 10 inch driver" width="460">
  <img src="docs/images/rsl-10s-mkii-front.png" alt="Front view: 10 inch cast-frame driver centred on the 1 inch baffle, four corner plugs, curved gloss plinth and rubber feet" width="460">
</p>

<p align="center">
  <a href="https://github.com/gumyr/build123d"><img alt="CAD: build123d" src="https://img.shields.io/badge/CAD-build123d-19457D?style=flat-square&labelColor=BCC4CC"></a>
  <a href="https://github.com/FortneyManufacturingLLC/fortney-cad"><img alt="Toolkit: fortney-cad v0.1.4" src="https://img.shields.io/badge/toolkit-fortney--cad%20v0.1.4-19457D?style=flat-square&labelColor=BCC4CC"></a>
  <img alt="Envelope: 381 x 400.05 x 393.7 mm" src="https://img.shields.io/badge/envelope-381%20%C3%97%20400.05%20%C3%97%20393.7%20mm-19457D?style=flat-square&labelColor=BCC4CC">
  <img alt="Bodies: 95 bodies / 45 parts (grille off)" src="https://img.shields.io/badge/bodies-95%20instances%20%C2%B7%2045%20parts-19457D?style=flat-square&labelColor=BCC4CC">
  <img alt="Driver: 10 in cast-frame, 400 W RMS / 1020 W peak" src="https://img.shields.io/badge/driver-10%20in%20%C2%B7%20400%20W%20RMS-19457D?style=flat-square&labelColor=BCC4CC">
  <img alt="Finishes: Black or White" src="https://img.shields.io/badge/finishes-Black%20%2F%20White-19457D?style=flat-square&labelColor=BCC4CC">
  <a href="https://fortneymanufacturingllc.github.io/rsl-speedwoofer-10s-mkii/"><img alt="Interactive 3D viewer" src="https://img.shields.io/badge/LIVE%203D%20VIEWER-Open%20in%20browser-19457D?style=flat-square&labelColor=BCC4CC"></a>
  <a href="LICENSE"><img alt="License: CERN-OHL-S-2.0" src="https://img.shields.io/badge/license-CERN--OHL--S--2.0-2F855A?style=flat-square&labelColor=BCC4CC"></a>
</p>

An open, parametric build123d model of the **RSL Speedwoofer 10S MKII**
rear-vented powered subwoofer, written in Python on the shared
[`fortney-cad`](https://github.com/FortneyManufacturingLLC/fortney-cad)
toolkit. It is a **planning and visualization reference**: RSL's published
381 x 400.05 x 393.7 mm cabinet envelope (15 x 15-3/4 x 15-1/2 in with feet),
10 in cast-frame driver, 400 W RMS / 1020 W peak XDR-400W amplifier, 1 in
front baffle, 3/4 in MDF panels, rear-vented slot port and Black / White
finishes define the model. Trim proportions, the driver profile, the amplifier
control layout and the internal brace are reconstructed from RSL's product
page, owner's manual and official product photography.

The repository covers the complete exterior as separate, toggleable layers:
hollow MDF cabinet, flush rear panel with through-cut slot port and port duct,
internal cross-brace, 1 in front baffle with four corner plugs, high-gloss
curved plinth with raised RSL icon + italic *Speedwoofer* wordmark, four rubber
feet, the full 10 in driver (cast flange, 8 screws, surround, cone, dust cap,
badge and a rear motor blockout), the removable full-baffle cloth grille, and
the XDR-400W amplifier plate with its knobs, binding posts, RCA jacks, IEC
inlet, fuse drawer, switches, LED, wireless button, printed legends and rear
`10SMK2` product label.

> **Unofficial, not affiliated with RSL Speakers.** This is an independent
> reconstruction of a commercially available subwoofer. "RSL", "Speakers",
> "Speedwoofer", "Speedwoofer 10S MKII", "Compression Guide" and "XDR" belong
> to RSL Speakers (Rogersound Labs, LLC) or their respective owner and are used
> only to identify the hardware this project documents. See
> [`TRADEMARKS.md`](TRADEMARKS.md).

## Interactive 3D viewer

**Live:** <https://fortneymanufacturingllc.github.io/rsl-speedwoofer-10s-mkii/>

Open [`docs/index.html`](docs/index.html) in a browser (it works offline from
disk; the same file is written to `exports/rsl-10s-mkii-viewer.html`). It is
the self-contained FortneyMFG
[`hardware-viewer`](https://github.com/FortneyManufacturingLLC/hardware-viewer)
page with a Black / White finish switch, one toggle per layer, quick presets,
click-to-inspect and an Explode slider:

- **Finish:** Black (black cabinet + black cloth grille) or White (white
  cabinet + heather gray cloth grille). Geometry is identical; materials and
  GLB assets differ.
- **Presets:** *Black - grille off*, *White - grille off*, *Black - grille on*,
  *White - grille on*, *Rear - amp + slot port*, *Front - 10 in woofer*,
  *Open back - brace + cavity*, *Woofer only*, *XDR-400W amplifier only*.
- **Layers (12):** cabinet, rear panel, brace, front baffle (+ corner plugs),
  plinth, front logo, feet, woofer, grille (off by default), port duct,
  amplifier, rear label.
- Each layer's mesh is multi-primitive, so one toggle can carry its own
  material palette (for example the amplifier's black plate, red/black binding
  posts, gold collars, white/red RCA jacks, green LED and white legends).

<p align="center">
  <img src="docs/images/rsl-10s-mkii-rear.png" alt="Rear three-quarter view: XDR-400W amplifier plate, controls, 10SMK2 label and rear-vented slot port" width="460">
  <img src="docs/images/rsl-10s-mkii-open-back.png" alt="Open-back preset with rear panel removed: hollow MDF cabinet, internal cross-brace, port opening and visible driver motor" width="460">
</p>
<p align="center">
  <img src="docs/images/rsl-10s-mkii-amp.png" alt="XDR-400W amplifier plate alone: knobs, binding posts, RCA jacks, IEC inlet, rocker and fuse drawer with printed legends" width="460">
  <img src="docs/images/rsl-10s-mkii-grille-white.png" alt="White Speedwoofer 10S MKII with the heather gray full-baffle cloth grille fitted" width="460">
</p>

The preview images under `docs/images/` are renders of this repository's own
geometry in the shared viewer; no RSL photography is redistributed.

Regenerate the GLBs, manifest and self-contained viewer after geometry or
material changes:

```powershell
uv run python tools/generate_viewer.py
python ../hardware-viewer/tools/build_viewer.py viewer.json
```

## Quick start

Requires [uv](https://docs.astral.sh/uv/) and Python 3.11+.

```powershell
uv sync
uv run pytest -q
uv run python -m rsl_10s_mkii.export
```

```python
from rsl_10s_mkii import (
    NODES, SPEC, VARIANTS, bom, build_assembly, build_instances,
    build_unique_parts, check_rsl, clearance_zones, envelopes,
)

sub = build_assembly()                    # grille off: 95 instances, 207 solids
sub_grille = build_assembly(include_grille=True)   # grille on: 96 instances, 208 solids
parts = build_unique_parts()              # 45 unique part designs (dict by part key)
zones = clearance_zones()                 # envelopes + 5 in rear wall clearance box
env = envelopes()                         # published, overall, amp, port, grille, driver, wall boxes
report = check_rsl()                      # 13 published-spec / construction checks, all pass
print(SPEC.width_mm, SPEC.depth_mm, SPEC.height_mm)  # 381.0 400.05 393.7
print(build_assembly().bounding_box().size)          # X=381, Y=441.45, Z=393.7 (grille off)
```

Model frame (millimetres): **+X** right across the front as seen by the
audience (0..381), **+Y** rearward (front baffle face at Y = 0, rear panel at
Y = 400.05), **+Z** up from the floor (feet underside at Z = 0, cabinet top at
Z = 393.7). The driver faces -Y; the amplifier plate faces +Y. The viewer maps
this to glTF metres as `(X, Z, -Y)`, so +Y in glTF is the front.

## What is modelled

| Spec (published by RSL) | Value | In the model |
|---|---|---|
| Cabinet envelope with feet (W x D x H) | **381 x 400.05 x 393.7 mm** (15 x 15-3/4 x 15-1/2 in) | `check_rsl()` bbox of baffle, cabinet, rear panel, feet and port, exact |
| Net weight | **40.6 lb (18.4 kg)** | recorded in `SPEC` / fit report; not a solid-property simulation |
| Woofer | **10 in** cast-frame, double magnet, 4 ohm | 254 mm nominal: O242 cut-out, O262 x 8.5 mm flange ring, 8 screws on O247 bolt circle, O227 surround, O182 cone, O106 dust cap, basket + motor blockout inside the cabinet |
| Amplifier | **XDR-400W**, 400 W RMS / 1020 W peak, integrated wireless receiver | 242 x 188 x 3 mm plate, 10 screws, 3 knobs (volume, crossover, phase), 2 red + 2 black binding posts with 4 gold collars, 4 RCA jacks (white/red + gold), rocker, fuse drawer, auto-power toggle, LFE/Music slide switch, IEC C14 inlet with 3 pins, ground thumbscrew, LED, wireless button, raised white legends/wordmark |
| Frequency response | 22-200 Hz +/-3 dB (LFE anechoic); ~18-200 Hz with room gain | recorded in `SPEC` / fit report |
| Crossover / phase | 40-200 Hz variable, 24 dB/oct; 0-180 deg continuous | control positions and travelling knobs; no electronics simulation |
| Front baffle | **1 in (25.4 mm)** laminated MDF | 381 x 371.7 x 25.4 mm plate with O242 driver opening and 4 black corner plugs |
| Side / top / bottom / rear panels | **3/4 in (19.05 mm)** MDF | hollow wraparound cabinet + 342.9 x 333.6 x 19.05 mm flush rear panel |
| Port | Rear-vented Compression Guide slot, 4-5 in placement allowance | 300 x 24 mm through-cut slot at Z 41.05..65.05, R8 corners, bottomless 90 mm duct with 10 mm walls and 16 mm roof; 5 in (127 mm) rear wall-clearance box in `clearance_zones()` |
| Removable grille | Cloth-covered, Black / heather gray | full-baffle hollow shell 30 mm deep, 2.8 mm skin, 9 mm walls, bottom edge following the plinth arc; 3.2 mm clearance to the driver surround |
| Controls and print | per rear product photo | plate/controls scaled from RSL's straight-on amplifier photo; legends and wordmark use a first-party stroke alphabet (stand-in, not RSL's typeface) |
| Finishes | **Black** (black grille) / **White** (heather gray grille) | `VARIANTS`: same geometry, separate material palettes and GLBs |
| Feet | 4 rubber feet included | 4 waisted rubber isolators, O48 x 22 mm, at X 48 / 333 mm, Y 60 / 340.05 mm |

The **381 x 400.05 x 393.7 mm** figure is the cabinet with feet, grille off,
measured from the front baffle plane. Because the rubber surround stands 24 mm
proud of the baffle and the binding posts stand 17.4 mm behind the rear panel,
the model's actual overall extents are larger; both sets are reported:

| Envelope | X (width) | Y (depth) | Z (height) | Notes |
|---|---:|---:|---:|---|
| `published_envelope` | 0..381.0 | 0..400.05 | 0..393.7 | RSL's cabinet with feet, grille off, driver surround / controls excluded |
| `cabinet_body` | 0..381.0 | 0..400.05 | 22.0..393.7 | without feet |
| `overall_no_grille` | 0..381.0 | **-24.0..417.45** | 0..393.7 | **381 x 441.45 x 393.7 mm**; driver surround to binding-post tips |
| `overall_with_grille` | 0..381.0 | **-30.0..417.45** | 0..393.7 | **381 x 447.45 x 393.7 mm**; removable grille adds 30 mm |
| `grille` | 4.5..376.5 | -30.0..0.0 | 61.38..389.2 | hollow shell; bottom edge follows the plinth arc + 3 mm gap |
| `port_opening` | 40.5..340.5 | 381.0..400.05 | 41.05..65.05 | 300 x 24 mm mouth |
| `amp_controls` | 69.5..311.5 | 397.85..417.45 | 112.0..300.0 | plate recessed 2.2 mm, controls reach 17.4 mm beyond the rear panel |
| `rear_wall_clearance` | 0..381.0 | 400.05..527.05 | 0..393.7 | 5 in (127 mm) placement zone; RSL states 4-5 in is enough |

See [`docs/PRODUCT_RESEARCH.md`](docs/PRODUCT_RESEARCH.md) for every source,
measurement basis and blockout note.

## Finishes

`VARIANTS` holds the two factory colourways. They share one geometry build and
one STEP export; only the viewer GLBs and material tables differ.

| Finish key | Cabinet | Plinth | Grille | Wordmark | Viewer GLB |
|---|---|---|---|---|---|
| `black` (default) | black textured vinyl | piano black gloss | black cloth | silver gray | `models/rsl-10s-mkii-black.glb` |
| `white` | white textured vinyl | piano white gloss | heather gray cloth | gray | `models/rsl-10s-mkii-white.glb` |

The rear panel remains black on both colourways (as are the driver, amplifier
plate, feet and rear label), matching the reference hardware; the white
cabinet/plinth/grille palette is applied to the wraparound shell, front baffle,
plinth and grille.

## Layers, exports and BOM

Each viewer node maps to one layer and one group of exported parts. The base
(`grille off`) assembly has **95 placed instances / 207 solids**; adding the
removable grille gives **96 instances / 208 solids**. There are **45 unique
part designs**; every one is exported to `exports/parts/<part-key>.step`.

| Viewer node | Instances | Solids | Part keys (qty) |
|---|---:|---:|---|
| `cabinet` | 1 | 1 | `cabinet-shell` |
| `rear_panel` | 1 | 1 | `rear-panel` |
| `brace` | 1 | 1 | `internal-brace` |
| `front_baffle` | 5 | 5 | `front-baffle` (1), `baffle-plug` (4) |
| `plinth` | 1 | 1 | `plinth` |
| `front_logo` | 1 | 3 | `front-wordmark` (compound of icon + wordmark solids) |
| `feet` | 4 | 4 | `foot` (4) |
| `woofer` | 16 | 16 | `driver-frame`, `driver-basket`, `driver-motor`, `driver-surround`, `driver-cone`, `driver-dustcap`, `driver-badge`, `driver-badge-mark` (1 each), `driver-screw` (8) |
| `grille` | 0 / 1 | 0 / 1 | `grille` (not in the base BOM) |
| `port` | 1 | 1 | `port-duct` |
| `amplifier` | 62 | 123 | `amp-plate` (1), `amp-screw` (10), `amp-knob` (3), `amp-knob-mark` (1), `amp-binding-red` (2), `amp-binding-black` (2), `amp-binding-gold` (4), `amp-rca-white` (2), `amp-rca-red` (2), `amp-rca-gold` (4), `amp-toggle-base` (1), `amp-toggle-lever` (1), `amp-ground-screw` (1), `amp-power-switch` (1), `amp-power-switch-dot` (1), `amp-fuse-strip` (1), `amp-fuse-drawer` (1), `amp-fuse-screw` (2), `amp-inlet` (1), `amp-inlet-pin` (1), `amp-led` (1), `amp-button` (1), `amp-lfe-switch` (1), `amp-print` (17: wordmark + 16 legends) |
| `rear_label` | 2 | 51 | `label-paper` (1), `label-ink` (1 compound: icon, 10SMK2 title, fine-print lines, 22 barcode bars, rules, part number) |

The full machine-readable bills of materials are
[`exports/bom.json`](exports/bom.json) (grille off) and
[`exports/bom-with-grille.json`](exports/bom-with-grille.json) (grille on).
`driver-badge-mark` and `front-wordmark` use the first-party stroke alphabet
in `src/rsl_10s_mkii/font.py`; no system or vendor font is embedded.

### Committed exports

| File | What it is |
|---|---|
| `exports/rsl-10s-mkii.step` | Grille-off assembly, 207 solids, overall 381 x 441.45 x 393.7 mm |
| `exports/rsl-10s-mkii-with-grille.step` | Grille-on assembly, 208 solids, overall 381 x 447.45 x 393.7 mm |
| `exports/parts/<part-key>.step` | 45 individual part STEP files |
| `exports/bom.json`, `exports/bom-with-grille.json` | BOMs aggregated by part key |
| `exports/fit/fit-report.json` | 13 pass/fail checks, envelopes and datums |
| `exports/fit/clearance-zones.json` | Envelope / port / control / 5 in rear-clearance boxes |
| `exports/metrics.json` | Geometry metrics for both assemblies, every part, instance counts and finishes |
| `exports/rsl-10s-mkii-viewer.html` | Offline copy of the interactive viewer (identical to `docs/index.html`) |

## Verification

`rsl_10s_mkii.fit.check_rsl()` runs 13 checks against the built geometry:

1. Published 381 x 400.05 x 393.7 mm cabinet envelope (baffle + cabinet + rear panel + feet + port).
2. Exact inch conversion of 15 / 15.75 / 15.5 in.
3. Four feet, 22 mm high, cabinet body Z 22..393.7 mm.
4. 1 in (25.4 mm) laminated front baffle by point classification.
5. 3/4 in (19.05 mm) MDF side, top and rear panel thickness.
6. 10 in nominal woofer: O242 cut-out below 254 mm nominal, O262 flange above it.
7. Driver assembly counts and 227 mm surround OD.
8. Rear 300 x 24 mm slot port through-cut and 90 mm port duct (open channel, solid walls).
9. XDR-400W plate 242 x 188 mm, control counts, 17.4 mm protrusion.
10. Grille fits inside the baffle plan and clears the driver surround by 3.2 mm.
11. Actual overall extents: 381 x 441.45 x 393.7 mm (grille off) and 381 x 447.45 x 393.7 mm (grille on).
12. Rear 62 x 41.8 mm product label size and position.
13. Published electrical, response, weight and clearance data recorded in `SPEC`.

The report is committed at `exports/fit/fit-report.json` (`"ok": true`). Tests
in `tests/` cover geometry, fit checks, viewer manifest/materials, part counts
and export consistency; `uv run pytest -q` currently passes **25 tests**.

## Repository layout

| Path | What it is |
|---|---|
| `src/rsl_10s_mkii/params.py` | Every dimension and published figure as data: `SpeedwooferSpec` / `SPEC`, `FinishSpec`, `VARIANTS`, derived arc/envelope properties |
| `src/rsl_10s_mkii/body.py` | Geometry for cabinet, rear panel, brace, port duct, baffle, plugs, plinth, wordmark, feet, driver, grille, amplifier and label; `NODES`, `build_instances()` |
| `src/rsl_10s_mkii/font.py` | First-party stroke alphabet and RSL-style speaker icon for raised wordmarks, legends and the rear label |
| `src/rsl_10s_mkii/geom.py` | First-party build123d placement, box, cylinder, slab, prism and fillet helpers |
| `src/rsl_10s_mkii/fit.py` | `envelopes()`, `clearance_zones()`, `check_rsl()`, datums, `FitReport` |
| `src/rsl_10s_mkii/model.py` | Instances, unique parts, BOM, part names, node/part-key map |
| `src/rsl_10s_mkii/export.py` | Regenerates `exports/` (STEP, parts, BOMs, fit report, clearance zones, metrics) |
| `tools/generate_viewer.py` | Writes both finish GLBs and `viewer.json` (one multi-primitive mesh per layer) |
| `exports/` | Committed deliverables listed above |
| `docs/` | Offline `index.html` viewer, `PRODUCT_RESEARCH.md`, preview images in `docs/images/` |
| `tests/` | 25 geometry, fit, viewer and export regression tests |
| `.github/workflows/` | `cad.yml` reruns `python -m rsl_10s_mkii.export` and fails on export drift; `pages.yml` deploys `docs/` with the shared hardware-viewer workflow |

## Licensing

Mixed-license repository following Fortney Manufacturing LLC policy:

- CAD reconstruction and CAD outputs (`exports/`, `models/`, geometry source
  `params.py`, `geom.py`, `font.py`, `body.py`, `fit.py`, `model.py`):
  **CERN-OHL-S-2.0** (`LICENSE`, `LICENSES/CERN-OHL-S-2.0.txt`)
- Python software (`export.py`, `tools/`, `tests/`, workflows):
  **GPL-3.0-only** (`LICENSES/GPL-3.0-only.txt`)
- Documentation (`README.md`, `docs/PRODUCT_RESEARCH.md`, policy documents,
  rendered preview images): **CC-BY-SA-4.0** (`LICENSES/CC-BY-SA-4.0.txt`)

See [`NOTICE`](NOTICE), [`TRADEMARKS.md`](TRADEMARKS.md),
[`GOVERNANCE.md`](GOVERNANCE.md), [`CONTRIBUTING.md`](CONTRIBUTING.md),
[`SECURITY.md`](SECURITY.md), [`COMMERCIAL_LICENSING.md`](COMMERCIAL_LICENSING.md)
and [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md).

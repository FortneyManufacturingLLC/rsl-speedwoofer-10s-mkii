<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->

# Third-Party Notices

First-party material is licensed as described in `NOTICE`. Third-party tools
and dependencies are **not** relicensed by the first-party licenses and are not
bundled here:

| Component | Use in this repo | Third-party terms |
|---|---|---|
| [build123d](https://github.com/gumyr/build123d) | CAD modelling (via `fortney-cad`) | Apache-2.0 |
| OpenCascade (OCP / OCCT) | Geometry kernel (via `build123d`) | LGPL-2.1 with OCCT exception |
| [fortney-cad](https://github.com/FortneyManufacturingLLC/fortney-cad) | STEP export and shape metrics toolkit | see upstream repository |
| [uv](https://docs.astral.sh/uv/) | Python environment and lockfile | Apache-2.0 / MIT |
| pytest | Tests | MIT |
| numpy, pygltflib | GLB generation for the hardware viewer (`tools/`) | BSD-3-Clause / MIT |
| [hardware-viewer](https://github.com/FortneyManufacturingLLC/hardware-viewer) | Shared viewer shell/engine embedded into `docs/index.html` and `exports/rsl-10s-mkii-viewer.html` | GPL-3.0-only (engine); brand marks all rights reserved; embedded in the viewer HTML by its own builder |

## Product information

RSL's Speedwoofer 10S MKII product page and owner's manual were consulted for
published dimensions, cabinet construction, electrical ratings and control
layout and are linked (not redistributed) in `docs/PRODUCT_RESEARCH.md`.
The preview images in `docs/images/` are first-party renders of this project's
own geometry; no vendor photography is redistributed. RSL, Speedwoofer,
Compression Guide, XDR and related marks belong to RSL Speakers (Rogersound
Labs, LLC). No vendor CAD, vendor photos, vendor manuals or other third-party
files are redistributed in this repository.

## Fonts and lettering

All raised lettering in the model (`src/rsl_10s_mkii/font.py`) is generated
from a small first-party stroke alphabet defined in this repository. No
third-party font file, font outline or vendor artwork is embedded, so the CAD
exports do not depend on system fonts.

## First-party re-use

The viewer generator in `tools/generate_viewer.py` and the repository policy
documents follow the conventions of Fortney Manufacturing's own CAD
repositories (`fractal-torrent`, `lg-27gp83b`, `tk-racing-pro`, `rs-ultimate`)
and the `fortney-cad` product template (first-party work; GPL-3.0-only for
scripts, CC-BY-SA-4.0 for docs).

Add a row here with source and license before adding any third-party CAD,
images, fonts or code.

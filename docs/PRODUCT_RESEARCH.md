<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->

# Product research - RSL Speedwoofer 10S MKII

Notes on where every number in `rsl_10s_mkii` comes from, what is RSL-published
and what is this repository's reconstruction.

## What the product is

The **RSL Speedwoofer 10S MKII** is RSL Speakers' (Rogersound Labs, LLC)
front-firing, rear-vented 10-inch powered home-theatre/music subwoofer. It
replaced the original Speedwoofer 10S in 2022 and is the mid-tier model between
the 10E and the 12-inch Speedwoofer 12S. Its main changes over the original 10S
are RSL's **XDR-400W** DSP amplifier (400 W RMS, 1020 W peak), selectable
LFE/Music DSP modes, a revised **rear-vented Compression Guide** slot port, a
cast-frame 10-inch driver with improved thermal capacity, and a full-baffle
removable cloth grille.

RSL offers the 10S MKII in **Black** (cabinet, gloss-black plinth, black
grille) and **White** (white cabinet, gloss-white plinth, heather-gray grille).
Both colourways share the same geometry, driver, amplifier and dimensions.

## Published dimensions and data (RSL)

From RSL's 10S MKII product page and owner's manual:

| Item | Value |
|---|---|
| **Dimensions with feet (H x W x D)** | **15-1/2 x 15 x 15-3/4 in = 393.7 x 381.0 x 400.05 mm** |
| Net weight | **40.6 lb (18.4 kg)** |
| Woofers | **10 in** (254 mm) high-excursion, die-cast aluminum frame, double magnet, 4 ohm nominal |
| Amplifier | **XDR-400W** class-D DSP, **400 W RMS**, **1020 W peak** |
| Frequency response (LFE, anechoic) | **22-200 Hz +/- 3 dB** |
| Frequency response (with room gain) | ~18-200 Hz |
| Crossover | **40-200 Hz** variable, 24 dB/oct |
| Phase | 0-180 deg continuously variable |
| Cabinet | 1 in laminated MDF front baffle; 3/4 in MDF panels; integrated cross-bracing |
| Port | Rear-vented Compression Guide slot port; RSL notes 4-5 in behind the cabinet is enough |
| Grille | Removable cloth grille (black on Black, heather gray on White) |
| Inputs / outputs | LFE RCA in, line-level RCA in/out, speaker-level binding posts, IEC C14 inlet |
| Controls | Volume, crossover, phase, LFE/Music mode switch, auto-power switch, power rocker, wireless pairing button, LED |
| Finish options | Black, White |
| Included accessories | 4 rubber feet, removable grille, power cord |

Sources:

- RSL Speedwoofer 10S MKII product page: <https://rslspeakers.com/products/rsl-speedwoofer-10s-mkii>
- RSL 10S MKII landing page (construction notes): <https://rslspeakers.com/pages/landing-page-10s-mkii>
- RSL 10S MKII owner's manual (Rev. 1b, 3-1-22), hosted by RSL:
  <https://cdn.shopify.com/s/files/1/0795/9203/0486/files/RSL-Speedwoofer-10SMK2-Owners-manual-Rev.1b-3-1-22.pdf>
- Audioholics review (measurements and physical description), 2022/2023:
  <https://audioholics.com/subwoofer-reviews/rsl-10s-mkii>
- Audioholics launch article: <https://audioholics.com/subwoofer-reviews/rsl-10s-mkii-sub>

Note on the owner's manual: its final "Specifications" page still prints
"16 H x 15 W x 17-3/4 D (including AC cord), 46 lbs", which appears to be
carried over from the original Speedwoofer 10S. RSL's current product page,
the 10S MKII landing page and Audioholics all give 15.5 x 15 x 15.75 in and
40.6 lb for the MKII, so this repository uses those current figures.

## Geometry frame and derived numbers

Model frame (millimetres): **+X** right across the front as seen by the
audience, **+Y** rearward (front baffle plane at Y = 0, rear panel at
Y = 400.05), **+Z** up from the floor (feet underside at Z = 0, cabinet top at
Z = 393.7).

| Derived item | Value | Basis |
|---|---:|---|
| Foot height | 22.0 mm | Scaled from RSL product photos; RSL publishes only the 15.5 in height with feet |
| Cabinet body height | 371.7 mm | 393.7 - 22.0 |
| Front baffle | 25.4 mm (1.00 in) | RSL construction note |
| Side / top / bottom / rear panels | 19.05 mm (0.75 in) | RSL construction note |
| High-gloss plinth | Z 22..66 mm, apex 66 mm at X = 190.5, edge 58 mm; 3 mm forward | Scaled from product photos |
| Driver centre | X = 190.5 mm, Z = 207.0 mm | Centred horizontally; scaled from front photos |
| Driver cut-out | O242 mm | Under the 10 in (254 mm) nominal driver |
| Driver flange OD / ID | O262 / O222 mm | Estimated from photos; 10.3 in flange |
| Driver bolt circle / screws | O247 mm, 8 screws | Estimated from front photos |
| Rubber surround | O227 mm OD, 23 mm section | Model torus R = 102 mm, r = 11.5 mm |
| Dust cap | O106 mm base, 15 mm dome | Estimated from front photos |
| Grille | full-baffle shell, 30 mm deep, 2.8 mm front skin, 9 mm walls | Estimated from photos; fits over the driver with 3.2 mm clearance |
| Port opening | 300 x 24 mm slot, R8 corners, Z 41.05..65.05 | Scaled from rear photos; bottom aligns with cavity floor (22 + 19.05) |
| Port duct | 90 mm long, 10 mm side walls, 16 mm roof | Reconstruction of the visible duct depth |
| Amplifier plate | 242 x 188 x 3 mm, centred on X = 190.5, Z = 206 | Scaled from RSL's straight-on amplifier photo |
| Plate recess | 2.2 mm deep, rear face 0.8 mm proud of the rear panel | To sit the plate flush with a small lip |
| Controls protrusion | 17.4 mm behind the rear panel (binding posts) | Binding posts, knobs, RCA, inlet, switches |
| Rear label | 62 x 41.8 mm, centred at Z = 89.4 | Scaled from rear photos |
| Overall with protrusions, grille off | 381 x 441.45 x 393.7 mm | Driver surround (24 mm ahead of baffle) + binding posts (17.4 mm behind rear panel) |
| Overall with grille | 381 x 447.45 x 393.7 mm | Grille adds 30 mm at the front |

RSL's **381 x 400.05 x 393.7 mm** is the cabinet-only envelope with feet and
grille removed. The driver surround protrudes forward of the baffle plane and
the rear controls protrude behind the rear panel, so both are reported
separately by `envelopes()` and `check_rsl()`.

## What is reconstructed from RSL's official product images

The following positions and details were measured by scaling RSL's official
product photos (front, angled, straight rear, amplifier close-up) to the
published 381 mm cabinet width and 393.7 mm height:

- **Driver flange and cone proportions**: large cast flange, 8 perimeter
  screws at 45 deg pitch with the RSL badge at 6 o'clock, thick half-roll
  surround, shallow conical cone, convex metal dust cap.
- **Front baffle**: four black plastic corner plugs (O16.5 mm), corner radius
  about 2 mm.
- **Plinth**: high-gloss strip across the full front, vertical front corners
  about 2.5 mm radius, upper lip a shallow circular arc rising about 8 mm at
  centre; raised RSL icon + italic "Speedwoofer" wordmark centred slightly
  right of the cabinet centreline (`X = 202 mm`).
- **Amplifier layout**: plate 242 x 188 mm with 10 perimeter screws; left-to-
  right in the rear view: IEC C14 inlet, fuse/voltage strip with red fuse
  drawer, power rocker, ground thumbscrew, 2 x 2 speaker-level binding posts
  (red top row, black bottom row, gold collars), RCA column (white LFE IN and
  LINE OUT L, red LINE IN R and LINE OUT R), vertical column of volume,
  crossover and phase knobs, LFE/Music slide switch, auto-power toggle, LED and
  wireless button. Printed legends are placed to match the photo.
- **Rear label**: white 62 x 41.8 mm label with RSL icon and bold "10SMK2"
  title, fine print, barcode and part-number line.
- **Rear port**: wide horizontal slot near the bottom, occupying roughly 80%
  of the rear width, with rounded corners and a dark recessed mouth.
- **Feet**: four black rubber pucks, approximately 48 mm diameter with a
  waisted groove and slightly smaller top puck.

## What is deliberately a blockout

- **Internal Compression Guide chambers and acoustic damping**: the real
  cabinet is filled with damping material and divided into compression /
  expansion volumes. The model provides a hollow MDF cabinet, a representative
  cross-braced panel with two lightening windows, and a visible port duct; it
  is not an acoustically equivalent internal layout.
- **Driver motor**: the rear basket tube and a double-magnet/steel-plate
  motor blockout are included so the open-back view shows a plausible driver,
  but spider, voice coil, tinsel leads, pole vent and exact magnet dimensions
  are not modelled.
- **Amplifier internals**: only the plate, controls and printed legends are
  modelled. The class-D board, DSP, heat-sink, transformer, IEC fuse link and
  wiring are not.
- **Rebadged labels and printed markings**: all lettering uses the first-party
  stroke alphabet in `font.py` as a legible stand-in for RSL's typefaces. The
  CE / double-insulation / WEEE / RCM marks, warning-triangle artwork and
  detailed fine print on the real plate are omitted or represented by simple
  lines.
- **Port interior**: only the straight 90 mm duct from the rear panel is
  modelled; the lower compression-guide passage ahead of it is not.
- **Fastener threads and radii under 0.8 mm**: screw threads, moulded fabric
  texture, vinyl grain and exact edge radii below about 0.8 mm are not
  modelled.

## Verification

`rsl_10s_mkii.fit.check_rsl()` runs 13 checks against the built geometry:

1. Published 381 x 400.05 x 393.7 mm cabinet envelope.
2. Exact inch conversion of 15 / 15.75 / 15.5 in.
3. Four feet, 22 mm high, cabinet body Z 22..393.7.
4. 1 in (25.4 mm) front baffle thickness by solid point classification.
5. 3/4 in (19.05 mm) side, top and rear MDF panel thickness.
6. 10 in nominal driver: O242 mm cut-out smaller than 254 mm nominal, O262 mm
   flange larger; baffle open at centre and closed outside the cut-out.
7. Driver assembly part counts (cast flange, basket, motor, surround, cone,
   dust cap, 8 screws, badge) and 227 mm surround OD.
8. Rear slot port and duct: open slot 300 x 24 mm at Z 41.05..65.05 with
   material above and beside it; duct walls and ceiling solid, channel open.
9. Amplifier plate 242 x 188 mm, 3 knobs, 2 red + 2 black binding posts, 4 gold
   collars, 4 RCA jacks, auto-power toggle, control protrusion 17.4 mm.
10. Grille clears the driver by 3.2 mm and stays inside the cabinet plan.
11. Actual overall extents: 381 x 441.45 x 393.7 mm (grille off) and
    381 x 447.45 x 393.7 mm (grille on).
12. Rear product label size and position.
13. Published electrical / response / weight data recorded in the spec.

The report is written to `exports/fit/fit-report.json`; it passes. Use this
model as a planning and visualization reference, not as a certified drawing or
a substitute for measuring the real unit.

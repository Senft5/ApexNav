# Branch F: complete thermal-system and manufacturing optimisation (small electric kiln wall)

Started 2026-12-08. Status: complete for this session (see end).

Scope: 4-gallon chamber (12 in flowerpot in 10 gal steel can, ~2 in wall, 1000-1300 W, 800-1200 C).
Phase I k(T) data already in `data/measurements.csv` (K-23/K-26 IFB, Superwool/Cerablanket/Kaowool blanket,
Promasil/Skamol CaSil, vermiculite board, Sproule perlite block, Perlite Institute loose-fill chart, Skamol Hipor
diatomite brick). Phase I prices in `research/notes/F_prices.csv`. This branch adds what is missing and builds
a wall-solver table. Source ids F01... are new to this branch.

## Findings (appended)

### F-1. Rock (stone) wool: real k(T) and real limits (measured = vendor ASTM C177 / EN 12667, MEAN temperature)
- ProRox SL 960, 100 kg/m3 (F01, PDS 007, 2018): k = 0.039 / 0.060 / 0.081 / 0.107 / 0.140 / 0.175 / 0.200 W/(m.K) at
  Tm = 50 / 200 / 300 / 400 / 500 / 600 / 660 C. Max service 660 C (EN 14706) but only 600 C by ASTM C411.
- North-American ProRox sheets (F03-F06, 2017-2024) give ACTUAL vs NOMINAL density (nominal assumes 40 % shot):
  SL 920 40 kg/m3 actual: 0.074 at 204 C, 0.089 at 260 C; SL 930 56 actual: 0.074 / 0.116 at 204 / 316 C;
  SL 940 70 actual: 0.061 / 0.088 / 0.105 at 204 / 316 / 371 C; SL 960 93 actual: 0.059 / 0.081 / 0.098 at
  204 / 316 / 371 C. All rated 650 C hot surface (ASTM C411), linear shrinkage <= 1-2 % at 650 C (ASTM C356).
- So rock wool is ~2x WORSE than ceramic fibre 128 at 400-600 C mean? No: Cerablanket 128 is 0.08 at 400 / 0.13 at
  600 (Phase I A27); SL 960 is 0.107 / 0.175. Rock wool 100 kg/m3 is ~30 % worse than ceramic-fibre blanket 128 at
  the same mean temperature, and must stay below ~650 C at its hot face.
- Low-density building batts (Safe'n'Sound, 38-40 kg/m3, F16/F18) have NO published k above ~260 C; at 40 kg/m3
  radiation dominates (SL 920 already 0.089 at 260 C), so as a 400-650 C layer they are poor per inch even though
  they are the cheapest per litre (~$0.17-0.20/L, snippet prices, CONDITIONAL).
- Binder: ROCKWOOL industrial sheets do not state organic content. JM's Thermo-1200 sheet (F07) states 450 F
  (232 C) is "the point at which most organic binders burn off" (vendor claim, generic). Expect smoke/odour on
  first firing and loss of board stiffness where the layer exceeds ~230 C; the fibre itself is rated 650 C.
  The consumer page (F18) says stone wool fibres "withstand temperatures exceeding 2000 F (1093 C)": that is a fire
  rating claim, NOT a service-temperature or k(T) datum; do not use it for a hot layer.

### F-2. Calcium silicate: 650 C and 927 C grades (vendor, MEAN, Btu.in/hr.ft2.F x 0.1442)
- JM Thermo-1200 (<240 kg/m3, 650 C, F07): 0.050 / 0.056 / 0.063 / 0.070 / 0.078 / 0.085 / 0.093 at 38 / 93 / 149
  / 204 / 260 / 316 / 371 C (ASTM C335 pipe). Shrinkage < 2 % after 24 h at 650 C.
- JM Super Caltemp Gold 1700 block (288 kg/m3, 927 C, no organic binder, F08): 0.078 / 0.088 / 0.097 / 0.105 /
  0.111 at 93 / 204 / 316 / 427 / 538 C. 24 h at 927 C: 1.0 % length, 2.1 % thickness shrink, 9.6 % weight loss.
- JM Super Firetemp H board (561 kg/m3, F09): 0.088 / 0.095 / 0.105 / 0.115 at 93 / 204 / 316 / 427 C.
- Compared with Promasil-1000 (Phase I A30, 0.105 at 400, 0.145 at 600, 0.175 at 800 C mean), the US 927 C block is
  in the same band. Per Phase I, small-lot US price is the problem: Zoro snippet ~$30/L (Phase I F_prices).
  Calcium silicate is NOT a cost winner for hobbyists; its role would be a rigid inner former, not bulk insulation.

### F-3. Vermiculite loose fill (weak data)
- Only ambient k is published by the trade association (F10): 0.058 / 0.064 / 0.071 at 56-64 / 80-96 / 160-192 kg/m3
  (temperature not stated). Sintering 1150-1250 C, fusion 1200-1320 C.
- Hot data found only as a search snippet of a MatWeb page (F11, not opened): 0.0865 at 316 C, 0.110 at 538 C (ASTM
  C201, density not seen). Bonded vermiculite (F12) is 0.11-0.18 at 650 C at 400-600 kg/m3.
- The snippet values are LOWER than loose perlite at 128 kg/m3 (Perlite Institute chart: 0.092 / 0.156 at 316 / 538)
  and close to ceramic-fibre 128 at 538 C (~0.115). Plausible physically (vermiculite flakes are opaque-ish platelets
  with Fe; perlite glass is IR-transparent in parts of 2-5 um), but UNVERIFIED. This is the single most valuable
  cheap measurement to make (experiment E1 below).

### F-4. Perlite, foil, other fills
- Perlite: Perlite Institute (F22, opened) states k data to 980 C, "conductivity increases appreciably above 980 C",
  and use "at service temperatures as high as 1100 C" (application claim, no shrinkage data). Phase I digitised its chart
  (A36, basis unstated): 128 kg/m3 0.092 / 0.156 / 0.241 / 0.264 at 316 / 538 / 760 / 816 C; 46 kg/m3 0.136 / 0.229 /
  0.363 / 0.412. Retail horticultural perlite density is not stated on listings; if it is near 46-100 kg/m3 it is the
  worst hot layer per inch in this set, though the cheapest ($0.19-0.41/L, Phase I).
- Aluminium foil gaps (cold side only): no measured k(T) found for crumpled "Alfol" above room temperature (failed
  search). Model: per gap k = k_air(T) + 4 sigma T^3 s / (2/eps - 1) (two parallel grey foils, no convection for
  s ~3 mm). Emissivity inputs are snippet handbook values (F20): ~0.03-0.06 bright, 0.19-0.31 oxidised at 500-600 C.
  With eps 0.1 and 3.2 mm gaps, a 0.5 in foil stack is about as good per inch as ceramic fibre 128 at 300-500 C and
  costs almost nothing, but only where the foil stays below ~500 C (Al melts 660 C; assumed working limit 500 C).
  Branch D's bound applies: foil gaps in air never go below k_air (~0.045 at 400 C, 0.071 at 816 C).
- Cenospheres, LECA, pumice, wood ash, diatomite powder: NO hot k(T) data found (failed searches, see list).
  Cenospheres: ambient 0.065-0.11 cited in reviews (snippet only), bulk 400-720 kg/m3, so radiation is small but solid
  conduction high; not obviously useful.

### F-5. System model of the 4-gallon kiln (derived/model)
Geometry assumed: chamber 15.1 L = cylinder D 0.26 m x H 0.285 m (4 US gal); terracotta pot wall 0.4 in (k ASSUMED
0.8); insulation 2.0 in around sides, top and bottom; outer shell 15 x 16 in. Method: steady 1-D conduction per layer
with Kirchhoff integral of k(T) (vendor mean-temperature k treated as local k: small error where k is curved);
Langmuir-type shape factor per layer = cylindrical side + 2 flat ends + 0.54 x rim length for edges; outside
h = 1.42 (dT/0.4 m)^0.25 free convection + eps sigma radiation, ambient 25 C, eps 0.9 (painted/oxidised) or 0.3
(galvanised, F21). Lid seams, element grooves, peep holes, venting and thermal mass are NOT included (all add loss).
Validation: Skutt KM-614-3 (21 L, 3 in brick, 2300 W, F13/F14): model loss 1988 W at 1232 C = 86 % of rated power,
consistent with small kilns running near 100 % duty at peak (qualitative, F19).

| Build (2.0 in insulation + pot) | Q at 800 C | Q at 1000 C | Q at 1200 C | Tmax on 1000 W | Tmax on 1300 W | interface / limit | material $ (31 L) |
|---|---|---|---|---|---|---|---|
| 2 in K-23 IFB | 1152 | 1565 | 2030 | 717 | 872 | OK | ~$82 (+cutting) |
| 2 in ceramic fibre 128 | 769 | 1223 | 1825 | 902 | 1026 | OK | ~$32-41 |
| 2 in ceramic fibre 96 | 917 | 1493 | 2252 | 829 | 933 | OK | price n/a |
| 1 in CF128 + 1 in perlite 128 | 819 | 1298 | 1930 | 875 | 1001 | perlite at 594 C | ~$17 |
| 2 in perlite 128 | 1025 | 1594 | 2298 | 788 | 897 | OK (1100 claim) | ~$5 |
| 2 in perlite 46 | 1429 | 2248 | 3285 | 657 | 757 | OK | ~$5 |
| 1 in CF128 + 1 in rock wool 100 | 792 | 1270 | 1903 | 887 | 1010 | RW 607 C at 1000 C; 736 C (>650) at 1200 | ~$21 |
| 1.5 in CF128 + 0.5 in rock wool 100 | - | 1225 | 1836 | - | - | RW 425 C | ~$26 |
| 2 in vermiculite (snippet k, unverified) | 801 | 1136 | 1529 | 919 | 1083 | 1148 C > ~1100 at 1200 | ~$10 |
| 1.5 in CF128 + 0.5 in Al foil (4 gaps) | 706 | 1114 | 1645 | 944 | 1070 | foil 523 C > 500 | ~$25 |
| 1 in CF128 + 1 in microporous 1000R | 400 | 576 | 799 | 1350 | >1400 | MPOR 855 C (1045 at 1200 C > 1000) | MPOR price unknown |

Q in W (eps 0.9; eps 0.3 shell changes Q by only -2 to -4 % but raises shell temperature by ~50 C).
Thickness sweep (all CF128, 1000 C): 2 / 3 / 4 / 5 / 6 in -> 1223 / 1004 / 898 / 841 / 808 W. Because the chamber is
small and convex, outer area grows quickly with thickness: the 3rd to 6th inch buy little. Per-inch quality of the
inner 1-1.5 in dominates.
Required properties: to hold 1000 C on 700 W (about 70 % of a 1000 W supply) the 2 in wall needs k = 0.54 x ceramic
fibre 128 at every temperature (k ~0.10 at 800 C mean, ~0.07 at 600 C); for 1200 C on 900 W, 0.45 x (k ~0.086 at
800 C, ~0.12 at 1000 C). So the project's stretch target (k < 0.08 at 816 C mean) is about what this kiln needs to
reach 1200 C on a 1300 W supply with margin; a cheap material at 0.10-0.12 at 800 C would already beat fibre.

### Wall-solver k(T) table (T in C, k in W/(m.K), mean-temperature basis unless noted)
| Material | density kg/m3 | k(T) points | limit (hot face) | $/L (evidence) | source |
|---|---|---|---|---|---|
| Rock wool ProRox SL 960 | 100 | 50:0.039, 200:0.060, 300:0.081, 400:0.107, 500:0.140, 600:0.175, 660:0.200 | 650 C (C411 600, EN 660) | ~0.37-0.6 CONDITIONAL (Comfortboard 80 CAD snippet) | F01, F17 |
| Rock wool ProRox SL 920 | 40 | 38:0.039, 93:0.050, 150:0.061, 204:0.074, 260:0.089 (no data above) | 650 C | 0.17-0.20 snippet (Safe'n'Sound, same density class) | F03, F16 |
| Ceramic fibre blanket (Cerablanket) | 128 | 200:0.05, 400:0.08, 600:0.13, 800:0.19, 1000:0.27 | 1260 C class | 1.17 opened (Durablanket 1 in, Phase I) | A27 |
| Ceramic fibre blanket (Cerablanket) | 96 | 200:0.06, 400:0.09, 600:0.16, 800:0.25, 1000:0.36 | 1260 C class | not found | A27 |
| AES blanket Superwool Plus | 128 | 200:0.05, 400:0.08, 600:0.12, 800:0.18, 1000:0.25 | ~1200 C | not verified (607 HT 1 in 8 lb $16.49/sq ft snippet = ~$7/L) | A26 |
| Ceramic fibre board I-2300 | 272 | 260:0.069, 538:0.104, 816:0.148, 1093:0.219 | 1260 C | 28 opened (Kaowool board, Phase I) | A29 |
| Calcium silicate Thermo-1200 | <240 | 38:0.050, 93:0.056, 204:0.070, 316:0.085, 371:0.093 | 650 C | ~30 snippet | F07 |
| Calcium silicate Super Caltemp 1700 | 288 | 93:0.078, 204:0.088, 316:0.097, 427:0.105, 538:0.111 | 927 C | not found | F08 |
| Calcium silicate Promasil-1000 | 245 | 200:0.075, 400:0.105, 600:0.145, 800:0.175 | 1000 C | not found | A30 |
| Vermiculite board SF 400 | 400 | 200:0.14, 400:0.16, 600:0.18 | 1100 C | not found | A34 |
| Vermiculite loose | ~80-96 (?) | 25:0.064 (TVA, T unstated), 316:0.0865, 538:0.110 (snippet) | sinter 1150-1250 C | 0.35-0.60 opened | F10, F11 |
| Perlite loose | 128 | 93:0.053, 316:0.092, 538:0.156, 760:0.241, 816:0.264 | 1100 C claim | 0.19-0.41 opened | A36, F22 |
| Perlite loose | 46 | 93:0.071, 316:0.136, 538:0.229, 760:0.363, 816:0.412 | 1100 C claim | 0.19-0.41 | A36 |
| Perlite block Sproule WR-1200 | <240 | 38:0.063, 204:0.080, 371:0.100 | 650 C | not found | A35 |
| Diatomite powder | - | NO hot data found; diatomite brick Hipor 550: 200:0.14, 800:0.17 | brick 900 C | DE 1.51 $/kg (~0.3-0.5 $/L at 200-300 kg/m3, ASSUMED density) | A33 |
| K-23 IFB | 513 | 260:0.13, 540:0.17, 815:0.20, 1100:0.24 | 1260 C | 2.95 opened | A23 |
| K-26 IFB | 657 | 260:0.20, 540:0.23, 815:0.26, 1100:0.29 | 1430 C | 3.95 opened | A23 |
| Al-foil air gaps (model) | - | per gap k_air + 4 sigma T^3 s/(2/eps-1); 3.2 mm, eps 0.1: ~0.04 at 200 C, ~0.07 at 500 C | ~500 C assumed | ~0 | model, F20 |
| Microporous panel 1000R | 240 | 200:0.023, 400:0.026, 600:0.031, 800:0.039 | 1000 C | no US small-lot price | A06 |
| AAC hot, LECA, pumice, cenospheres, wood ash | - | not found | - | - | failed |

## New hypotheses (with numbers or bounds)
H-F1 (bound, model): For this 15 L chamber with a 2 in wall, no layer arrangement of hobby-retail materials with
published k(T) (fibre, rock wool, perlite, K-23, foil) reaches 1000 C on 1000 W; best is ~900-945 C. Reaching 1200 C on
1300 W needs an effective wall k about 0.45 x ceramic fibre 128 (k ~0.086 at 800 C mean). Only microporous-class
material (Phase I lead) does it in 2 in. Falsifier: measured steady power to hold 1000 C in the real kiln < 1000 W.
H-F2 (cost): Material cost of the whole wall is small ($5-40 for ~31 L) compared with a microporous core; the binding
constraint is k per inch at the hot side, not $/L. A cheap material is worth adopting only if k(800 C) < ~0.15
(beats fibre per inch at the inner layer) or if it replaces fibre in the 300-650 C band without exceeding +5 % loss.
H-F3 (grading): Replacing the outer inch of fibre with 128 kg/m3 perlite costs +6 % loss at 1000 C and saves ~$15;
with 100 kg/m3 rock wool +4 % (hot face 607 C; unsafe at 1200 C chamber). Grading is cheap but saves little money
because fibre is already cheap per litre ($1.17/L).
H-F4 (vermiculite): If loose vermiculite really is 0.11 at 538 C (F11 snippet), a 2 in vermiculite wall beats 2 in
ceramic-fibre blanket at 1000 C (1136 vs 1223 W) for ~$10. Expected uncertainty is large; needs measurement.
H-F5 (geometry): Beyond ~3 in, thickness buys little for this size (1004 -> 808 W from 3 to 6 in). A larger can is a
weak lever; a better inner inch is the strong lever.

## Contrary evidence / caveats
- Vendor mean-temperature k values for blankets are for new, unfired material; shot content and settling raise k.
- Loose fills settle and open gaps at the top of vertical walls; the model assumes full, uniform fill.
- The model omits lid seam and element-groove losses, which in small kilns are often a large share (no measured
  number found), so real Tmax will be LOWER than tabulated; the ranking should hold.
- The vermiculite advantage rests on one unopened snippet. Ehsani (F12) bonded vermiculite at 400-600 kg/m3 is
  0.11-0.18 at 650 C: no better than fibre.
- Rock wool "withstands 1093 C" (F18) is a fire claim. Industrial sheets limit it to 600-660 C.
- Validation against only one commercial kiln (rated power, not measured hold power).

## Ranked practical experiments
E1. Hold-power test of the actual kiln at 600/800/1000 C with a plug-in energy meter (steady state 1 h each), for
    2 in fibre vs 1 in fibre + 1 in vermiculite vs 1 in fibre + 1 in perlite. Converts the model to measured system
    data at ~$0 extra; also measures seam losses. (No wiring changes; use the kiln's own controller.)
E2. Measure loose vermiculite and perlite k at 300-800 C in a guarded hot-box made from the kiln itself: a 1 in fill
    annulus with two thermocouples, compared with a fibre reference of known k (A27). Resolves H-F4.
E3. Same rig for diatomite powder (food-grade, tapped density measured) and for perlite fines + 5-10 wt % black iron
    oxide or MnO2 (cheap absorbing opacifier, Phase II D) to test radiation suppression at 600-800 C.
E4. Foil stack (4-6 layers of crumpled household foil) in the 200-450 C zone: measure shell temperature change.
E5. Rock wool binder burn-out: heat a Comfortboard 80 offcut to 300 and 600 C, measure mass loss, shrinkage, stiffness.

## Failed searches (could not find / could not open)
- High-temperature k of loose vermiculite (only a snippet), diatomite powder (Sil-O-Cel/Celite), cenospheres, LECA,
  pumice, wood ash, AAC at 400-800 C: none found with numbers.
- Measured k(T) for crumpled aluminium foil ("Alfol") above room temperature.
- ASTM C516 vermiculite thermal-resistance table (only on a non-authorised host; not used).
- Lytherm/Fiberfrax 970 paper k(T): JBC host blocked by the network allowlist; Alkegen PDF returned HTML.
- US retail prices for Rockwool (Home Depot pages return 403 to WebFetch; snippet prices only), Superwool Plus 1 in
  blanket, calcium-silicate 927 C block, any microporous board (none found, as in Phase I).
- Measured hold power or heat loss of hobby flowerpot / trash-can kilns: none found.
- Aduda 1996 (loose particulate k to 900 K): paywalled, not opened.

Status: COMPLETE for this session (2026-12-08).

### Addendum: slow full-precision run (same model, finer bisection), loss at 816 C chamber and highest temperature
Agrees with the table above within ~1 %. Extra builds: 2 in Superwool Plus 128: 770 W at 816 C, highest temperature 928 C on 1000 W / 1052 C on 1300 W;
0.5 in CF + 1.5 in perlite 128: 924 W, 849 / 965 C (perlite hot face 618 C at 816 C);
1.5 in CF + 0.5 in rock wool 40 (k above 260 C extrapolated): 819 W, 898 / 1014 C (rock wool 307 C);
0.5 in CF + 1.5 in microporous: 312 W, above 1400 C on 1000 W (microporous hot face 757 C at 816 C).

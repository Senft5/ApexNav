# Lead formulations (Phase II)

**Status of every number here: model output. Nothing was made or measured in this project.** Conductivity (k) is at
an 816 °C mean temperature in air, in W/(m·K), written as central [optimistic - conservative]. The target is 0.08.
A lead "passes" only if its conservative value is under 0.08; a value at 0.08 within the model's own error (about
17 %) is called "at the target", not a pass. Cost is dry ingredients per litre of finished body at the mid price
[low - high]. Candidate ids refer to `results/iterations_table.csv`.

All opacifier results assume grains of 1-3 µm. Check this before buying or mixing (EXPERIMENTS.md, test 2).
All four leads are made cold. None needs firing, a binder, or calcium aluminate cement, and none needs to "set".

| | Lead | k at 816 °C | Against 0.08 | Cost $/L | Evidence |
|---|---|---|---|---|---|
| A | Loose diatomaceous earth + 30 % fine iron oxide | 0.094 [0.075-0.113] | misses | 0.59 [0.42-1.14] | plain DE is measured (0.137); the opacifier gain is modelled |
| B | Milled attapulgite + 30 % fine iron oxide, poured | 0.076 [0.059-0.091] | central passes, conservative misses | 1.03 [0.68-2.31] | no measured anchor |
| C | Attapulgite 55-60 / fumed silica 10 / opacifier 30-35, loose | 0.062-0.066 [0.045-0.083] | at the target | 0.99-1.23 [0.73-2.34] | no measured anchor |
| D | Fumed silica 20 / attapulgite 47 / iron oxide 30 / fibre 3, pressed | 0.049 [0.033-0.067] | passes, by one model-error | 2.92 [2.37-5.15] | same family as commercial microporous board |

With chromite flour in place of iron oxide the model gives the same conductivities for about half the cost
(A 0.092 at $0.39/L; B 0.075 at $0.54/L; D 0.046 at $2.46/L) **if** the chromite is 2 µm and **if** it forms no
chromate with the clay (EXPERIMENTS.md, test 4). Until both are checked, iron oxide is the default.

For comparison: loose perlite 0.16-0.26 at $0.19/L; ceramic-fibre blanket 0.21 at $0.93-1.17/L; Phase I's lead
0.052 [0.037-0.090] at $4.18/L; commercial microporous board about 0.03-0.04 by vendor data (its price was not
re-checked in Phase II).

---

## A. Opacified loose diatomaceous earth (cheapest fill with a measured anchor)
Candidates DE-007 (iron oxide), DE-005 (chromite), DE-002 (10 % chromite).

| Ingredient | Mass % | For 10 L of fill (2.0 kg) |
|---|---|---|
| Natural (uncalcined, "food grade") diatomaceous earth | 70 | 1.40 kg |
| Red iron oxide, 1-3 µm | 30 | 0.60 kg |

- Make: dry-tumble in a closed bucket for 10 minutes until the colour is even. Pour into the wall gap in layers and
  tap the shell. Expected fill density about 200 kg/m³.
- Model: 0.094 [0.075-0.113] at 816 °C; 0.068 at 400 °C; 0.081 at 600 °C. Conduction 0.074, radiation 0.020.
- Limits: natural DE is rated to about 871 °C in the precursor table (vendor class value); at an 816 °C hot face the
  margin is small. Do not use pool-filter DE: it is flux-calcined, up to 70 % cristobalite, and dearer (B23, B24).
- Unknowns: opacifier grain size; whether a dense pigment stays mixed in a light powder when vibrated; long-term
  conversion of DE toward cristobalite at the hot face.

## B. Milled attapulgite + opacifier (cheap clay fill, more refractory than DE)
Candidates CLAY-015 (iron oxide), CLAY-012 (chromite).

| Ingredient | Mass % | For 10 L of fill (4.8 kg) |
|---|---|---|
| Attapulgite (palygorskite) clay, milled to powder | 70 | 3.36 kg |
| Red iron oxide, 1-3 µm | 30 | 1.44 kg |

- Make: mill the dry clay to a fine powder (the granules sold as absorbent are hard, heat-treated agglomerates);
  dry-blend with the opacifier; pour and tap. Expected fill density about 480-500 kg/m³.
- Model: 0.076 [0.059-0.091]; nearly flat with temperature (0.064 at 400 °C). Conduction 0.066, radiation 0.010.
- Why it might work: attapulgite needles keep about 60 m²/g of external surface after 750 °C (A07, measured), which
  at this density implies pores of 0.2-0.3 µm, comparable with the 0.32 µm mean free path of air at 816 °C.
- Why it might not: there is no measured k for any attapulgite powder above 400 °C; milling may not reopen the
  needle texture; the powder is 2.5 times denser than DE, so it is not better than DE as a whole wall (below).
- Best use: as the 30-40 mm layer against the hot face, with lead A behind it.

## C. Loose attapulgite / fumed silica / opacifier (about $1 per litre)
Candidates CLAY-016 (chromite), CLAY-017 (iron oxide). The loose-fill idea came from the benchmark's closed-loop agent.

| Ingredient | Mass % | For 10 L of fill (2.7 kg) |
|---|---|---|
| Attapulgite clay, milled | 55 | 1.46 kg |
| Fumed silica (hydrophilic, about 200 m²/g) | 10 | 0.27 kg |
| Red iron oxide, 1-3 µm | 35 | 0.93 kg |

- Make: blend the fumed silica into the milled clay first (long tumble with a few hard balls, lid sealed), then add
  the opacifier; pour and tap gently. Expected fill density about 270-300 kg/m³.
- Model: 0.066 [0.051-0.083] (iron oxide), 0.062 [0.045-0.080] (chromite). Conduction 0.050.
- This is the least certain lead. It assumes the fumed silica ends up between the clay particles rather than as
  separate fluff, and that a loose fill of this kind does not settle or shrink hot. EXPERIMENTS.md tests 3 and 6.

## D. Pressed fumed-silica / attapulgite tile (strict-k lead)
Candidates FS-008 (iron oxide), FS-006 (chromite), FS-009 (zircon). Replaces Phase I's T1.

| Ingredient | Mass % | For one 300 × 300 × 25 mm tile (0.97 kg at 430 kg/m³) |
|---|---|---|
| Fumed silica (hydrophilic, about 200 m²/g) | 20 | 194 g |
| Attapulgite clay, milled | 47 | 455 g |
| Red iron oxide, 1-3 µm | 30 | 290 g |
| Chopped glass or ceramic fibre, 3-6 mm | 3 | 29 g |

- Make: open the fibre, dry-blend everything thoroughly, fill a rigid frame to about 2.5 times the final thickness and
  press slowly to the stop, letting air escape. No water, no binder, no firing. Wrap the tile in foil or glass cloth:
  binder-free pressed boards are weak.
- Model: 0.049 [0.033-0.067]; 0.041 at 400 °C. Conduction 0.035, radiation 0.013.
- Against Phase I's T1 (0.052 [0.037-0.090], $4.18/L): the same central value, a tighter conservative case and
  30 % cheaper. It has no silica fume (which carries a firing penalty above 650 °C) and no lime.
- Pressing force is not modelled. Commercial boards of this kind are pressed at around 1 MPa (ASSUMED class value).
- With a 10 µm opacifier the tile falls to 0.076 [0.058-0.099].

---

## As a whole wall (flat wall, 816 °C hot face, 25 °C room)
| Wall | Thickness for 600 W/m², conservative | Cost per m² | Flux in a 50 mm gap |
|---|---|---|---|
| Loose perlite (vendor table) | 188 mm | $36 | about 1980 W/m² |
| Lead A with 10 % opacifier (chromite price) | 109 mm | $34 | about 1070 W/m² |
| Lead A with 30 % opacifier (chromite price) | 102 mm | $40 | about 990 W/m² |
| 40 mm lead B + 60 mm lead A (10 % opacifier, chromite price) | 102 mm | $34 | — |
| 40 mm lead B + 60 mm lead A (30 % opacifier, chromite price) | 95 mm | $43 | — |
| Ceramic-fibre blanket | 138 mm | $162 | — |

At wall level the extra opacifier buys little (radiation matters only in the hottest third), and the clay layer buys
durability margin for the DE rather than flux. The practical message: **an opacified DE fill should roughly halve the
wall loss of a perlite fill of the same thickness, for about the same money per square metre of a properly sized
wall.** That statement rests on one measured curve (plain DE) and a modelled opacifier gain.

## Hazards
- Fine powders: wear a P100/FFP3 respirator when milling, blending and pouring; work outdoors or with extraction.
  Cat-litter clays contain 1-7 % quartz (B08). Fumed silica is amorphous but very dusty.
- Attapulgite is a fibrous clay. Check the supplier's safety data sheet for fibre length and handle it as a
  respirable fibre hazard when milling. (General knowledge; no source was retrieved in this project.)
- Natural DE: under 0.1 % crystalline silica as sold (B27); never use calcined or pool DE.
- Chromite: see EXPERIMENTS.md test 4. Never with lime, cement, sodium silicate or wood ash.
- Iron oxide dust near electric elements: keep powder fills behind a liner; do not let powder reach FeCrAl elements.

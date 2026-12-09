# Lead formulations (Phase II, after the independent audit)

**Status of every number here: model output unless marked measured. Nothing was made or measured in this project.**
Conductivity (k) is at an 816 °C mean temperature in air, in W/(m·K), written as central
[optimistic - conservative]. The target is 0.08. A lead "passes" only if its conservative value is under 0.08; a value
at 0.08 within the model's own error (about 17 %) is called "at the target", not a pass. Cost is dry ingredients per
litre of finished body at the mid price [low - high]. Candidate ids refer to `results/iterations_table.csv`.

The first draft of this file listed four leads built on milled attapulgite clay, chromite and red iron oxide pigment.
The independent audit showed all three premises were wrong (REPORT.md section 9a). Those leads are withdrawn and
listed at the end. What is left is plainer.

| | Lead | k at 816 °C | Against 0.08 | Cost $/L | Evidence |
|---|---|---|---|---|---|
| A | Plain loose natural diatomaceous earth | 0.137 measured; model 0.134 [0.107-0.161] | misses | 0.27 [0.22-0.40] | measured k(T) curve (NBS 1963, source A01) |
| B | Loose DE + 30 % zircon opacifier | 0.099 [0.079-0.119] | misses | 0.81 [0.64-1.12] | DE measured; the opacifier gain is modelled on assumed zircon optics |
| C | Fumed silica 20 / kaolin 47 / zircon opacifier 30 / fibre 3, pressed | 0.051 [0.035-0.078] | at the target | 3.53 [2.93-5.13] | same family as commercial microporous board; kaolin dilution untested |

All three are made cold. None needs firing, a binder or calcium aluminate cement, and none needs to "set".

For comparison: loose perlite 0.16-0.26 at $0.19/L; ceramic-fibre blanket 0.21 at $0.93-1.17/L; Phase I's lead T1
0.052 [0.037-0.102] at $4.18/L; a hobby copy of the commercial microporous recipe (fumed silica 60 / 5 µm SiC 37 /
fibre 3) 0.047 [0.033-0.094] at $5.5/L; commercial microporous board about 0.03-0.04 by vendor data (its price was
not re-checked in Phase II).

---

## A. Plain loose natural diatomaceous earth (best cheap wall; the one lead with a measurement behind it)
Candidate DE-001; walls SYS-017, SYS-018.

| Ingredient | Mass % | For 10 L of fill |
|---|---|---|
| Natural (uncalcined, "food grade" or "feed grade") diatomaceous earth | 100 | about 1.5 kg |

- Make: pour into the wall gap in layers and tap the shell. Fill density about 150 kg/m³.
- Measured elsewhere: 0.053 at 100 °C, 0.099 at 500 °C, 0.137 at 816 °C for a 150 kg/m³ natural DE in a radial-flow
  apparatus (A01). Model: 0.074 at 400 °C, 0.098 at 600 °C, 0.134 at 816 °C.
- As a wall (816 °C hot face, 25 °C room): 100 mm passes 610 W/m² [491-728]; 600 W/m² on the conservative case needs
  122 mm at $33/m². Loose perlite needs 188 mm at $36/m².
- Limits: rated to about 871 °C in the precursor table (vendor class value), so the margin at an 816 °C hot face is
  small and it is not a 1000 °C material. Do not use pool-filter DE: it is flux-calcined, up to 70 % cristobalite,
  and dearer (B23, B24).
- Unknowns: one measured source only; settling over repeated firings; slow conversion toward cristobalite at the hot
  face; the bag you buy may differ in density and purity from the measured sample.

## B. Loose DE + zircon opacifier (only where the gap is fixed and small)
Candidate DE-008; wall SYS-019.

| Ingredient | Mass % | For 10 L of fill (2.05 kg) |
|---|---|---|
| Natural diatomaceous earth | 70 | 1.44 kg |
| Zircon glaze opacifier (Zircopax class, about 1-2 µm) | 30 | 0.62 kg |

- Make: dry-tumble in a closed bucket for 10 minutes; pour in layers and tap. Fill density about 205 kg/m³.
- Model: 0.099 [0.079-0.119]; 0.069 at 400 °C, 0.083 at 600 °C. Conduction 0.076, radiation 0.023.
- As a wall: 100 mm passes 535 W/m² [431-639] at $81/m²; 600 W/m² (conservative) needs 107 mm at $87/m². Against
  plain DE that is 15 mm less wall for $54/m² more, so plain DE is better value wherever there is room.
- Why zircon: it is the one oxide opacifier sold by its particle size at pottery suppliers. Its optical constants
  are assumed here (no measured hot data were found). Silicon carbide grit (5 µm) is worse and dearer (0.107,
  $1.0/L). Pigment-grade red iron oxide (0.2 µm) gives 0.129, almost no gain.
- Unknowns: zircon optics; whether a dense opacifier stays mixed in a light powder under vibration.

## C. Pressed fumed-silica / kaolin / zircon tile (strict-k lead)
Candidates FS-010 (20 % fumed silica), FS-011 (30 %).

| Ingredient | Mass % | For one 300 × 300 × 25 mm tile (0.97 kg at 430 kg/m³) |
|---|---|---|
| Fumed silica (hydrophilic, about 200 m²/g) | 20 | 194 g |
| Kaolin (EPK or similar) | 47 | 455 g |
| Zircon glaze opacifier | 30 | 290 g |
| Chopped glass or ceramic fibre, 3-6 mm | 3 | 29 g |

- Make: open the fibre, dry-blend everything thoroughly, fill a rigid frame to about 2.5 times the final thickness
  and press slowly to the stop, letting air escape. No water, no binder, no firing. Wrap the tile in foil or glass
  cloth: binder-free pressed boards are weak.
- Model: 0.051 [0.035-0.078]; 0.040 at 400 °C. Conduction 0.034, radiation 0.017. With 30 % fumed silica and 37 %
  kaolin at 400 kg/m³: 0.046 [0.032-0.077] at $4.14/L.
- Against Phase I's T1 (0.052 [0.037-0.102], $4.18/L): the same central value, a tighter conservative case, 15 %
  cheaper, no silica fume (which gains 0.02-0.03 on first heating) and no lime. It is the same idea, not a new one.
- The conservative value is set by the opacifier, not the pores: going from 20 % to 30 % fumed silica moves it from
  0.078 to 0.077.
- Unknowns: whether fumed silica fills the spaces between kaolin plates when dry-blended (the mixing rule is checked
  only against silica-fume blends, error about 26 %); kaolin loses about 13 % of its mass as water at 500-600 °C on
  first heating, and the shrinkage that goes with it is not modelled; pressing force is not modelled.

---

## As a whole wall (flat wall, 816 °C hot face, 25 °C room)
| Wall | Thickness for 600 W/m², conservative | Cost per m² | Flux in a 50 mm gap, W/m² |
|---|---|---|---|
| Loose perlite (vendor table) | 188 mm | $36 | 1976 [1787-2163] |
| Lead A, plain DE | 122 mm | $33 | 1190 [961-1415] |
| Lead B, DE + 30 % zircon | 107 mm | $87 | 1043 [843-1240] |
| Ceramic-fibre blanket | 138 mm | $162 | — |

**A plain DE fill should cut the wall loss of a perlite fill of the same thickness by about 40 %.** That statement
rests on one measured curve for DE and a vendor table for perlite; the kiln hold-power comparison
(EXPERIMENTS.md, test 1) would confirm or refute it directly.

## Phase II-B candidates (conditional: unmeasured, not leads yet)

Aligned vermiculite sheet and fired ettringite or sulfoaluminate-cement needle bodies: see `PHASE_II_B.md` section 1
and `EXPERIMENTS.md` tests 7 and 8. They become leads only if those tests support them.

## Withdrawn after the audit
| Withdrawn lead | First-draft claim | Why it is withdrawn |
|---|---|---|
| Loose DE + 30 % red iron oxide | 0.094 at $0.59/L | pigment is 0.2 µm as sold: 0.129 [0.103-0.154] |
| Loose DE + 10-30 % chromite | 0.092-0.109 at $0.31-0.39/L | chromite is $9.5-28/kg at US retail with no stated size: $0.44-0.86/L if it were 2 µm; needs a chromium(VI) leach test |
| Milled attapulgite + 30 % opacifier | 0.075 at $0.54-1.03/L | attapulgite's surface area falls to 10 m²/g at 800 °C; excluded above 750 °C |
| Attapulgite / fumed silica / opacifier, loose | 0.062-0.066 at about $1/L | same; and chromite with a Ca/Mg-bearing clay is a chromate risk |
| Fumed silica / attapulgite / iron oxide tile | 0.049 at $2.9/L | same two reasons; 0.091 [0.073-0.111] with pigment-size iron oxide |

They remain in the ledger with their original forecasts, their re-evaluation under model 1.6 and a second
reflection recording why they failed.

## Hazards
- Fine powders: wear a P100/FFP3 respirator when blending and pouring; work outdoors or with extraction. Fumed
  silica is amorphous but very dusty. Kaolin carries some quartz.
- Natural DE: under 0.1 % crystalline silica as sold (B27); never use calcined or pool DE. DE held near its limit
  for long periods can form cristobalite; treat fill removed from a used kiln as a crystalline-silica dust hazard.
- Chromite: not recommended. Never with lime, cement, clay, sodium silicate or wood ash.
- Keep powder fills behind a liner; do not let powder reach electric elements.
- Nothing here certifies a kiln lining or a first firing.

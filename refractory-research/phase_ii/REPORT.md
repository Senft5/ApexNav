# Phase II report: autonomous search for a very cheap high-temperature superinsulation

Date: 2026-12-08. Governing protocol: `PHASE_II_AUTONOMOUS_DISCOVERY.md`. Phase I (top level of
`refractory-research/`) is unchanged and still reproduces.

Conventions. Thermal conductivity k is in W/(m·K) at an 816 °C mean temperature in air at 1 atm unless stated,
written as central [optimistic - conservative]. The target is 0.08. Costs are dry ingredients per litre of finished
body at mid price. **No measurement was made in this project.** Every k that is not attributed to a source is a model
result. "Conservative pass" means the conservative value is below 0.08.

## 1. Result in brief

1. **No material was found that is both very cheap and under 0.08 in air.** The $0.25/L stretch cost is met only by
   loose perlite (0.16-0.26 depending on the source). On the conservative case, values at 0.08 within rounding start
   at about $1/L (0.0798, a margin far smaller than the model's error), and a margin as large as the model's
   held-out error (0.067 or lower) starts at $2.5-2.9/L.
2. **A physical floor explains why.** In air at 1 atm, any body whose pores are wider than a few micrometres
   conducts at least as well as still air, 0.071 at 816 °C, before radiation and solid contact are added. Getting
   under 0.08 needs pores well under a micrometre, or a different gas, or a vacuum. This is a bound, not a model.
3. **The cheapest worthwhile improvement is opacified natural diatomaceous earth**: 0.092-0.094 [0.074-0.113] at
   $0.39-0.59/L, against 0.137 measured for plain DE (NBS 1963) and 0.16-0.26 for perlite. As a wall it needs about
   105 mm where perlite needs about 190 mm, for the same money.
4. **A new cheap direction, unmeasured: milled attapulgite clay with 30 % fine opacifier**, 0.075 [0.058-0.091] at
   $0.54-1.03/L. With 10 % fumed silica blended in, 0.062-0.066 [0.045-0.083] at about $1.0-1.2/L. With 20 % fumed
   silica, pressed, 0.049 [0.033-0.067] at $2.9/L, which replaces Phase I's lead (0.052 [0.037-0.090] at $4.18/L).
5. **All of these depend on an opacifier of 1-3 µm.** With a 10 µm flour used as bought, the clay fill becomes 0.096
   and the pressed tile 0.076. This was found late, by checking a result that came out better than forecast.
6. **The discovery engine was built, used for all 68 candidates, and compared with other search policies.** It
   corrected the evaluator four times and the investigator once. Section 6.
7. **Stopping point.** Further progress needs a measurement. The decisive one is nearly free: the power the kiln
   needs to hold temperature with each fill (EXPERIMENTS.md, test 1).

## 2. What changed from Phase I

Phase I concluded that loose perlite was the cheap answer and that a fumed-silica/silica-fume tile (T1) was the
strict-k lead. Phase II re-examined both (branches H and E, `research/notes/`):

- Phase I mis-read US 4,574,012: the conductivities it quoted were the unopacified comparison bodies. The opacified
  ones are 0.163-0.204 at 850 °C. Calcium silicate is not a route to 0.08.
- Phase I mis-attributed a ×1.23 "fume correction". Re-reading US 6,921,506: 30 minutes at 700 °C raises all-fume
  discs by 0.020-0.031. Phase II applies that as a penalty to silica-fume bodies above 650 °C.
- Phase I's opacifier efficiency band (0.5-1.0) was too narrow; one of its own sources fits 0.25-0.33. Phase II uses
  0.4-1.0. T1's honest interval widened to 0.037-0.090.
- Phase I's sintering extrapolation and binder-neck penalty were upper bounds (branch C: stiffness-based solid term
  0.005-0.011; phosphate binder +0.004; alkali silicate +0.025 to +0.043, measured by Jo 2016).

## 3. Evidence gathered

Nine parallel literature branches (A-H and L) produced 180 source records and 495 extracted data rows
(`data/sources.csv`, `data/measured_properties.csv`; each row is labelled measured, vendor, patent, derived, model or
snippet). 108 sources were opened in full; 51 were seen only as search snippets and are marked so. Facts that shaped
the search:

| Finding | Source | Consequence |
|---|---|---|
| Loose natural DE, 150 kg/m³: 0.137 at 816 °C (radial-flow apparatus) | A01, measured | The one measured anchor for a cheap powder at temperature |
| Palygorskite (attapulgite) keeps 61 m²/g after 4 h at 750 °C | A07, measured | Basis of the clay lineage |
| Perlite + 40 % SiC: 0.087 at 400 °C measured; 0.117 at 816 °C and 0.045 at 10 hPa by a validated model | G03 | Opacifier optimum can be high; vacuum works |
| No primary measurement below 0.10 at 800 °C in air outside fumed silica and aerogel | G, search result | The target has no cheap precedent |
| Dissolved iron in glass or slag is 100-1000 times too weak to opacify | D04, D05 | Slag and coal-ash routes closed |
| C-S-H and tobermorite shrink more than 11 % between 715 and 815 °C | E05, measured | Lime-silica bodies confined to the cool zone |
| No cheap 2-inch wall reaches 1000 °C on 1 kW; rock wool is cool-side only | F | Whole-wall thinking matters more than one number |
| Chromite flour is sold from 200 to 2500 mesh; no optical constants found | D21 (snippet), D notes | Chromite results rest on a proxy and on milling |

## 4. Models and validation

`models/material.py` computes k(T) = solid/contact conduction + coupled gas-solid conduction + radiation for a body
described only by its ingredients, bulk density and bond state. The pore structure is derived, not asserted: grains,
fines (which count only where they reach 0.8 × their own loose density), leftover grain-scale voids, and, for fine
powders near loose density, up to 40 vol% inter-agglomerate voids. Gas conduction uses the Knudsen form with the
derived pore size; gas-solid coupling uses the Zehner-Bauer-Schlünder model floored by the Hashin-Shtrikman bound;
radiation uses a Rosseland mean from Mie spectra, blended toward void-to-void exchange when grains are opaque. Three
scenarios (optimistic, central, conservative) vary opacifier efficiency (1.0 / 0.75 / 0.4), pore size (×0.7 / 1 /
1.6), bond state and agglomerate behaviour; the range is widened to at least ±20 % for model form.

Validation against 79 literature and vendor points in eight groups (`results/validation_by_family.csv`):

| Family | Role | n | Mean abs. error | Bias |
|---|---|---|---|---|
| Fumed-silica boards | calibration / test | 4 / 11 | 17.5 % / 15.6 % | +17.5 % / +2.1 % |
| Fumed-silica granulate, loose | test | 4 | 14.1 % | +14.1 % |
| Dry soils at room temperature (Johansen) | test | 2 | 7.5 % | +7.5 % |
| Silica-fume/fumed blends | test | 3 | 25.6 % | +13.0 % |
| Diatomite | calibration / test | 4 / 7 | 7.8 % / 6.2 % | -7.8 % / +4.8 % |
| Expanded perlite | calibration / test | 4 / 12 | 16.5 % / 23.2 % | -16.5 % / -21.9 % |
| Refractory fibre | calibration / test | 5 / 8 | 8.5 % / 3.3 % | +8.5 % / -1.9 % |
| Calcium silicate | calibration / test | 4 / 11 | 27.9 % / 21.9 % | -27.9 % / -21.9 % |

Held-out points at or above 600 °C: n = 24, mean absolute error 16.8 %, bias -5.9 %.

What this does and does not support:
- The model is not used to rank calcium silicate (under-predicted) or coarse perlite (under-predicted by 27-50 %
  against a vendor chart); those are taken from vendor tables.
- **The attapulgite family has no high-temperature measurement at all.** Its only check is a room-temperature soil
  correlation. Every clay result is a prediction outside the validated set and is flagged as such by the engine.
- Chromite optics use magnetite's optical constants as a proxy; zircon's are assumed; hematite is treated as
  non-absorbing below 8 µm (conservative).
- Prices marked ASSUMED in `data/costs.csv` (chromite flour at US retail, gel-grade attapulgite) carry leads C4/C5.

## 5. What was investigated

Sixty-eight candidates in ten lineages (`results/iterations_table.csv`). Central values with ranges:

| Lineage | Best or representative candidates | k at 816 °C | $/L | Verdict |
|---|---|---|---|---|
| References | loose perlite; fibre blanket; Phase I T1 | 0.157 (model; vendor chart 0.264); 0.209; 0.052 [0.037-0.090] | 0.19; 0.93; 4.18 | baselines |
| Diatomite (7) | loose DE; +10 % / +30 % / +40 % chromite; +30 % iron oxide | 0.134; 0.109 / 0.092 / 0.089; 0.094 | 0.27; 0.31 / 0.39 / 0.45; 0.59 | best cheap fill with a measured anchor |
| Clay (17) | kaolin; bentonite; attapulgite +10 % / +30 % opacifier; +8-15 % fumed silica; loose 60/10/30 | 0.091; 0.093; 0.084 / 0.075; 0.059-0.068; 0.062 | 1.19; 0.59; 0.37 / 0.54; 1.1-1.7; 0.99 | new cheap direction, unmeasured |
| Fumed silica + clay (9) | 20-35 % fumed silica, 12 % opacifier; 20 % with 30 % opacifier | 0.056-0.060 [.. 0.079-0.081]; 0.046-0.053 [.. 0.066-0.073] | 2.2-3.6; 2.5-3.3 | strict-k lead |
| Radiation / grades (10) | fine perlite ± opacifier; vermiculite; opacifier size 0.3-10 µm | 0.119-0.151; 0.144 (inconclusive); see section 1 item 5 | 0.27-0.46 | perlite floors near 0.12; size decides |
| C-S-H (1) | non-autoclaved floc + 30 % hematite | 0.081, **vetoed** (shrinkage; 700 °C limit) | 0.44 | cool zone only |
| Oxide pseudomorph (1) | MgO from light magnesium carbonate | 0.116 | 1.53 | closed |
| Laminate (1) | mica/vermiculite-paper stack | **not evaluable**; bound 0.071 | — | experiment only |
| Non-air (3) | argon in clay body; 10 hPa in perlite or DE | 0.060 [0.046-0.077]; 0.047-0.048 | 0.37; 0.31-0.45 | works in the model; needs a hermetic hot jacket |
| Whole walls (16) | section 7 | | | |

Cheapest acceptable in-air material under each conductivity ceiling (`results/threshold_table.csv`):

| Ceiling | On the conservative value | $/L | On the central value | $/L |
|---|---|---|---|---|
| 0.05 | none | — | fumed silica 20 / attapulgite 47 / chromite 30 / fibre 3 | 2.46 |
| 0.08 | attapulgite 60 / fumed silica 10 / chromite 30, loose (0.0798: at the target, not a pass with margin) | 0.99 | attapulgite + 30 % chromite, loose | 0.54 |
| 0.10 | attapulgite + 30 % chromite, loose | 0.54 | attapulgite 90 / chromite 10 | 0.37 |
| 0.12 | attapulgite 90 / chromite 10 | 0.37 | DE + 10 % chromite | 0.31 |
| 0.15 | DE + 10 % chromite | 0.31 | loose vermiculite (inconclusive) | 0.27 |
| 0.20 | loose perlite | 0.19 | loose perlite | 0.19 |

Every chromite entry assumes 2 µm chromite and an unpriced US retail source; the iron-oxide equivalents cost roughly
twice as much per litre (LEAD_FORMULATIONS.md). No band at or below $0.25/L contains anything better than perlite.

## 6. The discovery engine, and what using it showed

`discovery/` holds an append-only, hash-chained ledger of candidates, proposals, evaluations, reflections and lessons,
with a command-line engine that enforces the order (a quantitative forecast is stored before any evaluation and is
never rewritten), the constraints, a four-step fidelity ladder, explicit `not_evaluable` results, versioned
re-evaluation when the evaluator changes, separate Pareto frontiers, and crash-safe resume and deterministic replay
(`discovery/README.md`, 15 tests).

Use, in numbers: 68 iterations; 67 numeric forecasts; outcomes 50 confirmed, 9 partly, 7 refuted, 1 inconclusive,
1 not evaluable; 4 candidates vetoed; 48 lessons, 5 of them superseded later. Median forecast error against the
evaluator 4 %, largest 42 %. **That accuracy is not evidence about nature**: the investigator wrote the evaluator and
learned its behaviour. It shows the loop was run honestly (forecasts were fixed first), nothing more.

What the loop did that a plain calculation would not have:

- **It caught the evaluator being wrong, four times.** (1) A few percent of fine powder was "subdividing" every pore
  of a coarse fill. (2) A bentonite compact beat its forecast by 20 %; the reflection rule "when the surrogate beats
  the forecast, check the surrogate" (lesson L021) led to an independent check against a soil correlation and to the
  agglomerate-void correction. (3) That correction then failed a new validation case by +360 % and was reworked.
  (4) The benchmark's numerical optimisers found a recipe scoring below the still-air bound. Each fix raised the
  model version and re-evaluated every candidate; the old evaluations remain in the ledger (DECISIONS.md P2-D5).
- **Traced lessons that changed later proposals.** L003 (the DE result splits into gas and radiation) → DE + opacifier
  (IT0010). L007 (C-S-H excluded above 700 °C) and L035 (a better insulator behind raises the interface temperature) →
  the resized cool-zone wall (IT0043, whose stored hypothesis starts from L035). L017 (chromite only in lime-free bodies) → FS-004. L019 (agglomerate voids need
  2× compaction) → gel-grade clay (IT0028). L042 (2 µm chromite is an assumption) → the size-sensitivity series
  IT0059-IT0064, which is the most practically important result of the project.
- **Failures and non-results are on the record.** The C-S-H body was thermally good and vetoed. A cheaper T1 with
  chromite and lime was vetoed for chromate risk. The laminate returned `not_evaluable` with only a bound. Vermiculite
  is recorded as inconclusive because two model versions disagreed by a factor of two and the only data were an
  unverified snippet. Four whole-wall ideas (stone-wool backing, foil stack, thin premium tile, C-S-H cool layer as
  first sized) were refuted or broke a temperature limit.
- **It caught the investigator being wrong.** Lesson L012, recorded early in dense clay compacts, said the opacifier
  optimum was 10-15 %. It was applied to every later lineage without a test. Random search and a no-feedback LLM,
  neither of which carried that lesson, both went to 30 % and scored better. The lesson was superseded (L038, L039),
  the fumed-silica lead was redone at 30 % (0.059 → 0.046-0.049), and the process lesson was recorded (L040).

### Search-policy comparison
One fixed task (cheap dry body from 11 precursors; score = conservative k, counted only at ≤ $1/L, no veto, in
domain), 24 evaluations per run (`results/benchmark_summary.csv`; design and limits in DECISIONS.md P2-D8):

| Policy | Runs | Median best | Range of best | Median best after 8 evaluations |
|---|---|---|---|---|
| Random | 20 | 0.122 | 0.088-0.166 | 0.140 |
| Differential evolution | 20 | 0.116 | 0.099-0.300 | 0.141 |
| Gaussian-process optimiser | 20 | 0.117 | 0.092-0.159 | 0.141 |
| LLM without feedback | 2 | 0.086 | 0.084-0.089 | 0.097 |
| LLM, closed loop with lessons | 2 | 0.076 | 0.076-0.076 | 0.090 |

The LLM policies were clearly better within 24 evaluations, and feedback added about 0.01. The comparison is small
(two runs per LLM arm, one task), favours the LLM arms (they were told the evaluator's public rules), and isolates
context but not prior knowledge (same base model as the investigator). The closed-loop agents also learned the
scoring rule itself (one fitted "conservative ≈ 1.13 × conduction + 1.95 × radiation"), which is surrogate
exploitation of a mild kind. A surrogate optimum is a hypothesis.

## 7. Whole walls

Flat wall, hot face 816 °C, room 25 °C, three scenarios (`models/system.py`, using Phase I's wall solver):

| Wall (hot to cold) | Flux as drawn, W/m² | Thickness for 600 W/m², conservative | $/m² |
|---|---|---|---|
| Loose perlite 171 mm (vendor table) | 601 [542-660] | 188 mm | 36 |
| Ceramic-fibre blanket 124 mm | 607 [548-666] | 138 mm | 162 |
| DE + 10 % chromite, 100 mm | 548 [441-654] | 109 mm | 34 |
| DE + 30 % chromite, 100 mm | 510 [411-609] | 102 mm | 40 |
| Attapulgite/chromite, 80 mm | 625 [487-756] | 102 mm | 38 |
| 40 mm attapulgite/chromite + 60 mm opacified DE | 505 [398-611] | 102 mm | 34 |
| same, both with 30 % chromite | 480 [380-573] | 95 mm | 43 |
| 55 mm attapulgite/chromite + 45 mm C-S-H floc | 441 [344-536] | 89 mm | 36 |
| 20 mm fumed-silica tile + 60 mm opacified DE | 569 [433-710] | 95 mm | 74 |

- Opacified DE needs a little over half the thickness of perlite for the same cost per square metre.
- The clay layer does not lower flux much; it takes the DE out of the hottest 260 °C.
- Extra opacifier is worth little at wall level: radiation matters only in the hottest third.
- A thin premium tile is poor value unless thickness is the binding constraint.
- The C-S-H cool layer is the best flux in the model but rests on an unmeasured conductivity for a material that has
  to be synthesised; it is an experiment, not a recommendation.

For the kiln discussed earlier (about 50 mm between a clay pot and a steel can, hot face near 800 °C): the wall flux
is about 1980 W/m² [1790-2160] with loose perlite and about 990-1070 [800-1270] with opacified DE. Wall area and lid
and floor losses were not re-derived here; the ratio is the useful number.

## 8. Other gases and vacuum

Argon in the pores lowers a clay or DE body by 0.02-0.025 (0.084 → 0.060 [0.046-0.077]); 10 hPa makes any opacified
cheap powder about 0.047. These are the only routes found that put a $0.4/L powder under 0.08 on the conservative
case. Both need a gas-tight jacket that is hot on one side; a continuous argon purge costs more than the heat it
saves. They are engineering projects with pressure and seal hazards, kept in a separate category and not recommended
for home construction.

## 9. Independent audit

See `INDEPENDENT_AUDIT.md` and the response in section 9a below.

## 10. What is and is not established

Established by measurement elsewhere or by bound:
- The still-air floor; plain loose DE at 0.137; perlite, fibre and calcium-silicate values; what heat treatment and
  binders do to fumed-silica bodies.

Predicted here, with a validated model family behind it:
- Opacified loose DE near 0.09-0.11 (diatomite family error about 7 %; the opacifier part is the uncertain part).
- The pressed fumed-silica/attapulgite tile near 0.05 (fumed-silica family error about 16 %; the clay dilution is the
  uncertain part).

Predicted here with no measured anchor:
- Everything in the attapulgite lineage, the loose fumed-silica/clay blend, the C-S-H cool layer, all chromite optics.

Not claimed: that any of these has been made; that any is safe in a particular kiln; that any is new in the patent
sense; that 0.08 has been achieved in air at low cost. It has not.

## 11. Limits met

- No experiment, purchase or supplier contact was possible or permitted.
- Several retail sites blocked automated access; their prices are search-snippet values and are marked conditional.
- A usage limit on the session's default model stopped the first set of research agents; later agents ran on other
  models. This affected time, not content.
- The stopping rule is met in the sense the protocol defines: several distinct architectures were investigated, the
  leads were put through independent scrutiny, and the next step needs a measurement that is not available here.

## 12. Reproduce

From `refractory-research/`:
```
python3 -m pytest phase_ii/tests -q                 # 15 tests
python3 -m phase_ii.models.validate                 # validation table
python3 -m phase_ii.discovery.engine resume         # integrity and next action
python3 -m phase_ii.discovery.engine replay         # recompute all 68 evaluations (about 2 min)
python3 -m phase_ii.discovery.engine benchmark      # numerical arms re-run; LLM arms re-scored from their ledgers
python3 -m phase_ii.tools.export_results            # rebuild the tables in data/ and results/
```

# Phase II report: autonomous search for a very cheap high-temperature superinsulation

Date: 2026-12-08. Governing protocol: `PHASE_II_AUTONOMOUS_DISCOVERY.md`. Phase I (top level of
`refractory-research/`) is unchanged and still reproduces.

Conventions. Thermal conductivity k is in W/(m·K) at an 816 °C mean temperature in air at 1 atm unless stated,
written as central [optimistic - conservative]. The target is 0.08. Costs are dry ingredients per litre of finished
body at mid price. **No measurement was made in this project.** Every k that is not attributed to a source is a model
result. "Conservative pass" means the conservative value is below 0.08.

This report was revised after an independent audit (`INDEPENDENT_AUDIT.md`). The audit overturned the cheap leads of
the first draft; section 9a gives the response to each finding, and the numbers below are the post-audit ones
(evaluator `p2-model-1.6`).

> **Phase II-B (2026-12-09).** The owner reopened the search after this report. New architecture models, 39 further
> iterations and the kiln as a cylinder are recorded in `PHASE_II_B.md`; this report is kept as the Phase II record.
> Its statement that laminates, foams and cylinders were not modelled (sections 7 and 11) no longer holds.

## 1. Result in brief

1. **No material was found that is both very cheap and under 0.08 in air, and no new cheap superinsulation was
   found.** The $0.25/L stretch cost is met only by loose perlite (0.16-0.26 depending on the source). The cheapest
   body whose conservative value reaches 0.08 costs $3.5/L (0.078: at the target within the model's error, not a pass
   with margin). Nothing has a conservative value a full model error below 0.08 at any price examined.
2. **A physical floor explains why.** In air at 1 atm, a body whose pores are wider than about 30 µm conducts at
   least as well as still air, 0.071 at 816 °C, before radiation and solid contact are added. Narrower pores help
   only gradually: confined air is still 0.054 at 3 µm and 0.034 at 1 µm. Getting under 0.08 with radiation and
   solid conduction included needs pores well under a micrometre, or a different gas, or a vacuum.
3. **The cheapest worthwhile improvement on perlite is plain natural diatomaceous earth (DE)**, with no opacifier:
   0.137 measured at 816 °C (NBS 1963), $0.27/L. As a wall it needs about 122 mm where perlite needs about 188 mm,
   for slightly less money per square metre.
4. **Opacifying DE works in the model but not at a hobby price.** The one opacifier sold by particle size, zircon
   glaze opacifier, gives 0.099 [0.079-0.119] at $0.81/L. At wall level that saves 15 mm for $54/m² more.
5. **The strict-k lead is still a fumed-silica tile at $3.5-4/L**: fumed silica 20 / kaolin 47 / zircon 30 /
   fibre 3, 0.051 [0.035-0.078]. It is Phase I's lead with kaolin in place of silica fume, 15 % cheaper.
6. **The first draft's cheap leads were wrong.** Milled attapulgite clay loses its fine pores between 700 and
   800 °C; chromite is not cheap at retail; pigment iron oxide is too fine to opacify. An independent reviewer found
   all three; the discovery engine did not.
7. **The discovery engine was built, used for all 77 candidates, and compared with other search policies.**
   Section 6.
8. **Stopping point.** Further progress needs a measurement. The decisive one is nearly free: the power the kiln
   needs to hold temperature with perlite and then with DE (EXPERIMENTS.md, test 1).

## 2. What changed from Phase I

Phase I concluded that loose perlite was the cheap answer and that a fumed-silica/silica-fume tile (T1) was the
strict-k lead. Phase II re-examined both (branches H and E, `research/notes/`):

- Phase I mis-read US 4,574,012: the conductivities it quoted were the unopacified comparison bodies. The opacified
  ones are 0.163-0.204 at 850 °C. Calcium silicate is not a route to 0.08.
- Phase I mis-attributed a ×1.23 "fume correction". Re-reading US 6,921,506: 30 minutes at 700 °C raises all-fume
  discs by 0.020-0.031. Phase II applies that as a penalty to silica-fume bodies above 650 °C.
- Phase I's opacifier efficiency band (0.5-1.0) was too narrow; one of its own sources fits 0.25-0.33. Phase II
  first used 0.4-1.0 and, after the audit, 0.25-1.0. T1's honest interval is 0.037-0.102.
- Phase I's sintering extrapolation and binder-neck penalty were upper bounds (branch C: stiffness-based solid term
  0.005-0.011; phosphate binder +0.004; alkali silicate +0.025 to +0.043, measured by Jo 2016).
- Phase I's cheap answer changes: plain DE beats perlite as a wall fill on a measured curve.

## 3. Evidence gathered

Nine parallel literature branches (A-H and L) and the audit produced 187 source records and 495 extracted data rows
(`data/sources.csv`, `data/measured_properties.csv`; each row is labelled measured, vendor, patent, derived, model or
snippet). 108 sources were opened in full; the rest were seen as search snippets or abstracts and are marked so.
Facts that shaped the search:

| Finding | Source | Consequence |
|---|---|---|
| Loose natural DE, 150 kg/m³: 0.137 at 816 °C (radial-flow apparatus) | A01, measured | The one measured anchor for a cheap powder at temperature |
| Palygorskite (attapulgite): 77 m²/g after 500 °C, 10 m²/g after 800 °C | P2-02, measured (found by the audit) | Closes the clay lineage above 750 °C. The first draft relied on 61 m²/g after 750 °C (A07) and extrapolated |
| US pottery "iron chromate" (chromite): $9.5-28/kg, no particle size stated | P2-03, P2-04 (found by the audit) | Chromite is not a cheap opacifier |
| Red iron oxide pigment: predominant particle size 0.17 µm | P2-05 (found by the audit) | Too fine to scatter 2-5 µm radiation |
| Cr(III) with CaO forms leachable chromate between 500 and 900 °C | P2-06, abstract | Chromite vetoed with lime-, alkali- or Ca/Mg-bearing partners |
| Perlite + 40 % SiC: 0.087 at 400 °C measured; 0.117 at 816 °C and 0.045 at 10 hPa by a validated model | G03 | Opacifier optimum can be high; vacuum works |
| No primary measurement below 0.10 at 800 °C in air outside fumed silica and aerogel | G, search result | The target has no cheap precedent |
| Dissolved iron in glass or slag is 100-1000 times too weak to opacify | D04, D05 | Slag and coal-ash routes closed |
| C-S-H and tobermorite shrink more than 11 % between 715 and 815 °C | E05, measured | Lime-silica bodies confined to the cool zone |
| No cheap 2-inch wall reaches 1000 °C on 1 kW; rock wool is cool-side only | F | Whole-wall thinking matters more than one number |

## 4. Models and validation

`models/material.py` computes k(T) = solid/contact conduction + coupled gas-solid conduction + radiation for a body
described only by its ingredients, bulk density and bond state. The pore structure is derived, not asserted: grains,
fines (which count only where they reach 0.8 × their own loose density), leftover grain-scale voids, and, for fine
powders near loose density, up to 40 vol% inter-agglomerate voids. Gas conduction uses the Knudsen form with the
derived pore size; gas-solid coupling uses the Zehner-Bauer-Schlünder model floored by the Hashin-Shtrikman bound;
radiation uses a Rosseland mean from Mie spectra, blended toward void-to-void exchange when grains are opaque. Three
scenarios (optimistic, central, conservative) vary opacifier efficiency (1.0 / 0.75 / 0.25), pore size (×0.7 / 1 /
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

What this does and does not support (audit finding F5 is accepted in full):
- Eight of the 24 hot held-out points fall outside ±20 %, and seven of those eight are under-predictions. Two of
  the 24 are model values from a thesis, not measurements. The headline 16.8 % is an average, not a bound.
- Calcium silicate is under-predicted by 13-33 % and coarse perlite by 27-50 % against a vendor chart. The model is
  not used to rank either; they are taken from vendor tables.
- **The validation set contains none of the lead compositions.** It has no clay-diluted fumed silica, no
  zircon-opacified powder and no opacified diatomite. Lead C is checked only by its nearest families (fumed-silica
  boards, fume blends); the opacifier gain in lead B is not checked at all.
- Zircon's optical constants are assumed; chromite uses magnetite's as a proxy; hematite is treated as
  non-absorbing below 8 µm. The Mie calculation itself was reproduced independently by the auditor.
- Unopacified loose fumed silica is predicted with an implausibly high radiation term (audit F11); no lead depends
  on it.

## 5. What was investigated

Seventy-seven candidates in ten lineages (`results/iterations_table.csv`). Central values with ranges:

| Lineage | Best or representative candidates | k at 816 °C | $/L | Verdict after the audit |
|---|---|---|---|---|
| References | loose perlite; fibre blanket; Phase I T1; hobby copy of the commercial microporous recipe | 0.157 (model; vendor chart 0.264); 0.209; 0.052 [0.037-0.102]; 0.047 [0.033-0.094] | 0.19; 0.93; 4.18; 5.54 | baselines |
| Diatomite (10) | plain DE; +30 % zircon; +30 % SiC; +30 % pigment iron oxide; +10 % / +30 % chromite | 0.134 (0.137 measured); 0.099; 0.107; 0.129; 0.109 / 0.092 | 0.27; 0.81; 1.01; 0.59; 0.44 / 0.86 | plain DE is the cheap answer; opacifier costs more than it saves |
| Clay (17) | kaolin + pigment iron oxide; attapulgite with opacifier and fumed silica | 0.116; all attapulgite bodies **vetoed** above 750 °C | 1.19 | lineage closed at 816 °C |
| Fumed silica (12) | 20-30 % fumed silica / kaolin / zircon / fibre, pressed; attapulgite-extended versions | 0.046-0.051 [.. 0.077-0.078]; **vetoed** | 3.5-4.1 | strict-k lead, at Phase I's price |
| Radiation / grades (10) | fine perlite ± opacifier; vermiculite; opacifier size 0.3-10 µm | 0.119-0.151; 0.144 (inconclusive); size decides | 0.27-0.90 | perlite floors near 0.12 |
| C-S-H (1) | non-autoclaved floc + 30 % hematite | **vetoed** (shrinkage; 700 °C limit) | 0.44 | cool zone only |
| Oxide pseudomorph (1) | MgO from light magnesium carbonate | 0.299 | 1.53 | closed |
| Laminate (1) | mica/vermiculite-paper stack | **not evaluable**; bound 0.071 | — | experiment only |
| Non-air (3) | 10 hPa in opacified perlite or DE; argon in a clay body | 0.047-0.048 [0.038-0.062]; vetoed (attapulgite) | 0.44-0.90 | vacuum works in the model; needs a hermetic hot jacket |
| Whole walls (19) | section 7 | | | |

Forty-three of the 77 candidates now carry a veto, almost all because they contain attapulgite at 816 °C. They stay
in the ledger with their original forecasts and evaluations.

Cheapest acceptable in-air material under each conductivity ceiling (`results/threshold_table.csv`):

| Ceiling | On the conservative value | $/L | On the central value | $/L |
|---|---|---|---|---|
| 0.05 | none | — | fumed silica 30 / kaolin 37 / zircon 30 / fibre 3 | 4.14 |
| 0.08 | fumed silica 20 / kaolin 47 / zircon 30 / fibre 3 (0.078: at the target, not a pass with margin) | 3.53 | same | 3.53 |
| 0.10 | same | 3.53 | DE + 30 % zircon | 0.81 |
| 0.12 | DE + 30 % zircon | 0.81 | DE + 10 % chromite (unsized; needs a chromium(VI) test) | 0.44 |
| 0.15 | DE + 10 % chromite (same caveat) | 0.44 | loose vermiculite (inconclusive) | 0.27 |
| 0.20 | loose perlite | 0.19 | loose perlite | 0.19 |

Plain DE (0.134 central, 0.161 conservative, $0.27/L) sits just above the 0.15 conservative ceiling and is the
practical choice in that band. No band at or below $0.25/L contains anything better than perlite.

## 6. The discovery engine, and what using it showed

`discovery/` holds an append-only, hash-chained ledger of candidates, proposals, evaluations, reflections and lessons,
with a command-line engine that enforces the order (a quantitative forecast is stored before any evaluation and is
never rewritten), the constraints, a four-step fidelity ladder, explicit `not_evaluable` results, versioned
re-evaluation when the evaluator changes, separate Pareto frontiers, and crash-safe resume and deterministic replay
(`discovery/README.md`, 16 tests).

Use, in numbers: 77 iterations; 76 numeric forecasts; latest outcomes 47 confirmed, 12 partly, 16 refuted,
1 inconclusive, 1 not evaluable; 60 lessons, 17 of them superseded. Median forecast error was 4 % against the
evaluator each forecast was made for, and is 6 % against the current one. **That accuracy is not evidence about
nature**: the investigator wrote the evaluator and learned its behaviour. It shows the loop was run honestly
(forecasts were fixed first), nothing more.

What the loop did that a plain calculation would not have:

- **It caught the evaluator being wrong, four times.** (1) A few percent of fine powder was "subdividing" every pore
  of a coarse fill. (2) A bentonite compact beat its forecast by 20 %; the reflection rule "when the surrogate beats
  the forecast, check the surrogate" (lesson L021) led to an independent check against a soil correlation and to the
  agglomerate-void correction. (3) That correction then failed a new validation case by +360 % and was reworked.
  (4) The benchmark's numerical optimisers found a recipe scoring below the still-air bound. Each fix raised the
  model version and re-evaluated every candidate; the old evaluations remain in the ledger (DECISIONS.md P2-D5).
- **Traced lessons that changed later proposals.** L003 (the DE result splits into gas and radiation) → DE + opacifier
  (IT0010). L007 (C-S-H excluded above 700 °C) and L035 (a better insulator behind raises the interface temperature)
  → the resized cool-zone wall (IT0043). L042 (2 µm chromite is an assumption) → the size-sensitivity series
  IT0059-IT0064.
- **Failures and non-results are on the record.** A C-S-H body vetoed for shrinkage; a laminate returned as
  `not_evaluable` with only a bound; vermiculite inconclusive because two model versions disagreed by a factor of two;
  four whole-wall ideas refuted or over a temperature limit; and, after the audit, 39 candidates vetoed and five
  leads given a second reflection recording why they failed.
- **It caught the investigator being wrong once.** Lesson L012 ("opacifier optimum 10-15 %"), recorded early in
  dense compacts, was applied everywhere without a test until random search and a no-feedback language model both
  went to 30 % and scored better (L040).

What the loop did **not** do:

- **It did not question its premises.** Three inputs were wrong from the start: that attapulgite keeps its surface
  area at 816 °C, that chromite costs $0.4-2/kg and is fine, and that pigment iron oxide is about 1 µm. The engine
  evaluated 53 candidates containing at least one of them, forecasts were confirmed, lessons were written, and nothing in the loop could
  notice, because the evaluator shared the same inputs. A reviewer with a fresh context and a web search found all
  three in one pass. The process lesson is recorded (L059): check retail price, particle size as sold and thermal
  stability of the retail material before building a lineage on a precursor.

### Search-policy comparison
One fixed task (cheap dry body from 11 precursors; score = conservative k, counted only at ≤ $1/L, no veto, in
domain; otherwise 0.30), 24 evaluations per run (design and limits in DECISIONS.md P2-D8, P2-D9).

As run, on the evaluator of the time (model 1.5; `results/benchmark_summary_model_1.5.csv`):

| Policy | Runs | Median best | Range of best | Median best after 8 evaluations |
|---|---|---|---|---|
| Random | 20 | 0.122 | 0.088-0.166 | 0.140 |
| Differential evolution | 20 | 0.116 | 0.099-0.300 | 0.141 |
| Gaussian-process optimiser | 20 | 0.117 | 0.092-0.159 | 0.141 |
| LLM without feedback | 2 | 0.086 | 0.084-0.089 | 0.097 |
| LLM, closed loop with lessons | 2 | 0.076 | 0.076-0.076 | 0.090 |

After the audit corrections (model 1.6; `results/benchmark_summary.csv`). The numerical arms were re-run; the LLM
arms' recorded recipes were re-scored, not re-searched:

| Policy | Runs | Median best | Range of best | Median number of valid recipes out of 24 |
|---|---|---|---|---|
| Random | 20 | 0.171 | 0.115-0.300 | 1 |
| Differential evolution | 20 | 0.300 | 0.135-0.300 | 0 |
| Gaussian-process optimiser | 20 | 0.188 | 0.122-0.300 | 4.5 |
| LLM without feedback (re-scored) | 2 | 0.300 | 0.300-0.300 | 0 |
| LLM, closed loop (re-scored) | 2 | 0.207 | 0.114-0.300 | 0.5 |

Reading the two tables together:
- On a fixed surrogate the LLM policies searched far more efficiently than the numerical ones, and feedback helped.
- Their winners sat on two limits of the task (40 % opacifier, $1/L) and used the same two ingredients, chromite
  and attapulgite, in almost every recipe. When those two premises were corrected, three of the four LLM runs had
  no valid recipe left. The comparison under model 1.6 is not a fair race (the LLM arms were not allowed to search
  again), but it shows how completely they had concentrated.
- The sample is two runs per LLM arm on one task; the LLM arms were told the evaluator's public rules and the
  numerical arms were not; the agents share a base model, and therefore prior beliefs, with the investigator.
- A surrogate optimum is a hypothesis. An efficient searcher reaches the surrogate's errors sooner.

## 7. Whole walls

Flat wall, hot face 816 °C, room 25 °C, three scenarios (`models/system.py`, using Phase I's wall solver):

| Wall (hot to cold) | Flux as drawn, W/m² | Thickness for 600 W/m², conservative | $/m² |
|---|---|---|---|
| Loose perlite 171 mm (vendor table) | 601 [542-660] | 188 mm | 36 |
| Ceramic-fibre blanket 124 mm | 607 [548-666] | 138 mm | 162 |
| **Plain loose DE, 100 mm** | 610 [491-728] | 122 mm | 33 |
| DE + 30 % zircon opacifier, 100 mm | 535 [431-639] | 107 mm | 87 |
| DE + 10 % chromite, 100 mm (unsized; chromium(VI) test needed) | 548 [441-654] | 109 mm | 48 |
| DE + 30 % chromite, 100 mm (same caveat) | 510 [411-610] | 102 mm | 88 |

- Plain DE needs two-thirds of the thickness of perlite for slightly less money, and it is the only cheap wall here
  whose conductivity curve was measured.
- Opacifier is poor value at wall level: radiation matters only in the hottest third. It is worth buying only where
  the gap is fixed and small.
- Walls with an attapulgite hot layer, a stone-wool or foil backing, a thin premium tile or a C-S-H cool layer are in
  the ledger as vetoed or refuted.

For the kiln discussed earlier (about 50 mm between a clay pot and a steel can, hot face near 800 °C): the wall flux
is about 1980 W/m² [1790-2160] with loose perlite, about 1190 [960-1415] with plain DE and about 1040 [840-1240] with
DE + 30 % zircon. Wall area and lid and floor losses were not re-derived here; the ratio is the useful number.
"816 °C" is used as the hot-face temperature in wall calculations and as the mean temperature for material
conductivities; the two uses are not the same condition (audit F11).

## 8. Other gases and vacuum

At 10 hPa an opacified cheap powder models at about 0.047-0.048 [0.038-0.062], the only route found that puts a
cheap powder under 0.08 on the conservative case. Argon in the pores lowers a body by 0.02-0.025. Both need a
gas-tight jacket that is hot on one side; a continuous argon purge costs far more than the heat it saves (the
auditor's estimate: about 100 times). They are engineering projects with pressure and seal hazards, kept in a
separate category and not recommended for home construction.

## 9. Independent audit

A separate reviewer with no access to the investigator's reasoning was given the thirteen claims of the first draft
(`research/AUDIT_BRIEF.md`) and wrote `INDEPENDENT_AUDIT.md`. Verdicts: two claims wrong, six overstated, five
holding with caveats. The file is kept as the reviewer wrote it.

### 9a. Response to each finding

| Finding | Response | Change made |
|---|---|---|
| F1. Attapulgite's surface area falls to 10 m²/g at 800 °C | **Accepted.** The source was re-opened and the figures confirmed | Attapulgite limit set to 750 °C: every attapulgite body at 816 °C is vetoed. Clay lineage closed; lessons L012, L020, L039, L048 superseded |
| F2. Chromite is $9.5-28/kg at US retail, size unstated | **Accepted** | Price row replaced (2.0 / 9.48 / 28.0 $/kg); chromite results kept only as what-ifs |
| F3. Red iron oxide pigment is about 0.2 µm | **Accepted** | Precursor set to 0.2 µm; a hypothetical 1-3 µm grade added separately and labelled as having no retail source; L043 superseded |
| F4. The only measured opacifier efficiency (0.25-0.33) is below the "conservative" 0.4 | **Accepted** | Conservative efficiency set to 0.25 |
| F5. Validation does not cover the leads; 8 of 24 hot points outside ±20 % | **Accepted** | Stated in section 4; no model change |
| F6. Proposer-supplied pore size, surface area or extinction were unmarked; "loose" accepted at any density | **Accepted** | Such candidates are now out of domain and cannot reach the frontier; a loose bond above 1.5 × fill density is flagged |
| F7. The floor applies to pores above about 30 µm, not "a few micrometres" | **Accepted** | Wording corrected in section 1; the engine's free-gas check moved to 30 µm |
| F8. "Nothing under $1.6/L passes" contradicted another claim | **Accepted**; both claims are now moot | Section 1 item 1 rewritten |
| F9. Chromate hazard is real and the veto was too narrow | **Accepted** | Veto widened to lime, alkali, carbonate, Mg and Ca/Mg-bearing clays; a leach-test flag otherwise |
| F10. Benchmark: n = 2, unequal information, winners on the caps | **Accepted** | Section 6 states it and adds the re-score under the corrected model |
| F11. Smaller points: a mislabelled figure; "non-clumping litter" is not reliably attapulgite; an optimistic radiation blend; implausible radiation for loose fumed silica; two meanings of "816 °C" | **Accepted** | Text corrected here and in LOCAL_SOURCING.md; the two model points are noted in section 4 and left unchanged because no lead depends on them |

Not resolved: the auditor's search budget ran out before looking for a measured hot conductivity of any clay powder,
and none was found by the investigator either.

## 10. What is and is not established

Established by measurement elsewhere or by bound:
- The still-air floor for coarse pores; plain loose DE at 0.137; perlite, fibre and calcium-silicate values; what
  heat treatment and binders do to fumed-silica bodies; the loss of surface area of palygorskite above 700 °C.

Predicted here, with a validated model family nearby:
- The plain-DE wall figures (diatomite family error 6-8 %).
- The fumed-silica/kaolin/zircon tile near 0.05 (fumed-silica board error about 16 %, fume blends 26 %; the kaolin
  dilution and the zircon optics are the uncertain parts).

Predicted here with no measured anchor:
- Every opacifier gain in a cheap powder; all chromite and zircon optics; the vacuum results.

Not claimed: that any of these has been made; that any is safe in a particular kiln; that any is new in the patent
sense; that 0.08 has been achieved in air at low cost. It has not.

## 11. Limits met

- No experiment, purchase or supplier contact was possible or permitted.
- Several retail sites blocked automated access; their prices are search-snippet values and are marked conditional.
- A usage limit on the session's default model stopped the first set of research agents; later agents ran on other
  models. This affected time, not content.
- The stopping rule is met in the sense the protocol defines: several distinct architectures were investigated, the
  leads were put through independent scrutiny (most did not survive it), and the next step needs a measurement that
  is not available here. This is not a claim of success.
- One direction was opened and not closed: a heat-stable absorbing black pigment (manganese-ferrite class, described
  at 0.1-1 µm in US 5,164,007) might be a correctly sized cheap opacifier. No heat-stability figure for 816 °C in air,
  no optical data and no retail price were found, so it was not evaluated.

## 12. Reproduce

From `refractory-research/`:
```
python3 -m pytest phase_ii/tests -q                 # 16 tests
python3 -m phase_ii.models.validate                 # validation table
python3 -m phase_ii.discovery.engine resume         # integrity and next action
python3 -m phase_ii.discovery.engine replay         # recompute all 77 evaluations (about 2 min)
python3 -m phase_ii.discovery.engine benchmark      # numerical arms re-run; LLM arms re-scored from their ledgers
python3 -m phase_ii.tools.export_results            # rebuild the tables in data/ and results/
```

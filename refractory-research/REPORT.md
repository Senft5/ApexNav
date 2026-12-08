# Refractory superinsulation discovery — technical report

Date: 2026-12-08. Status: **theoretical study complete to the experimental boundary; nothing here has been made or measured by this project.** Every conductivity attributed to a candidate is a model prediction. Vendor, patent and paper values are labelled as such.

Evidence labels used throughout: **measured** (by the cited source), **vendor** (datasheet claim), **patent** (applicant's example, not independent), **derived** (my arithmetic on sourced inputs), **model** (this project's calculation), **assumed**, **unknown**.

## 1. Answer in brief

1. **The target is physically reachable, but only by one class of material.** Still dry air at 816 °C conducts 0.0708 W/(m·K) (derived from NIST data, `models/air.py`), 88 % of the 0.08 budget. A body can only get below 0.08 if most of its pores are smaller than about a micron, so that air molecules hit pore walls before each other (air mean free path is 316 nm at 816 °C), and if it also contains an infrared opacifier. Perlite, vermiculite, fibre blanket, firebrick, calcium silicate and aerogel blankets all measure 0.09–0.41 W/(m·K) at 600–816 °C (vendor and measured data, §3) and cannot be the answer.
2. **No new "super material" was verified.** The search did not find, and the modelling does not predict, a hobby-makeable material that beats commercial opacified fumed-silica ("microporous") board (0.033–0.046 W/(m·K) at 800 °C mean, vendor). That class already sits within a factor of about two of the still-air limit for a solid body at atmospheric pressure.
3. **The best cost–performance lead is a tri-modal pressed powder body**: ferrosilicon or zirconia-process silica fume as the main matrix, a minority of fumed silica to fill the gaps between fume spheres, 20–25 % of a 1–3 µm opacifier, about 3 % fibre, and optionally 2 % hydrated lime with a warm humid cure for strength. Model: **0.058 W/(m·K) at 816 °C mean** (envelope 0.052–0.065; conservative 0.071–0.072), at **$3.2–4.1 per litre** of raw ingredients at verified retail prices (candidates T1, T2).
4. **The cheapest body that might pass is marginal.** An all-fume body (no fumed silica, candidate S2) models at 0.074 (conservative 0.091) for $2.09/L. The only measured analogue found, a patent example with 75 % fume-size silica, reported 0.0851 at 800 °C. Whether a better-opacified fume-majority body lands at 0.065–0.075 or stays above 0.08 cannot be settled without a measurement.
5. **A homogeneous castable "cement" does not reach the target.** The best wet- or damp-formed, chemically set version found (candidate R1) models at 0.10 (conservative 0.19). Liquid water and binder necks destroy exactly the pore structure and point contacts that make the dry-pressed bodies work. Best cement and best wall system are therefore different things (§8).
6. **The $0.25/L stretch cost is not met** by any candidate at verified retail prices. Opacifier ($5.5–12/kg, about 0.1 kg per litre) and silica fume ($2.76/kg retail) set a floor near $1.3–2.1/L.
7. **What remains is experimental.** The ranking between the leads depends on five things no document or model supplied: measured conductivity of a fume-majority body near 800 °C, whether such blends press into sound pieces, their shrinkage at 750–900 °C, the real particle size of retail opacifiers, and whether a lime humid cure works on >50 nm silica. `FIRST_TRIAL.md` gives the cheapest decisive test sequence.

## 2. Scope, requirements and amendments

The binding requirements are in `RESEARCH_PROTOCOL.md` §2. Two user amendments are recorded verbatim in `PLANS.md`: any form factor is acceptable if it meets the same constraints, and 0.08 W/(m·K) at 816 °C mean is treated as a stretch target and first ranking criterion, not a gate. Every candidate is still reported against 0.08 and none above it is described as meeting it. Calcium aluminate cement is excluded from all candidates.

## 3. Benchmarks (what existing materials do)

Mean-temperature conductivities, W/(m·K). Full table with locators: `data/measurements.csv` (301 rows); sources: `research/sources.csv`.

| Material | Density kg/m³ | ~600 °C | ~800 °C | Label / source |
|---|---|---|---|---|
| Still dry air (reference limit for large pores) | — | 0.060 | 0.0708 at 816 °C | derived, NIST WebBook |
| Microporous board, PROMALIGHT-1000R | 320 | 0.029 | 0.034 | vendor |
| Microporous board, MICROTHERM PANEL-1000R | 240 | 0.031 | 0.039 | vendor |
| Microporous board, WDS Ultra | 230 | 0.034 | 0.044 | vendor |
| NIST fumed-silica/ilmenite reference board | 301 | 0.027 at 427 °C | 0.048 at 816 °C (extrapolated beyond the fitted range) | measured to 460 °C; derived beyond |
| Microporous granules, FREEFLOW-1000R (poured) | 240 tap | 0.049 | 0.064 | vendor |
| Asahi Kasei Example 5 (21 % 14 nm + 63 % 150 nm silica + 16 % zircon) | 580 | — | 0.0851 | patent |
| Silica aerogel blanket (Pyrogel XTE) | 200 | 0.089 | above service limit | vendor |
| Calcium silicate board | 245–300 | 0.10–0.145 | 0.125–0.185 | vendor |
| RCF / AES blanket | 128 | 0.12–0.13 | 0.18–0.21 | vendor |
| Insulating firebrick K-23 | 513 | 0.17 | 0.20 | vendor |
| Loose expanded perlite | 128 | 0.16 at 538 °C | 0.26 at 816 °C | digitised chart |

Shrinkage and strength of the commercial class (vendor): linear shrinkage below 3–3.8 % after 24 h full soak at 1000 °C, below 0.5 % after 24 h at 800 °C for the granules; compressive strength 0.12–0.44 MPa.

## 4. Physics and model

Model: k = k_solid + k_gas + k_radiation (`models/body.py`).

- **Gas**: Kaganer/Knudsen expression with the hydraulic pore diameter computed from composition, density and specific surface (`models/gas.py`). A pore of 100 nm / 300 nm / 1 µm leaves roughly 8 / 20 / 40 mW/(m·K) of gas conduction at 816 °C (derived; independently reproduced by branch D).
- **Radiation**: Rosseland diffusion with a spectral specific extinction from Mie theory for each opacifier (`models/mie.py`, `models/optics.py`, `models/radiation.py`), derated by an efficiency factor (0.75; range 0.5–1.0 assumed) for agglomeration.
- **Solid**: density power law (exponent 1.8) with a temperature factor, multiplied by a neck factor for bonded bodies and a fibre penalty (`models/solid.py`).

Calibration (`models/calibrate.py`): three free parameters fitted to 12 vendor points for three Promat boards, RMSE 0.0005 W/(m·K). The solid amplitude and the gas pore multiplier are strongly correlated (−0.90), so two equally good parameterisations (A and B) are carried as model-form uncertainty.

Held-out validation (`models/validate.py`, `results/validation_heldout.csv`): 21 points from seven bodies not used in calibration (NIST guarded-hot-plate board, Min-K, three lab studies, two patent examples). **Mean absolute error 12.9 %, bias +6.3 %, 10 of 21 inside the model envelope.** Disclosures:

- Two fibre parameters (fibre penalty 1.5, fibre extinction 20 m²/kg) were tuned on one of those lab series (Jo 2016), so that series is not strictly held out.
- The model is **18.5 % optimistic** for the one fume-majority body with a reported value near 800 °C (0.0693 model vs 0.0851 patent). I therefore multiply fume-majority predictions by 1.23 in every "conservative" figure.
- The model is conservative on radiation for well-made fumed-silica boards: the calibration implies a commercial specific extinction near 107 m²/kg, and independent sources give about 50 (ilmenite board, derived) to about 100 m²/kg (20 % SiC, derived), while my Mie-based mixtures give 31–50 m²/kg.
- Working accuracy claim: about ±20 %, worse for bodies far from the calibration class.

Independent cross-check: a Zehner–Bauer–Schlünder packed-bed model (`models/zbs.py`) gives 0.009–0.016 W/(m·K) of gas-plus-solid conduction for 0.15 µm spheres, consistent with the main model's 0.03–0.06 once radiation and realistic contacts are added.

Optical constants are room-temperature data; zircon's are assumed (n = 1.92, no absorption) and ilmenite's do not exist in any database opened. Hematite absorption is uncertain by orders of magnitude, so it is modelled as a pure scatterer.

## 5. Key findings from literature, patents and prices

Details and locators are in `research/notes/` (branches A–G) and `research/decision_log.md`.

- **Opacifier size matters more than opacifier identity.** Mie optimum at 816 °C is 1.5–3 µm (model); the one direct experiment found 2.2 µm SiC best of seven sizes from 1.3 to 17.5 µm (measured, Jo 2016). Pigment-grade 0.2–0.3 µm titania or iron oxide is 10–25 times weaker (model). Unopacified fumed silica reaches 0.092 at only 600 °C (measured, Jo 2016). Blending two opacifiers gives at most a 3 % gain over the better one alone (model, `results/opacifier_blend.csv`), so a blend is only a hedge against one product being badly sized.
- **Silica fume is cheap but thermally limited.** Retail white fume is $2.76/kg against $22.50/kg for fumed silica (listings opened 2026-12-08). Pressed fume shows no shrinkage to about 900 °C in a fast dilatometer run, about 1 % at 950 °C and 12 % in 70 min at 1000 °C (measured, Majling 1994). Granules with 12 % fume shrank 5.5 % after 24 h at 900 °C against 1.3–1.8 % without (patent). Alkali accelerates cristobalite formation.
- **Fumed silica is stable to about 950–1000 °C**; about 5 % fumed alumina cuts 1000 °C shrinkage roughly threefold (literature); glass fibre lowers the shrinkage onset to 550–750 °C, so hot-zone fibre should be AES, RCF or silica.
- **Non-silica networks are not a counterexample.** Alumina-based microporous board reaches 0.044 at 800 °C at 400–450 kg/m³ (vendor) and fumed-alumina compacts 0.040–0.065 over 200–1000 °C (measured, abstract only), so the same pore physics applies with a higher solid conductivity and a higher price; no retail fumed alumina was found. Calcium-silicate boards are coarse-pored (0.125–0.185 at 800 °C, vendor), and no magnesia- or zirconia-based body below 0.08 at this temperature was found.
- **Precipitated silica is not a cheap substitute.** Room-temperature pressure-dependence measurements give 3.4 times larger effective pores and two to five times stronger gas–solid coupling than fumed silica (measured, KIT and IEA Annex 39). The only retail grade found is a 16 µm anti-caking powder. Model: 0.12 W/(m·K) at 816 °C.
- **Binders.** Alkali silicates, phosphates, oxychlorides and gypsum are all rejected (fluxing, dense necks, corrosive off-gassing). The least damaging bond is a point bond formed in place: 1–3 parts hydrated lime, dry-blended, pressed, then held at 80 °C and ≥90 % relative humidity for 3–6 h raised strength from 0.25 to 0.83–1.03 MPa with "no significant change" in conductivity (patent, Nichias, for ≤50 nm silica).
- **Contact necks are thermally expensive.** For binder localised at particle contacts, neck radius scales with the fourth root of binder volume (derived, `research/decision_log.md` D7), so 0.5 vol % binder already multiplies solid conduction several-fold. Strength rises with neck area, conduction with neck radius. This is why 2 % lime is the ceiling used here and why castables fail.
- **Prior art.** Silica-fume substitution, humid lime cure, and every opacifier considered are each individually disclosed (Wacker 1979, Microtherm 1999/2005, Asahi Kasei 2011, Nichias 2009–2010). **Not found** in the documented search: a fume-majority body with conductivity below 0.08 near 800 °C; humid cure applied to silica coarser than 50 nm; a wet-cast, cement-set body below 0.08 at ≥600 °C; a clay-mineral (sepiolite/kaolin) network used as binder and alkali getter in pressed opacified silica. "Not found" is a search result, not a novelty claim, and is not legal advice. The Nichias humid-cure patents appear to be in force to 2030–2032 (Google Patents status, unverified).
- **Prices** (178 listings, 169 opened; before shipping; `research/notes/F_prices.csv`): fumed silica $22.50/kg; white silica fume $2.76/kg (55 lb) or $7.50/kg (10 lb); zircon flour $9.02/kg; red iron oxide $5.51/kg; SiC "1000" grit $11.17–14.33/kg; hydrated lime $1.28–1.54/kg; ceramic fibre blanket $1.17/L; K-23 firebrick $2.95/L; loose perlite $0.19/L. No retail price was found for undensified grey silica fume, feed-grade MgO, sepiolite, SiC finer than 1000 grit, or commercial microporous board in US dollars.

## 6. Candidates

Compositions are dry mass per cent. FS = fumed silica, SF = silica fume, ZR = zircon flour, FE = red iron oxide, SC = SiC grit, GF = fibre, CH = hydrated lime. Conductivities are model values in W/(m·K); "conservative" is the worst of the model envelope and, for fume-majority bodies, the 1.23 correction. Costs are raw ingredients per litre of finished body at project-scale retail prices. Full table with k at 25/200/400/600/700/816 °C: `results/candidate_kT.csv`; all 31 candidates and rejects: `data/candidates.csv`.

| ID | Body | Density | k at 400 °C | k at 816 °C | Envelope | Conservative | $/L | Against 0.08 |
|---|---|---|---|---|---|---|---|---|
| P1z | 62 FS / 35 ZR / 3 GF, dry-pressed | 320 | 0.035 | **0.052** | 0.044–0.061 | 0.061 | 5.54 | pass (model, robust) |
| P1f | 67 FS / 30 FE / 3 GF | 320 | 0.038 | 0.054 | 0.046–0.063 | 0.063 | 5.42 | pass only if the iron oxide is ≥1 µm |
| P1 | 75 FS / 22 SC / 3 GF | 300 | 0.032 | 0.066 | 0.055–0.083 | 0.083 | 5.94 | central pass; limited by coarse retail SiC |
| **T1** | 40 SF / 30 FS / 25 ZR / 3 GF / 2 CH, humid-cured | 400 | 0.039 | **0.058** | 0.052–0.065 | 0.071 | 4.14 | pass (model, robust) |
| **T2** | 55 SF / 18 FS / 22 FE / 3 GF / 2 CH | 450 | 0.043 | **0.058** | 0.055–0.065 | 0.072 | 3.16 | pass, conditional on iron oxide size |
| T3 | 55 SF / 18 FS / 22 SC / 3 GF / 2 CH | 450 | 0.041 | 0.065 | 0.060–0.074 | 0.079 | 3.83 | pass, thin margin |
| S1 | 70 SF / 5 FS / 20 ZR / 3 GF / 2 CH | 550 | 0.051 | 0.071 | 0.067–0.081 | 0.087 | 2.81 | central pass, conservative miss |
| S2 | 73 SF / 22 FE / 3 GF / 2 CH (no fumed silica) | 600 | 0.056 | 0.074 | 0.071–0.086 | 0.091 | 2.09 | central pass, conservative miss |
| S3 | 76 SF / 22 FE / 2 GF, tamped loose fill | 380 | 0.052 | 0.075 | 0.072–0.096 | 0.096 | 1.31 | central pass, conservative miss |
| R1 | 60 SF / 10 FS / 20 ZR / 4 GF / 6 CH, damp-rammed "cement" | 600 | 0.076 | 0.099 | 0.095–0.114 | 0.188 | 3.66 | **miss** |
| G1 | crushed T1 granules, poured | 400 | 0.063 | 0.092 | 0.068–0.124 | 0.124 | 4.14 | miss |
| X1 | 75 precipitated silica / 22 SC / 3 GF | 300 | 0.078 | 0.124 | 0.088–0.184 | 0.184 | 2.12 | miss |

An extrapolation that does not rely on the gas and solid parts of my model: starting from the patent's measured 0.0851 at 800 °C for a 75 % fume-share body with only 16 % of 1 µm zircon, doubling the opacifier and sizing it at 1.5–3 µm lowers the modelled radiative term by 0.011–0.018, giving **0.064–0.074** (derived from a patent value plus a model difference).

A grid scan of 1,290 compositions (`results/candidates_scan.csv`, `results/pareto.png`) puts the cheapest composition that passes conservatively at 90 % fume share of silica, 25 % iron oxide, 550 kg/m³: 0.064 central, 0.079 conservative, $2.72/L. The number of rows scanned is not evidence.

### Thermal stability (model, `results/stability_sinter.csv`)

Viscous-sintering screening, calibrated separately on fumed-silica boards (vendor: <3 % in 24 h at 1000 °C) and on pressed silica fume (measured: 12 % in 70 min at 1000 °C), with activation energy 400–600 kJ/mol assumed:

| Silica | Hours to 2 % linear shrinkage at 700 °C | 750 °C | 816 °C | 850 °C | Temperature for 2 % in 1000 h |
|---|---|---|---|---|---|
| Fumed silica board | >10⁶ | >10⁵ | 9,500–230,000 | 2,500–31,000 | 874–913 °C |
| Silica fume compact | 22,000–7.5×10⁶ | 2,000–200,000 | **115–2,800** | 30–380 | **765–833 °C** |

Reading: silica fume at an 816 °C hot face would reach the 2 % limit in roughly 100–3,000 hours at temperature; kept at or below about 750 °C it is stable for thousands of hours. Fumed silica is comfortable at 816 °C. Crystallisation to cristobalite is not in this model and is an additional, unquantified risk for fume with alkali.

Temperature classes implied (project estimates, not ratings): fume-rich bodies continuous ≤750 °C, intermittent ≤816 °C; fumed-silica bodies continuous ≤900 °C, short exposure to 1000 °C; 1200 °C needs alumina-based microporous material (vendor 0.044 at 800 °C; no retail fumed-alumina price found); nothing here is credible at 1400 °C.

### Setting, drying and first heating

Dry-pressed bodies are handleable when they leave the die (estimated; commercial unfired analogues 0.12–0.44 MPa, vendor). The humid lime cure takes 3–6 h plus drying (patent, for ≤50 nm silica; untested with fume). There is no mixing water, so the steam-pressure screening (`models/moisture.py`) gives 3–58 kPa peak overpressure for 2 % adsorbed water, against 700–4,000 kPa for a dense wet castable (model). Hardened boards re-adsorb 5–19 wt % water in humid storage (literature), so "ready for a controlled first heating within 24 h" is plausible but **unverified, and no safe schedule is claimed**.

## 7. Adversarial audit

**Most favourable result (T1/T2 at 0.058).** `results/audit_sensitivity.csv` perturbs one assumption at a time:

| Perturbation | P1z | T1 | T2 | S2 |
|---|---|---|---|---|
| Baseline | 0.052 | 0.058 | 0.058 | 0.074 |
| Opacifier efficiency 0.5 | 0.061 | 0.065 | 0.064 | 0.078 |
| Opacifier badly sized (zircon 0.7 µm / iron oxide 0.3 µm) | 0.080 | 0.079 | **0.115** | **0.114** |
| Bond necks double solid conduction | 0.061 | 0.072 | 0.076 | **0.104** |
| Fume-majority correction ×1.23 | — | 0.071 | 0.072 | **0.091** |
| All adverse assumptions at once | 0.105 | 0.104 | 0.136 | 0.167 |
| Thermal accommodation 0.4 (favourable) | 0.040 | 0.044 | 0.044 | 0.056 |

Conclusions: T1 with zircon flour survives every single adverse assumption; T2 and every iron-oxide candidate fail outright if the retail iron oxide is pigment-fine, which I could not verify; S2 fails under three separate single assumptions. No candidate survives all adverse assumptions together.

**Strongest contrary evidence.**
- The only reported value for a fume-majority body near 800 °C is above the target (0.0851, patent), and the same patent says bodies of 100 % 80 nm or 320 nm silica "could not be moulded soundly".
- Lightly sintered, unopacified pressed fume measured 0.071–0.075 W/(m·K) at room temperature (Majling 1994), about 2.6 times my model for an unsintered, unopacified fume body of the same density (0.028). Sinter necks explain it, and they are what a fume body would grow in service above about 800 °C.
- Branch C's independent expert estimate for an opacified pure-fume body is 0.09–0.13 at 816 °C (low confidence).
- Fume in granules more than tripled 900 °C shrinkage (patent).
- SiC begins to oxidise between 840 and 1040 °C depending on size (measured in O₂), so SiC opacification decays at a hot face.

**Cheapest sourcing scenario.** At opened retail prices the floor is S3 at $1.31/L of consumed ingredients. What a builder would actually pay is higher, because powders come in fixed packages (`models/cost_scenarios.py`, `results/cost_scenarios.csv`; 10 % processing loss assumed; before shipping):

| Candidate | Package outlay for 10 L | for 50 L | Consumed $/L at retail | Hypothetical bulk (fume $0.40/kg, opacifier $1.50/kg) | Hypothetical free fume and $1/kg opacifier |
|---|---|---|---|---|---|
| P1z | $144 | $355 | 6.12 | 5.19 | 5.13 |
| T1 | $178 | $411 | 4.58 | 3.34 | 3.21 |
| T2 | $143 | $316 | 3.51 | 2.43 | 2.26 |
| S2 | $148 | $226 | 2.33 | 0.61 | 0.35 |
| S3 | $73 | $155 | 1.46 | 0.34 | 0.17 |

The hypothetical columns are not verified supply: no bulk quote or free source was obtained. They show that the $0.25/L stretch is reachable only by the fume-majority bodies, and only if both the fume and the opacifier come at industrial bulk or waste prices. The stretch cost is therefore classified **failed at verified prices, unknown at bulk prices**. Labour is not costed: 50 L is about 76 tiles of 230 × 115 × 25 mm, each needing about 5 tonnes-force at 2 MPa (derived), plus a few kilowatt-hours for the humid cure (estimated).

Per unit of thermal resistance at 816 °C mean (`results/cost_per_resistance.csv`, $ per m² per m²K/W): loose perlite 50, S3 99–125, S2 154–189, T2 184–226, fibre blanket 230, P1z 286–340, K-23 firebrick 590. Loose perlite is cheaper per unit resistance than anything here but needs 3.5–4.5 times the thickness.

## 8. Best homogeneous cement versus best wall system

- **Best homogeneous cement-like material found: R1** (damp-rammed fume/fumed-silica/zircon with 6 % lime). Model 0.10 W/(m·K) at 816 °C mean, conservative 0.19. It **misses** 0.08, would still be roughly twice as good as K-23 firebrick if it survives drying, and is untested. No wet-cast route below 0.08 at ≥600 °C was found in literature or patents.
- **Best wall system** (816 °C hot face, 25 °C room, free convection plus radiation outside; `results/wall_systems.csv`; model):

| Wall | Thickness mm | Heat loss W/m² | Outer face °C | Loss vs 114 mm K-23 |
|---|---|---|---|---|
| 114 mm K-23 firebrick (control) | 114 | 984 | 99 | 1.00 |
| 76 mm fibre blanket (control) | 76 | 966 | 98 | 0.98 |
| 50 mm P1 fumed-silica tile | 50 | 554 | 73 | 0.56 |
| 50 mm T1 tri-modal tile | 50 | 616 | 77 | 0.63 |
| 12 mm P1 hot layer + 40 mm S2 (conservative) | 52 | 882 | 93 | 0.90 |
| 64 mm K-23 hot face + 25 mm T1 backup | 89 | 717 | 83 | 0.73 |
| 13 mm blanket + 75 mm S3 tamped fill (conservative) | 88 | 608 | 76 | 0.62 |
| 13 mm blanket + 150 mm loose perlite | 163 | 613 | 77 | 0.62 |

Cheapest wall for a fixed heat loss of 600 W/m² with every fume-bearing layer kept at or below 750 °C (`models/wall_opt.py`, `results/wall_optimum.csv`; model, ingredient cost per m² of wall):

| Wall | Thickness mm | $/m² |
|---|---|---|
| Loose perlite alone | 171 | 33 |
| 25 mm fibre blanket + 70 mm S3 tamped fume fill | 95 | 121 |
| 6 mm P1z tile + 72 mm S3 tamped fume fill | 78 | 127 |
| Fibre blanket alone | 124 | 145 |
| 13 mm P1z tile + 37 mm T1 tile | 50 | 225 |
| P1z tile alone | 46 | 254 |
| K-23 firebrick alone | 191 | 563 |

So the graded fume wall is the cheapest option under 100 mm, the fumed-silica tile wall is the thinnest (46 mm) at about twice that cost, and loose perlite is far cheaper than either whenever 170 mm of wall is acceptable.

These are system results at a wall mean near 450 °C, not material-level passes at 816 °C mean. The powder walls also store far less heat: 50 mm of T1 is about 20 kg per m² of wall against 58 kg for 114 mm of K-23 firebrick (derived from densities), which shortens heat-up; transient behaviour was not modelled. A 13 mm blanket facing only lowers the fume layer's hot side to about 750–775 °C; a 12 mm fumed-silica layer lowers it to about 625 °C; a 64 mm firebrick face lowers it to 555–570 °C. A graded wall (stable hot layer, cheap fume core) is therefore the practical way to use fume, and the powder bodies need a facing in any case because they are friable and some opacifiers conduct electricity.

## 9. Requirement-by-requirement classification

| Requirement | Lead candidates T1/T2 | Performance reference P1z | Cost leader S2/S3 | Cement R1 |
|---|---|---|---|---|
| k < 0.08 at 816 °C mean | supported by validated modelling (±20 %); provisional | supported by modelling and by vendor data for the material class | provisional: central pass, conservative miss | failed (model) |
| 816 °C operation | provisional: needs a hot layer or ≤750 °C continuous | supported by vendor data for the class | provisional, same limit as T1 | unknown |
| Handleable ≤24 h | provisional (analogues only) | provisional | S3 not applicable (fill); S2 unknown (moulding doubt) | unknown |
| Ready for controlled first heating ≤24 h | provisional (no mixing water; screening model) | provisional | provisional | unknown, unlikely |
| No external firing ≥700 °C | demonstrated by process definition | same | same | same |
| No CAC | demonstrated by formulation | same | same | same |
| Hobbyist-accessible ingredients | demonstrated for listings opened; shipping unknown | same | same | same |
| Cost stretch <$0.25/L | failed at verified prices ($3.2–4.1/L) | failed ($5.5/L) | failed ($1.3–2.1/L) | failed |
| Strength ≥0.3 MPa | unknown (patent analogue 0.8–1.0 MPa after cure) | unknown (vendor class 0.12–0.44 MPa) | unknown | unknown |
| Shrinkage <2 %, 10-cycle retention | unknown; sinter screen supportive ≤750 °C | supported by vendor data for the class | unknown | unknown |
| Electrical compatibility | unknown; facing required | unknown | unknown | unknown |

Nothing is classified "demonstrated in directly relevant measurements" for conductivity, strength or stability, because no measurement of these compositions exists.

## 10. Audit of the earlier conversation's leads

| Lead | Finding |
|---|---|
| White cement / fumed silica / SiC, ~0.038 at 800 °C, 7.54 % shrinkage | Located: Luo et al. 2019, doi:10.1016/j.conbuildmat.2019.02.032. Abstract values confirmed (0.033 at 25 °C, 0.038 at 800 °C, 7.54 % after 30 min at 800 °C, four-day casting). Full text paywalled, so the temperature basis of the 800 °C value is unverified. Parked (N10). |
| Microporous granules ~0.064 at 800 °C | Verified on the Promat FREEFLOW-1000R datasheet: 0.064 at 800 °C mean, 240 kg/m³ tap density, <0.5 % shrinkage after 24 h at 800 °C (vendor). |
| US5900382A silica sol / phosphate / MgO binder | Read in full (source B01): 0.1–0.5 wt % MgO or Mg(OH)₂ gels the sol in 3–10 min. It is a binder for dense refractory aggregate; no low-conductivity body is disclosed. A sol-bound body is a wet route and inherits R1's problems. |
| MgO activation of silica sol | Confirmed at 0.03–0.5 % MgO (branch B). Useful only if a wet route were viable. |
| Al–Si stabilisation of silica | Supported: about 5 wt % fumed or nano alumina cuts 1000 °C shrinkage of fumed-silica bodies roughly threefold (branch C). No retail fumed-alumina price found. |
| Perlite / fumed silica, waterglass aerogel, rice-husk ash, diatomite | Room-temperature values do not transfer: large pores conduct like free air at 816 °C. Rejected as homogeneous answers (N01). |
| Agricultural MgO, pigments, waste desiccants | No retail feed-grade MgO price found; pigment-grade oxides are too fine to opacify; silica-gel cat litter is $6–8/kg in millimetre grains; it would need milling and was not evaluated further. |
| Earlier pore and radiation models | Rebuilt from units with tests (`tests/`); no number from the earlier conversation is used. |

## 11. Limits of this study

- No experiment, purchase or laboratory measurement was made. No formulation is validated, rated or safe to fire on this evidence.
- The model is calibrated on vendor datasheets, not independent measurements, and validated to about ±20 % on a small set.
- Several primary papers on opacified fumed silica were paywalled and are represented only by secondary quotations (list in `research/notes/D_radiation.md` §g).
- Optical constants are room-temperature; zircon's are assumed.
- Retail particle sizes (iron oxide, zircon flour, SiC grit, white fume) and the white fume's surface area and alkali content are unverified.
- Shipping costs and Cincinnati stock were not determined.
- Patent status and freedom to operate were not assessed.

## 12. Reproducing the results

```
cd refractory-research
python3 -m pip install -r requirements.txt     # numpy, scipy, matplotlib, pyyaml, pytest
bash run_all.sh                                # tests + every model + tables (several minutes)
```

Environment used: Python 3.13.18, numpy 2.5.3, scipy 1.18.1, matplotlib 3.11.2, PyYAML 6.0.3, pytest 9.1.1 (`environment.txt`). Index of outputs: `INDEX.md`.

# Refractory superinsulation discovery — technical report

Date: 2026-12-08. Status: **theoretical study taken to the experimental boundary; nothing here has been made or measured by this project.** Every conductivity attributed to a candidate is a model prediction. Vendor, patent and paper values are labelled as such. An independent adversarial audit of an earlier draft is recorded in `results/independent_audit.md`; this version incorporates its corrections.

Evidence labels used throughout: **measured** (by the cited source), **vendor** (datasheet claim), **patent** (applicant's example, not independent), **derived** (my arithmetic on sourced inputs), **model** (this project's calculation), **assumed**, **unknown**.

## 1. Answer in brief

1. **The target is physically reachable, but only by one class of material.** Still dry air at 816 °C conducts 0.0708 W/(m·K) (derived from NIST data, `models/air.py`), 88 % of the 0.08 budget. A body can only get below 0.08 if most of its pores are smaller than about a micron, so that air molecules hit pore walls before each other (air mean free path is 316 nm at 816 °C), and if it also contains an infrared opacifier. Perlite, vermiculite, fibre blanket, firebrick, calcium silicate and aerogel blankets all measure 0.09–0.41 W/(m·K) at 600–816 °C (vendor and measured data, §3) and cannot be the answer.
2. **No new "super material" was verified.** The search did not find, and the modelling does not predict, a hobby-makeable material that beats commercial opacified fumed-silica ("microporous") board (0.033–0.046 W/(m·K) at 800 °C, vendor, current rigid boards). That class already conducts about half as much as still air, so the room left for a better material at atmospheric pressure is small.
3. **The best cost–performance lead is a tri-modal pressed powder body**: silica fume as the main matrix, a minority of fumed silica to fill the gaps between fume spheres, 20–25 % of a 1–3 µm opacifier, about 3 % fibre, and optionally 2 % hydrated lime with a warm humid cure for strength (candidates T1, T2). Model: **0.058 W/(m·K) at 816 °C mean**, model envelope 0.052–0.065, 0.071–0.072 after a 1.23 correction taken from the one comparable patent value, at **$3.2–4.1 per litre** of raw ingredients at retail prices opened on 2026-12-08. This prediction is not independently checked above 600 °C, and it fails if the opacifier is outside roughly 0.7–5 µm or if the lime bond triples solid conduction (§7).
4. **All-fume bodies (no fumed silica) are not expected to reach 0.08.** The model puts them at 0.071–0.075, but patent data for pressed fume bodies run 1.14–1.39 times above the model at 400 °C as made and 1.6–1.9 times above it after firing at 700 °C. Applied at 816 °C, that gives about 0.08–0.105 as made and 0.11–0.14 after service (candidates S1–S3). They are backup-layer materials at best.
5. **A homogeneous castable "cement" does not reach the target in the model.** The best wet- or damp-formed, chemically set version designed here (candidate R1) models at 0.10 (0.19 with pessimistic bond necks). The one cast body found in the literature reports 0.038 at 800 °C in its abstract, but with 7.5 % shrinkage after 30 minutes at 800 °C and a four-day cast, so it fails two other requirements (§10). Best cement and best wall system are therefore different things (§8).
6. **The $0.25/L stretch cost is not met** by any candidate at verified prices. Opacifier ($5.5–12/kg, about 0.1 kg per litre) and silica fume ($2.76/kg retail) set a floor near $1.3–2.1/L, and the only bodies near that floor are the all-fume ones that miss on conductivity.
7. **What remains is experimental.** The ranking depends on things no document or model supplied: measured conductivity of a fume-bearing body near 800 °C before and after heating, whether such blends press into sound pieces, the real particle size of retail opacifiers, and what a lime humid cure does to strength and conduction with >50 nm silica. `FIRST_TRIAL.md` gives the cheapest decisive test sequence.

## 2. Scope, requirements and amendments

The binding requirements are in `RESEARCH_PROTOCOL.md` §2. Two user amendments are recorded verbatim in `PLANS.md`: any form factor is acceptable if it meets the same constraints, and 0.08 W/(m·K) at 816 °C mean is treated as a stretch target and first ranking criterion, not a gate. Every candidate is still reported against 0.08 and none at or above it is described as meeting it. Calcium aluminate cement is excluded from all candidates.

## 3. Benchmarks (what existing materials do)

Conductivities in W/(m·K) at the temperatures each source tabulates. Most vendors state a mean-temperature basis; for some the basis is not stated, which is noted per row in `data/measurements.csv` (301 rows). Sources: `research/sources.csv`.

| Material | Density kg/m³ | ~600 °C | ~800 °C | Label / source |
|---|---|---|---|---|
| Still dry air (reference limit for large pores) | — | 0.060 | 0.0708 at 816 °C | derived, NIST WebBook |
| Microporous board, PROMALIGHT-1000R | 320 | 0.029 | 0.034 | vendor |
| Microporous board, MICROTHERM PANEL-1000R | 240 | 0.031 | 0.039 | vendor |
| Microporous board, WDS Ultra | 230 | 0.034 | 0.044 | vendor |
| Microporous board, Min-K TE 1800 (older product) | 320 | 0.049 at 649 °C | 0.072 at 871 °C | vendor |
| NIST fumed-silica/ilmenite reference board | 301 | 0.027 at 427 °C | 0.048 at 816 °C (extrapolated beyond the fitted range) | measured to 460 °C; derived beyond |
| Microporous granules, FREEFLOW-1000R (at vibration-filled tap density) | 240 | 0.049 | 0.064 | vendor |
| Asahi Kasei Example 5 (21 % 14 nm + 63 % 150 nm silica + 16 % zircon) | 580 | — | 0.0851 | patent |
| Silica aerogel blanket (Pyrogel XTE) | 200 | 0.089 | above service limit | vendor |
| Calcium silicate board | 245–300 | 0.10–0.145 | 0.125–0.185 | vendor |
| RCF / AES blanket | 128 | 0.12–0.13 | 0.18–0.21 | vendor |
| Insulating firebrick K-23 | 513 | 0.17 | 0.20 | vendor |
| Loose expanded perlite | 128 | 0.16 at 538 °C | 0.26 at 816 °C | digitised chart |

The 0.033–0.046 range quoted for the class covers current rigid boards at 230–320 kg/m³. Older and lighter products are worse: Min-K TE 1800 is 0.072 at 871 °C, and quilted flexible Min-K at 128–256 kg/m³ is 0.06–0.08 at 800 °C (vendor).

Shrinkage and strength of the commercial class (vendor): upper bounds of 3–4 % linear shrinkage after 24 h full soak at 1000 °C, below 0.5 % after 24 h at 800 °C for the granules; compressive strength 0.12–0.44 MPa.

## 4. Physics and model

Model: k = k_solid + k_gas + k_radiation (`models/body.py`).

- **Gas**: Kaganer/Knudsen expression with the hydraulic pore diameter computed from composition, density and specific surface (`models/gas.py`). A pore of 100 nm / 300 nm / 1 µm leaves 6.9 / 17.3 / 36.7 mW/(m·K) of gas conduction at 816 °C in this model; a research-branch hand calculation gave 8 / 20 / 40. The pore size is computed as if the fumed silica were dispersed uniformly between the fume spheres. If it stays in separate agglomerates, the gas term of the tri-modal bodies moves toward that of the all-fume bodies.
- **Radiation**: Rosseland diffusion with a spectral specific extinction from Mie theory for each opacifier (`models/mie.py`, `models/optics.py`, `models/radiation.py`), derated by an efficiency factor (0.75; range 0.5–1.0 assumed) for agglomeration.
- **Solid**: density power law (exponent 1.8) with a temperature factor, multiplied by a neck factor for bonded bodies and a fibre penalty (`models/solid.py`).

Calibration (`models/calibrate.py`): three free parameters fitted to 12 vendor points for three Promat boards, RMSE 0.0005 W/(m·K). The solid amplitude and the gas pore multiplier are strongly correlated (−0.90), so two equally good parameterisations (A and B) are carried as model-form uncertainty. Against 37 further vendor datasheet points for commercial boards not used in the fit, RMSE is 0.0064 and bias −0.0033 W/(m·K) (the model reads low).

Held-out check on other people's bodies (`models/validate.py`, `results/validation_heldout.csv`): 21 points from ten bodies in six sources (NIST guarded-hot-plate board, Min-K, two laboratory studies covering six compositions, two patent examples). **Mean absolute error 12.8 %, bias +6.6 %, 10 of 21 inside the model envelope.** What this does and does not show:

- 20 of the 21 points are at or below 600 °C. **Only one is near 800 °C**, and the model missed it by 18.5 % on the optimistic side (0.0693 model against 0.0851, patent, a body whose silica is 75 % fume-sized). That single point is the source of the 1.23 correction used below. The model is therefore not independently validated at the target temperature.
- The 1.23 gap may not be caused by the fume share. The patent body also had only 16 % of 1 µm zircon and no fibre, and its measurement method is not in our notes. Applying the gap as a multiplier to other fume-bearing bodies is an assumption.
- Two fibre parameters (fibre penalty 1.5, fibre extinction 20 m²/kg) were tuned on one of the laboratory series (Jo 2016), so that series is not strictly held out.
- For well-made fumed-silica boards the model is pessimistic on radiation: the calibration implies a commercial specific extinction near 107 m²/kg, and independent sources give about 50 (ilmenite board, derived) to about 100 m²/kg (20 % SiC, derived), while my Mie-based mixtures give 31–50 m²/kg.
- Working accuracy: about ±20 % up to 600 °C for fumed-silica bodies; unknown above that and for fume-bearing bodies.

"Conservative" in the tables means the highest of: the upper end of the model envelope (parameterisations A and B, opacifier efficiency 0.5–1.0); the central value times 1.23 for bodies whose silica is at least half fume; the central value times 1.39 for bodies whose silica is at least 90 % fume (patent anchor, §6); and, for the rammed body R1, a case with doubled bond necks at efficiency 0.5. It is not a bound. It does not include a badly sized opacifier or bond necks in the lime-cured bodies, which are treated separately in §7.

Independent cross-check: a Zehner–Bauer–Schlünder packed-bed model (`models/zbs.py`) gives 0.009–0.016 W/(m·K) of gas-plus-solid conduction for 0.15 µm spheres, consistent with the main model's 0.03–0.06 once radiation and realistic contacts are added.

Optical constants are room-temperature data; zircon's are assumed (n = 1.92, no absorption) and ilmenite's do not exist in any database opened. Hematite absorption is uncertain by orders of magnitude, so it is modelled as a pure scatterer.

## 5. Key findings from literature, patents and prices

Details and locators are in `research/notes/` (branches A–G) and `research/decision_log.md`.

- **Opacifier size matters more than opacifier identity.** The Mie optimum at 816 °C is 1.5–3 µm (model). In the one direct experiment found, 2.2 µm SiC gave the lowest cold-face temperature of seven sizes from 1.3 to 17.5 µm (a thermography ranking, Jo 2016; a published model disagrees on the optimum). Pigment-grade 0.2–0.3 µm titania or iron oxide is 13–57 times weaker per kilogram (model). A fumed-silica body with only 2 % SiC and 2 % fibre reached 0.092 at 600 °C (measured, Jo 2016), and an unopacified fumed-silica/fibre compact 0.119 at 500 °C (abstract). Blending two opacifiers gives at most a 3 % gain over the better one alone (model, `results/opacifier_blend.csv`), so a blend is only a hedge against one product being badly sized. No prior-art example with iron oxide as the only opacifier and a reported conductivity was found, so the iron-oxide candidates rest on the optical model alone.
- **Silica fume is cheap but thermally limited, and its limit is not known.** Retail white fume is $2.76/kg against $22.50/kg for fumed silica (listings opened 2026-12-08). Pressed fume shows no shrinkage to about 900 °C in a fast dilatometer run, about 1 % at 950 °C and 12 % in 70 min at 1000 °C (measured, Majling 1994). Granules with 12 % fume shrank 5.5 % after 24 h at 900 °C against 1.3–1.8 % without (patent). Pressed fume bodies conducted 1.3–1.6 times more after firing at 700 °C than as made (patent, Microtherm US 6,921,506). Alkali accelerates cristobalite formation.
- **Plain fumed silica is stable to about 800–850 °C** in the literature read (research branch C). The 1000 °C classification of commercial boards is a vendor rating on a "<3 % in 24 h" criterion. About 5 wt % fumed alumina is reported to cut 1000 °C shrinkage roughly threefold, but that rests on a search snippet, an abstract and a patent (weak). Glass fibre lowers the shrinkage onset to 550–750 °C, so hot-zone fibre should be AES, RCF or silica.
- **Non-silica networks are not a counterexample.** Alumina-based microporous board reaches 0.044 at 800 °C at 400–450 kg/m³ (vendor) and fumed-alumina compacts 0.040–0.065 over 200–1000 °C (measured, abstract only), so the same pore physics applies with a higher solid conductivity and a higher price; no retail fumed alumina was found. Calcium-silicate boards are coarse-pored (0.125–0.185 at 800 °C, vendor), and no magnesia- or zirconia-based body below 0.08 at this temperature was found.
- **Precipitated silica is not a cheap substitute.** Room-temperature pressure-dependence measurements give effective pores 3.2–3.5 times larger than fumed silica (half-pressure 198 hPa against 630–686) and a gas–solid coupling factor of 0.96–3.91 against 0.53, which raises the gas term 1.3–3.2 times (measured, KIT and IEA Annex 39). The only retail grade found is a 16 µm anti-caking powder. Model: 0.12 W/(m·K) at 816 °C.
- **Binders.** Alkali silicates, oxychlorides and gypsum are rejected (fluxing, dense necks, corrosive off-gassing); monoaluminium phosphate is deprioritised rather than rejected. The least damaging bond found is a point bond formed in place. In a Nichias patent example, an unopacified body of 90 % fumed silica and 10 % glass fibre at 250 kg/m³, dry-blended with 1–3 parts hydrated lime, pressed, and held at 80 °C and 90 % relative humidity, rose from 0.25 MPa to 0.83–1.03 MPa in 3–6 h. Humidity alone gave 0.40 MPa at 3 h, strength fell once the lime was consumed, and no strength after heating is given. The patent says curing "had no significant effect on thermal conductivity" (figure only). Its claim covers ≤50 nm silica and ≥70 % humidity. Calcium silicate hydrates of this kind dehydrate at 200–700 °C, so the bond may not survive service.
- **Contact necks are thermally expensive.** For binder localised at particle contacts, neck radius scales with the fourth root of binder volume (derived, `research/decision_log.md` D7), so 0.5 vol % binder could multiply solid conduction about fivefold. Strength rises with neck area, conduction with neck radius. The lime-cured candidates are modelled with no neck penalty, on the strength of the patent statement above; §7 shows what happens if that is wrong.
- **Prior art.** Silica-fume substitution, humid lime cure, and every opacifier considered are each individually disclosed (Wacker 1979, Microtherm 1999/2005, Asahi Kasei 2011, Nichias 2009–2010). **Not found** in the documented search: a fume-majority body with conductivity below 0.08 near 800 °C; humid cure applied to silica coarser than 50 nm; a clay-mineral (sepiolite/kaolin) network used as binder and alkali getter in pressed opacified silica. "Not found" is a search result, not a novelty claim, and is not legal advice. The Nichias humid-cure patents appear to be in force to 2030–2032 (Google Patents status, unverified).
- **Prices** (178 listings, 169 opened; before shipping; `research/notes/F_prices.csv`): fumed silica $22.50/kg; white silica fume $2.76/kg (55 lb) or $7.50/kg (10 lb); zircon flour $9.02/kg; red iron oxide $5.51/kg; SiC "1000" grit $11.17–14.33/kg; hydrated lime $1.28–1.54/kg; ceramic fibre blanket $1.17/L by the roll; K-23 class firebrick $2.95/L; loose perlite $0.19/L. No retail price was found for undensified grey silica fume, feed-grade MgO, sepiolite, SiC finer than 1000 grit, or commercial microporous board in US dollars.

## 6. Candidates

Compositions are dry mass per cent. FS = fumed silica, SF = silica fume, ZR = zircon flour, FE = red iron oxide, SC = SiC grit, GF = fibre, CH = hydrated lime. Conductivities are model values in W/(m·K); "conservative" is defined in §4. Costs are raw ingredients per litre of finished body at project-scale retail prices; the fibre is priced as E-glass, and ceramic fibre would add about $0.02/L. Full table with k at 25/200/400/600/700/816 °C: `results/candidate_kT.csv`; all 31 candidates and rejects: `data/candidates.csv`.

| ID | Body | Density | k at 400 °C | k at 816 °C | Envelope | Conservative | $/L | Against 0.08 |
|---|---|---|---|---|---|---|---|---|
| P1z | 62 FS / 35 ZR / 3 GF, dry-pressed | 320 | 0.035 | **0.052** | 0.044–0.061 | 0.061 | 5.54 | model pass, central and conservative |
| P1f | 67 FS / 30 FE / 3 GF | 320 | 0.038 | 0.054 | 0.046–0.063 | 0.063 | 5.42 | model pass; depends on iron oxide size |
| P1 | 75 FS / 22 SC / 3 GF | 300 | 0.032 | 0.066 | 0.055–0.083 | 0.083 | 5.94 | model pass at central only; limited by coarse retail SiC |
| **T1** | 40 SF / 30 FS / 25 ZR / 3 GF / 2 CH, humid-cured | 400 | 0.039 | **0.058** | 0.052–0.065 | 0.071 | 4.14 | model pass, central and conservative |
| **T2** | 55 SF / 18 FS / 22 FE / 3 GF / 2 CH | 450 | 0.043 | **0.058** | 0.055–0.065 | 0.072 | 3.16 | model pass; depends on iron oxide size |
| T3 | 55 SF / 18 FS / 22 SC / 3 GF / 2 CH | 450 | 0.041 | 0.065 | 0.060–0.074 | 0.079 | 3.83 | model pass, thin margin |
| S1 | 70 SF / 5 FS / 20 ZR / 3 GF / 2 CH | 550 | 0.051 | 0.071 | 0.067–0.081 | 0.099 | 2.81 | model central pass; patent-anchored estimate misses |
| S2 | 73 SF / 22 FE / 3 GF / 2 CH (no fumed silica) | 600 | 0.056 | 0.074 | 0.071–0.086 | 0.103 | 2.09 | model central pass; patent-anchored estimate misses |
| S3 | 76 SF / 22 FE / 2 GF, tamped loose fill | 380 | 0.052 | 0.075 | 0.072–0.096 | 0.105 | 1.31 | model central pass; patent-anchored estimate misses |
| R1 | 60 SF / 10 FS / 20 ZR / 4 GF / 6 CH, damp-rammed "cement" | 600 | 0.076 | 0.099 | 0.095–0.114 | 0.188 | 3.66 | **miss** |
| G1 | crushed T1 granules, poured | 400 | 0.063 | 0.092 | 0.068–0.124 | 0.124 | 4.14 | miss |
| X1 | 75 precipitated silica / 22 SC / 3 GF | 300 | 0.078 | 0.124 | 0.088–0.184 | 0.184 | 2.12 | miss |

**Why the all-fume bodies are demoted.** Microtherm's patent US 6,921,506 tabulates pressed fume bodies at 600–700 kg/m³: 0.064–0.078 at 400 °C as made, and 0.089–0.105 at 400 °C after firing at 700 °C (patent; compositions not in our notes). The model gives 0.056 for S2 at 400 °C, so the reported values are 1.14–1.39 times the model as made and 1.59–1.87 times after firing. Carrying those ratios to 816 °C (assumed temperature-independent) gives S1–S3 0.081–0.105 as made and 0.112–0.141 after 700 °C service (`results/candidate_kT.csv`). Two independent patent datasets now say the model is optimistic for fume-rich bodies, and the gap grows with fume share.

**A second estimate for the tri-modal bodies** that does not rely on the gas and solid parts of the model: start from the patent's 0.0851 at 800 °C for a 75 % fume-share body with 16 % of 1 µm zircon, and add only the modelled change in radiation from using more, better-sized opacifier. Result **0.069–0.074** (`models/audit.py`; a patent value plus a model difference). This agrees with the conservative column, not the central one.

A grid scan of 1,290 compositions (`results/candidates_scan.csv`, `results/pareto.png`) puts the cheapest compositions that pass conservatively at 60–75 % fume share with 25–40 % iron oxide at 360–450 kg/m³: 0.054–0.057 central, 0.067–0.071 conservative, $3.0–3.2/L. That is the T2 neighbourhood. The number of rows scanned is not evidence.

### Thermal stability (model, `results/stability_sinter.csv`)

Viscous-sintering screening, calibrated separately on fumed-silica boards (vendor upper bound: <3 % in 24 h at 1000 °C) and on pressed silica fume (measured: 12 % in 70 min at 1000 °C). Activation energy 322 kJ/mol (measured for nanoporous silica, Woignier 2019) to 600 kJ/mol (assumed upper end):

| Silica | Hours to 2 % linear shrinkage at 700 °C | 750 °C | 816 °C | 850 °C | Temperature for 2 % in 1000 h |
|---|---|---|---|---|---|
| Fumed silica board | >10⁵ | 27,000–1.7×10⁷ | 2,700–230,000 | 930–31,000 | 848–913 °C |
| Silica fume compact | 2,300–7.5×10⁶ | 330–200,000 | **33–2,800** | 11–380 | **721–833 °C** |

Reading: silica fume at an 816 °C hot face would reach the 2 % limit in tens to a few thousand hours at temperature. Caveats: the fume calibration point (12 % shrinkage) lies outside the range where the initial-stage sintering law is valid; the fumed-silica calibration is a vendor upper bound; crystallisation to cristobalite is not modelled; and shrinkage is not the only failure, because the patent above shows conductivity rising 1.3–1.6 times after firing at 700 °C.

Temperature limits implied (project estimates, not ratings):

- Fume-bearing bodies: **unknown**. A 600 °C limit on the hot side of any fume-bearing layer is used below as a screening assumption only; there are no data between room temperature and 700 °C.
- Plain fumed-silica bodies: about 800–850 °C from the literature, so an 816 °C hot face is near the limit for retail fumed silica; commercial boards carry a 1000 °C vendor classification.
- 1200 °C needs alumina-based microporous material (vendor 0.044 at 800 °C; no retail fumed-alumina price found); nothing here is credible at 1400 °C.
- SiC opacifier: surface oxidation starts at about 840 °C (0.37 µm) to 1040 °C (48 µm) on a heating ramp in oxygen (graph reading), and other sources report slow oxidation from 500–850 °C, so long-term opacification by SiC at a hot face is unknown.

### Setting, drying and first heating

Dry-pressed bodies are handleable when they leave the die (estimated; commercial unfired analogues 0.12–0.44 MPa, vendor). The humid lime cure takes 3–6 h plus drying (patent example on fumed silica; untested with fume). There is no mixing water, so the steam-pressure screening (`models/moisture.py`) gives 3–58 kPa peak overpressure for 2 % adsorbed water, against 700–4,000 kPa for a dense wet castable (model). Hardened microporous boards took up 5–19 wt % water at 30 °C and 93 % relative humidity in two patents, and one unperforated board holding 11 % burst when heated fast; the model's 12 % case gives 15–215 kPa. "Ready for a controlled first heating within 24 h" is therefore plausible only for a body dried and kept dry, **is unverified, and no safe schedule is claimed**.

## 7. Adversarial audit

**Most favourable result (T1/T2 at 0.058).** `results/audit_sensitivity.csv` perturbs the central prediction; values at or above 0.08 are in bold.

| Perturbation | P1z | T1 | T2 | S2 |
|---|---|---|---|---|
| Baseline | 0.052 | 0.058 | 0.058 | 0.074 |
| Opacifier efficiency 0.5 | 0.061 | 0.065 | 0.064 | 0.078 |
| Opacifier 0.3 µm (pigment grade) | **0.159** | **0.135** | **0.115** | **0.114** |
| Opacifier 0.7 µm | **0.0801** | 0.079 | 0.067 | 0.0799 |
| Opacifier 10 µm | **0.110** | **0.104** | **0.103** | **0.106** |
| Bond necks ×2 solid conduction | 0.061 | 0.072 | 0.076 | **0.104** |
| Bond necks ×3 | 0.071 | **0.086** | **0.094** | **0.134** |
| Bond necks ×5 (the D7 estimate for 0.5 vol % binder at contacts) | **0.090** | **0.115** | **0.130** | **0.194** |
| Fume correction ×1.23 | — | 0.071 | 0.072 | **0.091** |
| ×1.23 and efficiency 0.5 | — | **0.080** | 0.079 | **0.096** |
| ×1.23 and necks ×2 | — | **0.088** | **0.094** | **0.127** |
| All-fume patent anchor, as made (×1.39) | — | — | — | **0.103** |
| All-fume patent anchor, after 700 °C (×1.59–1.87) | — | — | — | **0.117–0.138** |
| All adverse assumptions at once | **0.105** | **0.128** | **0.119** | **0.172** |
| Thermal accommodation 0.4 (favourable) | 0.040 | 0.044 | 0.044 | 0.056 |

Conclusions:

- Every candidate fails if its opacifier is pigment-fine (0.3 µm) or coarse (10 µm). The window is roughly 0.7–5 µm, and no retail listing opened states a particle-size distribution. This is the largest single risk and the cheapest to test.
- T1 and T2 pass with the 1.23 correction alone. Combined with halved opacifier efficiency, T1 lands on 0.080 and T2 at 0.079; combined with doubled bond necks, both miss. Both also miss without the correction if the lime bond triples solid conduction. The lime-free versions avoid the neck risk and take on a strength risk instead.
- P1z (no fume, no lime) fails only on opacifier size or the largest neck case, which does not apply to an unbonded body.
- S2 fails under most of the adverse assumptions, including both patent anchors.
- No candidate survives all adverse assumptions together.

**Strongest contrary evidence.**

- Pressed all-fume bodies measured 0.064–0.078 at 400 °C as made and 0.089–0.105 after firing at 700 °C (patent, Microtherm), 1.14–1.87 times this model.
- The only reported value for a fume-majority body near 800 °C is above the target (0.0851, patent, Asahi Kasei). The same patent states, in machine translation, that comparative bodies of 100 % 80 nm silica and of 100 % 320 nm silica "could not be moulded soundly". The patent does not say where its 150 nm silica came from.
- Lightly sintered, unopacified pressed fume measured 0.071–0.075 W/(m·K) at room temperature (Majling 1994), about 2.6 times my model for an unsintered, unopacified fume body of the same density (0.028). Sinter necks explain it, and they are what a fume body would grow in service.
- A research-branch estimate for an opacified pure-fume body is 0.09–0.13 at 816 °C (low confidence).
- Fume in granules more than tripled 900 °C shrinkage (patent).
- If the D7 neck estimate applies to the lime bond, every lime-cured candidate misses.

**Cheapest sourcing scenario.** At opened retail prices the floor is S3 at $1.31/L of consumed ingredients. What a builder would actually pay is higher, because powders come in fixed packages (`models/cost_scenarios.py`, `results/cost_scenarios.csv`; 10 % processing loss assumed; before shipping):

| Candidate | Package outlay for 10 L | for 50 L | Consumed $/L at retail | Hypothetical bulk (fume $0.40/kg, opacifier $1.50/kg) | Hypothetical free fume and $1/kg opacifier |
|---|---|---|---|---|---|
| P1z | $144 | $355 | 6.12 | 5.19 | 5.13 |
| T1 | $178 | $411 | 4.58 | 3.34 | 3.21 |
| T2 | $143 | $316 | 3.51 | 2.43 | 2.26 |
| S2 | $148 | $226 | 2.33 | 0.61 | 0.35 |
| S3 | $73 | $155 | 1.46 | 0.34 | 0.17 |

The hypothetical columns are not verified supply: no bulk quote or free source was obtained. Only one cell is below $0.25/L, the loose fill S3 with free fume and $1/kg opacifier, and S3 is not expected to meet the conductivity target. The stretch cost is therefore classified **failed at verified prices, and not jointly reachable with the conductivity target by anything found**. Labour is not costed: 50 L is about 76 tiles of 230 × 115 × 25 mm, each needing about 5 tonnes-force at 2 MPa (derived), plus a few kilowatt-hours for the humid cure (estimated).

Per unit of thermal resistance at 816 °C mean (`results/cost_per_resistance.csv`, $ per m² per m²K/W, central to conservative): loose perlite 50, S3 99–137, S2 154–214, T2 184–226, fibre blanket 230, T1 238–292, P1z 286–340, K-23 firebrick 590. Loose perlite is cheaper per unit resistance than anything here but needs 3.5–5 times the thickness.

## 8. Best homogeneous cement versus best wall system

- **Best homogeneous cement-like material designed here: R1** (damp-rammed fume/fumed-silica/zircon with 6 % lime). Model 0.10 W/(m·K) at 816 °C mean, 0.19 with pessimistic necks. It **misses** 0.08. At the central value it would conduct half as much as K-23 firebrick; at the pessimistic value it is no better. It is untested, and how much of the fine pore structure survives wetting and drying is an assumption of the model.
- **Best wall system** (816 °C hot face, 25 °C room, free convection plus radiation outside; `results/wall_systems.csv`). Basis: P1z and T1 at their central model values; S2 and S3 at central × 1.39; controls from vendor data.

| Wall | Thickness mm | Heat loss W/m² | Outer face °C | Hot side of fume layer °C | Loss vs 114 mm K-23 |
|---|---|---|---|---|---|
| 114 mm K-23 firebrick (control) | 114 | 984 | 99 | — | 1.00 |
| 76 mm fibre blanket (control) | 76 | 966 | 98 | — | 0.98 |
| 50 mm P1z fumed-silica tile | 50 | 552 | 73 | — | 0.56 |
| 19 mm P1z + 40 mm T1 | 59 | 507 | 70 | 612 | 0.52 |
| 64 mm K-23 hot face + 25 mm T1 | 89 | 717 | 83 | 570 | 0.73 |
| 19 mm P1z + 40 mm S2 | 59 | 742 | 85 | 502 | 0.75 |
| 38 mm blanket + 75 mm S3 tamped fill | 113 | 581 | 75 | 691 (above the screening limit) | 0.59 |
| 50 mm T1 alone | 50 | 616 | 77 | 816 (above the screening limit) | 0.63 |
| 13 mm blanket + 150 mm loose perlite | 163 | 613 | 77 | — | 0.62 |

Cheapest wall for a fixed heat loss of 600 W/m² with every fume-bearing layer kept at or below the 600 °C screening limit (`models/wall_opt.py`, `results/wall_optimum.csv`; model, ingredient cost per m² of wall):

| Wall | Thickness mm | $/m² |
|---|---|---|
| Loose perlite alone | 171 | 33 |
| Fibre blanket alone | 124 | 145 |
| 64 mm blanket + 55 mm S3 tamped fume fill | 119 | 147 |
| 19 mm P1z tile + 54 mm S3 tamped fume fill | 73 | 176 |
| 64 mm blanket + 31 mm T1 tile | 95 | 201 |
| 19 mm P1z tile + 30 mm T1 tile | 49 | 230 |
| P1z tile alone | 46 | 254 |
| K-23 firebrick alone | 191 | 563 |

Reading: on these assumptions a fume core behind fibre blanket saves almost nothing over blanket alone, so the all-fume bodies have little practical value even as backup. The thin walls are where the powder bodies earn their place: about 50 mm of fumed-silica tile, alone or with a tri-modal backing that trims about 10 % off the cost, does the job of 190 mm of firebrick or 125 mm of blanket. Loose perlite is far cheaper than any of them whenever 170 mm of wall is acceptable.

These are system results at a wall mean near 450 °C, not material-level passes at 816 °C mean. The powder walls also store far less heat: 50 mm of T1 is about 20 kg per m² of wall against 58 kg for 114 mm of K-23 firebrick (derived from densities), which shortens heat-up; transient behaviour was not modelled. The powder bodies need a facing in any case because they are friable and some opacifiers conduct electricity.

## 9. Requirement-by-requirement classification

| Requirement | Lead candidates T1/T2 | Performance reference P1z | All-fume S1–S3 | Cement R1 |
|---|---|---|---|---|
| k < 0.08 at 816 °C mean | provisional: model 0.058, anchored estimates 0.069–0.074; not checked above 600 °C | supported by modelling and by vendor data for the material class | not expected: patent-anchored 0.08–0.14 | failed (model) |
| 816 °C operation | unknown: fume limit unknown; needs a hot layer | provisional: near the limit for plain fumed silica; vendor class rated higher | unknown, same as T1 | unknown |
| Handleable ≤24 h | provisional (analogues only) | provisional | S3 not applicable (fill); S1/S2 unknown (moulding doubt) | unknown |
| Ready for controlled first heating ≤24 h | provisional (no mixing water; screening model) | provisional | provisional | unknown, unlikely |
| No external firing ≥700 °C | demonstrated by process definition | same | same | same |
| No CAC | demonstrated by formulation | same | same | same |
| Hobbyist-accessible ingredients | provisional: listings opened, but the retail white fume is a different grade from the literature's and its data sheets disagree; shipping unknown | demonstrated for listings opened; shipping unknown | provisional, as T1 | provisional, as T1 |
| Cost stretch <$0.25/L | failed at verified prices ($3.2–4.1/L) | failed ($5.5/L) | failed ($1.3–2.8/L) | failed |
| Strength ≥0.3 MPa | unknown (patent analogue 0.8–1.0 MPa after cure, on fumed silica) | unknown (vendor class 0.12–0.44 MPa) | unknown | unknown |
| Shrinkage <2 %, 10-cycle retention | unknown | supported by vendor data for the class | unknown | unknown |
| Electrical compatibility | unknown; facing required | unknown | unknown | unknown |

Nothing is classified "demonstrated in directly relevant measurements" for conductivity, strength or stability, because no measurement of these compositions exists.

## 10. Audit of the earlier conversation's leads

| Lead | Finding |
|---|---|
| White cement / fumed silica / SiC, ~0.038 at 800 °C, 7.54 % shrinkage | Located: Luo et al. 2019, doi:10.1016/j.conbuildmat.2019.02.032. Abstract values confirmed (0.033 at 25 °C, 0.038 at 800 °C, 7.54 % after 30 min at 800 °C, four-day casting). Full text paywalled, so the temperature basis and method of the 800 °C value are unverified. It is the one cast, cement-set body found with a reported value below 0.08; it fails the shrinkage and 24 h requirements and is built on fumed silica, so it is not cheap. Parked (N10). |
| Microporous granules ~0.064 at 800 °C | Verified on the Promat FREEFLOW-1000R datasheet: 0.064 at 800 °C mean at 240 kg/m³ vibration-filled tap density, <0.5 % shrinkage after 24 h at 800 °C (vendor). |
| US5900382A silica sol / phosphate / MgO binder | Read from the patent text extract (source B01): 0.1–0.5 wt % MgO or Mg(OH)₂ gels the sol in 3–10 min. It is a binder for dense refractory aggregate; no low-conductivity body is disclosed. A sol-bound body is a wet route and inherits R1's problems. |
| MgO activation of silica sol | Confirmed at 0.03–0.5 % MgO (branch B). Useful only if a wet route were viable. |
| Al–Si stabilisation of silica | Weakly supported: about 5 wt % fumed or nano alumina is reported to cut 1000 °C shrinkage of fumed-silica bodies roughly threefold (snippet, abstract and patent). No retail fumed-alumina price found. |
| Perlite / fumed silica, waterglass aerogel, rice-husk ash, diatomite | Room-temperature values do not transfer: large pores conduct like free air at 816 °C. Rejected as homogeneous answers (N01). |
| Agricultural MgO, pigments, waste desiccants | No retail feed-grade MgO price found; pigment-grade oxides are too fine to opacify; silica-gel cat litter is $6–8/kg in millimetre grains; it would need milling and was not evaluated further. |
| Earlier pore and radiation models | Rebuilt from units with tests (`tests/`); no number from the earlier conversation is used. |

## 11. Limits of this study

- No experiment, purchase or laboratory measurement was made. No formulation is validated, rated or safe to fire on this evidence.
- The model is calibrated on vendor datasheets, not independent measurements. Its held-out check has one point near 800 °C, which it missed.
- Two patent datasets indicate the model is optimistic for fume-bearing bodies; the corrections used for that are ratios taken from single sources.
- Several primary papers on opacified fumed silica were paywalled and are represented only by secondary quotations (list in `research/notes/D_radiation.md` §g).
- Optical constants are room-temperature; zircon's are assumed.
- Retail particle sizes (iron oxide, zircon flour, SiC grit, white fume) and the white fume's surface area and alkali content are unverified. One retail fume's safety data sheet lists its silica under the quartz CAS number while its data sheet says amorphous.
- Shipping costs and Cincinnati stock were not determined.
- Patent status and freedom to operate were not assessed.

## 12. Reproducing the results

```
cd refractory-research
python3 -m pip install -r requirements.txt     # numpy, scipy, matplotlib, pyyaml, pytest
bash run_all.sh                                # tests + every model + tables (several minutes)
```

Environment used: Python 3.13.18, numpy 2.5.3, scipy 1.18.1, matplotlib 3.11.2, PyYAML 6.0.3, pytest 9.1.1 (`environment.txt`). Index of outputs: `INDEX.md`.

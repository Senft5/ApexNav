# H: Independent skeptical review (branch H)

Status: in progress (2026-12-08). Numbered objections follow; each with its calculation or source.

All calculations are reproducible with read-only Python against `models/` (run from `refractory-research/`; nothing written to `results/` or `data/`). "Model" = Phase I `models/body.py` variant A unless stated.

## Part 1. Transferability of the Phase I thermal model

### 1. The x1.23 "fume correction" is not identifiable as a fume-share effect: the E44 gap is either a radiation miss (then P1z fails too) or in-test sintering (then every fume body degrades in service). Both are worse for Phase I than the rule it used (MOST DAMAGING)
- E44 Ex5 (580 kg/m3, 21 % 14 nm + 63 % 150 nm silica + 16 % 1 um zircon): model at 30 C = 0.0322 vs reported 0.0275 (model +17 % HIGH); model at 800 C = 0.0693 vs reported 0.0851 (model -18.5 % LOW) (`results/validation_heldout.csv`, reproduced).
- A gas or solid error would show at 30 C in the same sign; the room-temperature point says gas+solid are, if anything, over-predicted. Only the T^3 term can switch sign. Model parts at 800 C: solid 0.0268, gas 0.0157, rad 0.0269 (e_R = 24.0 m2/kg).
- Solving for the opacifier efficiency that reproduces 0.0851: eta = 0.33 with model gas+solid as is; eta = 0.25 if gas+solid are scaled by the 30 C ratio (0.85). Phase I's envelope is eta 0.5-1.0 and its baseline 0.75. Equivalent effective e_R of the body 13-15 m2/kg instead of 24.
- Applied at 816 C (eta 0.33 / 0.25): P1z 0.074 / 0.085; P1f 0.074 / 0.083; T1 0.075 / 0.083; T2 0.071 / 0.077; T3 0.084 / 0.092; S1 0.084 / 0.090; P1 0.103 / 0.120.
- Alternative (b), found after re-opening E44 (H02): the 800 C value is a guarded-hot-plate measurement (JIS A 1421-1) on 20 mm discs, i.e. the fume-rich body sat for hours near 800 C during the test. E03 (item 4) shows a fume body's solid term roughly doubles in 30 min at 700 C. The E44 gap is 0.0158 W/(m.K) = x1.59 on the modelled solid term (0.0268), the same size as E03's x1.7-1.9. So in-test neck growth explains the gap equally well, and it also does not show at 30 C (measured before heating). Under (b), T1 (solid 0.0144) gains +0.009-0.013 and S2 (solid 0.0299) +0.018-0.027 at 816 C, before any radiation correction.
- The single datum cannot separate (a) from (b). Under (a):
- Consequence under (a): the "performance reference" P1z, which Phase I says "fails only on opacifier size", fails at the E44-implied efficiency. The x1.23 should be a radiation-term correction applied to all zircon bodies, not a total-k multiplier applied only to fume-majority bodies. Recommendation: replace the fume-share rule by an opacifier-efficiency range of 0.25-1.0 (or more; see 2) and re-rank.

### 2. The radiation model cannot reproduce its own calibration boards; radiation is uncertain by a factor 2-3 in BOTH directions, which the 0.5-1.0 envelope does not cover
- `models/calibrate.py` fits one grey e_R = 107 m2/kg shared by three Promat boards. Refitting with e_R held fixed (A, c_D free; read-only): e_R 40 -> RMSE 0.0067 (max error 0.0129); 50 -> 0.0045; 75 -> 0.0017; 107 -> 0.00048; 150 -> 0.0011 W/(m.K). The 12 points demand e_R ~ 75-150 under this gas/solid form.
- The Mie route used for every candidate gives 31-50 m2/kg for 20-35 % opacifier (`results/opacifier_rosseland.csv`; P1 30.7, T1 42.6, P1z 48.4). So the model is internally inconsistent: commercial boards imply Mie is 2-3x pessimistic; E44 implies Mie (x0.75) is 3-4x optimistic. Dispersion/processing, not opacifier identity, controls this, and a hobbyist dry-mix is unlikely to match Promat's high-shear coating.
- Also: A_solid and c_D were fitted jointly with e_R = 107, so they are conditional on it; using them with a different (Mie) radiation term is a mixed parameterisation never tested on any single body above 600 C.

### 3. c_D is exactly degenerate with the accommodation coefficient; the "accommodation 0.4 (favourable)" audit row is double counting
- Refit with alpha = 1.0 / 0.5 / 0.3 gives c_D = 3.86 / 11.58 / 21.9 with identical A, e_R and RMSE (0.000477) to 10 significant figures. In Kaganer form Kn*beta ~ (2-alpha)/(alpha*D), so c_D only measures the combination.
- Varying alpha at prediction time with c_D frozen (audit row "thermal accommodation 0.4": T1 0.044) is not a physical case; it should be deleted. Also c_D = 3.86 is not a pore-size factor: it encodes fumed silica's aggregate geometry (BET counts intra-aggregate surface that bounds no transport pore). For smooth fume spheres BET is the true pore-wall area, so c_D ~ 1-1.5 might apply; transferring 3.86 to fume packings is unfounded in either direction.

## Part 2. Primary-source re-check of the anchors (task 2)

### 4. E03 (Microtherm US 6,921,506 B1) re-opened: Phase I applied it to the wrong body, and missed that the damage happens in 30 minutes
Source H01 (Google Patents full text, opened 2026-12-08). The compositions Phase I said were "not in our notes" are in Examples 4-11:
- Ex4: 98 % volatilised silica (VAW, 0.8-2 % C) + 2 % E-glass, 700 kg/m3: unfired 0.058 / 0.074 at 200 / 400 C "(mean)"; after the discs were fired **30 min at 700 C**: 0.081 / 0.105. Ex5 (88 fume / 2 glass / 10 rutile, 700): 0.056 / 0.064 unfired, 0.076 / 0.089 fired. Ex6-11 (discs 600 kg/m3, unfired): 0.048-0.062 / 0.065-0.078. Measurement method not stated.
- Flexural strength of Ex4 blocks after 10 min at each step: unfired 480, 400 C 480, 500 C 600, **600 C 1450**, 700 C 1950, 800 C 3200 kN/m2.
- Phase I modelled these with its own S2 (22 % iron oxide, 2 % lime, 600 kg/m3) instead of the actual bodies. Modelling the actual compositions (read-only): unfired ratios reported/model = 1.13 / 1.07 (Ex4), 1.12 / 1.07 (Ex5), 1.14 / 1.07 (Ex6), 1.10 / 1.11 (Ex8), 1.18 / 1.06 (Ex9). So the model is only 6-18 % low for unfired fume bodies; the Phase I "x1.14-1.39 unfired anchor" is an artefact (it divides an unopacified body's k by an opacified body's model). This partly REHABILITATES unfired fume bodies.
- But firing for 30 min at 700 C adds +0.020 to +0.031 W/(m.K) in absolute terms (Ex4: +0.023 at 200 C, +0.031 at 400 C; Ex5: +0.020, +0.025). The modelled solid term of Ex4 is 0.030-0.033, so 30 min at 700 C roughly doubles solid conduction (x1.7-1.9). Strength x4 at 700 C is consistent: strength ~ a^2, conduction ~ a, sqrt(4) = 2.
- The correction should be ADDITIVE to the solid term (about +0.02-0.03 W/(m.K), larger at 816 C by f_T), not a 1.59-1.87 ratio of total k "assumed temperature-independent".
- The Phase I sintering screen (`results/stability_sinter.csv`) gives 2,300-7.5e6 h to 2 % shrinkage at 700 C for fume. Initial-stage geometry gives linear shrinkage = (x/R)^2/4, so doubling a JKR contact (x/R 0.05 -> 0.10) needs only 0.25 % shrinkage, i.e. >= 290 h at 700 C in that model. E03 shows it in 0.5 h: the screen is at least ~600x too slow at 700 C (E = 322 kJ/mol; far more for higher E). Strength already triples after cumulative 30 min at <= 600 C, so the "600 C screening limit" for fume layers is not supported either; onset is 500-600 C for this ferrosilicon fume (0.8-2 % C, alkali not stated).
- Caveats: applicant data; carbon burn-out could remove some opacification, but at 200 C radiation is ~0.004 of 0.058, so it cannot explain +0.023. The retail white (zirconia-process) fume has different impurities; its behaviour is unknown, not better by assumption.
- Recommendation: replace the "hours to 2 % shrinkage" criterion by a neck-growth/conductivity criterion; treat any fume-bearing layer as degraded (+0.02-0.03 solid) above ~550 C until measured.

### 5. E08 (Wacker US 4,985,163) Ex12 re-opened: it is a HEAT-TREATED fume-majority body, and it contradicts item 4 for blends
Source H03 (opened full). Ex12 verbatim: 45.4 g "SiO2-filler N" (ferrosilicon/silicon filter dust, BET 10-20 m2/g, SiO2 84-92 %, free C 1-6 %, Fe2O3 0.9-6 %, CaO 0.7-3.2 %, MgO 1.2-2.5 %) + 19.4 g co-agglomerate (pyrogenic silica with 34 % ilmenite) + 7.2 g mineral fibre; 0.38 g/cm3; "heated for 2 hours in a chamber oven to 750 C"; "0.039 W/K m at 300 C" (mean basis not stated). Phase I's reading of the composition is correct.
- Phase I used this point as an ordinary held-out point (model 0.0397, +1.9 %). It is actually the only measured heat-treated fume-majority blend, and it shows NO post-firing excess at 300 C, whereas E03 Ex4/5 (fume without pyrogenic silica, 700 kg/m3) gain +0.02-0.03 after 30 min at 700 C.
- Candidate explanation (hypothesis, testable): pyrogenic silica coating the fume spheres keeps fume-fume contacts apart, and pyrogenic silica's own network does not coarsen much at 750 C for 2 h. Density also differs (380 vs 700 kg/m3). Quantitatively: if E03's x1.8 solid rise applied to E08 Ex12 (model solid 0.0116), it would read ~0.049, not 0.039.
- Consequence: the evidence for "fume degrades on firing" is real for all-fume bodies (S1-S3 family) and NOT established for fume/pyrogenic blends (T1/T2 family). This is the single most decision-relevant measurement: k at 300-400 C of a T1-type disc before and after 2 h at 750 C, beside an all-fume disc.

### 6. E13 (Nichias US 9,982,831 B2) re-opened: the "no significant effect" sentence is about a different example than Phase I says, and it cannot transfer to fume
Source H04 (opened full, both halves). Verbatim, Example 2: "a significant change in the thermal conductivity depending on whether or not curing was carried out was not found." Example 2 is 75 % silica fine particles (claim: <= 50 nm) / 5 % glass fibre / 20 % SiC, 0-10 parts Ca(OH)2, 240-300 kg/m3, cured 8 h at 80 C/90 % RH, k measured at 200/400/600 C by a cyclic heat (transient) method; values only in FIG. 7 (not in text). The strength data (0.25 MPa uncured, "increased remarkably") are from Example 1 (90 silica / 10 glass fibre, unopacified).
- Phase I (REPORT section 5, D8) attaches the conductivity sentence to the unopacified 90/10 body and paraphrases it as "had no significant effect". Both are inaccurate: it is the SiC body, and it compares cured with uncured (lime present in both), so it says nothing about lime vs no lime.
- No strength after heating and no k above 600 C. The 600 C measurement itself would already have dehydrated the C-S-H (200-700 C), so even "cured = uncured" at 600 C may simply mean the bond had gone.
- Why D7 and E13 can both be right: in fumed silica the solid path is limited by flame-sintered intra-aggregate necks (already large) and by aggregate-aggregate contacts, both 5-50 nm scale; a lime bond adds contacts where the network is not bottlenecked. In a fume packing (discrete 150 nm spheres, JKR a/R ~ 0.05 from `models/solid.py`) the inter-sphere contact IS the bottleneck, so the D7 algebra applies. D7 check: ring volume pi a^4/(2R) per contact is correct; (a/R)^4 = 16 phi_b/(3 N_c) is correct. But Phase I's 0.5 vol % example understates T1: 2 wt % Ca(OH)2 (2240 kg/m3) is ~2 vol % of solids before reaction, and C-S-H occupies more volume than the lime consumed. With phi_b = 2 %, N_c = 6: a/R = 0.37, i.e. x7 the JKR contact, if bond went to contacts. If it stays near the 5 um lime grains (likely in a dry-pressed humid cure), most fume contacts are untouched and the penalty is small. The geometry of the bond, not its amount, decides; nothing in the record measures it.
- Recommendation: treat the lime cure's k penalty as unknown in [x1, x7] on the solid term for fume bodies; measure k before/after cure at 400 C on the same disc.

## Part 3. Independent bounds at 816 C mean, 1 atm air (task 3)

### 7. Bounds by pore class, with my own arithmetic
Inputs (stated): k_air(1089 K) = 0.0708 W/(m.K), mean free path 316 nm (`models/air.py`, NIST data). Kaganer gas term, alpha = 1 (alpha = 0.8 values in brackets): k_g = 0.0098 (0.0069) at 150 nm; 0.0125 (0.0089) at 200 nm; 0.0173 (0.0125) at 300 nm; 0.0248 at 500 nm; 0.0367 (0.0296) at 1 um; 0.0483 at 2 um; 0.0541 (0.0483) at 3 um; 0.0648 at 10 um. k_rad = 16 sigma T^3 /(3 e rho) = 390.6/(e rho). Solid: Phase I fumed-silica law 0.0057 (rho/300)^1.8 x 1.44 (optimistic for any coarser or bonded matrix). Two gas mixing rules: Phase I's parallel (porosity x k_g) and the rigorous Wiener lower bound for any two-phase geometry with k_solid >= k_gas (gas+solid >= k_g). Minimum over density 100-900 kg/m3 (script: /tmp scratch `bounds.py`, reproduced in the table):

| Pore class | e = 25 m2/kg | e = 50 | e = 100 |
|---|---|---|---|
| (i) continuum (>= 30 um) | 0.107-0.123 | 0.092-0.104 | 0.082-0.092 |
| (ii) 3 um | 0.095-0.106 | 0.078-0.087 | 0.068-0.075 |
| (ii) 1 um | 0.081-0.088 | 0.064-0.070 | 0.053-0.058 |
| (iii) 300 nm | 0.066-0.069 | 0.048-0.050 | 0.036-0.038 |
| (iii) 150 nm | 0.060-0.062 | 0.041-0.043 | 0.030-0.031 |
(first number parallel rule, second Wiener; optimum density 290-550 kg/m3)

- (i) Rigorous: gas+solid >= 0.0708 for ANY geometry (Wiener bound; holds for closed cells, laminates and foams alike as long as each solid conducts better than air, which every mineral does). Below 0.08 needs e*rho > 43,400 m2/m3 AND zero excess solid; realistic floor 0.09-0.10. This class is closed in air; the protocol's challenge "still air is not a universal bound" fails for isotropic AND anisotropic continuum-pore bodies in air (only Knudsen, gas change or pressure reduction escape it).
- (ii) 1 um pores pass with e >= ~35 m2/kg; 3 um pores need e >= 60-100 m2/kg (hard; commercial-board class). So "1-3 um" is really "1-1.5 um", and only with good opacification.
- (iii) 150-300 nm pores pass even at e = 25 m2/kg, with 0.01-0.03 margin to absorb neck growth.

### 8. Cost floors: opacifier price, not the matrix, sets the $0.25/L stretch; but Phase I's design space missed a ~3x cheaper corner
- Pore size tied to density through D = c_D x 4(1/rho - 1/rho_s)/S (opacifier dilutes S), opacifier = 2 um hematite (Mie 228 m2/kg at 1089 K, `results/opacifier_rosseland.csv`) x efficiency eta, matrix grey 4 m2/kg, grey summation (optimistic vs Rosseland). Cheapest composition under 0.08 (script `bounds2.py`, scratch):
  - Silica fume ($2.76/kg, 20 m2/g assumed): c_D = 1: $0.59-1.31/L (retail $5.51/kg opacifier, eta 0.75-0.25); c_D = 3.86: $0.93/L (eta 0.75), $1.31/L (eta 0.5), none at eta 0.25 (k_min 0.086).
  - Kaolin ($1.32/kg, 24 m2/g ASSUMED): c_D = 1: $0.47-1.06/L; c_D = 3.86: $0.74-1.04/L, none at eta 0.25.
  - Fumed silica ($22.50/kg): $1.2-3.0/L.
  - Hypothetical $1.50/kg opacifier: $0.19-0.60/L. The $0.25/L stretch is reachable in this screen ONLY with opacifier <= ~$1.5/kg AND eta >= 0.5 AND c_D ~ 1; at verified retail opacifier prices the floor is ~$0.5/L for any matrix.
- Checked with Phase I's own `Mix` (Rosseland, c_D 3.86): loose fume fills 76-38 % SF / 22-60 % red iron oxide (2 um) / 2 % fibre at 250-380 kg/m3 model at 0.069-0.083 (variant A) for $0.86-1.71/L; e.g. 50 % FE, 300 kg/m3: 0.0716, $1.27/L; 35 % FE, 250 kg/m3: 0.0767, $0.95/L. Phase I never evaluated this corner: `models/candidates.py` forces rho >= 240 + 200 x_SF (a pressed-tile mouldability rule) and w_op <= 0.40, although the user amendment admits contained fills.
- BUT the variant-B upper envelope for these fills is 0.10-0.12 (the A/B gas-coupling ambiguity is largest for coarse fume pores), so the model cannot rank them; they need the same measurement as everything else. Opacifier efficiency in a loose, unmilled fill is unknown and probably at the low end.

### 9. The headline target rewards the wrong quantity for the stated kiln
- At an 816 C hot face the layer's mean is ~420-450 C; the material-level "k at 816 C mean" only matters for a hot face of ~1100-1300 C. For an 816 C kiln the decision metric is integral k dT / dT across the layer, i.e. $ per unit wall resistance. Phase I's own table (`results/cost_per_resistance.csv`) ranks loose perlite ($50 per m2 per m2K/W) 2-6x better than every candidate ($99-340), and `results/wall_optimum.csv` gives perlite $33/m2 vs $145+ for anything else at 600 W/m2, at 171 mm thickness.
- Recommendation: rank Phase II by $/(m2K/W) at the actual hot face, subject to a thickness cap; keep k(816 C mean) as a secondary label. Under that metric the problem is "beat loose perlite where thickness is limited", which changes which mechanisms matter (radiation suppression in perlite/vermiculite fills, graded walls).
- Numbers (my integration, 60-816 C, perlite conduction fitted to the Phase I perlite chart A36 as g x k_air(T) + Rosseland): loose perlite k(816 C mean) = 0.266 but layer-average k = 0.133-0.136, i.e. $25-26 per m2 per m2K/W, half the $50 Phase I lists (it multiplied price by k at 816 C mean).

## Part 4. Classes excluded too early, and what would reopen each (task 4)

### 10. Calcium-silicate-hydrate networks: the vendor curves do NOT show that they are radiation-limited (contrary to PI hypothesis 2); opacification alone gives 0.10-0.15
- PROMASIL-1000 (245 kg/m3; 0.075 / 0.105 / 0.145 / 0.175 at 200 / 400 / 600 / 800 C, vendor, A30) fitted two ways: k = a + cT^3 gives a = 0.075, e_eff = 14.3 m2/kg, radiation 0.112 at 816 C; k = g x k_air(T) + cT^3 gives g = 2.00, e_eff = 41 m2/kg, radiation 0.039. Four points cannot separate the terms (radiation share 22-60 %).
- Raising e to 60 m2/kg at 245 kg/m3 (k_rad = 0.027): total 0.10 (first split) to 0.15 (second). Neither reaches 0.08: conduction through the xonotlite/tobermorite network and its micron pores (0.075-0.14) is already at or above the target. A C-S-H route must ALSO deliver sub-micron transport pores and a low-solid network; "opacified low-density calcium silicate" is not sufficient. Reopen only with a measured pore-size distribution (Hg porosimetry) or a k-vs-pressure curve showing a half-pressure above ~300 hPa for a non-autoclaved C-S-H floc.
- Same test on RCF blanket 128 kg/m3 (A27): e_eff 21-27 m2/kg, radiation 0.11-0.14 of 0.19 at 800 C; on K-23: the T^3 fit is ill-posed (negative e in the second form), i.e. firebrick is solid-conduction-dominated and opacification cannot help it.

### 11. Opacified coarse fills (graded walls): cheap, real, but not a 0.08 material; Phase I never costed it
- Loose perlite + 30 g/L of 2 um hematite (Mie 228 m2/kg x eta 0.5; perlite e_eff 14-20 from the A36 fit): k(816 C mean) 0.15-0.18 (vs 0.27-0.29), layer-average k (60-816 C) 0.083-0.104 (vs 0.133-0.136), $0.36/L retail. Wall 24-38 % thinner for the same loss; $/resistance $29-37 vs $25-26 for plain perlite, i.e. equal-or-worse cost but much less thickness. With $1.5/kg opacifier: $0.23/L, $25 per m2K/W (parity with perlite at 0.77x the thickness).
- Caveats: Rosseland is marginal in mm-scale perlite (photon mean free path 1/(e rho) ~ 0.4-0.5 mm, comparable to grain size); a fine opacifier will sift down through a coarse fill unless it is bonded to the grains (e.g. slurried on and dried); efficiency unknown. Hypothesis with a number, not a result.
- This is the only family in this review that reaches the $0.25/L stretch on paper ($0.23-0.36/L) with a meaningful gain. It sits in the "wall system" ranking, not the material ranking.

### 12. Clay matrices (H5, parked "no conductivity data"): the Phase I model, if trusted at all, ranks kaolin among the cheapest routes
- With BET 24 m2/g (ASSUMED in `data/precursors.csv`), kaolin's hydraulic pore at 400 kg/m3 is 4(1/400 - 1/2600)/24,000 = 352 nm, at 600 kg/m3 214 nm: class (iii) by the same arithmetic that admitted silica fume (20 m2/g), at 48 % of fume's price. Item 8: cheapest sub-0.08 kaolin body $0.47-1.06/L retail vs $0.59-1.31/L for fume.
- Real objections (unquantified in the record): platelet face contacts carry far more solid conduction than sphere point contacts, so the fumed-silica power law is likely optimistic for kaolin; 13-14 % LOI (about 50 g of water per litre at 400 kg/m3) leaves at 450-600 C; card-house open packings need wet flocculation, and dry air-floated kaolin's bulk density at the target porosity is not in the record; metakaolin may sinter or crystallise near 950-1000 C.
- Reopen with three cheap numbers: tapped density of dry EPK, its BET, and k at 25 C and 400 C of an uncompressed bed (a heat-flow meter would do). If a dry kaolin bed at <= 500 kg/m3 measures <= 0.045 at 25 C, the class is live.

### 13. Absorbing opacifiers (PI hypothesis 3): the model shows exactly what is needed and that the only proven candidate is unstable
- From `results/opacifier_rosseland.csv` (Mie, 1089 K): at 0.25 um, magnetite (Querry, k ~ 0.1-1) gives 167 m2/kg (44 % of its 1 um peak of 384); hematite with its Querry absorption floor 18 m2/kg, with k = 0 below 8 um 4.0; zircon 3.3; TiO2 9.2; SiC 5.4. So "works at any size" needs an imaginary index of order 0.1-1 across 2-5 um, i.e. magnetite-like electronic absorption. Fe3O4 oxidises to Fe2O3 in air at 300-400 C (D30 per precursors.csv), losing it.
- Phase I's "hematite k = 0" choice matters only below ~0.5 um (1 um: 122 vs 131; 0.25 um: 4.0 vs 18), so it does not bias the 1-2 um candidates. A free-carrier estimate (alpha = sigma/(n eps0 c)) gives alpha ~ 140 1/m for sigma = 1 S/m, negligible; high-temperature hematite becomes useful as an absorber only if its 800 C conductivity is >= 1e4 S/m, which is not expected for an insulator-like oxide (not sourced).
- Reopen with any measured 2-5 um k > 0.1 at 800 C in air for a stable spinel black (Mn-Fe, Cu-Cr, Fe-Cr-Mn), or a hot emissivity/transmission measurement of a pigment-filled silica pellet. Without that, absorbing opacifiers remain a hypothesis.

### 14. Non-air controls (argon / rough vacuum, H8 "rejected for hobby use")
- This is a correct engineering verdict, but it was recorded as a rejection of the physics. Quantitatively (NIST table in `data/raw`, read-only): argon 0.0461 vs air 0.0708 W/(m.K) at 1089 K (0.65x; a 35 % cut before Knudsen, more in fine pores because argon's mean free path is longer). Kaganer at 10 mbar: 1 um pores 0.0007, 2 um pores 0.0015 W/(m.K) vs 0.037 / 0.048 at 1 atm. So a sealed shell at 10 mbar makes even coarse 1-2 um fills (or opacified perlite fines) gas-free, leaving solid + radiation (~0.02-0.04). Reopen as a separate "sealed steel double-shell" category with an explicit leak budget; do not mix it into the air ranking.

## Part 5. Validation, code and process objections

### 15. The validation set contains no independent check of anything Phase I proposes
- The 37-point vendor "holdout" is the calibration family itself (fumed-silica boards from the same makers). Of the 21 "held-out" body points, the 10 Jo 2016 points were used to tune two fibre parameters and have an ASSUMED density (350 kg/m3; Jo s1 even reads 0.028 at 400 C and 0.026 at 600 C, a non-physical fall that signals scatter of several mW/(m.K)); the NIST and Min-K points are fumed silica below 430 C; Lian is a "<0.031" upper bound. Fume-bearing bodies: two points (E08 at 300 C, which is a heat-treated body, item 5; E44, item 1). Above 600 C: one point, used to set the correction. MAE 12.8 % therefore describes fumed-silica boards below 600 C only.
- Protocol 7A.6 asks for grouped holdouts; by source there are effectively 2 independent fume sources and 0 independent >600 C sources. Say so instead of quoting an MAE.

### 16. Retail-fume transfer is assumed in the direction that helps
- Every fume datum (E03, E08, C01, E44's 150 nm silica) is ferrosilicon/silicon fume or of unstated origin; the priced retail product (Trinic Z3-95, `data/precursors.csv`) is a zirconia-process fume, SiO2 85-90 %, ZrO2 4-6 %, Al2O3 4-6 %, pH 2.5-4.5, with no stated BET, particle size or alkali. The model gives it 20 m2/g and 0.15 um. Its sintering behaviour (Al and Zr may stabilise it, acid residues may not) is unknown in both directions. Recommendation: BET (any university lab) and a 30 min / 700 C k-before-after test on the retail product before any modelling on it.

### 17. Sensitivity rows that are not physical cases
- "Thermal accommodation 0.4" (item 3) and "density -15 %/+15 %" at fixed pore multiplier (the pore size should follow density through D_h) mix calibrated and uncalibrated parameters. The x1.23/x1.39 "conservative" rows are scenario ratios, not bounds (protocol 7A.6 says so too). Recommend reporting the joint envelope: eta 0.25-1.0, c_D 1-3.86, variants A/B, neck x1-x2 for fired fume, as an interval; T1 at 816 C then spans 0.040 (variant A, c_D = 1, eta 1.0) to 0.100 (variant B, eta 0.25, necks x2) (computed read-only), which honestly says "unknown": the target sits in the middle of the interval.

### 18. Arithmetic checked and found correct (no objection)
- D7 pendular-ring algebra; k_rad = 390.6/(e rho) at 1089 K; air k 0.0708 and mean free path 316 nm (reproduced); Kaganer values 6.9/17.3/36.7 mW at 0.1/0.3/1 um (reproduced); calibration statistics (A 0.00569, c_D 3.86, e_R 107, RMSE 0.00048, holdout RMSE 0.0064, bias -0.0033; reproduced from `results/calibration_report.json` and a read-only refit); E08 composition reading.

## Part 6. Ranked practical experiments (cheapest discriminating first)
1. Same-disc before/after: a T1-type disc (fume + fumed silica + opacifier) and an all-fume disc (retail Trinic fume), k at 300-400 C (any heat-flow meter or a hot-wire), then 2 h at 750 C, then k again; plus flexural strength. Discriminates item 4 vs item 5 (necks vs pyrogenic spacer) for ~$50 of powder.
2. Opacifier efficiency in a hobby dry-mix: k at 600 C (or IR transmission of a 1 mm pressed wafer at 2-5 um) of the same matrix with 0 % and 25 % zircon flour / red iron oxide. Fixes eta (item 1, 2): the largest single lever in every candidate.
3. Laser-diffraction PSD of the three retail opacifiers (zircon flour, red iron oxide, SiC "1000"). Phase I's own audit says this is the cheapest decisive number; it is still not done.
4. Dry kaolin (EPK) tapped density + BET + k at 25 C of a loose bed (item 12): reopens or closes the clay class in a day.
5. Perlite + slurried-on hematite fill (30 and 60 g/L) in a small test wall at 816 C hot face; measure heat flux vs plain perlite at equal thickness (item 11).
6. Lime-cure effect on k at 400 C, same disc before/after cure, fume vs fumed silica (item 6).

## Part 7. Failed or partial searches
- High-temperature (>= 600 C mean, 1 atm air) tabulated independent datasets for xonotlite, diatomite, vermiculite, opacified aerogel composites and fibre blanket at several densities: not obtained in this pass. Daryabeigi 1999 (H05) has figures only and sample means <= ~500 C in N2; Wei 2007 xonotlite (H06) is paywalled (abstract snippet only). Task 5 is therefore largely UNMET; branches A/E/F/G may cover it.
- E44 last ~2 % of the page and E13 figure values (FIG. 7) not readable as text.
- No measurement found of hematite or spinel-black absorption at 2-5 um at 800 C.

## Summary ranking of the most consequential findings (most damaging first)
1 (radiation/in-test sintering ambiguity; P1z and T1 at 0.071-0.085), 4 (fume bodies gain +0.02-0.03 in 30 min at 700 C; strength triples by 600 C; sintering screen ~600x too slow), 2 (radiation model inconsistent with its own calibration by 2-3x either way), 8 (opacifier price sets a ~$0.5/L floor; Phase I's design space missed a ~$1/L corner but A/B spread 0.07-0.12 there), 5 (E08 contrary evidence: heat-treated blend shows no excess), 6 (E13 sentence misattributed; lime bond geometry decides), 7 (pore-class bounds), 10 (C-S-H not radiation-limited), 11/9 (opacified perlite and the wrong target metric), 15 (no independent >600 C validation), 12 (clay class excluded without data), 3 (accommodation degeneracy).

# Decision log

Hypotheses, the evidence that advanced or rejected them, prior-art notes and failed searches. Source IDs (A01, E13, …) resolve in `research/sources.csv`; locators and caveats are in `research/notes/`. Labels: measured, vendor, patent, derived, model, assumed, unknown.

## Decisions

**D1 — Large-pore materials are excluded as the homogeneous answer.** Still air conducts 0.0708 W/(m·K) at 816 °C (derived, NIST WebBook data, `models/air.py`; an independent correlation gives 0.0721, Lemmon & Jacobsen via D20). Only about 0.009 W/(m·K) would remain for solid conduction and radiation. Benchmarks confirm: loose perlite 0.26–0.41 at 816 °C (A36), fibre blanket 0.16–0.31 at 800 °C (A26–A28), K-23 firebrick 0.20 (A23, A25), calcium silicate 0.125–0.185 (A30–A32). Rejected: N01–N03.

**D2 — The pore-size requirement relaxes with temperature.** Air mean free path grows from 67 nm at 300 K to 316 nm at 1089 K (derived from viscosity; the hard-sphere formula gives 268 nm, D06). Pores of 0.3–1 µm already remove 45–75 % of gas conduction at 816 °C (model). This motivated silica fume (0.15 µm spheres, 15–30 m²/g) as a matrix.

**D3 — An opacifier of 1.5–3 µm is mandatory.** Unopacified fumed silica measured 0.092 at 600 °C (D01). Mie optimum 1.5–3 µm at 1089 K (model, `results/opacifier_rosseland.csv`); 2.2 µm SiC best of seven sizes (measured, D01); pigment sizes 10–25 times weaker (model). Rejected: N15.

**D4 — Model form and accuracy.** Additive solid + gas + radiation, calibrated on three vendor boards, validated on 21 held-out points to 12.9 % mean absolute error. Two parameterisations of gas–solid coupling fit equally well and are both carried. Fibre parameters were tuned on the Jo 2016 series and are disclosed as tuned. Fume-majority predictions carry a ×1.23 conservative correction from the single patent datum (E44 Ex5).

**D5 — Precipitated silica rejected as the nano matrix (pending a cheap screen).** Half-pressure 198 hPa against 630–686 hPa for fumed silica (measured, D06) and coupling factor 0.96–3.91 against 0.53 (measured fits, D09, D10), all at room temperature. The retail grade is a 16 µm anti-caking powder (F). Model 0.12 at 816 °C (X1). A patent claims 0.0245 at room temperature for a precipitated grade (C notes), so the rejection is for the retail grade, not the class.

**D6 — Alkali-bearing, phosphate, oxychloride, sulfate and waterglass binders rejected.** Alkali accelerates sintering and cristobalite (B43, C notes); bond phases are dense; chloride and sulfate off-gas. Rejected: N07–N09.

**D7 — Binder at contacts is thermally expensive (derived).** If a binder volume fraction φ_b (relative to particle volume) sits as rings at N_c contacts per sphere of radius R, each ring of radius a holds about πa⁴/(2R), each shared by two particles, so (a/R)⁴ = 16φ_b/(3N_c). For φ_b = 0.5 % and N_c = 6, a/R ≈ 0.26. Solid conduction through a contact scales with a, strength with a². Against an adhesive contact of a/R ≈ 0.05 for 150 nm fume spheres (JKR estimate with assumed work of adhesion 0.1 J/m², `models/solid.py`), that is about a five-fold rise in solid conduction per contact. Consequence: lime capped at 2 %; rammed and cast bodies modelled with a neck factor of 2–4.

**D8 — Humid lime cure chosen as the only bonding step.** Patent evidence for ≤50 nm silica: 0.25 → 0.83–1.03 MPa in 3–6 h at 80 °C and 90 % RH with "no significant change" in conductivity (E13). Capillary screening (`models/capillary.py`): at 95 % RH water rings on 75 nm spheres reach r/R ≈ 0.36 with only 0.4 wt % water, so reaction is confined to contacts (model). C-S-H converts to wollastonite near 820 °C (B notes): bond behaviour above that is unknown.

**D9 — Silica fume is limited to about 750 °C continuous.** Frenkel screening calibrated on C01 gives 2 % shrinkage in 115–2,800 h at 816 °C and thousands of hours at 750 °C (`results/stability_sinter.csv`); E22 reports −5.5 % after 24 h at 900 °C with 12 % fume. Consequence: graded wall with a fumed-silica or fibre hot layer.

**D10 — Castable cement branch closed as a route to 0.08.** No wet- or damp-formed cement-set body below 0.08 at ≥600 °C was found (branches B, E). R1 models at 0.10 (conservative 0.19). The one published cement-bonded fumed-silica body (Luo 2019, A lead 4) shrank 7.54 % in 30 min at 800 °C and took four days to make.

**D11 — Loose and granular forms.** Vendor granules are 0.058–0.064 at 800 °C against 0.034–0.044 for the same makers' boards (A01, A05), a factor of 1.3–1.9 from inter-granule voids. G1 rejected against 0.08; S3 tamped fill kept as the cheapest useful form.

**D12 — Cost stretch not met.** Floor at verified retail prices is $1.31/L (S3). No bulk quote was obtained; cheaper bulk supply is unknown, not assumed.

**D14 — Opacifier blends give no real synergy (negative result).** Because the Rosseland mean is a harmonic spectral mean, two opacifiers covering different windows could in principle be super-additive. A scan of binary blends of zircon, iron oxide, SiC and rutile at plausible sizes in the T1 matrix (`models/opacifier_blend.py`, `results/opacifier_blend.csv`) found at most 3.4 % improvement over the better single opacifier, and usually none (model). A blend is still a reasonable hedge against one product being badly sized. Rutile at 2 µm models slightly better than zircon (0.049 against 0.058 in T1), but retail milled rutile is 325 mesh and its size is unverified.

**D13 — Stop at the experimental boundary.** After the audit (`results/audit_sensitivity.csv`) every remaining ranking uncertainty is a measurement: conductivity of a fume-majority body near 800 °C, moulding soundness, shrinkage, retail particle sizes, lime cure on coarse silica. Further modelling would only re-express the same assumptions. The cheapest decisive test is in `FIRST_TRIAL.md`.

## Hypotheses

| ID | Hypothesis | Status | Evidence |
|---|---|---|---|
| H1 | Silica fume can replace most fumed silica at 816 °C because the pore-size requirement relaxes with temperature | Provisional; partly anticipated | For: D2; E08 Ex12 (0.039 at 300 °C, patent); model 0.058–0.074. Against: E44 Ex5 0.0851 at 800 °C (patent); C01 0.071–0.075 at room temperature after light sintering; branch C estimate 0.09–0.13 |
| H2 | Vapour-cured point bonds give strength without a conductivity penalty | Anticipated for ≤50 nm silica (E13); untested for fume | D8 |
| H3 | A wet-cast cement can reach the target | Rejected | D10 |
| H4 | A tri-modal packing (fume + fumed silica + opacifier) beats either silica alone on cost at equal conductivity | Supported by model only | `results/pareto_k816_cost.csv`; E44 used a similar blend |
| H5 | A clay-mineral network (sepiolite, kaolin) can bind and getter alkali | Parked, untested; no close art found | No retail sepiolite source (F); no conductivity data |
| H6 | Coarse lightweight aggregate with nano filler | Rejected | Disclosed in patents with poor performance (E notes) |
| H7 | A novel opacifier exists among cheap minerals | Rejected | All candidates already listed in D33–D35; size, not identity, controls |
| H8 | Argon or vacuum could beat the air limit | Rejected for hobby use | Argon would cut the gas term by about 40 % but needs a gas-tight envelope at 800 °C (N13) |
| H9 | Lamellar delaminated-vermiculite stack | Parked, speculative | One patent, flat 0.050–0.057 to 551 °C (G37); no higher-temperature data; feedstock not retail |

## Prior-art notes

Documented in `research/notes/E_prior_art.md` (46 documents, queries listed there). Anticipated: fume substitution (E03, E08, E22, E44), humid hydroxide cure (E13–E15), ammonia hardening (G26), all opacifiers (D33–D35). Not found: fume-majority body below 0.08 near 800 °C; humid cure with silica above 50 nm, with MgO, or with tamping instead of pressing; wet-cast cement-set body below 0.08 at ≥600 °C; clay-mineral network binder in pressed opacified silica. These are search results, not novelty or freedom-to-operate claims. E13–E15 appear to be in force (Google Patents status, unverified).

## Failed and blocked searches

- Paywalled or bot-walled primaries: Feng 2010, Zhao 2013, Wang 2013, Kuhn 1995, Caps & Fricke 2000, Mironov 2021, Luo 2019 full text (list in `research/notes/D_radiation.md` §g1). No access controls were bypassed.
- Not sourced: zircon and ilmenite infrared optical constants; any infrared extinction data for silica fume, diatomite or perlite; high-temperature gas–solid coupling factors; long-duration SiC oxidation at 800–1000 °C; electrical resistivity of opacified boards at temperature.
- Retail prices not found: undensified grey silica fume (quote-only), feed-grade MgO, sepiolite or attapulgite, SiC finer than 1000 grit, powdered ilmenite, commercial microporous board in US dollars. Several retailers refused automated access (list in `research/notes/F_prices.md`).
- All seven research sub-agents were interrupted once by a usage limit; five had already written complete notes, and the two unfinished branches (D, F) were resumed and completed.

# E — Patent / prior-art search notes (hypotheses H1–H8)

Date of search: 2026-12-08. Worker: prior-art research agent (web search + page fetch only).

## 0. How to read this file (evidence status)

- Every document in the source table with access status **opened** was fetched and read through an automated page-to-text extractor (Google Patents HTML, mostly). The extractor summarises; long claims were **paraphrased, not quoted verbatim**, and several pages are OCR or machine translations with garbled tables. Numbers below are therefore "as extracted from the opened page" and **must be re-checked against the original PDF before being used in a model or a claim chart**.
- All conductivity, strength and density values from patents are **patent-example assertions**, not independent measurements. Where a patent gives no measurement temperature, that is stated.
- Legal status is what Google Patents displays (an assumption by Google, not a legal conclusion). "Likely expired, not verified" is used for pre-2004 priorities.
- Unit conversions are mine (**derived**): 1 BTU·in/(h·ft²·°F) = 0.1442 W/(m·K); 1 lb/ft³ = 16.02 kg/m³; °C = (°F − 32)/1.8.
- "No close art found" means "not found in the queries listed in section 3". It is **not a novelty opinion** and not a freedom-to-operate opinion.

### Decision-relevant summary

1. **H1 (silica fume instead of fumed silica) is old.** Wacker's Consortium disclosed in 1979 that up to 95 % of the pyrogenic silica can be replaced by ferrosilicon filter dust of 10–20 m²/g (E08, E09); Microtherm claimed pressed bodies of 10–100 % "volatilised silica" in 1999 (E03); Asahi Kasei (2011) claimed blends of 5–30 nm and 40 nm–60 µm silica, naming ferrosilicon by-product silica as a large-particle source (E44). The only ~800 °C number found for a large-particle-dominant body is **0.0851 W/(m·K) at 800 °C** (E44, Example 5, 580 kg/m³, 16 % zircon) — just above the 0.08 target. Microtherm's fume bodies give 0.064–0.078 W/(m·K) already at 400 °C (600–700 kg/m³). No source found states the "mean free path at ≥800 °C makes 0.2–1 µm pores effective" rationale, and none shows k < 0.08 at ~816 °C for a fume-majority body.
2. **H2 (vapour-cured point bonding) is closely anticipated for fumed silica.** Nichias US 9,982,831 (priority 2009, shown as active to 2030) claims dry-mixing 0.1–10 parts of alkaline-earth or alkali hydroxide with ≤50 nm silica and fibre, dry pressing, and curing at ≥70 % RH; the description gives the capillary-condensation bridge mechanism and reports C-S-H by XRD (E13). Komatsu JP H01-145497 (1987) steamed a pressed Aerosil/Ca(OH)₂ layer at 95 °C saturated steam for 8 h (E16). Not found: the same route with silica fume (>50 nm), with MgO to M-S-H, or with tamping instead of pressing.
3. **H3 (wet / castable microporous):** wet routes exist, but no opened document shows a wet-cast, cement-set silica body below 0.08 W/(m·K) at ≥600 °C. Reported values are either room-temperature only or poor (0.11 W/(m·K) at 427 °C, E11; 0.15–0.4 W/(m·K), E33/E34).
4. **H6 (coarse aggregate + nanoporous filler):** disclosed, and the reported numbers are bad for this project: ≥0.10 W/(m·K) at 482 °C (E23), 0.27 W/(m·K) at 200 °C (E24).

---

## 1. Source table

| ID | Number / title | Assignee / authors | Priority year | URL | Access |
|---|---|---|---|---|---|
| E01 | US 4,529,532 A — Process for the production of binder-free press-molded heat-insulating parts | Degussa | 1983 | https://patents.google.com/patent/US4529532A/en | opened |
| E02 | US 3,055,831 A — Handleable heat insulation shapes | Johns-Manville (Barnett, Speil) | 1961 | https://patents.google.com/patent/US3055831A/en | opened (first 100k chars; claims garbled) |
| E03 | US 6,921,506 B1 — Method of manufacturing a thermal insulation body | Microtherm | 1999 | https://patents.google.com/patent/US6921506B1/en | opened |
| E04 | EP 1 304 315 B1 — Microporous thermal insulation body containing electric arc silicic acid | Wacker-Chemie (now Porextherm) | 2001 | https://patents.google.com/patent/EP1304315B1/en | opened |
| E05 | EP 0 623 567 A1 — Process for preparing microporous bodies with thermal insulating properties | Wacker-Chemie | 1993 | https://patents.google.com/patent/EP0623567A1/en | opened |
| E06 | US 3,950,259 A — Pourable granulated siliceous insulation | Johns-Manville | 1972 | https://patents.google.com/patent/US3950259A/en | opened |
| E07 | US 4,394,337 A — Thermal insulating body and a process for making the same | Grünzweig + Hartmann (later Micropore International) | 1979 | https://patents.google.com/patent/US4394337A/en | opened |
| E08 | US 4,985,163 A — Shaped heat-insulating body and process of making the same | Consortium für Elektrochemische Industrie (Wacker) | 1979 | https://patents.google.com/patent/US4985163A/en | opened (twice) |
| E09 | EP 0 029 227 B2 — Process for the manufacture of a shaped heat-insulating body (same family as E08) | Consortium für Elektrochemische Industrie | 1979 | https://patents.google.com/patent/EP0029227B2/en | opened (first 100k chars) |
| E10 | US 5,703,147 A — Extrudable microporous insulation | Schuller International (Johns Manville) | 1995 | https://patents.google.com/patent/US5703147A/en | opened |
| E11 | US 4,921,894 A — Novel, high temperature resistant insulation | Manville | 1988 | https://patents.google.com/patent/US4921894A/en | opened |
| E12 | WO 00/37389 A1 — Microporous heat insulating body (xonotlite) | Redco NV (Promat) | 1998 | https://patents.google.com/patent/WO2000037389A1/en | opened (k and strength only in figures) |
| E13 | US 9,982,831 B2 — Thermal insulation and method of producing the same | Nichias | 2009 | https://patents.google.com/patent/US9982831B2/en | opened (both halves, claims read) |
| E14 | US 8,591,780 B2 — Thermal insulation and method of producing the same | Nichias | 2009 | https://patents.google.com/patent/US8591780B2/en | opened (first 100k chars; claims not read) |
| E15 | US 9,950,963 B2 — Thermal insulator and method of manufacturing the same | Nichias | 2010 | https://patents.google.com/patent/US9950963B2/en | opened (first 100k chars; claims not read) |
| E16 | JP H01-145497 A — Reinforced heat-insulating material | Komatsu | 1987 | https://patents.google.com/patent/JPH01145497A/en | opened (machine translation, garbled) |
| E17 | EP 1 236 703 A2 — Thermal insulation body | E.G.O. Elektro-Gerätebau | 2001 | https://patents.google.com/patent/EP1236703A2/en | opened |
| E18 | EP 0 263 436 B1 — Shaped article for heat insulation applications and process for its production | Calsitherm Silikatbaustoffe | 1986 | https://patents.google.com/patent/EP0263436B1/en | opened |
| E19 | KR 2013-0116632 A — Composite insulation board comprising opacifier | LG Hausys | 2012 | https://patents.google.com/patent/KR20130116632A/en | opened (machine translation) |
| E20 | US 12,030,810 B2 — Thermal insulating composition based on fumed silica granulates | Evonik | 2018 | https://patents.google.com/patent/US12030810B2/en | opened (first 100k chars) |
| E21 | US 11,565,974 B2 — Granular thermal insulation material and method for producing the same | Evonik | 2017 | https://patents.google.com/patent/US11565974B2/en | opened (first 100k chars) |
| E22 | US 2008/0277617 A1 — Granular fibre-free microporous thermal insulation material and method | Microtherm | 2005 | https://patents.google.com/patent/US20080277617A1/en | opened |
| E23 | US 10,364,932 B2 — Hybrid high temperature insulation | Johns Manville | 2015 | https://patents.google.com/patent/US10364932B2/en | opened |
| E24 | EP 1 375 446 A1 — Thermal insulation material (vermiculite + microporous) | Ceramaspeed | 2002 | https://patents.google.com/patent/EP1375446A1/en | opened |
| E25 | EP 0 934 233 B1 — Heat insulating moulded body and process for producing the same | Wacker-Chemie | 1996 | https://patents.google.com/patent/EP0934233B1/en | opened |
| E26 | US 2,808,338 A — Thermal insulating bodies and method of manufacture | Johns-Manville (Bruno, Speil) | 1952 | https://patents.google.com/patent/US2808338A/en | opened (OCR) |
| E27 | US 2,811,457 A — Inorganic bonded thermal insulating bodies and method of manufacture | Johns-Manville (Speil, Barnett) | 1952 | https://patents.google.com/patent/US2811457A/en | opened (OCR, some numbers garbled) |
| E28 | US 4,221,672 A — Thermal insulation containing silica aerogel and alumina | Micropore International | 1978 | https://patents.google.com/patent/US4221672A/en | opened |
| E29 | US 4,221,578 A — Method of making controlled-pore silica structures for high temperature insulation | Corning Glass Works | 1979 | https://patents.google.com/patent/US4221578A/en | opened |
| E30 | US 5,911,903 A — Mixture and process for producing heat-insulating moldings | Wacker-Chemie | 1996 | https://patents.google.com/patent/US5911903A/en | opened |
| E31 | US 5,556,689 A — Microporous thermal insulation molding | E.G.O. / Wacker-Chemie | 1993 | https://patents.google.com/patent/US5556689A/en | opened |
| E32 | US 5,656,195 A — Moldings containing silica aerogel particles and their preparation | BASF | 1994 | https://patents.google.com/patent/US5656195A/en | opened |
| E33 | US 6,080,475 A — Composite material containing aerogel (cement / lime / gypsum binder) | Hoechst (now Cabot) | 1994 | https://patents.google.com/patent/US6080475A/en | opened |
| E34 | US 6,083,619 A — Composite material containing aerogel (phyllosilicate matrix) | Hoechst (now Cabot) | 1994 | https://patents.google.com/patent/US6083619A/en | opened (first 100k chars) |
| E35 | WO 2010/126792 A1 — Aerogel compositions and methods of making and using them | Bauer, Doshi (page lists no corporate assignee) | 2009 | https://patents.google.com/patent/WO2010126792A1/en | opened (first 100k chars; claims not read) |
| E36 | US 10,040,720 B2 — Thermally insulating aerogel based rendering materials | Fixit AG / Empa | 2012 | https://patents.google.com/patent/US10040720B2/en | opened |
| E37 | US 9,903,109 B2 — Thermal and/or acoustic insulation materials shaped from silica | Rhodia Chimie | 2003 | https://patents.google.com/patent/US9903109B2/en | opened |
| E38 | EP 0 032 176 B2 — Heat insulation composition and process for its production | Degussa | 1980 | https://patents.google.com/patent/EP0032176B2/en | opened (machine translation) |
| E39 | US 4,298,387 A — Agglomerated mixtures of highly dispersed metal oxides and opacifiers | Consortium für Elektrochemische Industrie | 1978 | https://patents.google.com/patent/US4298387A/en | opened |
| E40 | US 4,447,345 A — Thermal insulating flexible ceramic containing flame hydrolysis produced microporous oxide aerogel | Grünzweig + Hartmann | 1981 | https://patents.google.com/patent/US4447345A/en | opened (first 100k chars; claims not read) |
| E41 | US 2,188,007 A — Inorganic aerogel compositions | S. S. Kistler | 1937 | https://patents.google.com/patent/US2188007A/en | opened (OCR, exponents garbled) |
| E42 | US 2,174,770 A — Thermal insulating composition (silicon-opacified aerogel) | Monsanto | 1936 | https://patents.google.com/patent/US2174770A/en | opened (OCR, table garbled) |
| E43 | US 2,081,935 A — Refractory insulation (vermiculite + magnesium oxysulphate) | Illinois Clay Products / F. E. Schundler | 1934 | https://patents.google.com/patent/US2081935A/en | opened (OCR) |
| E44 | CN 103044060 A — Formed body, coated body and manufacturing method of formed body | Asahi Kasei Chemicals | 2011 | https://patents.google.com/patent/CN103044060A/en | opened twice (machine translation) |
| E45 | T.-W. Lian, "Structure Control and Characterization of Nanoporous Materials Prepared by Mechanical Method", doctoral dissertation, Osaka University, 2018 | Lian (Naito group) | 2018 | https://ir.library.osaka-u.ac.jp/repo/ouka/all/69572/29763_Dissertation.pdf (doi 10.18910/69572) | opened (PDF text-extracted locally, keyword-searched only) |

Not relied on (seen only as search-result snippets, never opened): Promat PROMALIGHT / MICROTHERM MPS / WDS data sheets; Key Eng. Mater. 697 (2016) 433 (see section 4); sepiolite–aerogel papers; EP 0090883 (bentonite coating suspension); US 6,689,286 (US counterpart of E17); US 6,773,618 (US counterpart of E04).

---

## 2. Findings per hypothesis

### H1 — Silica fume as majority replacement for fumed silica in opacified microporous insulation

**Closest prior art**

| Doc | What it discloses (locator) |
|---|---|
| E08 / E09 (Wacker Consortium, 1979) | Description: "SiO₂ fillers which are formed as wastes in the production of silicon and ferro-silicon", obtainable as filter dust ("SiO₂-Füller N"), BET 10–20 m²/g; "up to 95 % by weight" of the oxidic component may be substituted by it. Stated analysis: SiO₂ 84–92 %, total Fe as Fe₂O₃ 0.9–6 %, free C 1–6 %, MgO 1.2–2.5 %, CaO 0.7–3.2 %; the patent says added opacifier can be partly or wholly dispensed with because of this composition. **Example 12:** 45.4 g filler N + 19.4 g pyrogenic silica co-agglomerated with ~34 % ilmenite + 7.2 g aluminosilicate fibre (≈ 63 % fume by mass, derived), dry pressed to 0.38 g/cm³, heated 2 h at 750 °C: compressive strength 0.25 → 1.17 MN/m²; **0.039 W/(m·K) at 300 °C** (patent example). Claim 1 of E08: heating 200–900 °C, k 0.02–0.1 W/(m·K) "at about 300–500 °C". |
| E03 (Microtherm, 1999) | Claim 1: dry composition of 10–100 wt% volatilised silica containing 0.5–6 wt% carbon, 0–40 % IR opacifier, 0–50 % filler, 0–25 % filaments; press; heat-treat 400–1000 °C to harden. Definition: "Volatilised silica is produced as a by-product of the manufacture of silicon or ferro-silicon metal." Pressed density 300–1200 kg/m³ (preferably 500–800). **Tables 1–2 (patent examples, "mean" 200 / 400 °C):** unfired fume bodies at 600–700 kg/m³: 0.048–0.062 at 200 °C, **0.064–0.078 at 400 °C**; after firing at 700 °C: 0.076–0.081 at 200 °C, 0.089–0.105 at 400 °C. Comparative pyrogenic-silica bodies (350–400 kg/m³): 0.024–0.029 at 200 °C, 0.028–0.034 at 400 °C. Flexural strength rises from 200–480 to 1120–3200 kN/m² on firing. Opacifiers named: titanium oxide, iron oxide, mixed Ti/Fe oxides, zirconium oxide, zirconium silicate, chromium oxide, silicon carbide. |
| E44 (Asahi Kasei, 2011) | Claim 1: silica moulded body with pore-volume ratio R0.1 (pores 0.1–150 µm / pores 0.003–150 µm) of 50–85 %, k(30 °C) ≤ 0.05 W/(m·K). Small particles 5–30 nm plus large particles 40 nm–60 µm; listed large-particle sources include "silica fine powder produced [as] by-products such as ferrosilicon production". Stated purpose: suppress springback and delamination. **Example 5:** 21 % 14 nm silica + 63 % 150 nm silica + 16 % zirconium silicate (1 µm), no fibre, 0.58 g/cm³: k(30 °C) 0.0275; **k(800 °C) 0.0851 W/(m·K)** (guarded hot plate, two 30 cm discs × 20 mm; patent example). The origin of the 150 nm silica is not stated in the extracted text. Claimed limit for opacified bodies: ≤ 0.15 W/(m·K) at 800 °C. Comparative: 100 % 80 nm or 100 % 320 nm silica could not be moulded soundly. |
| E17 (E.G.O., 2001) | Example 2: 30 % pyrogenic silica (130 m²/g) + 24 % arc silica (30 m²/g) + 35 % SiC + 3 % S2 glass fibre + 8 % white lime, plus water; pressed to 0.67 g/cm³; hardened 250–700 °C. No conductivity value; only heater-plate temperatures. |
| E04 (Wacker, 2001) | Claim 1: 5–75 % pyrogenic silica + 5–50 % electric-arc silica (BET > 30 m²/g, C < 0.1 %, bulk density < 200 kg/m³) + 5–50 % opacifier, density 150–500 kg/m³. Says standard grades such as Elkem Microsilica differ from the claimed low-carbon grade. Benefit shown: lower moisture uptake (19 → 5–9 wt%). k "< 0.025 W/mK" with no temperature given. |
| E22 (Microtherm, 2005) | Granule mix 10: 48 % fumed silica + 12 % volatilised silica ("arc silica or silica fume") + 40 % TiO₂: 0.0397 W/(m·K) at 400 °C (tap density 395 kg/m³), but shrinkage −5.5 % after 24 h at 900 °C versus −1.3 to −1.8 % for the fumed-silica mixes. |

Supporting physics datum (not silica fume): E29 (Corning) made sol-gel silica bodies with controlled pore size at near-equal density; at 400 °F (204 °C) the examples give 0.536 BTU·in/(h·ft²·°F) for 500 Å pores versus 0.691 for 5000 Å pores (derived: 0.077 vs 0.100 W/(m·K)); at 125 °F, 0.384 vs 0.634 (0.055 vs 0.091). Patent examples.

**Disclosed:** silica fume (10–30 m²/g) as partial or majority silica in dry-pressed, opacified, fibre-reinforced insulation; its own Fe/C acting as opacifier; hardening by 400–900 °C heat treatment; blends of nano and ~0.1 µm silica.

**Not found:** (a) any statement of the high-temperature mean-free-path rationale for coarser pores; (b) any fume-majority body with reported k < 0.08 W/(m·K) at ~800 °C — the one 800 °C value found is 0.0851; (c) a peer-reviewed measurement of silica-fume microporous insulation at high temperature (none found; E45 used only 300 m²/g fumed silica); (d) fume-based bodies without a ≥400 °C hardening step that reach usable strength (E03 unfired: 200–480 kN/m² flexural).

**Caveat on the numbers:** E03's bodies are dense (600–700 kg/m³) and E44 Example 5 carried only 16 % zircon and no fibre, so these are not optimised for 800 °C. They do show that the fume route costs roughly a factor of two in conductivity versus fumed silica at 200–400 °C.

**Legal status:** E08/E09 expired (lapsed 2003 / 2000). E03 shown as expired (fee-related; lapsed 2013). E04 expired. E44 (CN) shown as expired fee-related; other family members not checked. E17 withdrawn.

**Judgement: anticipated** as a composition concept. The specific performance claim (k < 0.08 at 816 °C) is not shown by any opened document.

### H2 — Vapour-cured point bonding (dry-blended hydroxide, dry pressing, humid / steam cure ≤100 °C)

**Closest prior art**

| Doc | What it discloses (locator) |
|---|---|
| E13 (Nichias, priority 2009) | **Claim 1 (paraphrased from the opened claims):** dry-mix silica fine particles of average diameter ≤ 50 nm and reinforcement fibre with at least one alkaline-earth metal hydroxide or alkali metal hydroxide, 0.1–10 parts per 100 parts raw material; dry-press to a compact; cure at relative humidity ≥ 70 %. Dependent claims: Ca(OH)₂ (5, 6, 8); 40–95 °C for ≥ 2 h (7); autoclave option (9, 10); drying (11); SiC / zirconia / titania scatterer 5–40 % (12–14). Description: "capillary condensation of water vapor forms a bridge structure" between particles, silica elutes into it, drying hardens it; a basic environment promotes elution; XRD showed a calcium silicate hydrate peak after curing. Named hydroxides: Ca, Mg, Sr, Ba; Na, K, Li. **Example 1 (90 % fumed silica, 10 % glass fibre, 250 kg/m³, 80 °C / 90 % RH; patent examples):** uncured 0.25 MPa; no hydroxide 0.40 MPa at 3 h and 1.08 MPa at 400 h; 1 part Ca(OH)₂ 0.83 MPa at 3 h; 3 parts 0.89 MPa at 3 h and 1.03 MPa at 6 h; 10 parts 0.93 MPa at 3 h. Strength fell once Ca(OH)₂ was fully consumed. Mg(OH)₂ also strengthened, less than Ca(OH)₂ (figure only). "Curing had no significant effect on thermal conductivity" (figure only); stated target ≤ 0.05 W/(m·K) at 600 °C. |
| E14 (Nichias, priority 2009) | Same humid cure (≥ 70 % RH, 40–95 °C; examples 80 °C / 90 % RH / 24 h) with no added base; alkaline-earth silicate fibre is the alkaline-earth source. Stated ≤ 0.05 W/(m·K) at 600 °C. |
| E15 (Nichias, priority 2010) | Autoclave variant: saturated vapour ≥ 100 °C (preferably 160–180 °C, ≥ 0.2 MPa, 0.5–16 h). Measured (patent examples, cyclic heat method): ≤ 0.045 at 600 °C, ≤ 0.050 at 800 °C, ≤ 0.085 at 1000 °C; 0.6–1.4 MPa at 220–280 kg/m³. |
| E16 (Komatsu, 1987) | Laminated body: a pressed layer of Aerosil (7 nm) over a pressed 1:1 Aerosil / Ca(OH)₂ layer (0.6 g/cm³), then "saturated steam at 95 °C for 8 hours"; overall 0.32 g/cm³; integral, no delamination. No strength or usable conductivity value. |
| E26 (Johns-Manville, 1952) | Claim 1: aerogel holding ~2–35 % water plus ≤ 15 % fibre, moulded cold into a self-sustaining body "bonded by hydrous gel", no added binder. Example: mix humidified ~24 h at ~95 % RH and 100 °F to ~17 % moisture, then pressed. k ≈ 0.16 BTU·in/(h·ft²·°F) at 150 °F (0.023 W/(m·K), derived). |
| E01 (Degussa, 1983) | Basic nitrogen compound (ammonia, optionally as gas with water vapour) added before pressing; flexural strength +40 to +90 %, springback 9.5 % → 1.5–3 %. States that KOH, NaOH or water glass improve strength but reduce temperature stability and insulation. |
| E05 (Wacker, 1993) and E17 (E.G.O., 2001) | E05: 0.5–60 % alkaline-earth oxide / hydroxide / carbonate (CaCO₃, MgCO₃, Ca(OH)₂, MgO in examples) dry-mixed with pyrogenic silica and opacifier, pressed, then fired > 700 °C to form alkaline-earth silicates; 0.025 W/(m·K) at 200 °C (Example 1). E17: 1–25 % hardening agent (CaO, MgO, Ca(OH)₂, Mg(OH)₂, Al(OH)₃, Portland or alumina cement) **with liquid water 0.5–35 %**, pressed, hardened at 250–700 °C. |

Also seen, not opened: Key Eng. Mater. 697 (2016) 433–436, "Performance of Nano-Silica Insulation Material Enhanced by High Humidity-Reinforcement Method" — search snippet reports about 1.65 MPa (roughly double) at 23 % moisture uptake with conductivity unchanged. Publisher page returned HTTP 403, so this is abstract-level hearsay only.

**Disclosed:** every element of H2 for fumed silica — dry blend of a few parts Ca(OH)₂ (or Mg(OH)₂), dry pressing, cure in humid air at 40–95 °C and ambient pressure, capillary-condensation mechanism, C-S-H formation, no change in conductivity.

**Not found:** (a) the humid-cure route applied to silica fume or other > 50 nm silica (E13 claim 1 is limited to ≤ 50 nm); (b) MgO (oxide) as the dry-blended reactant, or M-S-H named as the bond; (c) tamping / hand compaction instead of pressing; (d) conductivity at ~800 °C after hydroxide cure (E13 gives only a 600 °C target; E15's 800 °C data are for the autoclave route without hydroxide); (e) long-term behaviour of the C-S-H necks on heating.

**Legal status:** E13 shown as active, anticipated expiry 2030-10-13; E14 active, 2031-02-22; E15 active, 2032-05-30 (all Google assumptions, not verified). E16 ceased. E26, E01, E05 expired. Whether a silica-fume or MgO variant falls inside or outside the Nichias claims is a legal question this note does not answer.

**Judgement: anticipated for fumed silica + Ca(OH)₂ / Mg(OH)₂; partially disclosed for the silica-fume / MgO / tamped variants** (mechanism and process disclosed, those material choices not found).

### H3 — Wet-processed / castable / trowelable / sprayable microporous silica insulation

**Closest prior art**

| Doc | Route, density, conductivity, how drying collapse is handled |
|---|---|
| E11 (Manville, 1988) | Aqueous slurry (20–40 % solids): 35–75 % inorganic fibre, 15–35 % colloidal-silica binder, 4–10 % fumed silica, polymer 0.5–5 %, gel-setting agent, 0–15 % opacifier; hand lay-up or moulding; dried ~105–110 °C. 12–30 lb/ft³ (190–480 kg/m³). k 0.54 BTU·in/(h·ft²·°F) at 550 °F and 0.78 at 800 °F (derived: 0.078 W/(m·K) at 288 °C, **0.112 at 427 °C**). Shrinkage 1.0 % after 24 h at 1800 °F. Collapse control: polymer "helps control drying shrinkage". |
| E10 (Schuller, 1995) | Extrudable / mouldable: 10–30 % fibre, 15–35 % colloidal-silica binder gelled by a second (base-stabilised) colloidal silica, 10–20 % hydrophilic fumed filler, **25–50 % hydrophobic fumed silica** (the microporous phase, not wetted), polymer; 15–40 % solids; 8–20 lb/ft³ (130–320 kg/m³). **No conductivity numbers**; only "more thermally efficient" than E11. |
| E29 (Corning, 1979) | Sol-gel cast: potassium silicate + colloidal silica gelled with formamide, with FeO/CrO absorber 0.25–5 %, TiO₂/ZrO₂ scatterer 1–10 %, fibre ≤ 15 %; acid-leached, dried < 100 °C (microwave), fired 900–1100 °C. 22–28 lb/ft³ (357–453 kg/m³). Best example 0.448–0.536 BTU·in/(h·ft²·°F) at 400 °F (derived 0.065–0.077 W/(m·K) at 204 °C). Needs leaching and a 900–1100 °C firing. |
| E37 (Rhodia, 2003) | Filter-pressed precipitated-silica cake (≤ 7 bar), dried slowly (10–20 days at room temperature or < 0.5 °C/min); no binder; 0.27–0.4 g/cm³; 38.8–45.4 mW/(m·K) at ~20 °C and atmospheric pressure. No high-temperature data. |
| E33 / E34 (Hoechst, 1994) | Aerogel particles < 0.5 mm (10–95 vol%) in cement / lime / gypsum (E33) or phyllosilicate (E34) matrix; wet-mixed, cast or extruded, dried, optionally fired 250–1200 °C. Examples: 0.45–1.0 g/cm³, **0.15–0.4 W/(m·K)** (temperature not stated). |
| E35, E36, E20 | Aerogel or hydrophobised fumed-silica granules in cement / lime / acrylic binders, cast, trowelled or sprayed. Room-temperature values only: 15.5–20.2 mW/(m·K) at 23 °C mean (E35, 0.06–0.35 g/cm³, compressive 0.05–0.3 MPa); ≤ 38 mW/(m·K) claimed (E36, 60–90 vol% aerogel, white cement + hydrated lime; machine spraying "markedly increases" conductivity); 82–113 mW/(m·K) at 10 °C (E20, 11 wt% granules in acrylic binder). |
| E18 (Calsitherm, 1986) | Not microporous silica but the closest wet-processed analogue with a high-temperature number: lime + silica (quartz powder; "condensed or pyrogenic silica" also named) + rutile slurry, foamed (5–50 µm closed macropores) or with ≤ 50 % perlite / cenospheres, autoclaved > 16 bar ≥ 4 h; 0.15–0.6 g/cm³; **≈ 0.06 W/(m·K) at 600 °C** (single stated value). Requires an autoclave. |
| E17 (E.G.O., 2001) | Semi-dry: Portland / alumina cement, lime or MgO "hardening agent" 1–25 % plus 0.5–35 % water in a pressed pyrogenic-silica / SiC mix, hardened 250–700 °C. No conductivity value. |

Commercial mouldable microporous products: the one search aimed at them returned only boards, shells and flexible mats (data sheets seen as snippets, not opened). No mouldable or castable microporous product was found in this search.

**Disclosed:** wet mixes containing fumed silica or aerogel that set with colloidal silica gel, cement, lime, gypsum, clay or water glass; collapse mitigations — hydrophobic silica that stays unwetted (E10), pre-formed hydrophobised granules (E20, E35, E36), water-retaining polymers (E10, E11), very slow drying (E37), keeping the binder inside vermiculite before adding the microporous powder (E25), foaming (E18), leach-and-fire (E29).

**Not found:** a wet-cast or trowelled, cement-set (non-CAC or CAC) silica composition with a reported k < 0.08 W/(m·K) at ≥ 600 °C. Every opened wet-route document either has no high-temperature data or is above 0.1 W/(m·K) by ~430 °C. Freeze-drying of such mixes: not found.

**Legal status:** E10, E11, E29, E33, E34, E18 expired; E37 expired (fees); E36 shown active to 2033; E20 shown active to 2041.

**Judgement: partially disclosed** (routes and collapse mitigations are known; the target performance from a wet route is not shown anywhere found).

### H4 — Pre-compacted microporous granules, contact-bonded or as dry fill

**Closest prior art**

| Doc | What it discloses |
|---|---|
| E22 (Microtherm, 2005; abandoned) | Claim 1: free-flowing fibre-free granules of 30–95 % microporous insulator, 5–70 % opacifier, 0–50 % filler, **0–5 % binder**, k < 0.05 W/(m·K) at 400 °C at tap density. Roll-compacted (5–20 bar), sieved 0.25–2.5 mm; tap density 250–450 kg/m³. **Patent examples at 400 °C, tap density:** 0.0337–0.0473 W/(m·K); denser granules are worse (0.0387 at 350 kg/m³ → 0.0473 at 450). Shrinkage −1.3 to −1.8 % after 24 h at 900 °C. Uses listed: pipe-in-pipe, exhaust, furnace cavities, double-skin linings, above arched roofs, joints, levelling hearths. Comparison: exfoliated vermiculite 0.145 W/(m·K) at 400 °C. Optional binders listed: polyvinyl alcohol, sodium or potassium silicate, aluminium orthophosphate; none used in examples. |
| E06 (Johns-Manville, 1972) | Dry free-flowing blend: 60–94 % precipitated silica 50–100 µm, 1–10 % 1–10 µm silica, 5–30 % opacifier of 10–80 µm (finer opacifier "seriously" degrades flow), optional 0.1–10 % fumed silica. k 0.27 / 0.30 / 0.48 BTU·in/(h·ft²·°F) at 300 / 500 / 800 °F (derived: 0.039 / 0.043 / **0.069 W/(m·K) at 149 / 260 / 427 °C**). No fill density reported. |
| E21, E20 (Evonik, 2017 / 2018) | Hydrophobised fumed silica + SiC granules, roll-densified, hardened at 950 °C or with gaseous ammonia; tamped density ≤ 250 g/L; bed conductivity 28–30 mW/(m·K) at 10 °C; compressive 840–1018 kPa at 50 % compression. In binder (E20: **40–95 % binder**): 82–113 mW/(m·K) at 10 °C. No high-temperature data. |
| E32 (BASF, 1994) | Aerogel beads 0.5–8 mm plus fines, bonded with 3–30 % organic or inorganic binder plus 0.5–10 % sheet silicate (montmorillonite, kaolinite, attapulgite); 149–188 kg/m³; 0.017–0.023 W/(m·K) at 23 °C. One inorganic (ceramic-fibre binder) example: 0.019–0.020. |
| E27, E26 (Johns-Manville, 1952) | Loose aerogel / zircon mix vibrated to 9.2 lb/ft³ (147 kg/m³): 0.26 BTU·in/(h·ft²·°F) at 350 °F (0.037 W/(m·K) at 177 °C, derived) versus 0.24 for the bonded block. E26: vibration compaction of loose material reached only ~10 lb/ft³. |
| E34 Example 6 | Pressed clay-bonded aerogel granules, 1.0 g/cm³: 0.40 W/(m·K) — shows the penalty of a continuous clay matrix. |

**Disclosed:** pourable opacified microporous granules as cavity fill in furnaces; vibration filling; granules embedded in a continuous binder; aerogel beads bonded with small binder fractions (room-temperature data only).

**Not found:** granules bonded only at their contacts by a small (< ~10 %) inorganic binder with high-temperature conductivity data; storage-heater or hobby-kiln wall fills specifically; fill-versus-block comparisons at ≥ 600 °C.

**Legal status:** E22 abandoned application; E06, E26, E27, E32 expired; E21 shown active to 2039; E20 to 2041.

**Judgement: anticipated** for dry pourable fill; **partially disclosed** for contact-bonded granules (concept and room-temperature data known; inorganic contact bonding with high-temperature data not found).

### H5 — Fibrous clays (sepiolite / palygorskite) or kaolin / metakaolin as binder + alkali getter + scaffold

**Closest prior art**

| Doc | What it discloses |
|---|---|
| E34 (Hoechst, 1994) | Claim 1: aerogel particles < 0.5 mm (10–95 vol%) in a **phyllosilicate matrix** (kaolins, clays, bentonites, synthetic magadiite / kenyaite; low-alkali preferred); extruded or cast, dried, optionally fired 250–1200 °C. Examples 0.55–1.0 g/cm³; 0.25–0.40 W/(m·K) where given. Sepiolite and attapulgite not mentioned. |
| E33 (Hoechst, 1994) | Example 3: clay + tylose only, calcined 600 °C: 0.45 g/cm³, 0.15 W/(m·K) (temperature not stated). |
| E32 (BASF, 1994) | Claim 1 requires sheet silicates in the binder; description names montmorillonites (preferred), kaolinites and **attapulgites**, at 0.5–10 wt% relative to aerogel, as water-swollen rheology / binder aid. |
| E28 (Micropore, 1978) | Not clay, but the nearest "getter / anti-sinter" additive: alumina (fibre or powder, up to 12 wt%) raises the usable temperature of pressed silica bodies from ~1000 °C to a stated 1100–1200 °C. |
| E08 | Lists alkaline-earth oxides such as CaO as optional additives (≤ 20 parts). |

Search snippets only (not opened): papers on sepiolite-fibre-reinforced silica aerogel made by sol-gel (reported 21–26 mW/(m·K) at room temperature); EP 0090883 (bentonite / fibre suspension coating for pressed bodies).

**Disclosed:** clays as wet-processed matrix or rheology aid for aerogel composites; attapulgite named once as such an aid; alumina as anti-shrink additive.

**Not found:** sepiolite or palygorskite nano-fibres dry-blended or wet-blended into opacified fumed-silica / silica-fume pressed insulation; any statement of a clay acting as alkali getter in such bodies; metakaolin in microporous insulation; high-temperature conductivity for any clay-bonded microporous body. Two English and one Chinese query returned nothing on point.

**Judgement: partially disclosed** (clay as binder / matrix for aerogel; attapulgite as minor additive). **No close art found in this search (not a novelty opinion)** for the sepiolite / palygorskite network + getter concept in pressed opacified silica.

### H6 — Bimodal: coarse porous aggregate with nanoporous silica in the interstices

**Closest prior art**

| Doc | Composition | Reported conductivity (temperature basis) |
|---|---|---|
| E23 (Johns Manville, 2015; shown active to 2035) | ≥ 70 % expanded perlite (50–1000 µm) + ≤ 30 % aerogel / fumed / precipitated silica granules + sodium silicate binder; pressed, oven dried; 9–16 lb/ft³ | Table 3, BTU·in/(h·ft²·°F) at 100 / 500 / 900 °F: perlite only 0.474 / 0.635 / 0.826; 10 % aerogel 0.364 / 0.495 / 0.733; 30 % aerogel 0.234 / 0.386 / 0.722; 10 % hydrophilic fumed silica 0.457 / 0.617 / 0.809. Derived at 900 °F (482 °C): **0.119 (perlite) vs 0.104–0.117 W/(m·K)** — the benefit nearly vanishes at temperature. Strength falls and friability rises with aerogel content. |
| E24 (Ceramaspeed, 2002; withdrawn) | 60–90 % expanded vermiculite + 6.5–20 % alkali silicate + 1–14.5 % microporous mix (58 % fumed silica, 30 % TiO₂, fibre); ~800 kg/m³ | At 200 °C mean: 0.34 (0 %) → 0.31 → 0.30 → **0.27 W/(m·K)** (13.5 %). States microporous silica is "relatively expensive". |
| E25 (Wacker, 1996) | 30–70 % expanded vermiculite + 15–40 % binder (water glass) + 15–50 % microporous silica + fibre; binder pre-absorbed in the vermiculite; ~700 kg/m³ | Room temperature only: ~0.06 W/(m·K) versus 0.2 (vermiculite / water glass) and 0.03 (microporous). Flexural ~0.8 N/mm². |
| E22 (Microtherm) | Granules with 5–10 % vermiculite | 0.037–0.038 W/(m·K) at 400 °C; +3 to +5 % expansion at 900 °C. |
| E18 (Calsitherm) | ≤ 50 % perlite / high-melting glass / cenospheres as closed macropores in an opacified microporous C-S-H matrix | ~0.06 W/(m·K) at 600 °C (single value; foamed version). |
| E03 (Microtherm) | Fillers list: vermiculite, perlite, expanded clays, glass microspheres (0–50 %) | Comparative vermiculite / water glass body: 0.245 at 200 °C, 0.360 at 400 °C. |

**Disclosed:** the bimodal concept with perlite and vermiculite, at aggregate-rich and at microporous-rich ends; binder-in-aggregate trick to keep the microporous phase dry.

**Not found:** diatomite as the coarse phase with nanoporous infill; silica fume as the infill; any bimodal body below 0.08 W/(m·K) above ~400 °C. Room-temperature-only data: E25. No high-temperature data for hollow-microsphere + nanoporous-silica bodies were found.

**Judgement: anticipated** as a concept; reported high-temperature performance is far from the target, and the trend with temperature is unfavourable (E23).

### H7 — Cheap opacifiers: what is claimed, at what size and loading

| Opacifier | Where named (doc) | Size / loading stated |
|---|---|---|
| Ilmenite (FeTiO₃) | E01, E02, E05, E07, E08, E12, E17, E21, E25, E28, E30, E31, E37, E39, E40 | E07: opacifier "typically 2 to 3 microns"; E39: ilmenite BET 8.4 m²/g, 15–45 %; E01: 20–50 % "finely divided"; E05: absorption maximum 1.5–10 µm, 0–60 %; E30 / E31 prefer ilmenite and zirconium silicate. E39 examples (temperature not stated): 15 % → 0.028, 45 % → 0.021 W/(m·K) co-agglomerated. |
| Rutile / TiO₂ (pigment or ore not distinguished) | Nearly all | E18: rutile 0.5–2 µm (0.5–5 µm in example); E22: 40–60 % in granules; E28: 31 parts. |
| Zircon / zirconium silicate | E02, E03, E05, E15, E19, E24, E25, E26, E27, E30, E31, E44 | E44: 1 µm, 15–16 %; E27: up to 125 % of aerogel weight; E31 example 31.7 %. |
| Iron oxides (hematite, magnetite, "ferrosoferric", Fe II/III mixed oxides) | E03, E05 (Fe₃O₄), E08, E17, E21, E24, E28 (phase-stabilised black ferrosoferric oxide), E30, E31, E33, E39; hematite and spinels in E32 | E21: opacifiers generally 0.1–25 µm, 5–50 %; E29: FeO or CrO 0.25–5 % as absorber. No iron-oxide-only conductivity example found. |
| Manganese oxide / MnO₂ | E02, E17, E21, E28, E30, E31, E39; E03 lists it as a filler | No size or data. |
| Chromium oxide | E02, E03, E12, E26, E28, E30, E31, E39 | No size or data. Note: chromium compounds raise a hazard question outside this note's scope. |
| Silicon carbide | E03, E04 (preferred), E13–E15, E17 (preferred, 35–40 %), E20–E22, E30, E31, E44 | E13: 1–50 µm, 5–40 %; E14 example 3 µm, 20 %; E44: 0.5–30 µm; E45 used 1.9–3.3 µm at 15–20 %. |
| Silicon / ferrosilicon powder, aluminium powder | E42 (silicon < 200 mesh or ferrosilicon, 7.5–30 wt%), E02, E26, E27; E19 (silicon) | E42 is the earliest (1936). |
| Carbon black, graphite | E02, E21, E26, E28, E32, E33 | Oxidises in air at temperature — not suited to 816 °C in air (my remark, not from the sources). |
| Fly ash, aluminium hydroxide | E19 (LG Hausys): 5–100 parts per 100 fumed silica, 0.1–1000 µm; example fly ash 50 µm, 30 parts | Only room-temperature vacuum-panel data (3.5 mW/(m·K)) and a 450 °C heater surface-temperature test; description states 15–30 mW/(m·K) at 450 °C. |
| Silica fume's own Fe / C content | E08 | States extra opacifier can be partly or wholly omitted. |
| Coarse opacifier for flow | E06 | 10–80 µm required for pourability. |

**Not found named anywhere opened:** chromite, mill scale, magnetic fly-ash fractions, "rutile ore" or "zircon flour" as such (the patents say rutile, zirconium silicate, without grade), SiC grit fines as a waste stream.

Comparative effectiveness: no opened source compares these opacifiers head-to-head at high temperature. Two papers that may do so were seen only as search snippets (see section 4).

**Judgement: anticipated** for ilmenite, rutile, zircon, iron oxides, manganese oxide, chromium oxide, SiC, silicon, fly ash as opacifiers. **No close art found in this search (not a novelty opinion)** for mill scale, chromite or magnetic fly-ash fractions specifically — these would most likely be read as species of "iron oxides".

### H8 — Historical / low-tech analogues

| Doc | Binder / form | Reported k (temperature) |
|---|---|---|
| E41 (Kistler, 1937) | Silica aerogel, apparent specific gravity 0.18; no binder or opacifier discussed; "withstand elevated temperatures of at least 800 °C indefinitely" | 4.85 × 10⁻ⁿ cal/(s·cm·°C) at 34 °C in air (exponent garbled in OCR; if 10⁻⁵, derived 0.020 W/(m·K)); 4.33 in CO₂, 3.71 in CCl₂F₂. |
| E42 (Monsanto, 1936) | Silica aerogel + 7.5–30 % silicon powder (or ferrosilicon), loose or compressed; "vermiculite and a binder" mentioned, binder unnamed | Table garbled in OCR; not usable without the PDF. |
| E26 (J-M, 1952) | Aerogel 45–95 % + opacifier (up to 100 % of aerogel) + amosite asbestos ~5 %; **no binder — moisture ("hydrous gel") bond**, cold pressed; 12–30 lb/ft³ | 0.2–0.4 BTU·in/(h·ft²·°F) at 350 °F mean (0.029–0.058 W/(m·K) at 177 °C); 0.16 at 150 °F. Service to ~1500 °F stated. States opacifier is needed above ~150 °F. |
| E27 (J-M, 1952) | Same family, **ceramic bond** formed by firing 600–1600 °F (reaction of aerogel impurities such as sodium sulphate with silica); zircon opacifier; 8–30 lb/ft³ | Claim 1: k < ~0.55 at 1000 °F mean. Example at 17 lb/ft³ (272 kg/m³): 0.22 at 350 °F and **0.4 at 1000 °F (0.058 W/(m·K) at 538 °C)**; range 0.35–0.55 at 1000 °F (0.050–0.079). Free still air stated as 0.404 at 1000 °F. Service to 1500 °F. |
| E02 (J-M, 1961) | Aerogel / pyrogenic silica / channel black 20–95 % + fibre + opacifier (ilmenite, MnO, Cr₂O₃, zircon, TiO₂, Al, Si) + **0.5–35 % binder, phenolic preferred**, sodium silicate also listed; hot pressed and cured ~150–175 °C; 6–52 lb/ft³ | Example I: 0.19 at 350 °F at 13 lb/ft³; 0.21 at 350 °F and **0.36 at 1000 °F** at 17 lb/ft³ (0.052 W/(m·K) at 538 °C). States pore spacing "of the same order" as the mean free path of air. |
| E43 (1934) | Exfoliated vermiculite ~70–80 % + magnesium oxysulphate cement (~20 % caustic magnesite + MgSO₄ solution); sets cold; hot face later ceramically bonded in service above 2000 °F | "K factor of from two to three at about 2000 °F" (units not stated in the extracted text). |

**85 % magnesia, kieselguhr lagging, diatomite + lime or clay masses:** no primary source could be opened. ASTM C319-55 (85 % magnesia block) returned HTTP 404; search snippets suggested ~0.46–0.53 BTU·in/(h·ft²·°F) at 200–400 °F, but this is unverified OCR and is not relied on. E22 cites clay / calcined-diatomite granules at "about 0.2 W/mK at 200 °C" as a comparison. Bonded Santocel beyond the J-M patents: not found.

**Take-away (derived from the above):** the 1950s Min-K family already reached ~0.052–0.058 W/(m·K) at 538 °C mean in air with a silica aerogel, zircon or ilmenite, and either a moisture bond, an impurity-derived ceramic bond, or phenolic resin. No 816 °C mean value was found for it.

**Judgement:** historical record confirms the opacified-aerogel pressed-body route and three bond types (moisture, in-situ ceramic, organic). Nothing found for diatomite or magnesia that approaches the target; that is a negative search result, not evidence of absence.

---

## 3. Search queries used

Queries that produced documents used above:

1. `silica fume microsilica microporous thermal insulation fumed silica replacement high temperature thermal conductivity opacifier`
2. `patent microporous thermal insulation "volatilised silica" OR "silica fume" OR "microsilica" pressed opacifier heat insulating body` → E03, E04, E05, E12
3. `microporous heat insulating body pyrogenic silica pressed "calcium hydroxide" hardening steam OR "water vapour" OR "humid" patent Wacker OR Grünzweig OR Micropore`
4. `Wärmedämmformkörper pyrogene Kieselsäure Trübungsmittel Härter Calciumhydroxid Wasserdampf Härtung Patent` → E09, E17, E18
5. `patent fumed silica thermal insulation molded body "magnesium oxide" OR "calcium hydroxide" dry mixed pressed "steam" cured "calcium silicate hydrate" binder microporous without wetting` → E13, E14
6. `Nichias dry-pressed fumed silica thermal insulation humidity curing compressive strength capillary condensation paper Ohmura …` → KEM 697:433 (snippet)
7. `castable OR mouldable OR "moldable" microporous insulation fumed silica patent wet mix sets cement binder thermal conductivity "microporous" trowelable sprayable` → E10, E20
8. `patent "free-flowing" OR "pourable" microporous insulation granules pyrogenic silica opacifier granulate fill cavity furnace "storage heater" OR kiln wall vibration compacted thermal conductivity` → E21
9. `expanded perlite fumed silica composite thermal insulation interstices filled high temperature thermal conductivity patent …` → E23
10. `Johns-Manville Min-K patent 1950s "silica aerogel" opacifier asbestos phenolic "thermal insulating bodies" US2808338 OR US2811457 …` → E26, E27, E28, E29
11. `patent microporous insulation granules bonded binder "granules" pyrogenic silica opacifier pressed pre-compacted granulate moulded body binder contact points …` → E22, E30, E31, E38
12. `patent thermal insulation "exfoliated vermiculite" "microporous" OR "pyrogenic silica" pressed body radiant heater base Ceramaspeed OR Microtherm …` → E24, E25, E42, E43
13. `"Asahi Kasei" heat insulating material silica powder "large particles" "small particles" molded body "thermal conductivity at 800" OR "800°C" patent US application` → E44, E15
14. `insulating castable OR "insulating concrete" fumed silica OR aerogel OR "nanoporous" hydraulic binder thermal conductivity "at 800 °C" below 0.1 W/mK patent …` → E33, E34, E35
15. `silica aerogel render plaster thermal conductivity elevated temperature … Empa Stahl aerogel based mineral rendering` → E36
16. `patent heat insulating material pyrogenic silica aqueous slurry cast OR "wet process" hydrophobic silica foam "calcium silicate" OR cement binder dried microporous … freeze drying OR foaming capillary shrinkage avoided` → E37
17. `气相二氧化硅 绝热板 干法压制 氢氧化钙 OR 氧化镁 蒸汽养护 OR 湿热养护 增强 纳米孔 专利` → E16
18. `Lian Kondo Naito "fumed silica" "specific surface area" fibrous compact thermal conductivity laser flash high temperature …` → E45

Queries with **no useful hit** for their intended target (negative results):

19. `"silica fume" nanoporous OR microporous thermal insulation board pressed "thermal conductivity" 800 °C glass fiber SiC opacifier journal` — no silica-fume paper; returned E19 and fumed-silica work.
20. `"silica fume" based thermal insulation material low thermal conductivity high temperature "microsilica" instead of "fumed silica" nano insulation board study conductivity 600 °C` (extended) — nothing on silica fume.
21. `微硅粉 纳米孔绝热材料 导热系数 气相二氧化硅 替代 高温 遮光剂 压制` — nothing on point.
22. `"silica fume" OR "microsilica" porous ceramic foam gelcasting ultra-low thermal conductivity high temperature insulation "W/(m·K)" 800 °C measured` — only sintered foams at 0.2–1.0 W/(m·K) (snippets, not opened).
23. `Elkem patent microsilica thermal insulation "amorphous silica" particles "thermal conductivity" insulation material microporous OR vacuum panel core microsilica` — no Elkem insulation patent found.
24. `"silica fume" vacuum insulation panel core OR "microporous insulation" low cost substitute fumed silica thermal conductivity study pore size "silica fume" compact gaseous conductivity` — nothing on silica fume.
25. `"silica fume" "thermal insulation" pressed OR compact "mean free path" OR "Knudsen" nanoporous powder insulation low-cost …` (extended) — nothing on silica fume.
26. `sepiolite OR palygorskite OR attapulgite fumed silica opacified thermal insulation composite binder high temperature thermal conductivity patent OR paper nanoporous` — nothing on point.
27. `海泡石 OR 凹凸棒石 气相二氧化硅 纳米孔 隔热板 遮光剂 高温 导热系数 专利` — nothing on point.
28. `sepiolite fibre fumed silica "thermal insulation" composite board OR "nano-porous" sepiolite reinforced "fumed silica" thermal conductivity high temperature paper` (extended) — only sepiolite–aerogel sol-gel papers (snippets).
29. `patent heat insulating molded body "sepiolite" "fumed silica" OR "pyrogenic silica" OR "silica aerogel" opacifier pressed OR dried binder "sepiolite" microporous insulation board` — no sepiolite document.
30. `"magnesium silicate hydrate" OR "M-S-H" binder "silica fume" OR "fumed silica" thermal insulation dry pressed humid curing porous low thermal conductivity lightweight MgO microsilica insulation board` — only M-S-H cement chemistry papers (snippets: MgO + silica fume reacts slowly at 20 °C); no insulation work.
31. `"microporous" insulation "moldable" OR "mouldable" OR "castable" OR "putty" product fumed silica high temperature data sheet thermal conductivity 800 °C Excelfrax OR Microtherm OR Promalight OR "WDS" moldable` — only boards, shells, mats.
32. `aerogel refractory castable OR "aerogel castable" OR "aerogel cement" high temperature thermal conductivity 600 °C 800 °C silica aerogel granules calcium aluminate OR geopolymer OR phosphate binder measured` — no hot-state data.
33. `patent thermal insulation "expanded perlite" OR vermiculite OR diatomite coated OR filled "pyrogenic silica" OR "silica aerogel" OR "precipitated silica" voids between granules filled microporous powder composite insulation board conductivity` — only ordinary perlite boards.
34. `microporous insulation opacifier comparison iron oxide OR magnetite OR ilmenite OR zircon vs silicon carbide vs TiO2 fumed silica compact thermal conductivity high temperature extinction coefficient particle size study` — leads only (snippets; see section 4).
35. `Santocel silica aerogel thermal conductivity high temperature White 1939 Industrial Engineering Chemistry "silica aerogel" opacifier silicon powder Kistler mean temperature` — the 1930s journal papers were not found.
36. `"85% magnesia" thermal conductivity Btu in/hr ft2 F mean temperature diatomaceous earth block "Sil-O-Cel" OR "Superex" historical insulation conductivity table 1000 F` — no usable primary source.
37. `calcined diatomite insulating brick OR block thermal conductivity mean temperature 500 °C 800 °C W/mK data sheet moler brick density 500 kg/m3` — vendor listings without temperature basis.
38. `Asahi Kasei patent heat insulating material silica "small particles" "large particles" average particle diameter 50 nm to 100 µm powder molded body thermal conductivity 800 °C infrared opacifying particles` and `Asahi Kasei Chemicals "powder, molded body" … 0.2 W/m·K or less` — first attempt missed; sibling Asahi Kasei family members not located.
39. `"high humidity" reinforcement nano-silica insulation material compressive strength 1.65 MPa hygroscopicity 23% Key Engineering Materials 697 433 abstract fumed silica dry process` — confirmed bibliographic details only.

Not searched (scope / time): Espacenet and J-PlatPat native interfaces, CNIPA, DEPATISnet, CPC-class browsing (C04B 30/02, F16L 59/02, C04B 2111/28), forward-citation chains of E13 and E44, and the older German documents listed in section 4.

---

## 4. Inaccessible or unopened sources

| Source | Why it matters | Status |
|---|---|---|
| Key Eng. Mater. 697 (2016) 433–436, "Performance of Nano-Silica Insulation Material Enhanced by High Humidity-Reinforcement Method" (doi 10.4028/www.scientific.net/KEM.697.433) | Independent (non-patent) report of humidity strengthening of dry-pressed fumed silica | scientific.net and sciencegate.app both HTTP 403; abstract-level content seen only in search snippets |
| Lian et al., "Effect of fumed silica properties on the thermal insulation performance of fibrous compact", Ceram. Int. (2015), ScienceDirect S0272884215008329 | Possible particle-size effect data | HTTP 403 |
| "Micro-nano scale heat transfer mechanisms for fumed silica based thermal insulating composite", Int. Commun. Heat Mass Transf. (2020), ScienceDirect S0735193319302581 | Radiative share versus temperature | HTTP 403 |
| Caps & Fricke-type paper, Int. J. Thermophys., doi 10.1023/A:1006691731253 (opacified powder fillers; magnetite, SiC, TiO₂, carbon black) | Opacifier comparison (H7) | Redirected to Springer login; not read |
| 2021 study on SiC and Mie screening of Fe₂O₃ / TiO₂ / ZrO₂ opacifiers in fibre-reinforced fumed silica (373–1173 K) | Opacifier comparison (H7) | Seen as snippet only; not located or opened |
| ASTM C319-55 (85 % magnesia block) | Historical k(T) | HTTP 404 |
| US 8,562,880 B2 (Nichias, parent of E13) | Parent claims | Google Patents returned HTTP 404 twice; not read |
| E13, E14, E15, E20, E21, E34, E35, E40 second halves | Claims / citation lists | Only E13's second half was read; for E14, E15, E35, E40 the claims were not read |
| E12 Figures 1–2; E13 Figures 7, 9, 11; E14 Figure 4 | Conductivity and strength curves | Images not readable by the text extractor |
| Documents cited inside opened patents but not opened: DE 1 671 186, DE 2 036 124, DE 2 524 096, DE 2 712 625, DE 2 747 663, DE 2 748 307, DE 2 754 956, DE 2 942 087, EP 0 027 633, EP 0 048 947, EP 0 090 883, EP 0 594 469, GB 2 256 192, GB 2 318 489, WO 2006/097668, WO 2011/083174, WO 2011/066209, US 4,564,547, US 4,636,416, US 6,099,749, US 5,122,291, BE 857 490 | Older G+H / Wacker / Micropore art on binders, granules, sheathing | Not opened; described here only as characterised by the citing patents |
| Kistler & Caldwell (1934) and White (1939), Ind. Eng. Chem., on aerogel conductivity | Historical k(T) for Santocel | Not found |
| Other Asahi Kasei family members of E44 and related "powder / moulded body" filings | May hold more 800 °C data for large-particle silica | Not located |

## 5. Caveats for whoever uses this note

- A documented search is not a novelty or freedom-to-operate opinion. Active patents were found in the exact area of H2 (Nichias) and near H4 and H6 (Evonik, Johns Manville); their scope against any specific recipe needs a qualified reading of the granted claims in each jurisdiction.
- The single 800 °C number for a coarse-silica body (E44) and the 400 °C numbers for fume bodies (E03) are patent examples on non-optimised compositions. They bound expectations; they do not prove the target is unreachable.
- Patent conductivity methods differ (guarded hot plate, cyclic heat, heat-flow meter, unspecified) and "mean temperature" is not always stated. Do not mix them into one curve without checking each source.

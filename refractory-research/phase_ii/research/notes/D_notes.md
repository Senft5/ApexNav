# Branch D notes (Phase II): absorbing opacifiers, radiation barriers, laminates

Started 2026-12-08. Builds on Phase I `research/notes/D_radiation.md` (sources D01-D44 there; Phase II ids
below restart at D01 in `D_sources.csv` and are prefixed "P2-" in prose where confusion is possible -- all
ids in this file and its CSVs refer to the Phase II `D_sources.csv` unless marked "PhI-Dxx").

Formula used for absorber screening (DERIVED, small-particle / Rayleigh absorption limit, valid for x = pi d/lambda << 1):
  mass absorption coefficient kappa_m = (6 pi / (lambda * rho_p)) * Im[(m^2-1)/(m^2+2)]  [m2/kg]
For a large absorbing particle (geometric limit), kappa_m -> 3 Q_abs / (2 rho_p d) with Q_abs <= 1.
Bulk absorption coefficient alpha = 4 pi k / lambda.

## 3. Radiation barriers in air

### 3.1 High-temperature MLI with fibrous spacers (D01, opened full)
- Gold-coated ceramic foils (10.4 um) between Saffil alumina-fibre spacers, 48 kg/m3 overall, 13.3-26.6 mm thick,
  1-4 foils, 300-1300 K, 1.3e-5 to 101 kPa (measured, steady-state, +/-7.5 %).
- At dT = 1000 K across the sample: 4 foils/13.3 mm gave k_e 3.4x lower than 1 foil/26.6 mm **in vacuum**, but
  only **1.2x lower at 13.3 kPa** (Sec. 5.1). k_e rises steeply between 1e-3 and 13 kPa then slowly to 101 kPa
  (Fig. 4). Authors: "At high pressures, both gas conduction and radiation are significant, and therefore, the MLI
  is not as effective."
- Decision reading: in air at 1 atm, reflective layers only remove the radiation term; the floor stays
  gas (~0.07 W/(m K) at 816 C in coarse spacing) + solid. Foils between coarse spacers **cannot** reach < 0.08 at
  816 C mean in air, because the gas term alone is ~0.071 (Phase I anchor). Foils are a radiation tool only, and
  only worth it where the spacer is itself sub-micron-pored or where the remaining gas term is acceptable.
- Bound (DERIVED): N parallel foils of emissivity eps in air, spacing s, with gas k_g: per gap
  k_eff = k_g + 4 sigma T^3 s / (2/eps - 1). At 816 C mean (T = 1089 K, 4 sigma T^3 = 293 W/(m2 K)), eps = 0.1,
  s = 1 mm: radiative part = 293*0.001/19 = 0.0154 W/(m K); total >= 0.071+0.015 = 0.086. Even perfect foils
  leave k >= k_gas(s). So foils in air are capped at ~0.07 at 816 C unless gaps < ~3 um (impractical).

## 1. Absorbing opacifiers: high-temperature evidence

### 1.1 Spinel blacks (Cu-Cr, Cu-Fe-Mn, Cu-Cr-Mn) -- D02 (opened full)
- 25 um coatings of spinel nanoparticles in a silica binder (cured stepwise to 750 C in air) were measured for
  directional spectral emissivity 2-22 um up to 800 C. Solar absorptance 0.955-0.972 (Table 1, RT).
- **Spectral emissivity of the spinel coatings increases with temperature at wavelengths below 8 um**, repeatably
  over cycles (authors: intrinsic optical-property evolution, not degradation); Pyromark 2500 shows no significant T
  dependence. This is direct measured evidence that transition-metal spinel absorption in exactly the 2-8 um band
  strengthens (or at least does not weaken) at 800 C, and that the pigments survive a 750 C air cure in a silica
  matrix.
- One of the pigments (Cu0.5Cr1.1Mn1.4O4) is a commercial ceramic colour from a Chinese pigment maker (Foshan Huayi),
  i.e. a stock ceramic-stain item, not a lab synthesis.
- Limitation: these are coating emissivities (absorption + scattering + substrate); no n,k or mass absorption
  coefficient can be extracted without a radiative model. Exposure time at 800 C in the measurement was < ~hours.

### 1.2 Iron-bearing glass / slag glass (dissolved Fe2+/Fe3+) -- D04, D05 (opened full). NEGATIVE.
- Fe2+ in silicate glass absorbs in a band at 1.0-1.1 um; Fe3+ gives only a UV tail. At 1200-1400 C the Fe2+ band
  **weakens with temperature** (D04 Sec 2.3.1). The darkest commercial melts (amber, olive, emerald green) still have
  photon mean free paths of 0.7-1 cm in the 1-2.5 um window (D04 Table 1): absorption ~100-140 m-1, i.e.
  **~0.04-0.06 m2/kg** (DERIVED, rho 2400).
- D05: a nuclear waste glass with 6.87 wt% Fe2O3 is still radiation-dominated at 1150 C (beta_R << 10 cm-1 =>
  mass extinction << 0.4 m2/kg); only the melt containing spinel crystals (Fe/Cr) suppressed radiation, and the
  crystal extinction exceeded ion absorption by >= 10x.
- Bound (DERIVED): for an absorber with bulk absorption coefficient K, small or large particles of it can give at
  most a mass absorption ~K/rho_p while optically thin per particle (K d << 1). To contribute e = 30 m2/kg at
  20 wt% loading the absorber needs K/rho >= 150 m2/kg, i.e. K >= ~4e5 m-1 (k >= ~0.1 at 3 um). Fe-glass
  (K ~ 1e2-1e3 m-1 even scaled to 10 wt% FeO) is **2-3 orders of magnitude short**. Iron-bearing slag GLASS is
  not an opacifier in the 2-5 um band; only crystalline Fe-Mn-Cr spinels / magnetite-type phases are. This
  refutes hypothesis 3 for "iron-bearing slag glass" unless the slag is crystallised to spinel (and stays so in air).

### 1.3 Ilmenite -- D06 (opened full, RT only)
- Reflectance-derived RT optical constants: authors classify < 7 um as "strong absorption" and 7-13 um as a
  transmission window with k ~ 1e-2; k > 0.1 beyond 13 um. Numbers at 2-5 um are only in Fig. 14 (not read by eye).
- In air above ~600-800 C ilmenite oxidises to pseudobrookite + rutile (Phase I PhI-D29), so RT constants are not
  service constants. The only service-relevant evidence remains the NIST oxidised-ilmenite board (PhI-D04/D05,
  e ~ 50 m2/kg at 35 wt%).

### 1.4 Own Mie screening of absorbers vs scatterers (DERIVED/model; RT optical constants D07, D08)
Method: Bohren-Huffman Mie for isolated spheres in air (my code, scratchpad `code/mie_rosseland.py`); mass
coefficient = 1.5 Q/(rho_p d); transport extinction e_tr = e_abs + e_sca (1-g); Rosseland harmonic mean over
1-20 um with dEb/dT weight at 1089 K; values are per kg of PURE particle (multiply by mass fraction for a mix,
before harmonic averaging with the matrix). Independent scattering assumed (dense packing lowers scatterers more).

| particle, d (um) -> | 0.2 | 0.5 | 1 | 2 | 5 |
|---|---|---|---|---|---|
| magnetite (absorber, k~1.2) | 399 | 824 | 653 | 251 | 78 |
| wustite (k~0.2-0.5) | 151 | 364 | 555 | 237 | 74 |
| hematite (k~0.03, scatterer n~2.6) | 27 | 165 | 477 | 221 | 72 |
| a-SiC film constants | 29 | 300 | 777 | 374 | 119 |
| basaltic glass (n~1.5, k~5e-4) | 5 | 51 | 203 | 261 | 89 |

Reading:
- **The PI's hypothesis 3 is half right.** Above ~1 um all candidates converge (geometric limit ~ 3/(2 rho d)), so
  an absorber is *not* better than a scatterer at 2-5 um size. The absorber's real advantage is at **sub-0.5 um
  (pigment-grade) sizes**, where magnetite keeps 400-800 m2/kg while hematite/SiC/glass collapse to 5-30.
  Pigment-grade (0.1-0.5 um) blacks are the cheapest powders on the market, so a *stable* absorbing black pigment at
  5-10 wt% would give e ~ 20-80 m2/kg of composite (DERIVED, magnetite constants as proxy).
- Magnetite itself oxidises to hematite in air (Phase I PhI-D30); pigment-size hematite is a weak opacifier (27 m2/kg
  of particle at 0.2 um). So the question becomes: which black spinel keeps magnetite-like k in air at 816 C?
  Candidates are the oxides manufactured by calcination in air at >= 900-1100 C: Mn-ferrite / Fe-Mn blacks, Cu-Cr(-Mn)
  spinel blacks, Co-Cr-Fe blacks. Using magnetite constants for them is an ASSUMPTION (no n,k found for any of them).
- Fe-bearing glass (basaltic glass proxy) absorbs ~1-3 m2/kg (Planck mean) whatever the size: it only works as a
  1-3 um **scatterer** (~200-260 m2/kg pure), i.e. like any n~1.5 mineral powder. A crushed 1-3 um rock/glass powder
  is therefore a legitimate cheap scatterer, but needs fine classification; sub-0.5 um fractions are useless.
- Caveat: RT constants; in a packed bed at 20-40 % solids dependent scattering reduces scatterer efficiency more than
  absorber efficiency; g from isolated-sphere Mie.

### 1.5 Stability and retail form of black spinels and Mn oxides
- Vendor heat-stability ratings (definition/test not stated): Mn-ferrite PBk 26 600 C (Shepherd BK0444, mean 9.1 um,
  D09); copper chromite PBk 28 800 C (Shepherd BK0430, mean 1.1 um, D10). Search snippets (not opened) give 700 C for
  another PBk 26 grade and 800-900 C for PBk 28 grades. These ratings are colour-retention ratings in plastics/coatings,
  not phase-stability limits; both are made by calcination at high temperature. **816 C is at or above the rated
  limit of every black spinel found**; no 1000 h air exposure data found.
- Mn oxides in air (D11 snippet only): MnO2 -> Mn2O3 ~570 C; Mn2O3 -> Mn3O4 ~990 C (pO2- and size-dependent; other
  snippets 750-1100 C). At 816 C service the stable phase is bixbyite Mn2O3; a hot face >~950-1000 C would cycle
  Mn2O3 <-> Mn3O4 (3.4 % mass change, O2 release/uptake). MnO2 (cheap pottery-supply item) would convert during the
  first firing. No IR n,k found for Mn2O3 or Mn3O4: their absorber status at 2-5 um is UNKNOWN (black colour only
  proves visible absorption).
- Hematite: visible reflectance darkens to near-black by 800 C (D12, snippet; Urbach band-edge shift). That is a
  visible-band effect; it says nothing reliable about k at 2-5 um. Mironov 2021 (D13, abstract only) nonetheless
  names iron sesquioxide as a promising high-T opacifier from measured 0.9-4.7 um coefficients -- contrary to my RT
  Mie ranking; the full text (paywalled) is the most important unopened source for this branch.

## 2. Measured opacifier comparisons hot (beyond Phase I)

### 2.1 McDonnell Douglas 1972 HCF mullite felt screening (D14, opened full; NASA CR-123945)
- 11 opacifiers at 1/3/6 wt% in ~232 kg/m3 mullite-fibre felt, oxy-acetylene torch at 1232 C hot surface, time for the
  cool face to reach 249 C (Table VIII). Controls 183-185 s. Best: 1 % ZrSiO4 and 1 % SiC (236 s), 3 % Co3O4 (222 s),
  3 % C (227 s), 1 % ZrO2 (224 s). NiO, SnO, TiO2 and K-titanate gave ~0-10 % gain. No monotonic loading trend
  (thickness varied 0.70-0.85 in). Co3O4 was rejected "because of its potential to act as a fluxing agent".
- **Reducing fibre diameter from 6 to 4.7 um improved the torch time 30-40 % (341-363 s -> 436-501 s), more than any
  opacifier** (p. 141). Matches my Mie result that 1-3 um sized scatterers are effective; fibre diameter is the
  cheapest "opacifier" in fibrous bodies.
- Transient screening only; not k. Measured.
- Mironov 2021 (D13): the Fe2O3 "promising" conclusion was from **Mie modelling** (search snippet of abstract: "The
  effect of Fe2O3, Si3N4, TiO2, graphite, ZrO2, TiN, TiC, AlN opacifiers was numerically analyzed using Mie theory");
  only SiC, ZrO2, TiO2 were measured. So it is not measured contrary evidence for hematite.

### 1.6 Chromite (natural Fe-Cr spinel) -- the cheapest stable black spinel candidate
- Chromite flour (ground foundry/pigment-grade chromite, 200-2500 mesh) is sold in bulk at ~$0.4-0.75/kg FOB China
  (D21, marketplace snippets, not US retail). It is used as a black/green colourant in glass and ceramic bodies.
- Oxidation in air: chromite oxidises "much more poorly" than magnetite; Fe-rich then Cr-rich sesquioxide nucleates out
  of the spinel at 800-1100 C (D19, D20, snippets; a 1963 JCerSJ snippet: surface Fe2O3/Cr2O3 ratio rises at 700-1100 C).
  So chromite degrades slowly at the surface rather than converting fully like magnetite (< 15 min at 180 C for fine
  magnetite, PhI-D30). Whether the IR absorption survives that surface sesquioxide is UNKNOWN.
- No n,k or IR emissivity for chromite found (searched). NiCr2O4 powders ~0.91 emissivity (snippet only).
- Cost bound (DERIVED): opacifier cost per litre = w * rho * price. At rho 300 kg/m3 and w = 0.10: retail pottery
  MnO2/black iron oxide ($8-16/kg, D22) => $0.24-0.48/L (at or over the whole $0.25/L stretch budget); chromite flour
  bulk ($0.4-0.75/kg) => $0.012-0.023/L. Only bulk mineral-grade blacks are compatible with the cost target.

## 3 (cont). Laminates and platelets (task 4)
- Mica: through-plane k of muscovite crystal ~0.8 vs ~5 W/(m K) in-plane (D17 snippet; ~6x), diffusivity anisotropy
  ~10x (D16 snippet). Muscovite film datasheet 0.3 W/(m K) at 20 C (search snippet). Dense mica paper/board is a
  ~0.2-0.5 W/(m K) material: useful as a facing/skin, not as insulation.
- Vermiculite: board 0.18 W/(m K) at 600 C (Phase I A34, 400 kg/m3); loose exfoliated 0.058-0.071 at ambient
  (vermiculite.org snippet); k rises steadily with T, attributed to radiation (D18 abstract). No high-T loose-fill
  numbers found (Phase I also failed). Platelet alignment does NOT suppress the gas term (inter-flake gaps are
  um-to-mm), so a vermiculite or mica laminate is capped near 0.071 + radiation at 816 C like any coarse-pore body.
- DERIVED bound for a stack of N semi-transparent platelets (n ~1.55, non-absorbing): each surface reflects
  ((n-1)/(n+1))^2 = 4.7 %; a flake reflects ~9 % per pass, so ~10 flakes per optical "screen" -- platelets are weak
  radiation screens unless they absorb (Fe-bearing vermiculite/biotite partly does; no IR data found).

## 5. Where Rosseland diffusion fails (task 5) -- DERIVED, standard radiative exchange
- Two grey parallel surfaces, emissivity eps, gap s: k_rad,gap = 4 sigma T^3 s / (2/eps - 1). At 1089 K,
  4 sigma T^3 = 293 W/(m2 K). With eps = 0.9 (opaque oxide walls): k_rad = 239 * s. So an open void of 100 um adds
  ~0.024, 300 um ~0.07, 1 mm ~0.24 W/(m K) along its length. **Any connected void or crack wider than ~30-40 um in
  the heat-flow direction costs >= 0.01 W/(m K) at 816 C**, regardless of how good the matrix extinction is.
- Packed beds of opaque grains (textbook Damkohler / Zehner-Schlunder form k_r = 4 F sigma T^3 d, F ~ 0.6-1; formula
  not re-read from a primary source in this session): k_r ~ 175-290 * d at 1089 K => grain/void size must be
  < ~35-60 um for k_r < 0.01. Coarse cheap aggregates (perlite 0.3-3 mm, expanded clay, vermiculite flakes) are
  therefore radiation-dominated unless their inter-particle voids are FILLED with an opacified fine powder.
- Rosseland is valid only when the photon mean free path 1/(e rho) << all void sizes and the wall thickness. For
  e = 50 m2/kg, rho = 300 kg/m3: 1/(e rho) = 67 um; so a body with 50-300 um voids is in the transition regime and
  must be treated as matrix-Rosseland + void surface-exchange in series/parallel.
- Phase I anchor check: loose perlite 0.26 at 816 C = 0.07 gas + ~0.19 radiation is consistent with effective radiating
  gaps of ~0.6-0.8 mm (DERIVED: 0.19/239 = 0.8 mm), i.e. bead-scale voids with semi-transparent glass walls.

## 3 (cont). Foils in the cool zone (hypothesis 4)
- Aluminium: emissivity ~0.05-0.06 bright/unoxidised at 500 C, ~0.19 "oxidised" at 599 C (Engineering Toolbox via search
  snippet; not a primary source); melts at 660 C, so only for zones < ~500 C. Stainless: 316L oxidised 500 h at 300 C
  went 0.28 (429 K) -> 0.38 (1096 K) (snippet); oxidised 304 at 800-1100 C is higher still (not opened). No crumpled-foil
  ("Alfol") k(T) measurement was found (MIT 1931 thesis exists, not opened).
- DERIVED estimate, Alfol at 300 C mean (T = 573 K, 4 sigma T^3 = 42.7 W/(m2 K)), eps 0.05, gap 5 mm (convection
  assumed suppressed): k_rad = 42.7*0.005/39 = 0.0055; k_gas(air, 573 K) ~ 0.045 (Lemmon-Jacobsen, PhI-c1 table
  interpolation); total ~ 0.05 W/(m K) -- no better than rock wool in the same zone. Foil wins only in vacuum (D01:
  3.4x) and loses most of its edge once gas conducts (D01: 1.2x at 13 kPa). Hypothesis 4 is true for cost (both nearly
  free) but foil offers no conductivity advantage over mineral wool at 1 atm; mineral wool is easier.

## 6. Hypotheses with estimates or bounds
H-D1 (supports H3 in modified form). A stable sub-micron black spinel at w = 0.10-0.15 in a 300 kg/m3 silica-type body
  gives e_composite ~ 40-120 m2/kg (DERIVED: magnetite-proxy pure-particle e_tr 400-800 m2/kg at 0.2-0.5 um x w),
  i.e. k_rad(816 C) ~ 0.011-0.033 W/(m K). Requires: k ~ 0.5-1 at 2-5 um retained in air at 816 C. Evidence it might:
  Cu-Cr-Mn spinel coatings get MORE emissive below 8 um at 800 C (D02). Unknown: n,k of any spinel black; long-term.
H-D2 (refutes H3 for glass). Dissolved Fe in glass/slag cannot opacify: bound e_abs <= K/rho <= ~0.4 m2/kg even at
  7 wt% Fe2O3 (D05), ~0.06 m2/kg for amber glass (D04), vs >= 30 needed. Crystallised (spinel-bearing) slag might work.
H-D3 (size, not absorption, for coarse powders). Above ~1 um all candidate particles converge to e_tr ~ 3 Q/(2 rho d):
  ~75-120 m2/kg at 5 um, ~220-370 at 2 um (Mie, pure). A 1-3 um classified mineral/glass powder (any n >= 1.5) is a
  valid scatterer; the cheapest "opacifier" may be the fine (<5 um) fraction of a ground rock or fibre diameter
  (D14: 6 -> 4.7 um fibre gave +30-40 % torch time, more than any opacifier).
H-D4 (bound on cheap aggregate bodies). Any connected void > ~35 um costs >= 0.01 W/(m K) at 816 C; a perlite/vermiculite
  skeleton must have its inter-particle voids filled by opacified fines, and the effective radiating gap must be
  < ~50 um to keep void radiation < 0.015.
H-D5 (foils). In air at 1 atm, reflective layers cannot push k below the gas conductivity of the gap (0.071 at 816 C for
  gaps >~10 um): radiation barriers alone cannot meet < 0.08 at 816 C mean.
H-D6 (Mn oxides). At 816 C the stable phase is Mn2O3 (bixbyite); hot faces above ~950-1000 C cycle Mn2O3<->Mn3O4 with
  3.4 % mass change. IR absorber status unknown; cheap pottery MnO2 is a plausible but untested absorber.

## 7. Strongest contrary evidence
- Mironov 2021 (D13) names Fe2O3 a promising high-T opacifier (but from Mie modelling, abstract-level only).
- Hematite darkens towards black by 800 C (D12, visible only); if its 2-5 um k rises by >~10x when hot, hematite (the
  cheapest red oxide, $0.5-1/kg bulk) would become a fine-size absorber and H-D1's need for a spinel disappears.
  RT k data disagree by 3 orders of magnitude (PhI-D section e), so this is genuinely open.
- Vendor heat-stability ratings of spinel blacks are 600 C (PBk 26) and 800 C (PBk 28), below or at 816 C (D09, D10).
- D14: in a real fibrous body at 1232 C hot face, opacifier choice gave noisy, non-monotonic gains (0-28 %).

## 8. Ranked practical experiments (cheapest decisive first)
1. Hot-emission screen (kiln + cheap IR thermometer/thermal camera with 2-5 um or 8-14 um band; or transmission through
   a thin pressed layer on a hot plate): 1 wt%, 5 wt%, 10 wt% of black iron oxide, red iron oxide, MnO2, chromite flour,
   copper chromite, rutile, 1-3 um ground basalt/glass in fumed silica or silica fume; fire 24 h and 200 h at 850 C in air;
   compare before/after colour, XRD and emitted signal. Decides H-D1/H-D6 and the hematite question.
2. k(T) of a 300 kg/m3 silica-fume/fumed-silica compact with 10 % chromite flour vs 10 % pottery MnO2 vs 10 % SiC F1200
   (benchmark) in a hot-face/cold-face plate test to 850 C (Phase I rig).
3. Thermogravimetry/kiln mass log of chromite flour and MnO2 at 850 / 1000 C for 100 h (stability, O2 cycling).
4. Void test: same opacified powder with and without 0.3-1 mm perlite aggregate at equal density (checks H-D4).
5. Alfol vs rock wool at 200-400 C (low priority; expected no k advantage).

## 9. Failed / incomplete searches
- No n,k (any temperature) found for spinel blacks (CuCr2O4, MnFe2O4, Fe-Mn blacks), Mn2O3, Mn3O4, Co3O4, CuO (IR),
  chromite, pseudobrookite. Ilmenite RT n,k exists only in a figure (D06).
- No high-temperature (> 300 C) IR optical constants for hematite or magnetite; no spectral data on hematite 2-5 um k vs T.
- Mironov 2021 full text (paywalled); Peletskii & Shur 2007 vermiculite numbers (paywalled); Alfol crumpled foil k(T)
  (only a 1931 MIT thesis record); vermiculite/mica high-T through-plane k; NASA 1972 core.ac.uk opacified silica felt
  (TiO2 10 % best, >20 % at 760 C mean; snippet only, page 403).
- Long-term (>= 100 h) air-aging of any black spinel at 800-1000 C with IR measurement.
- Daryabeigi 2006 Fig. 4 values at 101 kPa were not read by eye (only the text ratios used).

# Branch C notes: fundamentally different chemical bonding mechanisms

Started 2026-12-08. Appended as sources are opened. Builds on Phase I `research/notes/B_binders.md`
(ids B01-B56 there; not repeated) and decision D7 (`research/decision_log.md`). New source ids here are C01, C02, ...
Labels: measured / vendor / patent / derived / model / assumed / unknown. "Hot" means the temperature basis is stated
per datum (MEAN vs hot-face). Most pages were read through a fetch tool that returns a model-written extract;
numbers taken from such extracts are flagged where the extract was uncertain.


## Summary (read first)
1. Binders do raise k, but the exchange rate differs ~10x by chemistry and delivery. Same-density pair ROSLIM H/GH
   (C11): x1.9 strength for +0.004 W/(m.K) at 800 C. Fumed-silica board + 10 wt% liquid binder (C10, 600 C hot face):
   aluminium phosphate x2 flexural for ~+0.004; alkali silicates x2.6-3.5 for +0.025-0.043 (x1.5-2 in k).
2. Derived answer to "minimum binder for 0.3 MPa at 85 % porosity": binder volume is negligible (<0.1 % of solid in
   any neck model); the cost is neck stiffness: k_solid ~0.005-0.011 W/(m.K) at 816 C (Fricke stiffness bound and
   sqrt-scaling from ROSLIM H). Phase I D7's five-fold neck penalty is an upper bound, too high by ~3-10x for
   contact-confined bonds, about right for liquid alkali-silicate binders.
3. Mechanical holding by stitching costs more than good chemical hardening: Microtherm QUILTED vs PANEL, same core,
   +0.011 at 800 C (+28 %) (C16/C17). Commercial boards are binder-free at 0.12-0.15 MPa.
4. Phosphate bonds are not inert hot: AlPO4-SiO2 bond crystallises at ~650-700 C; phosphate foam k up to x3 after
   1000 C (C01).
5. Carbonate/hydrate bonds (CaCO3 > ~535 C in air, derived; 85 % magnesia rated ~316 C; MKPC; MOC/MOS) are cold-zone
   only. Cold sintering needs 100-500 MPa (excluded). A plastic-clay bond can form on first firing at 600-800 C
   without vitrification (C15, dense body) - untested in porous insulation.

## 0. Derivation first: what does 0.3 MPa at 85 % porosity cost in solid conduction? (derived, my arithmetic)

### 0.1 Neck (Rumpf) route, as in D7
Rumpf's tensile strength of a bonded packing of equal spheres (diameter d=2R, porosity eps, coordination N_c,
bond force F): sigma_t = (1-eps)/pi * N_c * F / d^2, with N_c*eps ~ pi, so sigma_t ~ ((1-eps)/eps) F/d^2.
A bond neck of radius a and bond tensile strength sigma_b carries F = sigma_b*pi*a^2, so
  sigma_t ~ ((1-eps)/eps) (pi/4) sigma_b (a/R)^2            (size-independent)
Solid conduction through the same necks (constriction resistance 1/(2 k_s a) per contact; simple cubic gives
k/k_s = a/R exactly; generalised): k_solid ~ (N_c (1-eps)/pi) k_s (a/R)   (upper bound: no dead ends, no tortuosity)
At eps = 0.85, N_c = pi/eps = 3.7: sigma_t = 0.139 sigma_b (a/R)^2; k_solid = 0.177 k_s (a/R).
For 0.3 MPa with a flaw-limited bond strength sigma_b = 20 MPa (assumed): a/R = 0.33 and, by D7's ring volume
(a/R)^4 = 16 phi_b/(3 N_c), binder = 0.7-1.3 vol % of the particle volume (N_c 3-6).
Then k_solid = 0.177 x 1.6 x 0.33 = 0.09 W/(m.K) at 816 C (k_s of silica glass ~1.6 assumed hot).
This is obviously far too high compared with real pressed fumed-silica boards of 250 kg/m3 that hold ~0.9 MPa
in compression (B08) yet have a solid term of a few mW/(m.K). Conclusion: the uniform-sphere neck picture
(the basis of D7) overpredicts the coupling by ~10x for fractal/aggregate networks, because load and heat both
travel along a sparse backbone with dead ends. D7 should therefore be read as an upper bound, not an estimate.

### 0.2 Stiffness (Fricke) route -- the binder-independent bound
For porous networks the solid conduction is tied to the network's sound velocity: lambda_s = lambda_0 (rho/rho_0)(v/v_0)
(Fricke relation for aerogels; source being checked, see C-sources). Since v = sqrt(E/rho), any bonding that raises
stiffness raises solid conduction as sqrt(E) at fixed density, whatever the chemistry.
A required compressive strength sigma_c with a brittle failure strain e_f gives E ~ sigma_c/e_f.
Worked case (derived): rho = 330 kg/m3 (85 % porosity of rho_0 = 2200), sigma_c = 0.3 MPa:
  e_f = 2 %  -> E = 15 MPa, v = 213 m/s, lambda_s = 1.4 x 0.15 x 213/5720 = 0.0078 W/(m.K) at RT (~0.011 hot)
  e_f = 5 %  -> E = 6 MPa,  v = 135 m/s, lambda_s = 0.0049 at RT (~0.007 hot)
(v_0 = 5720 m/s from E = 72 GPa, rho_0 = 2200 kg/m3 for silica glass; lambda_0 = 1.4 RT, ~1.6-2.0 at 800 C.)
Reading: the mechanical requirement alone sets a solid term of roughly 0.005-0.011 W/(m.K) at 816 C for a
silica-like skeleton. That is affordable within 0.08 if gas is Knudsen-suppressed and radiation is controlled.
The binder's job is to deliver strength with large failure strain (tough, compliant bonds; fibres) rather than
high stiffness; a bond chemistry that adds stiffness without toughness costs conduction for nothing.

## 1. Direct test of the neck argument: k before and after a binder in a microporous body

**C10 (Jo et al. 2016, J. Korean Ceram. Soc., measured, full text + figures read as page images)** is the only
controlled before/after test found so far. Base body: 80 % fumed silica (312 m2/g), 10 % glass fibre, 10 % SiC,
dry-pressed at 20 atm, dried 120 C. Liquid binders added at 5 and 10 wt% (K silicate; two Na silicates; Aremco 542
aluminium phosphate; a 76 %-solids phosphate compound). Small plates on a furnace at 400 or 600 C hot face, cold-face
temperature by IR camera, calibrated against guarded-hot-plate k (r = 0.96-0.97, Table 2).
- No binder: flexural 0.075 MPa; cold face 159 C at 600 C hot face (GHP k of the same composition 0.041 at 600 C).
- 10 % alkali silicates: flexural 0.195-0.26 MPa (x2.6-3.5); cold face +11.5 to +20 C, i.e. by the paper's own
  calibration about +0.025 to +0.043 W/(m.K) (x1.5-2.0 in k) (derived from Fig. 7b).
- 10 % phosphates: flexural 0.11-0.15 MPa (x1.5-2.0); cold face +2 to +3.5 C, about +0.004-0.008 (x1.1-1.2).
- 5 % phosphate AP-2: flexural 0.10 MPa (x1.3) with cold face 1.5 C LOWER (within scatter).
- Authors' own conclusion: binders raise heat transfer "due to an increase in contact points" and simultaneously
  raise strength; phosphates gave "loose bonding".
Reading (derived): across five binders, the k penalty tracks the strength gain, as the stiffness (Fricke) argument
of section 0 predicts, but with very different exchange rates: alkali silicate costs roughly 0.021-0.023 W/(m.K)
per 0.1 MPa of flexural gain at 600 C hot face (PS +0.12 MPa/+0.025; SS-1 +0.17/+0.037; SS-2 +0.185/+0.043),
aluminium phosphate AP-1 roughly 0.005 (+0.075 MPa/+0.004). Nothing here is at 816 C, and
silicate fluxing at 816 C would add sintering on top (Phase I B02: 10 % soda cut the limit from 950 to 600 C).
This is the first measured support for D7's direction (binders do raise k) and against D7's magnitude for the best
chemistry (phosphate at 10 wt% was x1.1-1.2, not x5).

**C02 (Lian et al. 2015, Nichias co-author, snippet only)**: hydrophilic fumed silica gave both higher k and higher
strength than hydrophobic in fibrous compacts; 1.58 MPa fracture strength, 0.0282 W/(m.K) at 400 C, 80.1 % porosity.
Same coupling, from surface chemistry rather than binder (silanol bridging).

**C01 (phosphate geopolymer foam, measured)**: metakaolin + H3PO4 foams, 580-730 kg/m3, 69-76 % porosity, k 0.07-0.09
at 28 C (needle probe). After 3 h at 1000 C, porosity slightly ROSE but k rose up to threefold (measured at RT).
The amorphous Al-P-Si-O bond crystallised to tridymite/cristobalite-type AlPO4-SiO2 solid solutions from about
650-700 C (DTA exotherm 694 C), mullite + cristobalite at 1000 C. So a phosphate "geopolymer" bond is not inert at
816 C: crystallisation and neck coarsening raise k even while porosity rises. Contrary evidence to the hope that a
phosphate bond is thermally passive.

**C07 (sepiolite-modified silica-sol fibre board, abstract)**: 75-90 % porosity, 0.063-0.15 W/(m.K) over 200-800 C,
sepiolite used to stop silica-sol agglomerating at fibre crossings (binder distribution, not amount, is the lever).
**C08 (abstract)**: colloidal silica binders in mineral-wool boards form "clot-like hubs at junctions"; with
silicate + polysiloxane, equivalent k to a phenolic-bonded board at higher compressive strength (RT; numbers not read).

## 2. 85 % magnesia: a binder-free, crystal-interlock body, and why it stops at ~300 C
- C04 (patent, opened): dolomite is calcined and slaked; CO2 dissolves Mg as bicarbonate (liquor ~3 % Mg(HCO3)2)
  while Ca stays as CaCO3; the clarified liquor is boiled (>200 F) to precipitate basic magnesium carbonate needles
  (~2 % solids suspension), which are thickened, mixed with ~15 % asbestos, filter-moulded at ~30 psi and dried.
  Example block 15.7 lb/ft3 = 251 kg/m3 (derived). No added binder: strength comes from interlocking precipitated
  crystals plus fibre. Water to remove: a 2 % suspension means ~50 kg water per kg of solid before filtering (derived).
- C03 (ASTM C319-55, snippet): service "up to approximately 600 F" (316 C, surface temperature), >=85 % hydrated
  basic magnesium carbonate, max 14.0 lb/ft3 (224 kg/m3).
- Why ~300 C (inference, chemistry well known but no source opened here): hydromagnesite-type basic carbonate loses
  water and then CO2 between roughly 250 and 550 C; the needle network becomes MgO pseudomorphs, shrinks and loses
  strength. Conductivity table not found (searches failed).
- Lesson for Phase II: crystal interlock grown from solution (85 % magnesia, xonotlite) can hold 220-250 kg/m3 with
  zero binder, but the interlocking phase itself must survive 816 C. Hydrated or carbonated interlock phases do not.

## 3. Cold sintering: excluded
- C09 (snippet): amorphous silica + 25 wt% 5 M NaOH at 250 C and 500 MPa for 24 h gives 5 % porosity and quartz.
  Diatomite cold-sintered at 100-300 MPa reaches ~90 % relative density (snippet). Pressures are 100-1000x a hobby
  press and the process aims at dense bodies with alkali left behind. Impossibility for this brief: at the
  <1 MPa a hobbyist can apply over a board, dissolution-precipitation only happens where capillary water sits, i.e.
  at contacts, which is exactly the humid-cure route already in Phase I (B08). Cold sintering adds nothing new.

## 4. Strength-for-conductivity exchange rate: the best anchors (vendor + measured)
- **C11 (NICHIAS catalogue, vendor, pages read as images):** ROSLIM Board H and GH, both 250 kg/m3, both rated
  1000 C. H: 0.54 MPa (10 % strain), k 0.027/0.032/0.040 at 400/600/800 C. GH: 1.02 MPa, k 0.032/0.037/0.044.
  Doubling strength at constant density cost +0.004-0.005 W/(m.K) (+10-19 %). The catalogue does not say how GH is
  hardened; Nichias's humid-hydroxide cure patent (Phase I B08) is the likely route (inference).
- If k_s scales as sqrt(strength) (both the Rumpf-neck picture, strength ~ a^2 and k ~ a, and the Fricke stiffness
  picture give this exponent), the H-to-GH step implies H's own solid term is about 0.011-0.013 W/(m.K) at 400-800 C
  (derived; assumes all of the change is solid conduction).
- **Derived answer to the task question (0.3 MPa at 85 % porosity):** scaling from ROSLIM H,
  k_s(0.3 MPa) ~ 0.012 x sqrt(0.3/0.54) ~ 0.009 W/(m.K) for a well-bonded nano-silica network; the Fricke estimate of
  section 0 gives 0.005-0.011. A crude (a/R)^4 = 16 phi_b/(3 N_c) ring volume with a/R ~ 0.1-0.15 (needed only if the
  bond carries ~0.3 MPa through a sparse backbone) gives phi_b ~ 0.007-0.035 % of solid volume (N_c = 3.7; illustrative); i.e. the binder
  VOLUME is negligible; what costs conduction is the neck stiffness, not the binder mass. Minimum binder for
  0.3 MPa is therefore set by distribution (getting a bond at enough contacts), not by mass balance. Phase I's
  D7 five-fold penalty is an overestimate by roughly 3-10x for vapour-delivered or contact-confined bonds.
- **C10 exchange rates (600 C hot face):** alkali silicate ~0.022 W/(m.K) per +0.1 MPa flexural; phosphate ~0.005.
  ROSLIM H->GH: ~0.001 W/(m.K) per +0.1 MPa compressive. The order-of-magnitude spread between binder
  chemistries (and delivery: liquid vs vapour) is the real lever.
- **Commercial strength targets (C12, snippets):** microporous boards ship at 0.12-0.38 MPa compressive
  (Microtherm 1000R 0.15 MPa at 240 kg/m3; WDS Ultra 0.38 MPa). So 0.3 MPa is already at the strong end of the
  commercial range; 0.15 MPa would be acceptable for a kiln-wall infill held by a shell.

## 5. Other bond families (short entries)

### 5.1 Lime/carbonate contacts (controlled carbonation)
- CaCO3 contacts are thermodynamically unstable in air above roughly 535 C (derived from an empirical equilibrium
  fit seen only as a search snippet, C13; ~895 C at 1 atm CO2). On cooling the CaO left behind re-carbonates and
  hydrates (volume change, dusting). Verdict: a carbonation bond is a cold-zone (< ~500 C) bond only. In the hot
  zone of an 816 C wall it decomposes; whether it leaves useful CaO-silica necks (C-S... wollastonite above ~800 C)
  is unknown and would act as a flux-free but sinter-promoting contact (inference).
- C-S-H from lime + reactive silica: covered in Phase I (B08, B29): converts to wollastonite + SiO2 at 820-827 C for
  C/S 0.75-0.83; Nichias (B08) humid-cured hydroxide bodies show "no significant change" in k at 200-600 C. ROSLIM
  GH (C11) shows doubling strength costs ~+0.004 at 800 C, which is the best available proxy for this bond class.

### 5.2 Low-alkali silicates
- Retail lithium silicate "concrete densifier" (C14) has SiO2:Li2O 4-8 molar, ~20 % solids, i.e. 6-11 wt% Li2O on a
  dry basis. 5 wt% dry Li-silicate in a silica body adds ~0.3-0.55 wt% Li2O (derived). First liquid in Li2O-SiO2 is
  ~1028 C (Phase I B45), so no liquid at 816 C. But: alkali of any kind is a mineraliser for cristobalite and a
  sintering aid for nanosilica, and C10 shows silicate binders in general (K, Na) cost x1.5-2 in k already at 600 C
  hot face, before any fluxing. Lithium silicate in a nanosilica body is untested (gap). If used, use it only
  as a surface hardener or on the cool face.

### 5.3 Phosphates
- Aluminium phosphate binder in a fumed-silica/SiC board (C10): x1.5-2 flexural for ~x1.1-1.2 k at 600 C hot face:
  the best measured exchange rate found for an added liquid binder.
- But the bond phase is not inert hot: in metakaolin-phosphate foams (C01) the amorphous Al-P-Si-O bond crystallises
  to tridymite/cristobalite-type AlPO4-SiO2 at ~650-700 C and k rose up to x3 after 1000 C/3 h. At 816 C the bond
  phase will be crystalline AlPO4 (cristobalite/tridymite form) plus residual acid phosphate if heated fast (B34).
- AlPO4-cristobalite displacive transition was seen at ~113 C in C01 (vs 200-275 C for pure SiO2 cristobalite),
  i.e. a volume jump on every cool-down through ~100-200 C at the necks: a thermal-cycling crack risk (inference
  from C01 Sec. 3 lines 382-393).
- Consumer route (inference): phosphoric acid (rust converters, 'Ortho' etc., 25-85 %) + aluminium hydroxide or
  kaolin -> Al(H2PO4)3 in situ; cure 100-300 C; acid fumes and pH < 2 slurry; corrosive to steel shells.

### 5.4 Clay as binder
- Clay bonds strengthen just above dehydroxylation without vitrification (C15, patent): a bentonite-kaolin-illite-talc
  body fired at only 600-800 C reached MOR 21-26 MPa (dense, 1650-1800 kg/m3; 14-18 % water absorption).
  Dehydroxylation: kaolinitic 500-650 C, illitic ~550 C, an abnormal bentonite 520 C. Relevance: a few % of plastic
  clay can form its permanent bond on the kiln's FIRST heating, inside the 700 C manufacturing limit, with no
  added chemistry. Corning attapulgite data (Phase I B48): 2-5 % attapulgite carried 1.2-2.1 MPa MOR at 400-800 C in a
  dense extruded body.
- Contrary/unknown: no measured k of a clay-bonded nanoporous or 80-90 % porous body; clay must be dispersed wet
  (slurry), which Phase I found harmful to fumed-silica microstructure (capillary collapse), and clay films at
  contacts are plate-like with large contact area (bad for solid conduction per unit strength: inference).

### 5.5 Cold sintering: excluded (section 3).
### 5.6 Basic magnesium carbonate / Mg oxychloride / oxysulfate: excluded for the hot zone (section 2; Phase I B53/B54).

## 6. Mechanical holding (fibre, stitching, pockets, envelopes)
- **C16 vs C17 (Promat data sheets, vendor, opened):** same opacified, filament-reinforced pyrogenic-silica core,
  binder-free, in an E-glass cloth envelope. Rigid PANEL-1000R 240 kg/m3, 0.15 MPa: k 0.023/0.026/0.031/0.039 at
  200/400/600/800 C. QUILTED-1000R (25 x 25 mm stitch grid, 3-10 mm thick) 220 kg/m3, 0.14 MPa: 0.027/0.031/0.039/0.050.
  Quilting costs +0.011 W/(m.K) at 800 C (+28 %); 1200 grade +0.021 (+48 %). Causes (inference): thread and pinched
  seams are through-thickness solid/compressed paths; thin panels. So stitching through the insulation is a more
  expensive "bond" than a good chemical hardening step (ROSLIM H->GH +0.004 for x1.9 strength).
- Commercial microporous boards are binder-free and survive on 0.12-0.15 MPa (Microtherm 1000R/HY) from filament
  reinforcement + van der Waals/silanol contacts + an envelope. Design implication: a hobby insulation inside a steel
  can or between rigid skins needs only handling strength; put the strength in the container (envelope/pocket
  without through-stitches), not in the core.
- Fugitive organic binders give handling strength only: Corning bars without attapulgite crumbled to ~5 psi at
  400-800 C once methylcellulose burned out (Phase I B48). Starch/PVA/methylcellulose are therefore a forming aid,
  not a service bond (inference consistent with B48).

## 7. Hypotheses (new; each with a number or a bound)
- **C-H1 (strength-conduction law).** Solid conduction added by bonding scales as sqrt(strength gain) at fixed
  density, with a chemistry/delivery-dependent prefactor. Anchors: ROSLIM H->GH x1.9 strength, +0.004 at 800 C (C11);
  phosphate x2 flexural, ~+0.004 at 600 C hot face (C10); alkali silicate x2.6-3.5 flexural, +0.025-0.043 (C10).
  Prediction for a 330 kg/m3 nanosilica-type body at 0.3 MPa: k_solid 0.005-0.011 W/(m.K) at 816 C (section 0, 4).
  Falsifier: a bonded body with x2 strength and > +0.015 k at equal density with a vapour/contact-confined bond.
- **C-H2 (delivery beats chemistry).** Contact-confined delivery (vapour, adsorbed water, in-situ reaction at
  contacts) gives <= +0.005 W/(m.K) per doubling of strength; liquid binders that fill necks and gaps give +0.02-0.04
  per doubling (C10 silicates). Bound: a liquid binder at >= 5 wt% cannot give < +0.01 at 600 C hot face unless it
  forms "loose" porous deposits (C10 phosphate).
- **C-H3 (first-firing clay bond).** 2-5 wt% plastic clay (ball clay/bentonite) in a coarse-pore (1-3 um) matrix
  forms its permanent bond during the first kiln heat at 550-750 C without vitrification (C15). Estimated penalty:
  unknown; plate-like contacts suggest a worse exchange rate than phosphate (guess +0.01-0.02 W/(m.K) at 816 C for
  0.3 MPa). Cheap to test; only relevant for 1-3 um-pore bodies where k_total is already >= 0.06.
- **C-H4 (carbonate/hydrate bonds only for the cold zone).** CaCO3 (> ~535 C in air, derived), basic MgCO3 (85 %
  magnesia, rated ~316 C), struvite-K, Mg oxychloride/oxysulfate: impossibility bound for the 816 C zone; acceptable
  below ~300-500 C.
- **C-H5 (phosphate necks crystallise).** Any AlPO4-type bond at 816 C will be crystalline (tridymite/cristobalite
  form) after first heating; C01 measured k up to x3 after 1000 C in a 70 %-porous foam. Expect a k drift upward over the
  first heating for phosphate-bonded nanoporous bodies; bound the risk at x1.3-3 until measured at 816 C.
- **C-H6 (no binder may be best).** For a contained wall (steel can), the minimum-conduction design is binder-free
  with fibre filament and an envelope at 0.12-0.15 MPa (C17), i.e. k_solid unchanged; every bond adds >= +0.004.

## 8. Contrary evidence (against my own leads)
- C01: phosphate bond crystallises at ~700 C and k of a phosphate foam rose up to x3 after 1000 C, so the C10 phosphate
  advantage measured at 600 C hot face may not survive 816 C.
- C10 is a hot-face/surface-temperature screen on 6 mm plates, calibrated with r = 0.96-0.97 to GHP data; my k
  equivalents are read from bar charts (+-1 C ~ +-0.002 W/(m.K)). The body is fumed silica, not a cheap matrix.
- ROSLIM H vs GH (C11) is vendor data with an undisclosed difference between grades; the +0.004 might include
  composition changes, not only bonding.
- Quilting penalty (C16 vs C17) is confounded by thinner panels and 20 kg/m3 lower density.
- The Fricke sound-velocity relation was only seen as a secondary statement (C06); I could not open its origin.

## 9. Ranked practical experiments (cheapest decisive first)
1. **Same-density pair test (1 day, < $10):** press two identical discs of the Phase I matrix (e.g. S2/S3 body),
   one dry, one with 2-3 % Ca(OH)2 + 80 C/90 % RH 6 h box cure (Phase I B08 route). Measure crush strength and the
   hot-plate cold-face temperature (C10's method: hot face 600 and 816 C, IR thermometer on the cold face,
   calibrate with a known board). Decides C-H1/C-H2 for the actual matrix.
2. **Binder ladder on the same rig:** 5 % aluminium phosphate (phosphoric acid + Al(OH)3, or Aremco-type), 5 % lithium
   silicate densifier, 3 % ball clay, 0 %; after first 816 C soak re-measure (detects C-H5 crystallisation drift).
3. **Contained, binder-free control:** loose-filled/tamped body in a steel can with glass-cloth face and no
   through-stitches; compare with item 1 to price the bond at all.
4. **First-firing clay bond (C-H3):** 3 % ball clay in a 1-3 um-pore diatomite/perlite-fines body, dried at 110 C,
   then 750 C once; strength before/after; shrinkage.
5. Skip: cold sintering (100-500 MPa), MKPC, magnesium oxychloride/oxysulfate, 85 % magnesia chemistry for the hot zone.

## 10. Failed / blocked searches
- 85 % magnesia k versus mean temperature: no table found (ASTM C319 sample PDF 404; NBS report opened was about
  'Unibestos', not magnesia).
- Fricke/Lu sound-velocity relation: primary papers (Fricke et al. 1992 IJHMT; Lu et al. 1995 JNCS; Bi & Tang) not
  opened; Bheekhun 2013 review 403.
- Lian et al. 2015 (C02) full text and Ko et al. 2020 (C08) full text: 403.
- DTIC cold-sintering report page: 403 (numbers from snippet).
- Promat Microtherm data are opened; Morgan WDS sheets only as snippets.
- No study found that measures k at >= 800 C mean before and after a binder in a nanoporous body (the C10 600 C
  hot-face screen and the ROSLIM H/GH pair are the closest).
- No measured strength of any low-dose bond (lime, phosphate, clay) in a silica body AFTER 816 C exposure.

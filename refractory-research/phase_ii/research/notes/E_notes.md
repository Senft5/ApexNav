# Branch E notes: pore engineering and controlled mineral transformations

Started 2026-12-08. Priority: item 1 (calcium silicate hydrates). Labels: measured / vendor / patent / derived / model / assumed / unknown.
Phase I context: US 4,574,012 was C43 / B30. B notes read Table 1 k at 850 C as 0.240 / 0.185 kcal/(m.h.C) for "plain" 0.10 / 0.20 g/cm3; re-checked below.

## Log (appended as work proceeds)

### 1(a) US 4,574,012 (E01, opened full) — re-read
- Process (all examples): 49.6 parts quicklime (96.2 % CaO) slaked + 50.4 parts ground quartzite (96.4 % SiO2), water 27.5x solids,
  reacted 2 h at 15 kg/cm2G steam (about 200 C) to C-S-H(I); + 3 parts glass fibre + 5 parts opacifier; filter-pressed to
  300x300x50 mm; steam-cured at 10 kg/cm2G (Ex1) or 15 kg/cm2G (Ex4) to xonotlite; dried 15 h at 180 C. Ex3: reacted 8 h to
  xonotlite slurry, pressed and only dried (no post-cure). AUTOCLAVE throughout -> outside hobbyist brief.
- Text allows "reaction under atmospheric pressure then filter press then steam cure" (method 3) and a direct-dry route, but no example
  of a non-autoclaved product. Claims 1-7 cover SiC/Si3N4/ilmenite in filter-pressed calcium silicate; claim 1 does not require autoclave.
- Opacifier criterion: absorptivity >= 20 % over 2-5 um (0.1 wt% KBr disc); size 0.5-30 um, pref. 1-10; dose 0.5-20 wt%, pref. 1-10;
  "if amount exceeds the range k tends to be too great". Lists also TiO2, iron oxide, manganese oxide as eligible (no example).
- Xonotlite needles 0.1-0.3 um diameter; tobermorite laths a few um. Topotactic dehydration at 750-800 C weakens interlock.
- Table 1 (hot-wire, specimen temperature; values W/(m.K) = kcal x 1.163):
  | body | rho | 20 C | 300 C | 650 C | 850 C |
  |---|---|---|---|---|---|
  | plain (Comp. 1) | 100 | 0.040 | 0.076 | 0.174 | 0.279 |
  | plain (Comp. 1) | 200 | 0.056 | 0.094 | 0.151 | 0.215 |
  | +5 SiC 3 um (Ex1) | 100 | 0.040 | 0.067 | 0.143 | 0.204 |
  | +5 SiC (Ex1) | 200 | 0.056 | 0.087 | 0.134 | 0.163 |
  | +5 ilmenite (Ex4) | 100 | 0.038 | 0.069 | 0.141 | 0.217 |
  Correction to Phase I B30 note: 0.240/0.185 kcal are the COMPARATIVE (plain) values; the opacified values at 850 C are 0.175/0.140 kcal
  (0.204/0.163 W/(m.K)). Best opacified xonotlite in this patent is still 2x the 0.08 target.
- Derived decomposition (two-density fit k = a + b/rho at 850 C; radiation coefficient 390.6 x (1123/1089)^3 = 428):
  plain: b = 12.8 W/m.K.kg/m3 -> e_R ~ 33 m2/kg; a = 0.151. SiC: b = 8.1 -> e_R ~ 53 m2/kg; a = 0.122 (derived, two points only).
  The non-radiative remainder a = 0.12-0.15 at 850 C is ABOVE still air (0.074 at 850 C): gas in these bodies is not Knudsen-suppressed
  (transport pores are the inter-globule voids of xonotlite secondary particles, tens of um) and/or hot-wire overestimates; at 20 C the
  100 kg/m3 body (0.040) is also well above still air (0.026). Interpretation: autoclaved xonotlite is a continuum-gas body with fibrous
  solid, not a nanoporous one. Its BET/internal nano-texture does not govern transport. (derived; caveat: two-point fit, hot-wire on
  opaque-poor bodies at high T can be biased by radiation.)
- Strength after 24 h at 1000 C: plain 100 kg/m3 1.0 kgf/cm2 (from 6.4 as made), + SiC 4.5. At 850 C the plain body keeps ~80 %.

### 1(a) related opacified-xonotlite patents
- E02 US 4,647,499 (Osaka Packing, prio. 1983; opened full). Autoclave (191 C, 12 kg/cm2, 5 h, stirred, water 15-20x solids) gives
  globular shell-like xonotlite secondary particles 5-150 um OD; opacifier added BEFORE reaction gets enclosed in the globules, so
  21-70 wt% opacifier keeps strength (added after reaction or to C-S-H(I) before steam cure: strength collapses / body shrinks).
  k (JIS A 9510 pipe, MEAN temperature, only to 350 C), ~150 kg/m3, W/(m.K): plain 0.050 (70) / 0.094 (350); 45 % hematite 0.51 um
  0.043 / 0.069; 45 % rutile 0.044 / 0.066; 30 % SiC 3.5 um 0.044 / 0.067; 75 % opacifier worse (0.078-0.079 at 350) = solid term.
  Opacifier optimum 35-55 wt%, far above Mitsubishi's 5 %. Hematite (absorber, 0.51 um) performs like rutile and SiC here.
  Lime-milk "sedimentation volume" >= 10-15 ml (50 ml at water:lime 120:1, 20 min) is the stated key to 0.1 g/cm3 bodies: a cheap
  hobbyist-measurable quality test for slaked lime reactivity (patent).
  Amorphous silica (10 % white carbon, Opsil-II, ferrosilicon dust, diatomite, fly ash) added AFTER reaction lowers k at 70 C mean by
  ~10 %: i.e. fine silica partly fills the inter-globule voids. No data above 350 C.
- Note: Opsil-II (US 4,230,765) = xonotlite globules carbonated with CO2 (3 kg/cm2, 30 min, wet) then HCl-leached -> porous silica-gel
  globules 10-60 um that keep the shape. A topotactic route to a nanoporous silica pseudomorph (relevant to item 2).
- E03 DE 2940230 (Hari, 1979): earliest opacified CaSi board claim; SiC/TiC/TiN about 1 um, >= 30 g/m3 (!), no data. E04 US 4849195:
  Ti/Zr inside xonotlite globules; autoclave; no k. E06 US 4427611: filter-press at 30-80 C then autoclave steam cure; no k.
  None of these gives a non-autoclaved product with high-temperature k.

### 1(d) heating: C-S-H(I) vs xonotlite (E05, opened full; also Phase I B29)
- KEY CONTRARY FINDING for hypothesis 2: semi-amorphous C-S-H(I) and 1.13 nm tobermorite (Al-bearing, from opoka) shrink >11 % LINEAR
  between 715 and 815 C (E05 Fig. 4 text); authors limit tobermorite insulation to ~700 C. Pure xonotlite shrinks only 0.86 % to 1000 C;
  "even a small amount of C-S-H(I)" raises it to >= 2 %. Mechanism (E05): xonotlite -> wollastonite is topotactic (similar chain
  structure) with negligible shrinkage; C-S-H(I) -> wollastonite exotherm at 820-845 C has large shrinkage.
- Implication (derived): any non-autoclaved lime + reactive-silica body (product = C-S-H(I)/C-S-H gel, the phase that forms below 100 C)
  will see a large densifying shrinkage at the 816 C target. It is usable as an insulation matrix only below ~700 C, OR must be
  pre-fired (shrink first, then use), OR must be a minor phase/bond inside a rigid skeleton. This is a decisive constraint.

### 1(c) non-autoclaved C-S-H powders (commercial and patent)
- E10 US 5,399,397 (ORNL, Kollie & Lauf): Micro-Cel E (Celite) "formed by the reaction of diatomaceous earth and lime in the presence
  of a catalyst at about 79 C"; bulk density 5.8 lb/ft3 = 93 kg/m3; BET 120 m2/g. Tested in vacuum panels only (figure, R vs pressure,
  room temperature; at < 2 mm Hg better than precipitated silica 500LS). NO 1-atm high-temperature data.
- E09 US 4,557,916 (Huber): lime + precipitated silica, CaO/SiO2 0.5, 100 C, 2 h, atmospheric -> amorphous C-S-H powder with oil
  absorption 500 cc/100 g (rub-out); range of invention BET 100-400 m2/g, pour density 0.1-0.2, pack density 0.2-0.3 g/ml.
  Lime:water ~1:130 molar (very dilute: ~7 wt% solids). Alum (sulfate) lowers oil absorption; Na aluminate raises it.
- Derived: oil absorption 5 cm3/g at skeletal density ~2.3 means a powder that, packed to "oil-saturation", is ~1/(5+0.43) = 184 kg/m3
  with ~92 % porosity. So the hypothesis-2 floc densities of 90-200 kg/m3 ARE reached at 79-100 C without autoclave (patent/vendor).
  But these powders are C-S-H(I)/amorphous (low C/S), i.e. exactly the phase that shrinks >10 % near 800 C (E05).
- E11 (reference compilation): commercial Micro-Cel-type: CaO 19 / SiO2 67 / H2O 6-8 wt% -> C/S ~0.3 molar (derived): i.e. mostly
  unreacted/altered diatom silica coated with low-C/S C-S-H; ultimate particles 0.02-0.07 um; 95-175 m2/g; 240-256 kg/m3 bulk (a
  denser grade than Micro-Cel E 93 kg/m3). Made from lime + diatomite.
- E12/E13 Florite (Tomita; Tokuyama patent): petal-like gyrolite + amorphous SiO2, loose 70 / tapped 100-150 kg/m3, 160-230 m2/g,
  oil 3.2-4.8 mL/g. BUT made hydrothermally at 150-250 C (autoclave; E13 snippet only). Not a hobbyist route; useful as a density
  benchmark for "nano-foil" calcium silicate powders.
- No high-temperature (>= 600 C) conductivity was found for Micro-Cel, Florite or any loose/packed C-S-H powder in air.

### 1(c) historic pan-cast calcium silicate
- Every historic "pan-cast" calcium-silicate lagging opened (E15 1908 Armstrong; E14 1948 Ruberoid; Kaylo-type) is set by STEAM PRESSURE
  (125-150 psi, 7-10 h). Pan-cast = slurry poured into pans/molds, then autoclaved; not an atmospheric route.
- Useful statements: E14 "diatomaceous earth and lime react at low temperatures, below 212 F, forming calcium hydrosilicate. This reaction is
  quite fast"; slurry must be kept below 100 F because at ~140 F the diatomite-lime reaction makes the slurry too viscous to pour (i.e.
  C-S-H gel forms and sets up the floc network within minutes-hours at 60 C) (patent). Sand + lime does not react below ~250 F.
- E14 block 208-228 kg/m3: k 0.059 / 0.077 / 0.091 W/(m.K) at 93 / 204 / 288 C mean; rated to 1250 F (677 C).
- E16: a foamed diatomite + cement + lime green body is rigid enough to demould and cut after 20 h at 40 C at 85 kg/m3 (then autoclaved).
  Evidence that a ~85-100 kg/m3 lime/cement-diatomite foam survives demoulding without autoclave (green strength only; patent).

### 1(b) high-temperature k of calcium-silicate insulation: the floor
| body | rho kg/m3 | k at 800-850 C (W/m.K) | basis | source |
|---|---|---|---|---|
| xonotlite + 5 % SiC (autoclaved) | 200 | 0.163 (850) | hot wire | E01 |
| xonotlite + 5 % SiC | 100 | 0.204 (850) | hot wire | E01 |
| xonotlite plain | 100 / 200 | 0.279 / 0.215 (850) | hot wire | E01 |
| Promasil 1100 SUPER (opacified) | 300 | 0.125 (800 mean) | vendor | Phase I A31 |
| Promasil 1000L | 300 | 0.163 (800 mean) | vendor | Phase I A31 |
| Skamol SUPER-1100 E | 245 | 0.14 (800 mean) | vendor ASTM C182 | Phase I A32 |
| Calsitherm commercial panels | 170-550 | 0.12-0.15 (800) | vendor EN 12939 | E18 |
| Calsitherm patent foamed + rutile | 150-500 | ~0.06 (600 mean) | patent, single claim | E17 |
- The commercial floor at 800 C mean is 0.12-0.125 W/(m.K) (opacified, 245-300 kg/m3). The only sub-0.08 calcium-silicate claim found
  is a single 600 C value in E17, and the same company's measured product range is 0.12-0.15 at 800 C (E18). Treat E17 as unverified.
- Wei, Zhang & Yu (E07, E08: transient hot strip 300-970 K, 0.045 Pa to 1 atm; extinction > 7-10 m2/kg spectral) could not be opened
  (Springer redirect; abstract elided in OpenAlex/S2). Their k(T, p) curves would separate gas and radiation; still missing.

### Hypothesis 2 test: are calcium-silicate boards radiation-limited only? (derived)
- Two-density fits of E01 at 850 C give non-radiative remainders a = 0.12 (opacified) to 0.15 (plain) W/(m.K), ABOVE still air
  (~0.074 at 850 C). E02 explains the structure: the product is a packing of hollow globular xonotlite secondary particles 5-150 um OD
  (needles 0.1-0.3 um inside the shells), with "voids interspersed between the secondary particles". Transport pores are the
  inter-globule voids (~10-100 um), i.e. continuum gas. So commercial CaSi is BOTH radiation-limited AND gas-unsuppressed: opacifying it
  alone cannot reach 0.08; even with e -> infinity the floor is ~0.10-0.12 at 800 C (derived from a; with large uncertainty: two-point
  fits, hot-wire method, possible fibre/solid contributions).
- This is the clearest real-world case for item 6 (bimodal): fine-pored agglomerates + coarse inter-agglomerate voids behave like
  the coarse voids. The nano-texture (BET 30-60 m2/g in xonotlite; 100-200 in C-S-H powders) is irrelevant to transport unless the
  inter-agglomerate voids are themselves < ~1 um.
- Requirement for hypothesis 2 to work (model, Phase I anchors): k = k_gas(d) + 390.6/(e rho) + k_s. With rho = 200 kg/m3, e = 50 m2/kg
  (SiC/ilmenite xonotlite level, E01 derived) -> k_rad = 0.039. To total 0.08 needs k_gas + k_s <= 0.041 -> transport pores <= ~1 um
  (0.037 at 1 um) with k_s ~0. With e = 80 -> k_rad 0.024; pores ~1-2 um and k_s <= 0.01. So the network must be a continuous,
  homogeneous floc with no voids above 1-2 um, i.e. NOT globules and NOT a powder packing of 10-100 um agglomerates.
- E19 (NIST, Do/Bentz/Stutzman, opened full): two commercial CaSi boards are "a randomly packed arrangement of closed cell fibrous
  structures" (ellipsoidal globules); maximum pore dimensions 95 and 108 um by SEM. After 4 h at 1000 C: density 339 -> 288 and 506 ->
  445 kg/m3 (mass loss, no gross shrinkage), mm-scale cracking, collapse of inter-fibre filling; k at 400 C slightly higher after
  exposure. This independently confirms that the transport-controlling voids in commercial CaSi are ~100 um (measured).

### 1(c) low-temperature tobermorite (E20, abstract opened)
- 11 A tobermorite forms at ATMOSPHERIC pressure from opaline silica rock + lime (W/S 20): C-S-H gel first; tobermorite after 72 h
  at 90 C (300 h at 70 C); well crystallised after >480 h (20 days) at 90 C. Converts to wollastonite at ~800 C in air.
- So a hobbyist CAN make crystalline tobermorite without an autoclave (a 90 C water bath for 3-20 days; sealed against CO2).
  But per E05, Al-bearing tobermorite/C-S-H(I) shrinks >11 % at 715-815 C, so tobermorite is a <= 700 C material anyway.
  Xonotlite (the 1000 C phase) needs >= ~180-200 C in every source opened (E01, E02, E04, E05, E06): autoclave only. No atmospheric
  xonotlite route was found.

### Item 3: ambient-dried gels (brief)
- E21 (abstract): waterglass silica gels dried at ambient pressure WITHOUT silylation reach 280 kg/m3 after washing at elevated pH, and
  ~200 kg/m3 monoliths after aging the wet gel in a fresh-monomer (silicate) solution for 27 h (shear modulus 4 -> 20 MPa). The
  stiffening-by-aging route is the known way to limit capillary collapse. Pore size not given in the abstract (mesoporous expected,
  unknown). Open issues for 816 C: residual Na (washing efficiency), viscous sintering of a high-area gel at 800-1000 C (unknown here).
- Precipitated calcium silicate (Na silicate + CaCl2 or lime): the Huber-type route (E09) gives 100-200 kg/m3 pour density powders at
  100 C, atmospheric. Same caveat: these are agglomerated powders; their transport pores are inter-agglomerate (unknown size).

### Item 1 mass balance and cost (derived; prices from data/precursors.csv CH, SF, FE, SC)
- Slurry water in the patents: 15-50x solids (E02: 20-40x for ~100 kg/m3; E01 27.5x; E09 ~13x by mass). For 1 L of product at
  150 kg/m3: 0.15 kg solids in 2.2-7.5 kg water; nearly all removed by filtration/pressing. A saturated cake at 150 kg/m3 holds
  ~0.94 L pore water (porosity 1 - 150/2400): ~0.94 kg water to evaporate per litre = ~2.1 MJ/L latent (0.59 kWh/L) if no shrinkage.
  Calsitherm's industrial figure: 23.4 GJ/t primary energy, 41 % of manufacturing for drying (E18) = ~6 MJ/L at 259 kg/m3.
- Raw-material cost at 200 kg/m3, C/S ~1 (product ~42 % CaO, 45 % SiO2, 13 % H2O): Ca(OH)2 0.555 kg + silica fume 0.47 kg per kg
  product -> 0.555 x 1.54 + 0.47 x 2.76 = $2.15/kg -> $0.43/L. Add 30 wt% red iron oxide (E02 optimum band 25-55 %): ~0.086 kg/L x
  $5.51 = $0.47/L. Total ~$0.9/L (derived; diatomite instead of fume not priced in precursors.csv). At 100 kg/m3 about half.
  So hypothesis 2's "well under $0.5/L" requires <= ~100 kg/m3 or a cheaper silica (diatomite/RHA) and cheaper opacifier dose.
- Equipment: 90 C water bath or insulated tank (E17 used 60 C insulated tank 12 h), high-shear mixer, filter (vacuum/press), drying oven.
  No pressure vessel needed for C-S-H gel or (slow) tobermorite; xonotlite NEEDS an autoclave (>= ~180 C, 10-20 bar): OUT of hobbyist
  brief (pressure vessel).

## New hypotheses (each with number or bound)
- HE1 (bound, derived from E01/E02/E19): any calcium-silicate body made of globular secondary particles or agglomerates with ~100 um
  voids is floored at roughly 0.10-0.12 W/(m.K) at 800-850 C regardless of opacifier (non-radiative remainder 0.12-0.15 in E01).
  Commercial opacified boards (0.12-0.125 at 800 C mean) sit on this floor. To beat 0.08 the transport voids must be <= ~1 um
  (k_gas <= 0.037 at 816 C) AND e*rho >= ~10,000 kg/m2.m3 (k_rad <= 0.04), e.g. rho 200 with e 50.
- HE2 (testable): a non-autoclaved, high-shear-dispersed lime + silica-fume floc (C/S ~0.8-1, 60-90 C, 2-24 h) filtered without
  agglomerating could give a homogeneous C-S-H network at 120-200 kg/m3 with voids ~0.2-1 um (silica fume 0.15 um template). Estimate if
  it works and survives: k(816) = 0.02-0.037 (gas) + 0.03-0.04 (rad, 30 % hematite, e ~50) + 0.01 (solid) = 0.06-0.09. UNPROVEN:
  void size of such cakes was not found anywhere.
- HE3 (impossibility-style constraint, E05 + B29): the phase that forms below 100 C (C-S-H(I)/C-S-H gel, and Al-bearing tobermorite)
  converts to wollastonite at ~800-845 C with large shrinkage (>11 % linear measured on an Al-bearing tobermorite/C-S-H(I) powder).
  So a non-autoclaved C-S-H matrix cannot serve at 816 C unless it is pre-shrunk by firing to >= 850-900 C (which breaks the
  "made below 700 C" rule unless first service firing counts) or kept in the < 700 C zone. Expected volume change if 11 % linear:
  ~30 % volume, densifying 150 -> ~210 kg/m3 and coarsening pores (magnitude for Al-free low-C/S C-S-H: unknown).
- HE4 (graded wall use): tobermorite or C-S-H made at 90 C (tobermorite in 3-20 days at atmospheric pressure, E20) is a legitimate
  <= 700 C back-up layer. Benchmarks at 350 C mean: 0.069 (45 % hematite, 153 kg/m3) vs 0.094 plain (E02); opacified CaSi 0.084 at
  400 C, 0.101 at 600 C (Promasil Super). That is comparable to rock wool, so value depends on cost, not performance.
- HE5 (opacifier): in xonotlite at 850 C, 5 % ilmenite performs like 5 % SiC (0.217 vs 0.204 at 100 kg/m3, E01), and 25-45 % hematite
  0.51 um performs like rutile and SiC at <= 350 C (E02). Absorbing iron/titanium oxides are as effective as SiC in calcium silicate at
  equal mass; optimum dose ~35-55 wt% (E02), beyond which solid conduction wins (75 % worse). Supports PI hypothesis 3 at the
  "equal performance per kg" level; NOT shown above 350 C for hematite.

## Contrary evidence (strongest first)
1. Commercial opacified calcium silicate, the industrial version of hypothesis 2, measures 0.12-0.15 at 800 C (E18; Promasil Super
   0.125; Skamol 0.14) and the best patent example is 0.163 at 850 C (E01, 200 kg/m3, hot wire). The bodies are NOT only
   radiation-limited: derived non-radiative remainder 0.12-0.15 at 850 C (> still air), voids ~100 um (E19, E02).
2. C-S-H(I) and tobermorite shrink >11 % linear between 715 and 815 C (E05); only xonotlite (autoclave-only) is stable to 1000 C.
3. Non-autoclaved C-S-H powders (Micro-Cel 93-256 kg/m3, 95-175 m2/g; Huber pour density 100-200) exist, but NO high-temperature k
   in air was found for them; the ORNL work used them only in vacuum panels at room temperature (E10).
4. The single attractive number (0.06 at 600 C, E17) is an unsupported patent claim, and the same company's products measure
   0.12-0.15 at 800 C (E18).

## Ranked practical experiments
1. (cheapest, decisive) Shrinkage of a dried 90 C lime + silica-fume (and lime + diatomite) cake at C/S 0.8 and 1.0 after 24 h soaks at
   650 / 750 / 816 / 900 C: ruler/calipers on 50 mm bars. Kill criterion: > 3 % linear at 816 C. (Tests HE3.)
2. Floc and cake density: lime-milk sedimentation volume (E02 method: 50 ml at water:lime 120:1, 20 min; target >= 10-15 ml); react
   with silica fume at 60-90 C for 2, 6, 24 h at 20-40x water; record settled volume, vacuum-filtered cake density, drying shrinkage,
   dried density. Target 120-200 kg/m3 with < 5 % drying shrinkage.
3. Transport pore size: air-permeability (pressure drop through a disc, Kozeny-Carman) on dried cakes, dispersed vs agglomerated
   (high-shear vs hand-stirred). Target equivalent pore diameter <= 1 um. (Tests HE1/HE2.)
4. Hot-face/cold-face comparison in the same test kiln: cake + 0 / 15 / 30 % red iron oxide vs a Promasil/Skamol offcut, 816 C hot face.
5. Tobermorite at 90 C (3-20 days, sealed against CO2) vs 24 h C-S-H: XRD not hobbyist; use shrinkage at 750 C as proxy.

## Items 2, 4, 5, 6 (limited effort; see also above)
- Item 2: Opsil-II (E02, citing US 4,230,765): xonotlite globules carbonated wet with CO2 at 3 kg/cm2 for 30 min, then 6N HCl 1 min,
  washed -> porous amorphous silica-gel globules 10-60 um that keep the shape (patent). Topotactic, but needs HCl and the autoclaved
  precursor. Brucite/hydromagnesite -> MgO and gibbsite -> transition alumina: no primary numbers retrieved (searches failed; Cardiff and
  Springer copies bot-blocked). General caution (derived): pseudomorph powders inherit their precursor's packing, so internal BET
  pores do not set transport pores (same lesson as E01/E19); CaO from Ca(OH)2 rehydrates/carbonates in air (not verified here).
- Item 4 (dry open packings): no new data gathered; Florite tapped 100-150 kg/m3 and Micro-Cel 93 kg/m3 show that 'card-house'
  calcium silicate powders pack loosely without pressing (vendor).
- Item 5 (puffing): not researched (time).
- Item 6 (bimodal): E01 + E02 + E19 are the measured case: fine-pored globules (needles 0.1-0.3 um) with ~100 um inter-globule voids
  give a body whose non-radiative k at 850 C exceeds still air. Bimodality destroys the benefit of the fine pores.

## Failed / blocked searches
- Wei G., Zhang X., Yu F. (Int. J. Thermophys. 2007; J. Therm. Sci. 2009): Springer redirect to login; OpenAlex/Semantic Scholar have
  abstracts elided; Chinese search found no open copy. k(T,p) and extinction spectra of xonotlite therefore not obtained.
- "Ultra-light xonotlite" (< 100 kg/m3) with k at 800 C: not found.
- Micro-Cel current datasheet (Imerys): not found; only the ORNL patent and a reference compilation.
- Any measured k >= 600 C of a non-autoclaved lime-silica body or C-S-H powder in air: NOT FOUND.
- Pore-size distribution (Hg or permeability) of filter-pressed C-S-H cakes: not found.
- Drying shrinkage of dilute C-S-H flocs, and dilatometry of Al-free low-C/S C-S-H to 1000 C: not found (Rodriguez 2017 gives only
  transformation temperatures, Phase I B29).
- Brucite/hydromagnesite/gibbsite pseudomorph area vs temperature: no primary source opened (bot blocks).
- Patents named but not opened: US 3,001,882 text downloaded (Owens-Corning, inert additive in CaSi) but not mined; US 4,179,303
  (Owens-Corning xonotlite, iron chromite opacifier per search snippet) not opened; JP S60-155562 / S61-183160 (Nippon Insulation
  family) not opened.
- E22 US 3,001,882 (Owens-Corning, 1957): first systematic opacified CaSi; at 550 F (288 C) mean, 10 pcf (160 kg/m3) control 0.099
  W/(m.K); 1 % carbon black 0.087; 5 % graphite 0.077; iron chromite + carbon ~0.072 (OCR uncertain). Optimum additive 5-25 %;
  "15 % iron chromite gave no reduction over 10 %". Patent states dead air 0.045 at 550 F: the 160 kg/m3 body is 1.6x still air even
  at 288 C, again pointing to continuum-gas voids plus radiation. E23: tobermorite insulation limited to ~1200 F (649 C), xonotlite
  ~1800 F (982 C); xonotlite does not form with free Al ions (relevant: metakaolin/fly-ash silica sources push to tobermorite/C-A-S-H).

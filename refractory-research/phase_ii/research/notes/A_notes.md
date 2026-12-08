# Branch A — Natural mineral microstructures and biological minerals (Phase II)

Started 2026-12-08. Question: can a cheap natural or bio-derived mineral, used with its existing
microstructure, be the matrix of a high-temperature insulation, and what is its MEASURED k at 600-1000 C?
Phase I already holds: Skamol Hipor moler brick (A33, 550 kg/m3: 0.17 at 800 C mean), Techno-Physik vermiculite
board (A34), Perlite Institute loose perlite chart (A36). Not repeated here.

## Findings (appended as found)

### A1. Loose diatomaceous earth measured hot (A01, NBS 1963) — the best primary anchor found
- Flynn, J. Res. NBS 67C (1963): radial-flow apparatus, commercial diatomaceous earth, in-place bulk density
  150 kg/m3, air, 1 atm, temperatures are MEAN ((T_core+T_shell)/2), dT 30-60 K, uncertainty <= 3 %.
- Fit eq (9) (p.132): k [mW/(cm.K)] = 0.414 + 1.114 (T/1000) + 0.072 (T/1000)^2, T in C.
  Evaluated (derived): 0.053 at 100 C, 0.099 at 500, 0.111 at 600, 0.135 at 800, **0.137 at 816 C mean**,
  0.160 at 1000 (past sintering onset).
- Sintering: after the 946 C mean test the sample was "slightly fused together, but easily broken apart"
  and k rose; footnote: commercial DE may contain enough clay to sinter as low as 800 C.
- Same apparatus: alumina powder 400-440 kg/m3 = 0.18 at 816 C. A low-density diatom powder beats a
  dense-grain powder at 3x lower density.
- Meaning: loose DE at 150 kg/m3 is about HALF loose perlite (128 kg/m3, 0.26 at 816 C, Phase I A36),
  and below the 550 kg/m3 moler brick (0.17 at 800 C mean, Phase I A33). This is evidence for a
  cheap powder matrix at 0.137 with no opacifier.
- Derived decomposition (model, assumptions stated): if gas ~0.05-0.06 (inter-particle pores of a few um
  at 816 C) and solid ~0.01, radiation ~0.07 => e = 390.6/(0.07*150) ~ 37 m2/kg. That is plausible for a
  fine silica powder with some Fe/clay. Halving radiation (e ~ 75 m2/kg via an opacifier) would give
  ~0.10-0.105; the gas term then dominates, so the floor for air-filled loose DE is ~0.08-0.09 unless
  inter-particle pores shrink to ~1 um (compaction raises solid conduction).

### A2. Rice-husk ash (A02, A03) — contrary evidence
- Chemex US 9868149 (A03): "highly crystalline" RHA (>75 % crystalline SiO2 + feldspar), 200-400 g/L,
  k 0.12-0.13 at 100 C and **0.39-0.40 at 1000 C** (patent, method/basis not stated). Hot RHA beds are
  poor: coarse husk-skeleton particles (most of the bed is 0.1-1 mm grains) leave large voids and silica
  is IR-transparent at 1.5-4 um. Interpolating linearly (derived, rough) gives ~0.30 at 816 C.
- Refratechnik US 11150022 (A02): RHA + water glass plate, example 730 kg/m3: 0.17-0.21 at 700 C and
  0.25-0.29 at 995 C (DIN EN 993-15 hot wire, isothermal specimen; patent ranges).
- Black RHA's carbon (up to 5 wt%) is an opacifier only in reducing conditions; in air at 816 C it burns
  out. Burning RHA above ~700-800 C, especially with K2O, crystallises cristobalite (silicosis hazard) —
  literature well known; not re-sourced here.
- Verdict: RHA as-received is a granular body whose transport pores are the voids between 0.1-1 mm husk
  fragments, not its internal nanopores (BET is internal). It only becomes useful if milled to <10 um and
  opacified, at which point it is just another amorphous silica powder (like DE) with crystallisation risk.

### A3. Historic US diatomite products (A04-A06; Johns-Manville/Celite, OCR scans on Toxic Docs)
- Sil-O-Cel Insulating Powder (natural DE, fine): loose ~192 kg/m3, packed 240-272 kg/m3, limit 1600 F
  (871 C). Coarse grade 352 kg/m3 packed, 1600 F. Calcined granular C-3 449 kg/m3, 2000 F (A06 p.14).
  So the 150 kg/m3 NBS sample (A01) was lighter than the trade powder's loose density.
- Superex block (calcined DE + "other insulating materials" + asbestos fibre), 384 kg/m3: 0.097 at
  149 C, 0.108 at 371 C, **0.118 at 538 C mean**; 2.7 % shrinkage at 1038 C (A04, A05). Superex-M
  (336 kg/m3, 1500-1600 F limit): 0.107 at 538 C mean. No data above 1000 F mean were published.
  Linear extrapolation of the 700-1000 F slope to 816 C gives ~0.135 (derived; probably low because
  radiation grows as T^3).
- Sil-O-Cel 16L brick (33-35 pcf, ~545 kg/m3): 0.133/0.154/0.176 at 260/538/816 C mean; C-33 calcined
  brick (497 kg/m3) 0.296 at 816 C; Super brick (641 kg/m3) 0.316 at 816 C. CALCINED (high-limit) diatomite
  bricks are ~1.7-1.8x worse than natural ones at the same temperature: calcination sinters frustules
  (solid paths) and converts to cristobalite. The natural material has the low k but the 871 C limit.
- Implication: the hobbyist target (816 C service) sits right at the natural-DE limit (1600 F = 871 C).
  Flux-calcined pool-filter DE is already cristobalite-rich and sintered (and a silica hazard).

### A4. Palygorskite/sepiolite on heating (A07, A08)
- Natural palygorskite (A07, Table 3): BET 67 m2/g as received, 74 after 350 C, 86 after 550 C, **61 m2/g
  after 750 C for 4 h** although XRD shows the channel structure destroyed. So the external needle surface
  (the only area that matters for transport-pore size) survives 750 C; only channels (sub-nm, irrelevant
  to gas transport) collapse. Weight loss ~14 % to 300 C and dehydration complete by ~750 C.
- Sepiolite: N2 BET ~300 m2/g commonly reported (range 80-350); part of this is structural micropores
  (one study: total 290, external 170 m2/g) (A08, snippet only).
- Derived pore scale: for needles (cylinders) of density 2.2-2.6 g/cm3 with external area 60-170 m2/g,
  equivalent needle diameter d = 4/(rho*S) ~ 10-30 nm. In an 85 % porous felt the hydraulic pore size is
  ~ d*phi/(1-phi)*(2/3)... order 0.1-0.3 um. That is Knudsen-class at 816 C (gas 0.007-0.017) IF the felt
  can be kept at 85 % porosity. Whether attapulgite granules (cat litter, oil-dri) are that open is doubtful:
  litter granules are calcined/extruded at ~500-600 kg/m3 granule bulk density (see Branch B for SDS data).
- Still unknown (searched, not found): any MEASURED k of sepiolite/palygorskite boards or loose powders
  above 400 C in air.

### A5. Kaolin as an as-received open powder (A09-A11) — new quantitative hypothesis H-A1
- EPK (air-floated, Florida): BET 28.5 m2/g, median 1.36 um; loose 32.4 and packed 46.2 (units not shown,
  presumably lb/ft3 => 519 and 740 kg/m3) (A09, snippet only; must be verified by Branch B or by weighing).
- Derived: loose porosity = 1 - 519/2600 = 0.80. Mean platelet thickness t = 2/(rho_s*S) = 27 nm.
  Hydraulic pore diameter d_h = 4*phi/((1-phi)*rho_s*S) = 4*0.80/(0.20*2600*28500) = 0.22 um.
  (Real powders are bimodal: agglomerate voids are larger; this d_h is a lower bound.)
- Michot et al. (A10): kaolin green bodies and bodies treated below 1050 C keep room-temperature
  k < 0.3; densification/mullite/cristobalite raise it to ~3 above 1050 C. So kaolin's microstructure
  does not sinter appreciably at 816-1000 C, unlike flux-bearing diatomite (A01 sinters ~946 C).
- Dehydroxylation (450-700 C) releases 13-14.5 wt% water (A11) and causes some shrinkage; a pre-calcined
  (metakaolin) powder avoids in-service shrinkage of this step.
- **H-A1 (model, to test):** a loose or lightly tapped metakaolin/kaolin bed at ~500 kg/m3 with ~0.2-0.5 um
  transport pores: gas 0.015-0.03 (Phase I anchors), radiation 390.6/(e*500) = 0.039 at e = 20 m2/kg or
  0.016 at e = 50, solid unknown (0.02-0.06 for a platelet powder at 20 % solid with point/edge contacts,
  assumed). Predicted 816 C mean: 0.07-0.13 W/(m.K) at ~$0.4-1.0/kg x 0.5 kg/L = $0.2-0.5/L.
  Impossibility bound: if solid conduction at 20 % solid exceeds ~0.06 (as in pressed powder compacts),
  the bed cannot beat 0.10. The A01 alumina powder at 400-440 kg/m3 measured 0.18 at 816 C — a dense-grain
  powder at similar density was poor; kaolin's 27 nm platelets should give finer pores than that alumina,
  but this is the single most important unknown. NO measured hot k of a low-density kaolin powder was found.

### A6. Diatomite grades and thermal limits (A06, A12, A13; mostly snippet-level)
- Natural DE: trade limit 1600 F (871 C) for Sil-O-Cel powder and natural brick (A06); NBS saw slight
  sintering after ~946 C mean (A01). Calcination area loss: ~22 m2/g at 650 C to ~2 m2/g at 1000 C (A13,
  snippet); opal -> cristobalite complete at ~1100 C without flux, ~200 C lower with Na flux (A13).
- Flux-calcined (pool-filter) DE: 35-70 % cristobalite in several SDSs (A12); already sintered and
  coarsened; calcined DE bricks are 1.7x worse than natural (A06). Use NATURAL (food/feed) DE only, and
  only to ~850 C hot face, or protect it behind a 900-1000 C layer.

### A7. Exfoliated vermiculite (A14-A16)
- Loose exfoliated vermiculite 85-130 kg/m3, k 0.058-0.071 at room temperature (A16 and search snippets).
  No measured loose-fill k above 400 C was found. Peletskii & Shur 2007 (300-1100 K) is paywalled (A14).
  Secondary: Russian vermiculite-clay insulating refractory 400-600 kg/m3, 0.11-0.18 at 650 C (A15).
- Exfoliated flakes are mm-scale with um-thick lamellae and voids of 10-100 um: continuum-gas class
  (>= 0.07 at 816 C) plus radiation through flake gaps. Its iron (Fe2O3 ~8 %) gives some absorption.
  Useful as a cheap spacer/aggregate, not as a Knudsen matrix.

### A8. Decomposition of the NBS DE curve (model; A01 eq 9)
- Fitting k(T) = a*k_air(T) + b + g*T^3 to eq (9) over 100-950 C: with a = 0.6-1.2 the radiative part at
  816 C is 0.03-0.05 (e = 50-80 m2/kg), solid 0.02-0.04; free fit gives a = 1.8, radiation 0.012
  (e ~ 220). The split is ill-conditioned, but every fit says loose natural DE at 150 kg/m3 is NOT
  radiation-dominated: its 0.137 is mostly gas in the 1-10 um voids between frustules (~0.06-0.09) plus solid.
- This contradicts the brief's working assumption that radiation dominates cheap insulation, for this
  one material: DE frustules (10-50 um, with 0.1-1 um areolae) are themselves efficient scatterers.
  Contrast perlite at 128 kg/m3: 0.26 at 816 C (Phase I A36), radiation-dominated.
- Consequence: opacifying loose DE gains little (maybe 0.01-0.03); the lever is the inter-frustule gas
  gap. Filling those voids with fine kaolin, silica fume or attapulgite (pores 0.1-0.3 um) should
  cut the gas term from ~0.07 toward ~0.02-0.03 while adding density (and solid conduction).

## New hypotheses (with numbers or bounds)
- **H-A1 kaolin/metakaolin open powder** (see A5): 0.07-0.13 at 816 C mean, 500 kg/m3, $0.2-0.5/L
  (model). Bound: fails if solid term > 0.06. Unmeasured; top experiment.
- **H-A2 DE + fines void filling:** natural DE (150-200 kg/m3) + 20-40 wt% fine kaolin or silica fume
  dry-blended so fines sit in inter-frustule voids. Estimate at 816 C: gas 0.02-0.035 (0.3-1 um pores),
  radiation 0.02-0.04 (e ~60-80 at 250-300 kg/m3), solid 0.02-0.04 => 0.06-0.11 (model). Cost: DE at
  ~$1-2/kg retail (Phase I F015/F016) x 0.2 kg/L + kaolin $0.5-1/kg x 0.08 kg/L = $0.25-0.5/L.
  Bound: cannot beat 0.071 + solid if the fines agglomerate and leave >3 um voids (gas >= 0.054).
- **H-A3 palygorskite felt:** attapulgite external area survives 750 C (61 of 67 m2/g, A07); needles
  10-30 nm (derived). At 85 % porosity pores ~0.1-0.3 um => gas 0.007-0.017. If dispersed and dried as a
  felt at 300-400 kg/m3: predicted 0.06-0.10 at 816 C (model). Risk: dried gels collapse to dense
  granules (cat-litter granules); dehydration releases ~20 wt% water up to 750 C with shrinkage.
- **Bound H-A4 (RHA):** as-received RHA beds cannot beat ~0.25-0.3 at 816 C (A03: 0.39-0.40 at
  1000 C, 200-400 g/L); only milled RHA is a candidate, and then it is a fine amorphous silica with
  cristobalite risk above ~800 C.
- **Bound H-A5 (calcined/flux-calcined DE):** calcined DE bricks 0.30-0.32 at 816 C (A06); flux-calcined
  powders are sintered and cristobalite-rich: exclude.

## Contrary evidence
1. RHA hot k 0.39-0.40 at 1000 C (A03) and RHA/water-glass plate 0.26-0.28 at 995 C (A02).
2. Calcined DE bricks ~1.8x worse than natural ones (A06); natural DE sinters near 946 C (A01) and
   trade limit is 871 C; the target 816 C has only ~50 C margin.
3. Alumina powder at 400-440 kg/m3 measured 0.18 at 816 C (A01): powders of 0.4 g/cm3 are not
   automatically good; particle/pore size decides.
4. Asbestos-bonded diatomite block (Superex, 384 kg/m3) was only 0.118 at 538 C mean (A04) despite
   decades of industrial optimisation; nobody published < 0.10 at 816 C for a natural-mineral body.
5. No measured hot k exists (found) for any clay powder, sepiolite or palygorskite body above 400 C.

## Ranked practical experiments
1. Hot-plate or radial test of loose natural (food-grade) DE at its as-poured and tapped densities,
   600/816 C mean, to reproduce A01 (expect 0.11/0.137 at 150 kg/m3). Calibrates the rig cheaply.
2. Same rig: DE + 20/30/40 wt% calcined EPK (pre-fired 750 C) or silica fume, dry tumbled (H-A2).
   Decision rule: keep if < 0.11 at 816 C mean at < 350 kg/m3.
3. Loose and tapped metakaolin (EPK fired 750 C, sieved) alone (H-A1); measure bulk density and shrinkage
   after 24 h at 900 C.
4. Attapulgite (oil absorbent/cat litter: check it is attapulgite, not bentonite) milled, dispersed in
   water at 3-5 %, dried on a mould: measure dried density; if < 400 kg/m3, test hot (H-A3).
5. Each of the above with 3-5 wt% red iron oxide to check whether radiation is really a minor term
   in fine-pored mineral beds (A8).
6. Soak test: natural DE and DE+kaolin at 850/900/950 C for 24 h; weigh, measure shrinkage, XRD if any
   cristobalite (or proxy: re-test k).

## Failed or incomplete searches
- Sil-O-Cel powder k vs temperature tables (Calvert & Caldwell 1924, Int. Critical Tables Vol II p.315):
  not found online; only the NBS comparison figure (A01 Fig. 4) exists and it is a graph.
- Perry's / Kaye & Laby kieselguhr tables: not found.
- Exfoliated vermiculite loose-fill k at 600-1000 C: not found (Peletskii & Shur 2007 paywalled).
- Sepiolite/palygorskite board, paper or foam k above 400 C in air: not found.
- k of any low-density kaolin, ball clay, halloysite powder above 400 C: not found (only pressed bodies,
  room-temperature after treatment, A10).
- Halloysite, pumice, zeolite hot k and card-house dry clay structures: not searched to completion
  (time); EPK data sheet with units not opened (A09 snippet only).
- Mineralised cellulose / paper-templated oxides: not searched (time).
- Opacified diatomite/clay/vermiculite insulation with hot data: patents list DE + opacifiers
  (Phase I E-series) but no hot k for a DE-based opacified body was found.

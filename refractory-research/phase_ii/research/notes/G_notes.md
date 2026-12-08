# Branch G notes: radical alternatives from adjacent disciplines
Started 2026-12-08. Labels per brief: measured / vendor / patent / derived / model / assumed / unknown.

## G2. Fill gases at 816 C (task 2)
- Reference values at 1090 K (G01 Hanley 1973 Tables 3-5; G02 Huber 2016 Table 8), air 0.0708 (Phase I):
  Ar 0.0462 (0.65x air), Kr 0.0264 (0.37x), Xe 0.0166 (0.23x), CO2 ~0.0768 (1.08x, interpolated 1000-1100 K, 0.1 MPa).
  [measured reference correlations]
- **CO2 is worse than air at 816 C** (its conductivity grows faster with T; G02). So "CO2 from dry ice /
  baking soda" as a cheap heavy fill gas is dead for the hot zone. Argon only buys 35 %.
- Krypton/xenon are the only gases that cut the gas term >2x, but they are $ per litre of gas and need a
  hermetic metal shell; once you have a hermetic shell, pumping to ~10-50 hPa beats any fill gas (see G1).
  So fill gas is dominated by rough vacuum. Non-air category.

## G1. Evacuated/reduced-pressure perlite at 20-800 C (task 1) -- key source G03 (Rottmann TUM thesis 2021)
- Only study found that measures perlite AND SiC-opacified perlite from 20-800 C and 1e-4 to 1000 hPa
  (GHP and hot wire). Materials: Stauss Technoperl C1.5 (53 kg/m3) and Eurocell 140 (180 kg/m3, 20-100 um
  grains), mix with 40 wt% SiC 1-3 um (263 kg/m3).
- Measured (abstract): opacified mix evacuated 0.013 at 400 C mean, ~0.03 at 800 C; at ambient pressure
  0.087 (opacified) and 0.096 (pure fine perlite) at 400 C mean.
- I re-implemented the thesis' validated model (Gl. 8.12, all coefficients from its tables; script kept in the
  session scratchpad) and checked it reproduces 0.087/0.096 at 400 C ambient and 0.030 at 800 C vacuum.
  At 816 C (model, air):
  | material | 980 hPa | 300 | 50 | 30 | 10 | 1 hPa | vacuum |
  | P-1.5 coarse | 0.313 | 0.308 | 0.292 | 0.286 | 0.274 | 0.251 | 0.241 |
  | P-0.14 fine | 0.153 | 0.134 | 0.102 | 0.094 | 0.081 | 0.070 | 0.068 |
  | P-0.14-T (+40 % SiC) | 0.117 | 0.095 | 0.065 | 0.058 | 0.045 | 0.033 | 0.032 |
- Consequences: (a) at 1 atm, fine opacified perlite is 0.117 -- not < 0.08; the gas term (0.086) EXCEEDS
  still air (0.0717) because of solid-gas coupling H ~1.5-1.7 (Tab 8.4), i.e. Phase I's bound "k >= 0.071 +
  rad" is, for real powder beds with 100 um interparticle gaps, closer to k >= ~0.085 + rad.
  (b) A soft vacuum of only ~50 hPa (50 mbar) puts the opacified fine perlite at 0.065 (model): the target
  is reachable with a vacuum a hobbyist's refrigeration-service pump (or even a good water aspirator at ~25
  hPa) can make, IF the hot shell is hermetic. Coarse perlite is hopeless at any pressure (radiation 0.24).
  (c) Pore sizes from the p-fits: interparticle ~109-130 um, intra-grain 5-9 um (Tab 8.1); half-value
  pressure for the 109 um gaps at 800 C is ~23 hPa (derived from Z(800 C) ~0.25 N/m).
- Opacifier: thesis excludes aluminium, carbon black and Fe3O4 for HT because they oxidise (Fe3O4 -> Fe2O3 with
  worse extinction; G03 sec. 2.5.2 and 3.5) -- in a vacuum/hermetic shell that objection largely disappears
  (no O2), which reopens magnetite / carbon as cheap opacifiers inside evacuated or inert jackets.
- Prices (G03 footnote 94, author estimates): calcium silicate board ~EUR 1000/m3, opacified fumed silica
  board ~EUR 4000/m3, perlite+SiC mix ~EUR 600/m3 (EUR 0.6/L, mostly the SiC).

## G3. Shuttle tiles and fibrous bodies (task 3) -- TPSX (G05-G07), property tables at LOCAL temperature
- LI-900 (silica fibre, 144 kg/m3) through-thickness at 1089 K (816 C): 1 atm 0.163; 0.1 atm 0.151; 10 hPa
  0.107; 1 hPa 0.0795; 0.1 hPa 0.072. [measured design data, +-18 %]
- LI-2200 (352 kg/m3): 1 atm 0.206; 10 hPa 0.123. AETB-8 (128 kg/m3): 1 atm ~0.23 (interp.), 10 hPa ~0.14.
- Bound: a refractory fibre body at 128-352 kg/m3 sits at 0.16-0.23 in 1 atm air at 816 C, and even near
  vacuum LI-900 is 0.072 (radiation through unopacified silica fibre dominates). So the best aerospace fibrous
  insulations are 2-3x off the target in air; fibres only help as a matrix for an opacifier/nano-powder.
- Note: TPSX values are k(T) at a local temperature (property table), the right basis to integrate; they are
  NOT hot-face claims.

## G4/G5. Old/odd insulations and low-solid-conduction bodies (tasks 4, 5)
- Opacified low-density calcium silicate (US4574012, G10, hot wire, isothermal): at 850 C, 200 kg/m3 board with
  5 parts SiC = 0.163; without SiC 0.215; the 100 kg/m3 board is worse (0.204 with SiC, 0.279 without).
  The opacifier dose (5 parts) is far below the ~40 wt% Rottmann found optimal for perlite.
  [patent; 0.140 kcal/m.h.C x 1.163]
- Hollow ceramic spheres 2-3.5 mm (ORNL, G08): 0.5-0.6 at ~1000 K in air (bed 240-900 kg/m3); Rosseland E only
  800-1200 1/m. Dead end. Glass microsphere beds ~1.5x still air (G09 abstract), i.e. ~0.1 at 816 C even before
  radiation -- and soda-lime/borosilicate bubbles soften well below 816 C (not verified here).
- Cenosphere loose fill (Pyrotek US7083758, G17): 0.205 at 516 C MEAN, 0.262 at 650 C MEAN (400-480 kg/m3).
  Dead end for the target (mm-scale voids + radiation + dense walls).
- Historical diatomite block (JM US2793131, G16): diatomite + magnesium carbonate + asbestos, 15-25 lb/ft3, ~2000 F
  service; no k data in the patent. 85 % magnesia: no source opened that states its temperature limit or hot k
  (searched; failed). Basic magnesium carbonate decomposes on heating, so it cannot be a 816 C body as made.
- Silicate-gel controlled-pore silica (Corning US4221578, G15) with TiO2/Fe3O4 opacifier, fired 950 C,
  300-5600 A pores, 360-450 kg/m3: 0.065-0.10 W/mK at 400 F only (basis not stated). Interesting as a
  low-T analogue of a hobbyist sol-gel route, but no 816 C data.

## G6. Hobbyist nano-powders below 700 C (task 6)
- MgO smoke from burning Mg in air is ~100 nm perfect cubes (G11 abstract) -> ~17 m2/g (derived). A loose smoke
  deposit would have sub-um to um pores (gas term ~0.02-0.04 at 816 C per Phase I table) but MgO is nearly
  IR-transparent below ~8 um and 100 nm cubes are Rayleigh scatterers, so the deposit would need a separate
  opacifier. Deposit bulk density: NOT FOUND. Cost per litre depends on Mg retail price (not checked).
- No measured hot k found for any smoke/fume deposit made outside industry. Unknown stays unknown.

## G7. Measured k < 0.10 at 800 C mean, 1 atm air, NOT fumed silica / aerogel (task 7)
- None found with a primary measurement. Every < 0.10 value at 800 C surfaced by search was a microporous
  fumed-silica board (vendor), and vendor snippets quoting <=0.02 at 800 C for such boards look like
  hot-face or misreported values (not opened; flag only).
- Nearest non-fumed-silica numbers at 1 atm air:
  - perlite + 40 % SiC (P-0.14-T): 0.117 at 816 C (model validated to +-5 % against GHP/THW, G03); 0.087 at
    400 C (measured). Best non-microporous number I could find.
  - LI-900 0.163 (816 C local), opacified Ca-silicate 0.163 (850 C isothermal), cenosphere fill 0.262 (650 C mean).
- Hot-wire caution (G03 Ch. 8.2): at ambient pressure THW over-reads porous refractories by 4-22 % (literature up
  to 30 %), while in vacuum it UNDER-reads radiation. Claims from hot-wire data need method checks either way.

## New hypotheses (with numbers)
H-G1 (non-air category): "Rough-vacuum opacified perlite cartridge". Fine perlite (<=0.14 mm, ~180 kg/m3) + ~40 wt%
  micron absorber in a sealed steel can pumped to <=30 hPa: 0.058 at 816 C (model, G03); <=10 hPa: 0.045.
  Any HVAC pump (0.02-0.03 hPa rated, G12) has >100x margin. Fails if: hydrogen/water outgassing raises p above
  ~30 hPa (G13), the hot steel face oxidises/creeps, or edge conduction through the can wall dominates
  (1 mm steel at ~20 W/mK is a big thermal short around the edge: needs long, thin, corrugated or stainless foil
  edges). Perlite sinters at 850-900 C (G03 Tab 4.1): hot face must stay < ~850 C.
H-G2: Inside a hermetic/evacuated shell the oxidation veto on cheap absorbers is lifted (G03 sec 3.5 rejects Fe3O4,
  carbon, Al only because of O2). Mill scale/magnetite or carbon black could replace SiC at much lower price.
  Estimate: if magnetite gives specific extinction comparable to SiC in the mix (Caps et al. via G03 Tab 3.1: 30 %
  Fe3O4 in fumed silica gave 26,000 1/m, the best of the set), radiation term ~0.02-0.03 at 816 C.
H-G3 (bound): in 1 atm air, any powder bed whose transport pores are ~100 um has a gas term ~0.085 at 816 C
  (> still air, because of solid-gas coupling H~1.5-2, G03 Tab 8.4). So no coarse-powder or fibre body can reach
  0.08 in air at 816 C regardless of opacifier; the target in air REQUIRES interparticle gaps << 3 um.
H-G4 (bound): fill gases. Best realistic heavy gas, argon, only reduces gas term 35 % (0.0462 vs 0.0708);
  opacified perlite under argon ~0.087 (derived). CO2 is worse than air at 816 C (G02). Kr ~0.063 (derived) but
  expensive and needs the same hermetic shell as vacuum, so vacuum dominates.

## Contrary evidence
- Hydrogen permeation through hot steel destroys vacuum in jackets over time; getters saturate (G13 snippet);
  aluminised steel cuts permeation ~1000x (snippet, not opened). Not quantified at 800 C for a hobby can.
- Thesis evacuated perlite data above 600 C relies on THW + model (GHP only to 600 C).
- The ambient-pressure values for P-0.14-T at 800 C are model, not a direct GHP point (GHP ambient to 600 C, in N2).
- Glass microspheres and cenospheres measured values are far above target.

## Ranked practical experiments
1. Steel paint-can/vacuum test: fine perlite (Eurocell-140-class or sieved retail perlite <150 um) + 30-40 wt% SiC
   grit (F600-F1200) vs + 30-40 wt% magnetite/mill scale, sealed can with brazed copper tube, HVAC pump, gauge;
   hot plate at 400 / 700 C; measure heat flux at 1 atm, 50, 10, 1 hPa. Predicts (816 C) 0.117 / 0.065 / 0.045 / 0.033.
2. Leak-up test: seal at 1 hPa, hold at 700 C for 7 days, log pressure; pass if < 30 hPa.
3. Same bed at 1 atm with argon from a welding cylinder (predict ~0.087 at 816 C) -- cheap check of gas-term scaling.
4. Control: coarse retail perlite at 1 atm (predict ~0.3) to validate the rig against G03.

## Failed / not found
- Kr and Xe retail price per litre (no usable source).
- Measured loose diatomite (kieselguhr) k at 800 C; 85 % magnesia hot k and service limit (no source opened).
- Rottmann & Beikircher 2022 IJTS paper itself (DOI 10.1016/j.ijthermalsci.2022.107652) not opened; the thesis
  (G03) covers the same data.
- MgO smoke deposit bulk density; measured hot k of any smoke/fume deposit.
- Measured edge-loss or long-term pressure data for a high-temperature (>500 C) evacuated powder prototype.
- Any non-fumed-silica, non-aerogel material with a primary measured k < 0.10 at 800 C mean in 1 atm air.

# Branch B notes: industrial waste and overlooked supply chains

Started 2026-12-08. Appended as sources are opened. Phase I prices (`research/notes/F_prices.csv`) are not
repeated; this branch adds items Phase I did not price, or cheaper channels for the same item.
Conventions: lb = 0.4536 kg; cu ft = 28.32 L; $/L loose = $/kg x bulk density (kg/m3) / 1000.
VERIFIED = product page opened on 2026-12-08 and price read from it. CONDITIONAL = snippet, bulk/industrial
quote, or waste stream with no listed price. Shipping is not included unless stated.

## Log (appended as found)

### 1. Access reality (important for every later price)
- Big-box pages (Home Depot, Walmart, Lowe's, Tractor Supply, Zoro, OnlineMetals) returned 403/503 or a bot
  check to the fetch tool on 2026-12-08. Their prices below are CONDITIONAL (search snippets only). I did not
  try to get around the blocks. Smaller vendors (Seven Springs Farm Supply, The Mill, WebstaurantStore,
  Clay-King, Poolweb, Leslie's, Family Farm & Home, Expressions LTD, Direct Colors) opened normally.

### 2. Dark / IR-absorbing powders (opacifier candidates)
- **Coal-slag blasting grit is the cheapest iron-bearing dark solid found: 0.62-0.75 USD/kg.** Black Beauty
  BB400 medium, 50 lb, $16.99 at Family Farm & Home (B03, VERIFIED online price; store locations not checked); Black Diamond fine 50 lb
  $13.99-15.99 at Tractor Supply (B04, snippet). Harsco SDS (B01): fused silica 40-53 %, iron oxide 5-31 %,
  Al2O3 17-25 %, CaO 3-20 %, quartz < 0.1 %, Be 0-5 ppm; particle density 2.6-2.8 g/cm3. Reade typical
  analysis (B02): Fe2O3 19.08 %, SiO2 48.78 %, Al2O3 20.97 %, CaO 6.02 %; bulk 75-100 lb/ft3.
  Caveats: (a) it is sand-size grit (nozzle grades, roughly 0.2-1.5 mm); it must be ball-milled to a few um
  to be a useful opacifier, and it is hard (Mohs 6-7), so milling is slow; (b) the iron sits in a
  calcium-aluminosilicate glass; its Fe2+/Fe3+ ratio and hence its 1.5-8 um absorption are NOT given in any
  source opened, and in air at 816 C Fe2+ in glass may oxidise toward Fe3+ (lower near-IR absorption);
  (c) the glass will soften well below typical refractory limits (CaO + K2O + Fe flux); softening point
  not in SDS ("Melting point: Not determined"); (d) Be trace and a CDC-cited lung-toxicity study (snippet)
  mean dust control is mandatory. Status: cheap, credible, needs a hot-optics and softening test.
- **Natural magnetite 325 mesh: 2.83 USD/kg** (Euclid's 50 lb $64.29, B06; page opened but sold out ->
  CONDITIONAL). This is the cheapest fine-ground Fe3O4 found. Magnetite oxidises to maghemite/hematite in air
  at 816 C, so its hot absorption will move toward hematite's (branch D to quantify).
- Synthetic iron-oxide concrete pigments are NOT cheaper at retail: Direct Colors 25 lb black or red =
  12.3-12.8 USD/kg (B05). Pottery-channel red/black iron oxide in Phase I was 5.5-8.8 USD/kg. Bayferrox 318
  class blacks are 0.15-0.2 um, tamped 0.8-1.3 g/mL (snippets only; TDS not opened) - too fine to need
  milling but expensive at retail.
- Black copper oxide ~39.5 USD/kg (Marjon 50 lb tier, snippet): excluded.

### 3. Matrix powders
- Pulverised high-calcium limestone 0.52 USD/kg (Seven Springs, B15; 85 % < 75 um) and oyster-shell flour
  0.46 USD/kg in 2000 lb totes (B16). Carbonates are not a matrix above ~700 C (calcination), but they are the
  cheapest CaO source for a lime-silica route and CaCO3 calcined in place leaves porous CaO.
- Hydrated lime 0.83 USD/kg (The Mill, 50 lb $18.75, B12) undercuts Phase I's Type S (1.28-1.54).
- Ag wollastonite (Vansil W-20) 1.18 USD/kg (B13) undercuts pottery wollastonite.
- Natural (uncalcined) DE: Perma-Guard 50 lb at 1.51-1.71 USD/kg (Phase I + B16); SDS (B27) < 0.1 %
  crystalline silica. Pool-filter DE is flux-calcined: up to 70 % cristobalite (B23, B24), pH 8-11 from soda
  flux, and 2.9-4.0 USD/kg (B10, B26). **Pool DE is the wrong DE**: more expensive, already sintered,
  fluxed and a respirable-crystalline-silica hazard.
- Non-clumping clay cat litter: about 0.60-0.62 USD/kg (Walmart snippets, B09); Fresh Step SDS (B08) =
  fuller's earth 80-100 % + quartz 1-7 %. Oil-Dri attapulgite LVM granules (B07): 31-32 lb/ft3
  (500-510 kg/m3) granule beds, Fe2O3 5.3 %, MgO 5.7 %, LOI 4.6 % (already heat-treated). Litter granules
  are hard heat-treated agglomerates: to get the needle surface back they must be slaked/dispersed in water
  (attapulgite does not swell like bentonite), which kills the "dry route" advantage.
- Sepiolite: no US retail source found (only a UAE listing for Sepicat, B-failed search). Phase I's
  Sigma price (93 USD/kg) remains the only US number.
- EPK kaolin: Digitalfire analysis LOI 13.2-14.5 % (B28); a vendor snippet gives loose/packed bulk density
  32.4/46.2 (units not shown, likely lb/ft3 = 519/740 kg/m3, i.e. ~80 % porous loose; B29, CONDITIONAL).
  No EPK BET or PSD on any page opened.
- Cenospheres retail 9.35 USD/kg (Expressions LTD 50 lb $212.09, B17); bulk density stated 18 lb/ft3 but
  50 lb = 1.6 ft3 implies 31 lb/ft3 -> 2.8-4.7 USD/L loose. Not cheap at retail.
- Perlite filter aid (Harborlite) 6.81 USD/kg (B25): far dearer than horticultural perlite.

### 4. Foils and sheets
- Food-service aluminium foil 0.41-0.56 USD/m2 (WebstaurantStore 18 in x 1000 ft rolls, B19, B20).
  At one sheet per 5 mm this is 0.09 USD per litre of shielded volume. Usable only where T < ~500 C
  (Al melts at 660 C).
- 304 stainless foil 0.002 in ~21 USD/m2 (Zoro snippet, B22): 40-50x aluminium; ceramic paper 1/4 in
  ~13 USD/m2 (snippet). Phlogopite mica (McMaster snippet) 1275 F continuous: not a cheap shield.

### 5. Other items checked
- Synthetic hydrous calcium silicate (Micro-Cel / Silene class; B39, compiled handbook page citing Boss 1949
  and Steinour 1947): 95-175 m2/g, bulk 15-16 lb/ft3 (240-256 kg/m3), CaO ~19 %, SiO2 ~67 %, H2O 6-8 %,
  absorbs ~600 % water. This is an existing commercial nano-C-S-H-like powder at the density Phase II wants.
  No US retail price found (industrial quote only; one Chinese FOB snippet $430/t). Pass to branch E.
- Redart (B42, B43): 1.54-1.85 USD/kg (Marjon, Arizona), Fe2O3 7.0 %, K2O 4.1 %, LOI 4.9 %, 200 mesh,
  vitrifies at cone 1-2. Mined by Cedar Heights in southern Ohio, but no local price found.
- Black Beauty IRON Blend (B37) has 20-80 % iron oxides including FeO and Fe3O4, but also Pb 0.1-1 %,
  Cu 0.1-1 %, Mo 0.1-1 %: EXCLUDED.
- Coal-slag hazards (B45, B46): NIOSH found detectable As, Be, Cd, Co in coal slag; older analyses 7-48 ug/g
  Be in 12 slags (snippet). Milling slag to a few um makes respirable Be-bearing dust. Wet milling and a
  P100 respirator are the minimum; this is a real negative for a hobbyist route.
- Mill scale (B38): ~68 % Fe, wustite/magnetite/hematite; no US retail; free waste at fabricators is
  plausible but oily and uncharacterised -> CONDITIONAL, not ranked.
- Garnet abrasive 80 mesh ~1.49 USD/kg (snippet, B40): Fe2+ almandine, hot stability in air unknown.
- Crushed-glass abrasive 1.3-2.6 USD/kg (B36): soda-lime glass, a flux, rejected.
- Biochar 0.7-1.4 USD/L (B35): burns in air hot; rejected except in sealed/inert zones.
- Rice-hull ash: no US retail; home-made from bagged hulls ~7-8 USD/kg ash (derived; ash yield assumed 18-20 %).
  RHA is only cheap if hulls are free (no rice mill near Cincinnati found; not searched exhaustively).
- Fly ash class F: no retail bag found in the US; ready-mix plants only (not contacted).
- Undensified silica fume: Norchem sells it only in 50 lb bags and super sacks (snippet, B18); no price.
- Rock-wool batts (Safe'n'Sound, 38-40 kg/m3 per snippet): 0.16-0.20 USD/L (price snippets, B34) - the
  cheapest fibre volume found. Rockwool claims fibres withstand > 2000 F (B32) but binder burns out early.
- Joint compound (B41): < 60 % CaCO3 + perlite, mica, small kaolin/attapulgite/sepiolite: rejected.
- Precipitation reagents (Phase I + B44): Epsom 1.03, CaCl2 1.59, soda ash ~1.9-2.1 (snippet), feed MgO
  ~0.87 USD/kg-equivalent (Canada, CAD 30/25 kg, B21), borax 7.6 (industrial snippet), alum sulfate 5.1-5.6
  (snippet) USD/kg.

## Ranked table 1: ten cheapest credible matrix powders/volumes (816 C capable or a direct precursor)
$/L is for the stated density (bulk loose where measured, otherwise a TARGET density, labelled).
| # | material | USD/kg | basis | density for $/L (kg/m3) | USD/L | status | ids |
|---|---|---|---|---|---|---|---|
| 1 | Rock-wool batt (fibre, cool/mid zone only) | - | per volume | 38-40 (vendor snippet) | 0.16-0.20 | CONDITIONAL | B33,B34 |
| 2 | Horticultural perlite (4 ft3) | - | per volume | loose | 0.19 | VERIFIED (Phase I, Seven Springs) | F_prices |
| 3 | Non-clumping clay litter (fuller's earth; granules) | 0.60-0.62 | 25-48 lb | 500 (attapulgite LVM, B07) | 0.30-0.31 | CONDITIONAL | B08,B09 |
| 4 | Exfoliated vermiculite (4 ft3) | - | per volume | loose | 0.35 | VERIFIED (Phase I) | F_prices |
| 5 | Hydrated lime (C-S-H precursor; BET ~18 m2/g, EU TDS) | 0.83 | 50 lb | 352-360 loose (B47, B48) | 0.29-0.30 | VERIFIED price | B12,B47,B48 |
| 6 | Bentonite (Na) | 1.15 | 50 lb | 300 target | 0.35 | VERIFIED (Phase I) | F_prices |
| 7 | Ag wollastonite Vansil W-20 | 1.18 | 50 lb | 300 target | 0.35 | VERIFIED | B13 |
| 8 | Kaolin / ball clay (EPK substitute, KY Mudworks) | 1.32 | 50 lb | 519 loose (EPK snippet) / 300 target | 0.69 / 0.40 | VERIFIED price, CONDITIONAL density | F_prices,B29 |
| 9 | Natural uncalcined DE (Perma-Guard) | 1.51-1.71 | 50 lb | 300 target | 0.45-0.51 | VERIFIED | F_prices,B16,B27 |
| 10 | Redart (iron-bearing clay, self-darkening) | 1.54-1.85 | 50-100 lb | 300 target | 0.46-0.56 | VERIFIED (Arizona seller) | B42,B43 |
Precursors cheaper than all of these but not matrices themselves (calcine to CaO above ~700-900 C):
pulverised high-Ca limestone 0.52 USD/kg (B15), oyster-shell flour 0.46 USD/kg in 2000 lb (B16).
Not cheap after checking: pool DE 2.9-4.0 USD/kg and crystalline; cenospheres 9.35 USD/kg; perlite filter aid
6.81 USD/kg; talc 1.63-2.91; silica fume 2.76 USD/kg = 1.15 USD/L loose (Phase I).

## Ranked table 2: ten cheapest credible opacifiers (USD per litre at two loadings)
Loading cost = USD/kg x loading. "Light": 10 wt % of a 250 kg/m3 body = 25 g/L. "Heavy": 30 wt % of a
300 kg/m3 body = 90 g/L (typical of microporous boards). Hot-air stability is branch D's job; noted only.
| # | material | USD/kg | light $/L | heavy $/L | status | stability/hazard note | ids |
|---|---|---|---|---|---|---|---|
| 1 | Coal-slag grit (Black Beauty / Black Diamond) - must be milled | 0.62-0.75 | 0.02 | 0.06-0.07 | VERIFIED (B03) / snippet | Fe in glass, redox unknown; glass softening unknown; Be 7-48 ug/g | B01-B04,B45,B46 |
| 2 | Garnet abrasive 80 mesh - must be milled | ~1.49 | 0.04 | 0.13 | CONDITIONAL | Fe2+ silicate; oxidation hot unknown | B40 |
| 3 | Natural magnetite 325 mesh | 2.83 | 0.07 | 0.25 | CONDITIONAL (sold out) | oxidises to hematite in air | B06 |
| 4 | Manganese dioxide (50 lb) | 4.41 | 0.11 | 0.40 | VERIFIED (Phase I) | MnO2 -> Mn2O3 ~500-550 C (branch D) ; Mn dust | F_prices |
| 5 | Red iron oxide (50 lb, pottery) | 5.51 | 0.14 | 0.50 | VERIFIED (Phase I) | stable; weak absorber cold | F_prices |
| 6 | Ilmenite granular (50 lb) - coarse | 5.51 | 0.14 | 0.50 | VERIFIED (Phase I) | oxidises to pseudobrookite/rutile+hematite | F_prices |
| 7 | Silicon carbide (45 lb) | 7.42 | 0.19 | 0.67 | VERIFIED (Phase I) | slow oxidation; scatterer/absorber | F_prices |
| 8 | Rutile milled (50 lb) | 8.27 | 0.21 | 0.74 | VERIFIED (Phase I) | stable scatterer, needs 1-3 um | F_prices |
| 9 | Black iron oxide (55 lb) | 8.82 | 0.22 | 0.79 | VERIFIED (Phase I) | oxidises | F_prices |
| 10 | Zircon opacifier (55 lb) | 9.02 | 0.23 | 0.81 | VERIFIED (Phase I) | stable scatterer | F_prices |
Not cheaper: concrete-pigment iron oxides at retail 12.3-12.8 USD/kg (B05); CuO ~39.5 USD/kg (snippet).
Free/unpriced: mill scale (CONDITIONAL, B38); the 7 % Fe2O3 already inside Redart.

## New hypotheses (each with a number or bound)
- HB1 (cost bound, opacifier): at light loading (25 g/L) every listed opacifier costs <= 0.23 USD/L, and the
  cheapest real candidates (coal slag, magnetite) <= 0.07 USD/L. At heavy loading (90 g/L) pottery-channel
  opacifiers cost 0.4-0.8 USD/L, above the whole 0.25 USD/L target, while coal slag stays at 0.06-0.07.
  So a cheap absorber matters only if the design needs heavy loading; the binding question is extinction
  per kg hot (branch D), not price per kg, for loadings below ~10 %.
- HB2 (matrix cost bound): to meet 0.25 USD/L at 250 kg/m3 the blended solid must cost <= 1.00 USD/kg
  (<= 0.83 USD/kg at 300 kg/m3). Only hydrated lime (0.83), clay litter (0.60, CONDITIONAL) and the
  carbonates (0.46-0.52) are below that among verified fine powders; every clay, DE, wollastonite and silica
  fume is 1.15-2.76 USD/kg. A 1:1 lime + Perma-Guard DE C-S-H body is ~1.17-1.27 USD/kg -> 0.29-0.32 USD/L
  at 250 kg/m3 before opacifier and shipping: near but above the stretch target.
- HB3 (shipping dominates): most VERIFIED cheap prices exclude shipping; a 50 lb parcel commonly costs
  tens of dollars (assumption, not verified). At 0.5-1 USD/kg base, shipping can double the price, so
  pickup channels (farm stores, Tractor Supply, hardware) beat online pottery suppliers for the cheap matrix.
- HB4 (litter as attapulgite source): fuller's-earth litter at ~0.6 USD/kg is the cheapest high-area clay
  source found, but it is heat-treated granules (LVM, LOI 4.6 %). If a wet slake + blend recovers a floc
  that dries at <= 300 kg/m3, matrix cost is <= 0.18 USD/L. Bound: if granules do not disperse, the bed is
  ~500 kg/m3 of mm-size granules with continuum-gas macropores and k >= 0.071 + radiation (Phase I bound).
- HB5 (graded wall): aluminium foil at 0.41-0.56 USD/m2 gives radiation shields every 5 mm for
  0.08-0.11 USD/L; with rock wool (0.16-0.20 USD/L) a < 500 C cool zone costs ~0.25-0.3 USD/L.

## Contrary evidence and traps
- Pool DE is flux-calcined, up to 70 % cristobalite (B23, B24) and pricier than natural DE.
- Cat-litter and oil-absorbent clays are calcined (LVM) granules; species not always stated (B08 "fuller's
  earth" may be montmorillonite or attapulgite); quartz 1-7 %.
- Coal slag: glass with fluxes (CaO up to 20 %, K2O up to 3 %), unknown softening point, unknown Fe redox,
  Be/As traces (B01, B45, B46). It may sinter or glaze a porous body at 816-1000 C. Untested.
- Iron-oxide concrete pigments at retail cost more than pottery-grade oxides (B05).
- Sepiolite, RHA, fly ash, Micro-Cel and undensified silica fume: none purchasable at a verified US retail
  price in small lots.
- Big-box prices could not be opened (403/503/bot checks): all CONDITIONAL.

## Ranked practical experiments (cheapest information first)
1. Coal slag (one 50 lb bag, ~$15-17): wet-mill 1 kg in the Phase I rotary tumbler (Harbor Freight 79.99)
   for 24/48/96 h; sediment-test PSD; heat a loose 10 mm bed to 816 C and 1000 C for 24 h in air; record mass
   change, colour, sintering/glazing, bed shrinkage. Go/no-go for HB1.
2. Clay-litter slake test (one 25 lb bag, ~$7): 100 g litter in 1 L water, soak 24 h, blend; settled floc
   volume at 24 h; dry at 105 C; bulk density; fire 850 C, shrinkage. Go/no-go for HB4.
3. Lime + Perma-Guard DE (1:1 by mass, water 10:1) at 60-90 C for 24-72 h; filter, dry, measure density and
   drying shrinkage; fire 816 C. Go/no-go for HB2 (overlaps branch E).
4. Redart loose powder and Redart + 10 % hydrated lime: fire to 816 / 1000 C, shrinkage and colour.
5. Foil/rock-wool cool-zone mock-up (branch F's wall solver first).

## Failed or incomplete searches
- No verified price from Home Depot, Walmart, Lowe's, Tractor Supply, Zoro, OnlineMetals, Univar (blocked).
- No US retail sepiolite (litter or powder); no US retail rice-hull ash; no retail class F fly ash bag;
  no small-lot undensified silica fume price; no Micro-Cel price; no 50 lb bag price for synthetic iron-oxide
  pigment from Davis/Solomon/Lanxess; no EPK BET or PSD; no Black Beauty mesh-per-grade table; no FeO/Fe2O3
  split for coal slag; no softening point for coal slag; no Kentucky Mudworks price list for Redart/talc;
  no 1/8 in ceramic paper roll price; Watershed Ceramics 2026 price list PDF 404.
- Shipping costs were not determined for any online seller.

Finished 2026-12-08: 49 source rows, 60 data rows. Prices re-used from Phase I are cited as PhaseI_F_prices / F_prices.

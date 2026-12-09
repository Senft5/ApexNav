# F. Retail price and sourcing survey for hobbyist refractory-insulation ingredients

Accessed 2026-12-08. Target buyer: US hobbyist, Cincinnati OH area or normal domestic shipping. Companion data: `F_prices.csv` (same rows, same folder).

**Status:** survey complete to the limits of site access on 2026-12-08; gaps are listed in "Items not found" at the end.

## Method and evidence rules

- Every price row comes from a listing that was opened on 2026-12-08 (evidence = `opened`), or from a search-result snippet that showed the price (evidence = `snippet`, i.e. not opened; treat as unverified).
- "Opened" includes reading the store's own public product data for the same listing URL (Shopify `/products/<handle>.json`, WooCommerce Store API, or the JSON-LD/price block embedded in the product page). No purchases, logins or checkouts were attempted, so **shipping cost is almost never known** ("shipping not determined").
- $/kg = listed price / package mass (1 lb = 0.45359 kg). $/L is computed only when the listing states a volume (bags sold by cu ft, boards, bricks, liquids) or when a bulk density from an opened datasheet/listing is available; the arithmetic is shown in each cell. Blank = unknown, never guessed.
- Prices are list prices before tax and shipping. Home Depot prices are the non-localized online prices returned to an anonymous request; store prices and store stock in Cincinnati were **not confirmed** for any item.
- Blocked sites (could not be opened from this environment, so no "opened" rows): eBay, Amazon search, Walmart, Tractor Supply, Lowe's, Menards, Rural King, Zoro, Chewy, Petco, Grainger search, Fibre Glast product JSON.

## Headline findings (cheapest opened listing per key item)

| Item | Cheapest $/kg | Cheapest $/L | Source | Caveat |
|---|---|---|---|---|
| Silica fume (white, Zr-process, bulk density 336-497 kg/m3 per TDS) | 2.76 (55 lb) | 0.93-1.37 | Trinic Z3-95 | not labelled undensified; pH 2.5-4.5; Zr/Al-bearing |
| Silica fume, small pack | 7.50 (10 lb) / 3.46 (50 lb) | unknown | Fishstone | densified status not stated |
| Grey ferrosilicon silica fume explicitly "undensified" (Elkem 920U/940U/971U, Norchem) | **no retail price found** | - | - | quote-only; 25 kg / 50 lb bags exist per datasheets |
| Fumed silica (Aerosil 200 / generic) | 22.50 (10 kg generic), 25.13 (10 lb Aerosil) | ~1.98-2.27 (tub volume) | US Composites | Cab-O-Sil M-5 is 3x dearer (79.78/kg, GracoRoberts) |
| Precipitated silica (Zeofree 5162, 16 um) | 5.51 | unknown | US Pigment | |
| Silica gel cat litter | 6.14 | unknown | PetSmart | additives not verified |
| Perlite, medium/coarse 4 cu ft | - | 0.19 | Seven Springs Farm Supply | shipping not determined; Home Depot online 0.41/L |
| Vermiculite, coarse 4 cu ft | - | 0.35 | Seven Springs Farm Supply | Home Depot online 0.53-0.60/L |
| Food-grade DE 50 lb | 1.51 | unknown | Seven Springs Farm Supply | |
| Rice hulls 50 lb | 1.43 | unknown | Seven Springs Farm Supply | |
| Hydrated lime Type S 50 lb | 1.28 | - | Valley Wide Co-op (not Ohio) | Ace snippet 1.41 |
| MKP 0-52-34 50 lb | 3.55 | - | Custom Hydro Nutrients | |
| Epsom salt 50 lb | 1.03 | - | Custom Hydro Nutrients | |
| CaCl2 (93%) 50 lb | 1.59 | - | Custom Hydro Nutrients | |
| Sodium silicate solution, 1 gal | - | 5.28 | US Pigment | concentration not stated |
| Kaolin (EPK substitutes) / OM4 ball clay 50 lb | 1.32 | - | Kentucky Mudworks | true EPK: supply problems noted by two vendors |
| Sodium bentonite 50 lb | 1.15 | - | Sheffield Pottery | calcium bentonite not found as such |
| Wollastonite 50 lb | 1.32 | - | Cornell Studio Supply | |
| SiC "600" / "1000" grit 45 lb | 8.29 / 11.17 | - | Kingsley North | 1 lb packs 11.79 / 14.33 per kg |
| Zircon opacifier (Ultrox 500W) 55 lb | 9.02 | - | Kentucky Mudworks | |
| TiO2 55 lb | 8.82 | - | US Pigment | rutile/anatase not stated |
| Milled dark rutile 50 lb | 8.27 | - | US Pigment | |
| Granular ilmenite 50 lb | 5.51 | - | Kentucky Mudworks | no powdered ilmenite found |
| Red / black iron oxide | 5.51 / 8.82 | - | Kentucky Mudworks | |
| MnO2 325 mesh 50 lb | 4.41 | - | Kentucky Mudworks | |
| Control: ceramic fibre blanket 1" 8 lb | - | 1.17 ($2.75/sq ft) | Smith-Sharpe | |
| Control: IFB 2300F (K-23 class) | 3.18 | 2.95 ($4.90/brick) | Smith-Sharpe | |
| Control: Kast-O-Lite 22 Plus | 2.83 | 2.54 ($70.62/55 lb) | Smith-Sharpe | |
| Control: ceramic fibre board 1" | - | 28.18 | Sheffield Pottery | |
| Control: microporous board | **no USD price found** | - | - | see section 8 |

## 1. Silica fume / microsilica

| Item | Grade / notes | Vendor | Pack | Mass kg | Price $ | $/kg (arithmetic) | Bulk density kg/m3 | $/L (arithmetic) | Shipping | Evidence | URL |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Silica fume (white, zirconia-process) | "Z3-95"; TDS (opened): "bright white amorphous silica fume", SiO2 85-90%, ZrO2+HfO2 4-6%, Al2O3 4-6%, pH 2.5-4.5, bulk density 21-31 lb/ft3 (=336-497 kg/m3; midpoint 416 used for $/L; range gives $0.93-1.37/L). Not labelled densified/undensified; density sits between Elkem U (200-350) and D (500-700) | Trinic (trinic.us) | 55 lb bag | 24.95 | 68.75 | 2.76 (68.75/24.95 kg) | 416 | 1.146 (2.76 $/kg x 416 kg/m3 /1000) | shipping not determined | opened | <https://trinic.us/products/silica-fume-z3-95> |
| Silica fume (white, zirconia-process) | "Z3-95" full skid, 40 bags ~2200 lb (page text) | Trinic (trinic.us) | skid of 40 x 55 lb | 997.9 | 2750.00 | 2.76 (2750.00/997.9 kg) |  |  | freight; not determined | opened | <https://trinic.us/products/silica-fume-z3-95> |
| Silica fume (white, zirconia-process) | Trinic Z3-95 resold; page says backordered; densified/undensified not stated | Concrete Decor Store | 55 lb bag | 24.95 | 68.75 | 2.76 (68.75/24.95 kg) |  |  | "Shipping calculated at checkout" | opened | <https://concretedecorstore.com/products/silica-fume-z3-95-55-lb> |
| Silica fume (white) | "Silica Fume, White" SKU 167; densified/undensified NOT stated; MSDS linked not opened | Fishstone (concretecountertopsupply.com) | 10 lb bag | 4.536 | 34.00 | 7.50 (34.00/4.536 kg) |  |  | shipping not determined | opened | <https://concretecountertopsupply.com/silica-fume-white-50lb-bag/> |
| Silica fume (white) | "Silica Fume, White" SKU 167-50; densified/undensified NOT stated | Fishstone (concretecountertopsupply.com) | 50 lb bag | 22.68 | 78.50 | 3.46 (78.50/22.68 kg) |  |  | shipping not determined | opened | <https://concretecountertopsupply.com/silica-fume-white-50lb-bag/> |

**Datasheet properties (opened 2026-12-08):**

- Elkem Microsilica 920 ASTM PDS rev 02 April 2025 (<https://www.elkem.com/globalassets/05---pds-sds-psi/construction/concrete/pds-con-elkem-microsilica-920-astm.pdf>): Undensified (U) typical bulk density 200-350 kg/m3; Densified (D) 500-700 kg/m3; SiO2 min 85%; H2O max 3.0%; LOI max 6.0%; retained on 45 um max 10.0%; specific surface area min 15.0 m2/g; packaging "25 kg bags, various other size bags and bulk road tanker".
- Elkem Microsilica 940 PDS rev 01 June 2024 (<https://www.elkem.com/globalassets/05---pds-sds-psi/construction/concrete/elkem-microsilica-940-concrete.pdf>): SiO2 min 90.0%; H2O max 1.0%; LOI max 3.0%; retained on 45 um max 1.5% (tested on undensified); bulk density U 200-350, D 500-700 kg/m3; 25 kg bags.
- Elkem Microsilica 971 PDS revised August 2026 (<https://www.elkem.com/globalassets/05---pds-sds-psi/refractories/pds-ms971-august-2026.pdf>): SiO2 typical 97.5%; H2O max 0.5%; LOI max 0.7% (typ 0.31); >45 um max 0.5%; pH 5.5-7.8; bulk density 971-U 250-350 (typ 300), 971-D 450-550 (typ 500) kg/m3; 25 kg bags and big bags.
- Trinic Z3-95 TDS (<https://cdn.shopify.com/s/files/1/0706/4027/1653/files/Z3-95_TDS.pdf?v=1763579998>): SiO2 85-90%, ZrO2+HfO2 4-6%, Al2O3 4-6%, C 0.20%, Fe2O3 0.10%, moisture 0.30%, +325 mesh 0.24%, pH 2.5-4.5, bulk density 21-31 lb/ft3, colour white. The Trinic SDS lists SiO2 under CAS 14808-60-7 (the quartz CAS number) while the TDS says amorphous - an inconsistency to resolve with the vendor before relying on it.
- Red Industrial Products silica fume page (<https://www.redindustrialproducts.com/silica-fume>, quote-only, no price): states undensified "16 to 48 lb/ft3 (250 to 400 kg/m3)", semi-densified 400-550 kg/m3, densified 550-650 kg/m3 (the lb/ft3 and kg/m3 figures on that page do not agree with each other).

**Densified vs undensified - what could be established:** no retail listing opened states "undensified". The only priced silica fumes found are white zirconia-process fumes sold to GFRC/countertop makers. Trinic's TDS density (336-497 kg/m3) is intermediate. Norchem (50 lb undensified paper bags per its datasheet snippet), Elkem, metakaolin.com and Red Industrial are quote-only. Sikacrete 950DP is densified (25 lb bags, per Sika listing snippet) and had no retail price. BASF MasterLife SF 100, Euclid Eucon MSA, Kingdom Products and Direct Colors: no priced listing found (Kingdom Products and Direct Colors site searches returned zero results for "silica fume"). Buddy Rhodes site refused access (HTTP 403).

## 2. Fumed silica

| Item | Grade / notes | Vendor | Pack | Mass kg | Price $ | $/kg (arithmetic) | Bulk density kg/m3 | $/L (arithmetic) | Shipping | Evidence | URL |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Fumed silica | Aerosil 200 (hydrophilic, brand named on page) | US Composites | 8 oz net in 5 qt tub (FL-AER050) | 0.2268 | 10.75 | 47.40 (10.75/0.2268 kg) |  | 2.273 (10.75/4.73 L) | shipping not determined | opened | <https://www.uscomposites.com/fillers.html> |
| Fumed silica | Aerosil 200 | US Composites | 1.7 lb net in 4 gal pail (FL-AER400) | 0.771 | 29.95 | 38.85 (29.95/0.771 kg) |  | 1.978 (29.95/15.14 L) | shipping not determined | opened | <https://www.uscomposites.com/fillers.html> |
| Fumed silica | Aerosil 200, 10 lb bag (FL-AERBG); $104/bag for 5+, $98/bag per 18-bag pallet | US Composites | 10 lb bag | 4.536 | 114.00 | 25.13 (114.00/4.536 kg) |  |  | shipping not determined | opened | <https://www.uscomposites.com/fillers.html> |
| Fumed silica | "Generic Fumed Silica ... meets the same specification" as Aerosil (vendor claim) | US Composites | 2.2 lb (1 kg) bag (FL-FS-2.2) | 1 | 35.00 | 35.00 (35.00/1 kg) |  |  | shipping not determined | opened | <https://www.uscomposites.com/fillers.html> |
| Fumed silica | Generic fumed silica (FL-FMS-22-10KG) | US Composites | 22 lb (10 kg) bag | 10 | 225.00 | 22.50 (225.00/10 kg) |  |  | shipping not determined | opened | <https://www.uscomposites.com/fillers.html> |
| Fumed silica | Cab-O-Sil M-5 untreated; "In Stock - 14 Available" | GracoRoberts | 10 lb bag | 4.536 | 361.90 | 79.78 (361.90/4.536 kg) |  |  | shipping not determined | opened | <https://www.gracoroberts.com/specialties/cabot-cab-o-sil-m-5-untreated-fumed-silica-powder-10lb> |
| Fumed silica | TotalBoat Silica Thickener (sold by volume; net mass not stated) | TotalBoat | 1 quart |  | 14.99 |  |  | 15.846 (14.99/0.946 L) | shipping not determined | opened | <https://www.totalboat.com/products/silica-thickener> |
| Fumed silica | TotalBoat Silica Thickener (sold by volume; net mass not stated) | TotalBoat | 5 quarts |  | 27.99 |  |  | 5.918 (27.99/4.73 L) | shipping not determined | opened | <https://www.totalboat.com/products/silica-thickener> |
| Fumed silica | West System 406 Colloidal Silica (406-2) | Fiberglass Supply | 1.7 oz | 0.0482 | 23.73 | 492.32 (23.73/0.0482 kg) |  |  | shipping not determined | opened | <https://fiberglasssupply.com/epoxy/west-system/west-system-fillers/west-system-406-colloidal-silica/> |
| Fumed silica | West System 406 Colloidal Silica (406-7) | Fiberglass Supply | 5.5 oz | 0.1559 | 41.82 | 268.25 (41.82/0.1559 kg) |  |  | shipping not determined | opened | <https://fiberglasssupply.com/epoxy/west-system/west-system-fillers/west-system-406-colloidal-silica/> |
| Fumed silica | West System 406 Colloidal Silica (406-B) | Fiberglass Supply | 10 lb | 4.536 | 359.02 | 79.15 (359.02/4.536 kg) |  |  | shipping not determined | opened | <https://fiberglasssupply.com/epoxy/west-system/west-system-fillers/west-system-406-colloidal-silica/> |
| Fumed silica | West System 406 Colloidal Silica | Chesapeake Light Craft (clcboats.com) | 5.5 oz | 0.1559 | 39.73 | 254.84 (39.73/0.1559 kg) |  |  | shipping not determined | opened | <https://clcboats.com/products/west-system-406-colloidal-silica> |
| Fumed silica | Cab-O-Sil M5 10 lb (search snippet price) | Zoro | 10 lb bag | 4.536 | 666.99 | 147.04 (666.99/4.536 kg) |  |  | shipping not determined | snippet | <https://www.zoro.com/cabot-10-lb-cab-o-sil-m5-epoxy-thickener-white-1-52bg/i/G8643591/> |
| Fumed silica | Cab-O-Sil M5 10 lb (search snippet price) | Aircraft Spruce | 10 lb bag | 4.536 | 593.00 | 130.73 (593.00/4.536 kg) |  |  | shipping not determined | snippet | <https://www.aircraftspruce.com/catalog/cmpages/cabosil.php> |

**Notes:** US Composites tub rows give a loose-fill density from the listing itself: 8 oz in a 5 qt tub = 0.2268 kg / 4.73 L = 48 kg/m3; 1.7 lb in a 4 gal pail = 0.771 kg / 15.14 L = 51 kg/m3 (derived, container nominal volume). No manufacturer datasheet for Aerosil 200 or Cab-O-Sil M-5 was opened, so the bulk-density column is left blank. Applying the listing-derived ~50 kg/m3 to the 10 kg generic bag gives roughly $1.1/L (estimate, not in CSV). Other snippet-only prices: Hisco Cab-O-Sil M5 $56.98/lb, 4 lb minimum; Univar 10 lb bags are quote-only. Fibre Glast lists "Thixotropic Silica" but its price could not be read.

## 3. Precipitated silica, silica gel, crystal cat litter, desiccant

| Item | Grade / notes | Vendor | Pack | Mass kg | Price $ | $/kg (arithmetic) | Bulk density kg/m3 | $/L (arithmetic) | Shipping | Evidence | URL |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Precipitated silica | "Air Floated/Fuming/Precipitated Silica"; page describes Zeofree 5162, avg particle 16 um (anti-caking grade) | US Pigment | 20 lb | 9.072 | 50.00 | 5.51 (50.00/9.072 kg) |  |  | shipping not determined | opened | <https://uspigment.com/product/precipitated-silicon-dioxide/> |
| Silica gel crystal cat litter | ExquisiCat Litter Crystals, unscented; page: "Silica Gel"; indicator/blue beads not stated | PetSmart | 14 lb bag | 6.35 | 38.99 | 6.14 (38.99/6.35 kg) |  |  | shipping not determined; Cincinnati store stock not confirmed | opened | <https://www.petsmart.com/cat/litter-and-waste-disposal/litter/exquisicat-litter-crystals-multi-cat-silica-cat-litter---unscented-low-dust-20098.html> |
| Silica gel crystal cat litter | ExquisiCat Micro Crystals, unscented (ingredients not verified) | PetSmart | 7 lb bag | 3.175 | 24.99 | 7.87 (24.99/3.175 kg) |  |  | shipping not determined | opened | <https://www.petsmart.com/cat/litter-and-waste-disposal/litter/exquisicat-litter-micro-crystals-multi-cat-silica-cat-litter---unscented-low-dust-23769.html> |
| Silica gel crystal cat litter | Fresh Step Crystals (scent/additives not verified) | PetSmart | 8 lb bag | 3.629 | 24.99 | 6.89 (24.99/3.629 kg) |  |  | shipping not determined | opened | <https://www.petsmart.com/cat/litter-and-waste-disposal/litter/fresh-step-crystals-cat-litter-bag-8-lb-51280.html> |

**Notes:** bulk desiccant silica gel and matting-agent grades were not priced (Uline search page returned no usable data). Additives (fragrance, blue indicator beads) were not verified for any litter; the ExquisiCat page says only "Silica Gel"/"silica sand crystals" and "unscented".

## 4. Diatomaceous earth, perlite, vermiculite, rice hulls, microspheres

| Item | Grade / notes | Vendor | Pack | Mass kg | Price $ | $/kg (arithmetic) | Bulk density kg/m3 | $/L (arithmetic) | Shipping | Evidence | URL |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Hollow glass microspheres | 3M Glass Bubbles (grade not stated) | US Composites | 2.5 lb net in 4 gal pail (FL-3M400) | 1.134 | 44.75 | 39.46 (44.75/1.134 kg) |  | 2.956 (44.75/15.14 L) | shipping not determined | opened | <https://www.uscomposites.com/fillers.html> |
| Hollow glass microspheres | Q-Cells inorganic hollow spheres (FL-QC32B) | US Composites | 32 lb bag | 14.515 | 120.00 | 8.27 (120.00/14.515 kg) |  |  | shipping not determined | opened | <https://www.uscomposites.com/fillers.html> |
| Hollow glass microspheres | Q-Cells | US Composites | 3 lb net in 4 gal pail (FL-QC400) | 1.361 | 37.95 | 27.88 (37.95/1.361 kg) |  | 2.507 (37.95/15.14 L) | shipping not determined | opened | <https://www.uscomposites.com/fillers.html> |
| Perlite (horticultural) | Viagrow 4 cu ft perlite VPER4 (grade not stated in title) | Home Depot (online) | 4 cu ft bag |  | 46.88 |  |  | 0.414 (46.88/113.27 L) | non-localized online price; store stock not confirmed | opened | <https://www.homedepot.com/p/Viagrow-4-cu-ft-Perlite-VPER4/207112647> |
| Perlite (horticultural) | Vigoro 2 cu ft Organic Perlite | Home Depot (online) | 2 cu ft bag |  | 29.97 |  |  | 0.529 (29.97/56.63 L) | non-localized online price; store stock not confirmed | opened | <https://www.homedepot.com/p/Vigoro-2-cu-ft-Organic-Perlite-Soil-Amendment-100552701/205655210> |
| Perlite (horticultural, coarse) | The Harvest Company 1 cu ft "Coarse and Chunky" | Home Depot (online) | 1 cu ft bag |  | 29.92 |  |  | 1.056 (29.92/28.32 L) | non-localized online price | opened | <https://www.homedepot.com/p/THE-HARVEST-COMPANY-1-cu-ft-29-9-Qt-Perlite-Coarse-and-Chunky-Grade-1-Pack-VPERCH1/315875640> |
| Vermiculite (exfoliated, horticultural) | Viagrow "Coarse and Chunky" 4 cu ft / 113 L VERCH4 | Home Depot (online) | 4 cu ft bag |  | 68.00 |  |  | 0.600 (68.00/113.27 L) | non-localized online price | opened | <https://www.homedepot.com/p/Viagrow-Vermiculite-Coarse-and-Chunky-4-cubic-foot-bag-25-71-US-gallons-113-l-VERCH4/325211302> |
| Vermiculite (exfoliated, horticultural) | "Horticultural Coarse Vermiculite" 4 cu ft CVH/4EA | Home Depot (online) | 4 cu ft bag |  | 59.99 |  |  | 0.530 (59.99/113.27 L) | non-localized online price | opened | <https://www.homedepot.com/p/Horticultural-Coarse-Vermiculite-Natural-and-Odorless-Mix-Soil-Amendment-4-cu-ft-CVH-4EA/339435527> |
| Vermiculite (exfoliated, horticultural) | Vigoro 2 cu ft Organic Vermiculite | Home Depot (online) | 2 cu ft bag |  | 49.97 |  |  | 0.882 (49.97/56.63 L) | non-localized online price | opened | <https://www.homedepot.com/p/Vigoro-2-cu-ft-Organic-Vermiculite-Soil-Amendment-100552351/205655205> |
| Vermiculite (exfoliated, horticultural) | Vigoro 8 qt Organic Vermiculite | Home Depot (online) | 8 qt bag |  | 9.97 |  |  | 1.317 (9.97/7.57 L) | non-localized online price | opened | <https://www.homedepot.com/p/Vigoro-8-Qt-Organic-Vermiculite-Soil-Amendment-100536863/307678042> |
| Diatomaceous earth, natural food grade | Harris DE Food Grade 4 lb with duster (amorphous/natural per "food grade" label; crystalline-silica % not checked) | Home Depot (online) | 4 lb bag | 1.814 | 17.42 | 9.60 (17.42/1.814 kg) |  |  | non-localized online price | opened | <https://www.homedepot.com/p/Harris-4-lbs-Diatomaceous-Earth-Food-Grade-with-Powder-Duster-Applicator-DE-FG4P/337863002> |
| Diatomaceous earth, natural (insecticide label) | Garden Safe 4 lb DE Crawling Insect Killer | Home Depot (online) | 4 lb bag | 1.814 | 12.98 | 7.16 (12.98/1.814 kg) |  |  | non-localized online price | opened | <https://www.homedepot.com/p/Garden-Safe-4-lbs-Diatomaceous-Earth-Crawling-Insect-Killer-HG-93209-2/317858409> |
| Perlite (horticultural) | "Perlite Medium/Coarse" | Seven Springs Farm Supply (7springsfarm.com) | 4 cu ft bag |  | 21.90 |  |  | 0.193 (21.90/113.27 L) | shipping not determined (bulky; freight likely significant) | opened | <https://7springsfarm.com/products/perlite-medium-coarse-4-cu-ft> |
| Vermiculite (exfoliated, horticultural) | "Vermiculite - Coarse" | Seven Springs Farm Supply (7springsfarm.com) | 4 cu ft bag |  | 39.70 |  |  | 0.350 (39.70/113.27 L) | shipping not determined | opened | <https://7springsfarm.com/products/vermiculite-coarse-4-cu-ft> |
| Diatomaceous earth, natural food grade | Perma-Guard DE Food Grade (natural/uncalcined freshwater DE; crystalline silica % not checked) | Seven Springs Farm Supply (7springsfarm.com) | 50 lb bag | 22.68 | 34.30 | 1.51 (34.30/22.68 kg) |  |  | shipping not determined | opened | <https://7springsfarm.com/products/perma-guard-de-diatomaceous-earth-food-grade-50-lb> |
| Rice hulls | whole rice hulls | Seven Springs Farm Supply (7springsfarm.com) | 50 lb | 22.68 | 32.50 | 1.43 (32.50/22.68 kg) |  |  | shipping not determined | opened | <https://7springsfarm.com/products/rice-hulls-50-lb> |
| Rice hulls | brewing adjunct, unmilled | Northern Brewer | 1 lb | 0.4536 | 3.49 | 7.69 (3.49/0.4536 kg) |  |  | shipping not determined | opened | <https://www.northernbrewer.com/products/rice-hulls-adjunct-c> |
| Rice hulls | brewing adjunct, unmilled | Northern Brewer | 10 lb | 4.536 | 32.99 | 7.27 (32.99/4.536 kg) |  |  | shipping not determined | opened | <https://www.northernbrewer.com/products/rice-hulls-adjunct-c> |
| Rice hulls | brewing adjunct | Northern Brewer | 50 lb sack | 22.68 | 49.99 | 2.20 (49.99/22.68 kg) |  |  | shipping not determined | opened | <https://www.northernbrewer.com/products/rice-hulls-adjunct-c-50-lb-sack> |

**Notes:** calcined (pool-filter) DE was not priced - Home Depot's pool-DE search returned only filters and dusters. Calcined/flux-calcined DE contains substantial crystalline silica (cristobalite) and is a respirable-silica hazard; natural food-grade DE is predominantly amorphous. Perlite fines, rice hull ash and cenospheres: no retail listing found. Home Depot perlite/vermiculite prices looked high relative to the farm-supply listing; they are the anonymous online prices and may be ship-to-home prices.

## 5. Reactive binders

| Item | Grade / notes | Vendor | Pack | Mass kg | Price $ | $/kg (arithmetic) | Bulk density kg/m3 | $/L (arithmetic) | Shipping | Evidence | URL |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Calcium chloride | Bare Ground calcium chloride pellets (ice melt; purity not stated in title) | Home Depot (online) | 40 lb box | 18.14 | 45.63 | 2.52 (45.63/18.14 kg) |  |  | non-localized online price | opened | <https://www.homedepot.com/p/Bare-Ground-40-lbs-Box-of-Calcium-Chloride-Pellets-BGCCP-40/203458882> |
| Sodium silicate solution (dilute, ready-to-use) | Foundation Armor S2000 RTU sodium silicate concrete densifier (solids % not stated in title) | Home Depot (online) | 1 gal |  | 79.99 |  |  | 21.133 (79.99/3.785 L) | non-localized online price | opened | <https://www.homedepot.com/p/Foundation-Armor-1-gal-Ready-To-Use-Sodium-Silicate-Concrete-Sealer-Hardener-and-Densifier-S20001GAL/205719971> |
| Sodium silicate solution (dilute, ready-to-use) | Foundation Armor S2000 RTU | Home Depot (online) | 5 gal |  | 224.99 |  |  | 11.885 (224.99/18.93 L) | non-localized online price | opened | <https://www.homedepot.com/p/Foundation-Armor-5-gal-Ready-To-Use-Sodium-Silicate-Concrete-Sealer-Densifier-and-Hardener-S20005GAL/205720520> |
| Sodium silicate solution | pottery "water glass" (concentration not stated) | Sheffield Pottery | 1 gallon |  | 46.00 |  |  | 12.153 (46.00/3.785 L) | shipping not determined | opened | <https://www.sheffield-pottery.com/products/sodium-silicate-water-glass-1-quart-rmsodsilw35q> |
| Sodium silicate solution | pottery "water glass" (concentration not stated) | Sheffield Pottery | 3.5 gallon pail |  | 72.00 |  |  | 5.434 (72.00/13.25 L) | shipping not determined | opened | <https://www.sheffield-pottery.com/products/sodium-silicate-water-glass-1-quart-rmsodsilw35q> |
| Sodium silicate solution | concentration not stated | US Pigment | 1 gallon |  | 20.00 |  |  | 5.284 (20.00/3.785 L) | shipping not determined | opened | <https://uspigment.com/product/sodium-silicate-gallon/> |
| Sodium silicate solution | concentration not stated | US Pigment | 1 pint |  | 5.00 |  |  | 10.571 (5.00/0.473 L) | shipping not determined | opened | <https://uspigment.com/product/sodium-silicate-pint/> |
| Sodium silicate solution | concentration not stated | Columbus Clay (Columbus OH) | 1 gallon |  | 31.00 |  |  | 8.190 (31.00/3.785 L) | shipping not determined | opened | <https://www.columbusclay.com/product/sodium-silicate/> |
| Sodium silicate solution | concentration not stated | Columbus Clay (Columbus OH) | 1 pint |  | 6.00 |  |  | 12.685 (6.00/0.473 L) | shipping not determined | opened | <https://www.columbusclay.com/product/sodium-silicate/> |
| Sodium silicate solution | concentration not stated | Cornell Studio Supply (Dayton OH) | 1 pint |  | 21.75 |  |  | 45.983 (21.75/0.473 L) | shipping not determined | opened | <https://cornellstudiosupply.com/products/sodium-silicate-pint> |
| Epsom salt (MgSO4.7H2O) | "Magnesium Sulfate" | Kentucky Mudworks | 1 lb bag | 0.4536 | 3.00 | 6.61 (3.00/0.4536 kg) |  |  | shipping not determined | opened | <https://kymudworks.com/products/magnesium-sulfate> |
| Epsom salt (MgSO4.7H2O) | "Magnesium Sulfate" | Kentucky Mudworks | 55 lb bag | 24.95 | 165.00 | 6.61 (165.00/24.95 kg) |  |  | shipping not determined | opened | <https://kymudworks.com/products/magnesium-sulfate> |
| Epsom salt (MgSO4.7H2O) | sold per lb | Columbus Clay (Columbus OH) | 1 lb | 0.4536 | 3.35 | 7.39 (3.35/0.4536 kg) |  |  | shipping not determined | opened | <https://www.columbusclay.com/product/magnesium-sulfate-epsom-salts/> |
| Colloidal silica rigidizer | "Kaowool Rigidizer" (solids % not stated in listing data) | Sheffield Pottery | 1 gallon |  | 109.00 |  |  | 28.798 (109.00/3.785 L) | shipping not determined | opened | <https://www.sheffield-pottery.com/products/kaowool-rigidizer-gallon> |
| Hydrated lime Type S | Chemstar Type S "Organic" Hydrated Lime (sold as lawn/garden lime); listed In Stock | Valley Wide Cooperative (regional farm co-op, not Ohio) | 50 lb bag | 22.68 | 28.99 | 1.28 (28.99/22.68 kg) |  |  | shipping not determined; likely store pickup only | opened | <https://shop.valleywidecoop.com/p/chemstar-type-organic-hydrated-lime-735026000115> |
| Hydrated lime Type S | Chemstar Type S Hydrated Lime 50 lb | Cooper's True Value | 50 lb bag | 22.68 | 34.99 | 1.54 (34.99/22.68 kg) |  |  | shipping not determined | opened | <https://cooperstruevalue.com/p/chemstar-type-organic-hydrated-lime-735026000115> |
| Hydrated lime Type S | Graymont Mortaseal Type S mason's lime (search snippet price) | Ace Hardware | 50 lb bag | 22.68 | 31.99 | 1.41 (31.99/22.68 kg) |  |  | store stock not confirmed | snippet | <https://www.acehardware.com/p/7008168> |
| Monopotassium phosphate (0-52-34) | ICL PeaK MKP | Custom Hydro Nutrients | 4 lb | 1.814 | 18.66 | 10.29 (18.66/1.814 kg) |  |  | shipping not determined | opened | <https://customhydronutrients.com/products/icl-peak-mkp-4-lb> |
| Monopotassium phosphate (0-52-34) | ICL PeaK MKP | Custom Hydro Nutrients | 20 lb | 9.072 | 47.28 | 5.21 (47.28/9.072 kg) |  |  | shipping not determined | opened | <https://customhydronutrients.com/products/icl-peak-mkp-20-lb> |
| Monopotassium phosphate (0-52-34) | ICL PeaK MKP | Custom Hydro Nutrients | 50 lb bag | 22.68 | 80.45 | 3.55 (80.45/22.68 kg) |  |  | shipping not determined | opened | <https://customhydronutrients.com/products/icl-peak-mkp-0-52-34-fertilizer-50-lb> |
| Epsom salt (MgSO4.7H2O) | Haifa BitterMag horticultural grade | Custom Hydro Nutrients | 50 lb bag | 22.68 | 23.36 | 1.03 (23.36/22.68 kg) |  |  | shipping not determined | opened | <https://customhydronutrients.com/products/haifa-bittermag-magnesium-sulfate-heptahydrate-horticultural-grade-50-lb-bag> |
| Epsom salt (MgSO4.7H2O) | technical grade | Seven Springs Farm Supply (7springsfarm.com) | 50 lb | 22.68 | 29.60 | 1.31 (29.60/22.68 kg) |  |  | shipping not determined | opened | <https://7springsfarm.com/products/epsom-salt-magnesium-sulfate-technical-grade-50-lb> |
| Calcium chloride | "93% Anhydrous" | Custom Hydro Nutrients | 1 lb | 0.4536 | 7.58 | 16.71 (7.58/0.4536 kg) |  |  | shipping not determined | opened | <https://customhydronutrients.com/products/calcium-chloride-fertilizer-1-lb> |
| Calcium chloride | "Calcium Chloride fertilizer 50 lb" (purity per 1 lb/20 lb siblings: 93% anhydrous; not verified for this SKU) | Custom Hydro Nutrients | 50 lb | 22.68 | 36.02 | 1.59 (36.02/22.68 kg) |  |  | shipping not determined | opened | <https://customhydronutrients.com/products/calcium-chloride-fertilizer-50-lb> |
| Calcium chloride | brewing salt | Northern Brewer | 1 lb | 0.4536 | 5.99 | 13.21 (5.99/0.4536 kg) |  |  | shipping not determined | opened | <https://www.northernbrewer.com/products/calcium-chloride> |
| Colloidal silica sol | EMS colloidal silica; snippet: 29-31% solids, SG 1.2, pH 9-11, ~80 nm (lab-supply price) | Electron Microscopy Sciences | 1 gallon |  | 132.00 |  |  | 34.875 (132.00/3.785 L) | shipping not determined | snippet | <https://www.emsdiasum.com/colloidal-silica> |
| Magnesium oxide (lab grade, upper bound only) | "Magnesium Oxide Heavy Lab Grade" 50 lb (search snippet; NOT feed grade) | Lab Alley | 50 lb | 22.68 | 1007.60 | 44.43 (1007.60/22.68 kg) |  |  | shipping not determined | snippet | <https://laballey.com/products/magnesium-oxide-heavy-lab> |

**Notes:** no priced retail listing was found for light-burned / feed-grade MgO (MagOx, Baymag, Premier). Pottery suppliers checked (Cornell, Kentucky Mudworks, Sheffield, US Pigment, Columbus Clay, Clay-King) list magnesium carbonate, not oxide. Micron Metals lists "Magnesium Oxide, Light" (50 lb bags or pails; -325 mesh) but its per-lb price table did not render; a search snippet put Micron's fused MgO at $13.71-20.16/lb. A horse-forum anecdote of ~$5 per 50 lb feed-grade bag is undated and is not a listing. Seven Springs "Hi-Cal Lime Pulverized" ($11.75/50 lb) is ground limestone, not hydrated lime. Home Depot's Oldcastle Type S lime page opened but showed no price. Not priced: pickling lime, monoaluminum phosphate solution, sodium hexametaphosphate, aluminium chlorohydrate/PAC, Ludox/Remasol/Nyacol. Foundation Armor S2000 is a dilute ready-to-use sodium silicate densifier, far dearer per litre than pottery water glass.

## 6. Clays and fibres

| Item | Grade / notes | Vendor | Pack | Mass kg | Price $ | $/kg (arithmetic) | Bulk density kg/m3 | $/L (arithmetic) | Shipping | Evidence | URL |
|---|---|---|---|---|---|---|---|---|---|---|---|
| EPK kaolin | sold per lb (1-49 lb); page notes manufacturer supply-chain issues | Columbus Clay (Columbus OH) | 1 lb | 0.4536 | 2.66 | 5.86 (2.66/0.4536 kg) |  |  | shipping not determined | opened | <https://www.columbusclay.com/product/kaolin-epk/> |
| EPK kaolin | priced per lb; listed OUT OF STOCK ("Due to Supply Issues") | Clay-King | 1 lb | 0.4536 | 1.14 | 2.51 (1.14/0.4536 kg) |  |  | shipping not determined | opened | <https://www.clay-king.com/product/edgar-plastic-kaolin-epk/> |
| Kaolin (EPK substitute) | "Kaolin, Rogers" (vendor: good sub for EPK) | Kentucky Mudworks | 5 lb bag | 2.268 | 10.00 | 4.41 (10.00/2.268 kg) |  |  | shipping not determined | opened | <https://kymudworks.com/products/kaolin-rogers-good-sub-for-epk> |
| Kaolin (EPK substitute) | "Kaolin, Rogers" | Kentucky Mudworks | 50 lb bag | 22.68 | 30.00 | 1.32 (30.00/22.68 kg) |  |  | shipping not determined | opened | <https://kymudworks.com/products/kaolin-rogers-good-sub-for-epk> |
| Kaolin (EPK substitute) | Pioneer Georgia Kaolin ("A Good Sub for EPK") | Sheffield Pottery | 50 lb bag | 22.68 | 36.00 | 1.59 (36.00/22.68 kg) |  |  | shipping not determined | opened | <https://www.sheffield-pottery.com/products/pioneer-georgia-kaolin-50-lb-bag-rmpiogeo> |
| Kaolin | McNamee Kaolin | Cornell Studio Supply (Dayton OH) | 50 lb | 22.68 | 30.50 | 1.34 (30.50/22.68 kg) |  |  | shipping not determined | opened | <https://cornellstudiosupply.com/products/mcnamee-kaolin> |
| Kaolin | Tile #6 Kaolin | Cornell Studio Supply (Dayton OH) | 50 lb | 22.68 | 50.50 | 2.23 (50.50/22.68 kg) |  |  | shipping not determined | opened | <https://cornellstudiosupply.com/products/tile-6-kaolin> |
| Ball clay | Kentucky OM4 | Kentucky Mudworks | 5 lb bag | 2.268 | 7.50 | 3.31 (7.50/2.268 kg) |  |  | shipping not determined | opened | <https://kymudworks.com/products/ball-clay-om4> |
| Ball clay | Kentucky OM4 | Kentucky Mudworks | 50 lb bag | 22.68 | 30.00 | 1.32 (30.00/22.68 kg) |  |  | shipping not determined | opened | <https://kymudworks.com/products/ball-clay-om4> |
| Ball clay | Kentucky OM4 | Cornell Studio Supply (Dayton OH) | 5 lb | 2.268 | 9.25 | 4.08 (9.25/2.268 kg) |  |  | shipping not determined | opened | <https://cornellstudiosupply.com/products/kentucky-ball-clay-om4> |
| Ball clay | Kentucky OM4 | Cornell Studio Supply (Dayton OH) | 50 lb | 22.68 | 45.50 | 2.01 (45.50/22.68 kg) |  |  | shipping not determined | opened | <https://cornellstudiosupply.com/products/kentucky-ball-clay-om4> |
| Ball clay | Tenn #10, sold per lb | Columbus Clay (Columbus OH) | 1 lb | 0.4536 | 2.39 | 5.27 (2.39/0.4536 kg) |  |  | shipping not determined | opened | <https://www.columbusclay.com/product/ball-clay-tenn-10/> |
| Bentonite (sodium, Wyoming type) | Volclay 325 mesh (NOT calcium bentonite) | Sheffield Pottery | 1 lb | 0.4536 | 2.00 | 4.41 (2.00/0.4536 kg) |  |  | shipping not determined | opened | <https://www.sheffield-pottery.com/products/bentonite-rmbenvol3255> |
| Bentonite (sodium, Wyoming type) | Volclay 325 mesh | Sheffield Pottery | 50 lb | 22.68 | 32.00 | 1.41 (32.00/22.68 kg) |  |  | shipping not determined | opened | <https://www.sheffield-pottery.com/products/bentonite-rmbenvol3255> |
| Bentonite (sodium, Wyoming type) | Volclay 200 mesh | Sheffield Pottery | 50 lb | 22.68 | 26.00 | 1.15 (26.00/22.68 kg) |  |  | shipping not determined | opened | <https://www.sheffield-pottery.com/products/bentonite-rmbenvol20050> |
| Bentonite | "Bentonite (325)" type not stated | US Pigment | 5 lb | 2.268 | 10.00 | 4.41 (10.00/2.268 kg) |  |  | shipping not determined | opened | <https://uspigment.com/product/bentonite-325/> |
| Bentonite | "Bentonite (325)" type not stated | US Pigment | 50 lb | 22.68 | 50.00 | 2.20 (50.00/22.68 kg) |  |  | shipping not determined | opened | <https://uspigment.com/product/bentonite-325/> |
| Bentonite | "Bentonite 325M" type not stated | Kentucky Mudworks | 50 lb bag | 22.68 | 75.00 | 3.31 (75.00/22.68 kg) |  |  | shipping not determined | opened | <https://kymudworks.com/products/bentonite-325m> |
| Bentonite | "Bentonite" type not stated | Cornell Studio Supply (Dayton OH) | 50 lb | 22.68 | 64.85 | 2.86 (64.85/22.68 kg) |  |  | shipping not determined | opened | <https://cornellstudiosupply.com/products/bentonite-1lb> |
| Bentonite | "Bentonite (Western)" sold per lb | Columbus Clay (Columbus OH) | 1 lb | 0.4536 | 2.75 | 6.06 (2.75/0.4536 kg) |  |  | shipping not determined | opened | <https://www.columbusclay.com/product/bentonite-western/> |
| Wollastonite | W-20, 325 mesh | Sheffield Pottery | 5 lb | 2.268 | 9.50 | 4.19 (9.50/2.268 kg) |  |  | shipping not determined | opened | <https://www.sheffield-pottery.com/products/wollastonite-w-20-325m-5-pound-unit-rmwolw20> |
| Wollastonite | W-20, 325 mesh | Sheffield Pottery | 50 lb | 22.68 | 41.50 | 1.83 (41.50/22.68 kg) |  |  | shipping not determined | opened | <https://www.sheffield-pottery.com/products/wollastonite-w-20-325m-5-pound-unit-rmwolw20> |
| Wollastonite | grade not stated | US Pigment | 5 lb | 2.268 | 5.00 | 2.20 (5.00/2.268 kg) |  |  | shipping not determined | opened | <https://uspigment.com/product/wollastonite/> |
| Wollastonite | grade not stated | US Pigment | 50 lb | 22.68 | 35.00 | 1.54 (35.00/22.68 kg) |  |  | shipping not determined | opened | <https://uspigment.com/product/wollastonite/> |
| Wollastonite | grade not stated | Cornell Studio Supply (Dayton OH) | 2 lb | 0.907 | 3.50 | 3.86 (3.50/0.907 kg) |  |  | shipping not determined | opened | <https://cornellstudiosupply.com/products/wollastonite-1lb> |
| Wollastonite | grade not stated | Cornell Studio Supply (Dayton OH) | 50 lb | 22.68 | 30.00 | 1.32 (30.00/22.68 kg) |  |  | shipping not determined | opened | <https://cornellstudiosupply.com/products/wollastonite-1lb> |
| Wollastonite | sold per lb | Columbus Clay (Columbus OH) | 1 lb | 0.4536 | 2.30 | 5.07 (2.30/0.4536 kg) |  |  | shipping not determined | opened | <https://www.columbusclay.com/product/wollastonite/> |
| Chopped E-glass strand | 1/4" chopped strand (SM-CH141) | US Composites | 1 lb tub | 0.4536 | 5.95 | 13.12 (5.95/0.4536 kg) |  | 6.290 (5.95/0.946 L) | shipping not determined | opened | <https://www.uscomposites.com/fillers.html> |
| Chopped E-glass strand | 1/4" chopped strand (SM-CH146) | US Composites | 50 lb box | 22.68 | 165.00 | 7.28 (165.00/22.68 kg) |  |  | shipping not determined | opened | <https://www.uscomposites.com/fillers.html> |
| Chopped E-glass strand | 1/2" chopped strand (SM-CH126) | US Composites | 40 lb box | 18.14 | 130.50 | 7.19 (130.50/18.14 kg) |  |  | shipping not determined | opened | <https://www.uscomposites.com/fillers.html> |
| Milled glass fibre | 1/32" milled fibre (SM-MF500) | US Composites | 50 lb bag | 22.68 | 145.00 | 6.39 (145.00/22.68 kg) |  |  | shipping not determined | opened | <https://www.uscomposites.com/fillers.html> |
| Ceramic (RCF) bulk fibre | UniTherm ceramic bulk fiber 2300F, 5 lb box (RCF, not bio-soluble AES per title) | Home Depot (online) | 5 lb box | 2.268 | 20.69 | 9.12 (20.69/2.268 kg) |  |  | non-localized online price | opened | <https://www.homedepot.com/p/UniTherm-Ceramic-Bulk-Fiber-6-8-Densities-2300-F-12-in-L-x-12-in-W-x-12-in-H-5-Box-for-Chimney-and-Furnace-Insulation-BF-6-8-5/311018863> |
| Ceramic (RCF) bulk fibre | UniTherm ceramic bulk fiber 2300F, 25 lb box (price as listed; lower per lb than 5 lb box - verify before relying) | Home Depot (online) | 25 lb box | 11.34 | 29.99 | 2.64 (29.99/11.34 kg) |  |  | non-localized online price | opened | <https://www.homedepot.com/p/UniTherm-Ceramic-Bulk-Fiber-6-8-Densities-2300F-24L-x-18W-x-18H-25-lbs-R-Value-56-75-Box-for-Chimney-and-Furnace-Insulation-BF-6-8-25/311018306> |
| Sepiolite (lab grade, upper bound only) | Sigma-Aldrich 70253 sepiolite powder; price from ChemicalBook price page snippet dated 2025-07-31 | Sigma-Aldrich (via ChemicalBook listing) | 1 kg | 1 | 93.20 | 93.20 (93.20/1 kg) |  |  | shipping not determined | snippet | <https://www.chemicalbook.com/Price/SEPIOLITE.htm> |

**Notes:** sepiolite and attapulgite - no hobby-retail listing found. Univar lists Min-U-Gel 400 (attapulgite) in 50 lb bags, quote-only. No cat litter or oil absorbent was confirmed as sepiolite or attapulgite from an SDS: a search snippet says EP Minerals "Oil Absorbent" SDS names calcined montmorillonite, and Oil-Dri SDSs exist but were not opened. Calcium bentonite was not found labelled as such (pottery bentonites are Wyoming sodium type). Basalt, silica and bio-soluble AES bulk fibre were not priced; the UniTherm bulk fibre is listed as 2300F ceramic fibre (RCF). Vendor locations (addresses read from the vendors' home pages): Columbus Clay - Columbus, OH 43212; Cornell Studio Supply - 8290 N Dixie Dr, Dayton, OH 45414 (the nearest opened pottery supplier to Cincinnati). Kentucky Mudworks' address was not confirmed. In-store stock was not confirmed for any of them. Queen City Clay (Cincinnati) could not be read: its site redirected in a loop, so no local Cincinnati price is recorded.

## 7. Opacifiers

| Item | Grade / notes | Vendor | Pack | Mass kg | Price $ | $/kg (arithmetic) | Bulk density kg/m3 | $/L (arithmetic) | Shipping | Evidence | URL |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Silicon carbide powder | "Silicon Carbide (325 mesh)", page says "240 Grit" (coarse vs F600+) | US Pigment | 1 lb | 0.4536 | 8.00 | 17.64 (8.00/0.4536 kg) |  |  | shipping not determined | opened | <https://uspigment.com/product/silicon-carbide-325-mesh/> |
| Silicon carbide powder | "Silicon Carbide (325 mesh)" / 240 grit | US Pigment | 5 lb | 2.268 | 40.00 | 17.64 (40.00/2.268 kg) |  |  | shipping not determined | opened | <https://uspigment.com/product/silicon-carbide-325-mesh/> |
| Silicon carbide powder | "Silicon Carbide (150 mesh)" / 120 grit | US Pigment | 5 lb | 2.268 | 40.00 | 17.64 (40.00/2.268 kg) |  |  | shipping not determined | opened | <https://uspigment.com/product/silicon-carbide-150-mesh/> |
| Silicon carbide powder | listed as "Silicon Carbide 500 Micron" black (unit ambiguous: micron vs mesh - not verified) | Sheffield Pottery | 1 lb | 0.4536 | 9.85 | 21.72 (9.85/0.4536 kg) |  |  | shipping not determined | opened | <https://www.sheffield-pottery.com/products/silicon-carbide-500m-black-50-pounds-rmsilcar500> |
| Silicon carbide powder | listed as "Silicon Carbide 500 Micron" black | Sheffield Pottery | 50 lb | 22.68 | 350.50 | 15.45 (350.50/22.68 kg) |  |  | shipping not determined | opened | <https://www.sheffield-pottery.com/products/silicon-carbide-500m-black-50-pounds-rmsilcar500> |
| Titanium dioxide (pottery grade) | crystal form (rutile/anatase) not stated | Kentucky Mudworks | 1 lb bag | 0.4536 | 7.00 | 15.43 (7.00/0.4536 kg) |  |  | shipping not determined | opened | <https://kymudworks.com/products/titanium-dioxide> |
| Titanium dioxide (pottery grade) | crystal form not stated | Kentucky Mudworks | 55 lb bag | 24.95 | 302.50 | 12.12 (302.50/24.95 kg) |  |  | shipping not determined | opened | <https://kymudworks.com/products/titanium-dioxide> |
| Titanium dioxide (pottery grade) | crystal form not stated | US Pigment | 5 lb | 2.268 | 25.00 | 11.02 (25.00/2.268 kg) |  |  | shipping not determined | opened | <https://uspigment.com/product/titanium-dioxide/> |
| Titanium dioxide (pottery grade) | crystal form not stated | US Pigment | 55 lb | 24.95 | 220.00 | 8.82 (220.00/24.95 kg) |  |  | shipping not determined | opened | <https://uspigment.com/product/titanium-dioxide/> |
| Titanium dioxide (pottery grade) | crystal form not stated | Cornell Studio Supply (Dayton OH) | 1 lb | 0.4536 | 13.75 | 30.31 (13.75/0.4536 kg) |  |  | shipping not determined | opened | <https://cornellstudiosupply.com/products/titanium-dioxide-1lb> |
| Titanium dioxide (pottery grade) | crystal form not stated | Cornell Studio Supply (Dayton OH) | 50 lb | 22.68 | 228.00 | 10.05 (228.00/22.68 kg) |  |  | shipping not determined | opened | <https://cornellstudiosupply.com/products/titanium-dioxide-1lb> |
| Titanium dioxide (pottery grade) | sold per lb | Columbus Clay (Columbus OH) | 1 lb | 0.4536 | 13.79 | 30.40 (13.79/0.4536 kg) |  |  | shipping not determined | opened | <https://www.columbusclay.com/product/titanium-dioxide/> |
| Rutile, milled (ceramic grade) | "Rutile (Milled Dark)" | US Pigment | 5 lb | 2.268 | 22.50 | 9.92 (22.50/2.268 kg) |  |  | shipping not determined | opened | <https://uspigment.com/product/rutile-milled-dark/> |
| Rutile, milled (ceramic grade) | "Rutile (Milled Dark)" | US Pigment | 50 lb | 22.68 | 187.50 | 8.27 (187.50/22.68 kg) |  |  | shipping not determined | opened | <https://uspigment.com/product/rutile-milled-dark/> |
| Rutile, milled (ceramic grade) | "Rutile, Dark" | Cornell Studio Supply (Dayton OH) | 1 lb | 0.4536 | 12.50 | 27.56 (12.50/0.4536 kg) |  |  | shipping not determined | opened | <https://cornellstudiosupply.com/products/rutile-dark> |
| Rutile, milled (ceramic grade) | "Rutile, Dark" | Cornell Studio Supply (Dayton OH) | 50 lb | 22.68 | 209.00 | 9.22 (209.00/22.68 kg) |  |  | shipping not determined | opened | <https://cornellstudiosupply.com/products/rutile-dark> |
| Rutile, milled (ceramic grade) | "Rutile, Dark Milled" | Sheffield Pottery | 1 lb | 0.4536 | 13.55 | 29.87 (13.55/0.4536 kg) |  |  | shipping not determined | opened | <https://www.sheffield-pottery.com/products/dark-milled-rutile-rmrutdar> |
| Rutile, milled (ceramic grade) | "Rutile, Dark Milled" | Sheffield Pottery | 50 lb | 22.68 | 520.00 | 22.93 (520.00/22.68 kg) |  |  | shipping not determined | opened | <https://www.sheffield-pottery.com/products/dark-milled-rutile-rmrutdar> |
| Rutile, granular | granular (speckling grade) | US Pigment | 50 lb | 22.68 | 225.00 | 9.92 (225.00/22.68 kg) |  |  | shipping not determined | opened | <https://uspigment.com/product/rutile-granular/> |
| Ilmenite, granular | granular (mesh not stated) | Kentucky Mudworks | 1 lb bag | 0.4536 | 5.00 | 11.02 (5.00/0.4536 kg) |  |  | shipping not determined | opened | <https://kymudworks.com/products/ilmenite-granular> |
| Ilmenite, granular | granular (mesh not stated) | Kentucky Mudworks | 50 lb bag | 22.68 | 125.00 | 5.51 (125.00/22.68 kg) |  |  | shipping not determined | opened | <https://kymudworks.com/products/ilmenite-granular> |
| Ilmenite, granular | granular (mesh not stated) | US Pigment | 5 lb | 2.268 | 25.00 | 11.02 (25.00/2.268 kg) |  |  | shipping not determined | opened | <https://uspigment.com/product/illmenite-granular/> |
| Ilmenite, granular | granular (mesh not stated) | US Pigment | 50 lb | 22.68 | 225.00 | 9.92 (225.00/22.68 kg) |  |  | shipping not determined | opened | <https://uspigment.com/product/illmenite-granular/> |
| Zirconium silicate opacifier | "Ultrox 500W" (listed under Zircopax Plus handle) | Kentucky Mudworks | 1 lb bag | 0.4536 | 6.00 | 13.23 (6.00/0.4536 kg) |  |  | shipping not determined | opened | <https://kymudworks.com/products/zircopax-plus> |
| Zirconium silicate opacifier | "Ultrox 500W" | Kentucky Mudworks | 55 lb bag | 24.95 | 225.00 | 9.02 (225.00/24.95 kg) |  |  | shipping not determined | opened | <https://kymudworks.com/products/zircopax-plus> |
| Zirconium silicate opacifier | "Zircopax ... Now called Ultrox 500W" | US Pigment | 5 lb | 2.268 | 25.00 | 11.02 (25.00/2.268 kg) |  |  | shipping not determined | opened | <https://uspigment.com/product/zircopax/> |
| Zirconium silicate opacifier | "Zircopax ... Now called Ultrox 500W" | US Pigment | 55 lb | 24.95 | 247.50 | 9.92 (247.50/24.95 kg) |  |  | shipping not determined | opened | <https://uspigment.com/product/zircopax/> |
| Zirconium silicate opacifier | "Ultrox: Zirconium Glaze Opacifier" | Sheffield Pottery | 1 lb | 0.4536 | 5.15 | 11.35 (5.15/0.4536 kg) |  |  | shipping not determined | opened | <https://www.sheffield-pottery.com/products/ultrox-zirconium-glaze-opacifier-rmultzir> |
| Zirconium silicate opacifier | "Ultrox: Zirconium Glaze Opacifier" | Sheffield Pottery | 55 lb | 24.95 | 247.50 | 9.92 (247.50/24.95 kg) |  |  | shipping not determined | opened | <https://www.sheffield-pottery.com/products/ultrox-zirconium-glaze-opacifier-rmultzir> |
| Zirconium silicate opacifier | "Ultrox" | Cornell Studio Supply (Dayton OH) | 50 lb | 22.68 | 230.00 | 10.14 (230.00/22.68 kg) |  |  | shipping not determined | opened | <https://cornellstudiosupply.com/products/superpax-1lb> |
| Zirconium silicate opacifier | "Zircopax (Zirconium Silicate)" sold per lb | Columbus Clay (Columbus OH) | 1 lb | 0.4536 | 8.60 | 18.96 (8.60/0.4536 kg) |  |  | shipping not determined | opened | <https://www.columbusclay.com/product/zircopax-zirconium-silicate/> |
| Red iron oxide | "Iron Oxide, Red Natural" | Kentucky Mudworks | 1 lb bag | 0.4536 | 6.00 | 13.23 (6.00/0.4536 kg) |  |  | shipping not determined | opened | <https://kymudworks.com/products/iron-oxide-red-natural> |
| Red iron oxide | "Iron Oxide, Red Natural" | Kentucky Mudworks | 50 lb bag | 22.68 | 125.00 | 5.51 (125.00/22.68 kg) |  |  | shipping not determined | opened | <https://kymudworks.com/products/iron-oxide-red-natural> |
| Red iron oxide | "Spanish Red Iron OX" | Cornell Studio Supply (Dayton OH) | 1 lb | 0.4536 | 8.50 | 18.74 (8.50/0.4536 kg) |  |  | shipping not determined | opened | <https://cornellstudiosupply.com/products/spanish-red-iron-ox> |
| Red iron oxide | "Spanish Red Iron OX" | Cornell Studio Supply (Dayton OH) | 50 lb | 22.68 | 138.00 | 6.08 (138.00/22.68 kg) |  |  | shipping not determined | opened | <https://cornellstudiosupply.com/products/spanish-red-iron-ox> |
| Red iron oxide | "Iron Oxide-Red (High Purity)" | US Pigment | 5 lb | 2.268 | 25.00 | 11.02 (25.00/2.268 kg) |  |  | shipping not determined | opened | <https://uspigment.com/product/iron-oxide-red-high-purity/> |
| Red iron oxide | "Iron Oxide-Red (High Purity)" | US Pigment | 55 lb | 24.95 | 233.75 | 9.37 (233.75/24.95 kg) |  |  | shipping not determined | opened | <https://uspigment.com/product/iron-oxide-red-high-purity/> |
| Black iron oxide | "Iron Oxide, Black" | Kentucky Mudworks | 1 lb bag | 0.4536 | 6.00 | 13.23 (6.00/0.4536 kg) |  |  | shipping not determined | opened | <https://kymudworks.com/products/iron-oxide-black> |
| Black iron oxide | "Iron Oxide, Black" | Kentucky Mudworks | 55 lb bag | 24.95 | 220.00 | 8.82 (220.00/24.95 kg) |  |  | shipping not determined | opened | <https://kymudworks.com/products/iron-oxide-black> |
| Black iron oxide | Fe3O4 "Iron Oxide Black 750 / Pigment Black 11" (page text) | US Pigment | 5 lb | 2.268 | 25.00 | 11.02 (25.00/2.268 kg) |  |  | shipping not determined | opened | <https://uspigment.com/product/iron-oxide-black-high-purity/> |
| Black iron oxide | Fe3O4 "Iron Oxide Black 750 / Pigment Black 11" | US Pigment | 55 lb | 24.95 | 220.00 | 8.82 (220.00/24.95 kg) |  |  | shipping not determined | opened | <https://uspigment.com/product/iron-oxide-black-high-purity/> |
| Black iron oxide | grade not stated | Cornell Studio Supply (Dayton OH) | 1 lb | 0.4536 | 19.30 | 42.55 (19.30/0.4536 kg) |  |  | shipping not determined | opened | <https://cornellstudiosupply.com/products/black-iron-ox> |
| Manganese dioxide | 325 mesh | Kentucky Mudworks | 1 lb bag | 0.4536 | 4.00 | 8.82 (4.00/0.4536 kg) |  |  | shipping not determined | opened | <https://kymudworks.com/products/manganese-dioxide-milled-325m> |
| Manganese dioxide | 325 mesh | Kentucky Mudworks | 50 lb bag | 22.68 | 100.00 | 4.41 (100.00/22.68 kg) |  |  | shipping not determined | opened | <https://kymudworks.com/products/manganese-dioxide-milled-325m> |
| Manganese dioxide | 325 mesh | US Pigment | 5 lb | 2.268 | 15.00 | 6.61 (15.00/2.268 kg) |  |  | shipping not determined | opened | <https://uspigment.com/product/manganese-dioxide-325/> |
| Manganese dioxide | 325 mesh | US Pigment | 50 lb | 22.68 | 112.50 | 4.96 (112.50/22.68 kg) |  |  | shipping not determined | opened | <https://uspigment.com/product/manganese-dioxide-325/> |
| Manganese dioxide | grade not stated | Cornell Studio Supply (Dayton OH) | 1 lb | 0.4536 | 7.50 | 16.53 (7.50/0.4536 kg) |  |  | shipping not determined | opened | <https://cornellstudiosupply.com/products/manganese-dioxide> |
| Silicon carbide powder | "Silicon Carbide 600" (URL handle "600f"; FEPA F vs ANSI not stated on listing data) | Kingsley North | 1 lb | 0.4536 | 5.35 | 11.79 (5.35/0.4536 kg) |  |  | shipping not determined | opened | <https://kingsleynorth.com/products/silicon-carbide-600f-1lb> |
| Silicon carbide powder | "Silicon Carbide 600" | Kingsley North | 5 lb | 2.268 | 21.85 | 9.63 (21.85/2.268 kg) |  |  | shipping not determined | opened | <https://kingsleynorth.com/products/silicon-carbide-600f-5lb> |
| Silicon carbide powder | "Silicon Carbide 600" | Kingsley North | 45 lb | 20.41 | 169.10 | 8.29 (169.10/20.41 kg) |  |  | shipping not determined | opened | <https://kingsleynorth.com/products/silicon-carbide-600f-45lb> |
| Silicon carbide powder | "Silicon Carbide 1000" (grit standard not stated) | Kingsley North | 1 lb | 0.4536 | 6.50 | 14.33 (6.50/0.4536 kg) |  |  | shipping not determined | opened | <https://kingsleynorth.com/products/silicon-carbide-1000-1lb> |
| Silicon carbide powder | "Silicon Carbide 1000" | Kingsley North | 5 lb | 2.268 | 27.85 | 12.28 (27.85/2.268 kg) |  |  | shipping not determined | opened | <https://kingsleynorth.com/products/silicon-carbide-1000-5lb> |
| Silicon carbide powder | "Silicon Carbide 1000" | Kingsley North | 45 lb | 20.41 | 228.05 | 11.17 (228.05/20.41 kg) |  |  | shipping not determined | opened | <https://kingsleynorth.com/products/silicon-carbide-1000-45lb> |
| Silicon carbide powder | "Silicon Carbide 400" | Kingsley North | 45 lb | 20.41 | 151.45 | 7.42 (151.45/20.41 kg) |  |  | shipping not determined | opened | <https://kingsleynorth.com/products/silicon-carbide-400f-45lb> |

**Notes:** SiC finer than 1000 grit (F1200, 1-5 um) was not found at the suppliers opened. US Pigment's "325 mesh" SiC is described on its page as 240 grit. Median particle size for Zircopax Plus / Ultrox 500W was not on any listing opened. No listing states whether pottery TiO2 is rutile or anatase. Ilmenite was found only as granular; no powdered grade. The Rock Shed's product data could not be read.

## 8. Commercial controls

| Item | Grade / notes | Vendor | Pack | Mass kg | Price $ | $/kg (arithmetic) | Bulk density kg/m3 | $/L (arithmetic) | Shipping | Evidence | URL |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Ceramic fibre blanket 1" 8 lb/ft3 | Unifrax Durablanket 2300F, 1" x 24" x 25 ft roll (50 sq ft => $2.75/sq ft) | Smith-Sharpe Fire Brick Supply | roll 50 sq ft x 1" |  | 137.50 |  | 128 | 1.165 (137.50/117.99 L) | shipping not determined | opened | <https://ssfbs.com/product/durablanket-8-lb-density-1-x-24/> |
| Ceramic fibre blanket 1" 8 lb/ft3 | UniTherm 2300F 1" x 24" x 60" (10 sq ft => $4.49/sq ft) | Home Depot (online) | 10 sq ft x 1" |  | 44.89 |  | 128 | 1.902 (44.89/23.6 L) | non-localized online price | opened | <https://www.homedepot.com/p/UniTherm-Ceramic-Fiber-Insulation-Blanket-Roll-8-Density-2300F-1in-x24in-x60in-for-Kilns-Ovens-Furnaces-Forges-Stoves-CF8-1-24X60in/305879916> |
| Ceramic fibre blanket 1" 8 lb/ft3 | UniTherm 2300F 1" x 48" x 25 ft (100 sq ft => $3.54/sq ft) | Home Depot (online) | 100 sq ft x 1" |  | 353.98 |  | 128 | 1.500 (353.98/235.97 L) | non-localized online price | opened | <https://www.homedepot.com/p/UniTherm-Ceramic-Fiber-Insulation-Blanket-Roll-8-Density-2300-F-1in-x48in-x25ft-for-Kilns-Ovens-Furnaces-Forges-Stoves-CF8-1-48X25/305950815> |
| Ceramic fibre blanket 1" | "Kiln Insulating Fiber Blanket" $10.00 per sq ft, 1" thick, 2 ft wide, cut to length (density not stated) | Columbus Clay (Columbus OH) | 1 sq ft x 1" |  | 10.00 |  |  | 4.237 (10.00/2.36 L) | shipping not determined | opened | <https://www.columbusclay.com/product/kiln-insulating-fiber-blanket/> |
| Insulating firebrick 2300F | "IFB 2300" 9 x 4.5 x 2.5 in, 3.4 lb each (K-23 class; brand not stated) | Smith-Sharpe Fire Brick Supply | 1 brick | 1.542 | 4.90 | 3.18 (4.90/1.542 kg) |  | 2.954 (4.90/1.659 L) | shipping not determined | opened | <https://ssfbs.com/product/ifb-2300-9-x-4-5-x-2-5/> |
| Insulating firebrick 2600F | "IFB 2600" 9 x 4.5 x 2.5 in, 3.7 lb each (K-26 class) | Smith-Sharpe Fire Brick Supply | 1 brick | 1.678 | 6.56 | 3.91 (6.56/1.678 kg) |  | 3.954 (6.56/1.659 L) | shipping not determined | opened | <https://ssfbs.com/product/ifb-2600-9-x-4-5-x-2-5-2/> |
| Insulating firebrick 2800F | "IFB 2800" 9 x 4.5 x 2.5 in, 4 lb each | Smith-Sharpe Fire Brick Supply | 1 brick | 1.814 | 6.92 | 3.81 (6.92/1.814 kg) |  | 4.171 (6.92/1.659 L) | shipping not determined | opened | <https://ssfbs.com/product/ifb-2800-9-x-4-5-x-2-5/> |
| Insulating firebrick 2300F | G-23 soft brick straight 2.5" (dimensions beyond 2.5" not shown in listing data; assumed 9x4.5x2.5 standard straight) | Sheffield Pottery | 1 brick |  | 5.60 |  |  | 3.376 (5.60/1.659 L) | shipping not determined | opened | <https://www.sheffield-pottery.com/products/nc23-g23-softbrick-firebrick> |
| Insulating firebrick 2300F | G-23 soft brick straight 3" (assumed 9x4.5x3) | Sheffield Pottery | 1 brick |  | 6.50 |  |  | 3.265 (6.50/1.991 L) | shipping not determined | opened | <https://www.sheffield-pottery.com/products/nc233a1-g-23-softbrick-arch-3-1-nc233> |
| Ceramic fibre board | Kaowool Board HT 2600F, 1" x 2' x 3' | Sheffield Pottery | 1 board 6 sq ft x 1" |  | 399.00 |  |  | 28.178 (399.00/14.16 L) | shipping not determined | opened | <https://www.sheffield-pottery.com/products/6-kaowool-boards-tchtb> |
| Insulating castable 2200F | KAST-O-LITE 22 Plus, 55 lb bag, "56 lb required per cubic foot" (=> 0.982 ft3 = 27.8 L per bag) | Smith-Sharpe Fire Brick Supply | 55 lb bag | 24.95 | 70.62 | 2.83 (70.62/24.95 kg) | 897 | 2.539 (70.62/27.81 L) | shipping not determined | opened | <https://ssfbs.com/product/kast-o-lite-22-plus/> |
| Insulating castable 2600F | KAST-O-LITE 26 LI Plus, 55 lb bag, "86 lb required per cubic foot" (=> 0.640 ft3 = 18.1 L per bag) | Smith-Sharpe Fire Brick Supply | 55 lb bag | 24.95 | 57.27 | 2.30 (57.27/24.95 kg) | 1378 | 3.162 (57.27/18.11 L) | shipping not determined | opened | <https://ssfbs.com/product/kast-o-lite-26-li-plus/> |
| Insulating castable 3000F | KAST-O-LITE 30 LI Plus, 55 lb bag, "90 lb required per cubic foot" (=> 0.611 ft3 = 17.3 L per bag) | Smith-Sharpe Fire Brick Supply | 55 lb bag | 24.95 | 81.85 | 3.28 (81.85/24.95 kg) | 1442 | 4.731 (81.85/17.3 L) | shipping not determined | opened | <https://ssfbs.com/product/kast-o-lite-30-li-plus/> |
| Aerogel blanket (Pyrogel XTE) | third-party pricing guide figure "$26.84 per sq ft"; thickness and date not stated - weak evidence | sourcifychina.com (guide, not a seller) | per sq ft |  | 26.84 |  |  |  | n/a | snippet | <https://www.sourcifychina.com/aerogel-insulation-price/> |
| Calcium silicate board | Johns Manville 1/2" x 12" x 12" calcium silicate, 1700F (search snippet) | Zoro | 1 board 12x12x0.5 in |  | 39.59 |  |  | 33.551 (39.59/1.18 L) | shipping not determined | snippet | <https://www.zoro.com/johns-manville-12-in-x-12-in-x-12-in-calcium-silicate-high-temperature-insulation-676058/i/G8641421> |
| Calcium silicate board | Johns Manville 1/2" x 24" x 48" calcium silicate (search snippet) | Zoro | 1 board 24x48x0.5 in |  | 284.99 |  |  | 30.193 (284.99/9.439 L) | shipping not determined | snippet | <https://www.zoro.com/johns-manville-12-in-x-24-in-x-48-in-calcium-silicate-high-temperature-insulation-638324/i/G8641437> |

**Arithmetic for controls:** blanket 1" x 24" x 25 ft = 50 sq ft = 4.167 ft3 = 118.0 L; $137.50/50 = $2.75/sq ft. Standard straight 9 x 4.5 x 2.5 in = 101.25 in3 = 1.659 L. Kast-O-Lite 22 Plus: 55 lb / 56 lb per ft3 = 0.982 ft3 = 27.8 L cast volume. Kaowool board 1" x 2 ft x 3 ft = 0.5 ft3 = 14.16 L.

**Microporous board:** no US-dollar price was found for Microtherm, Promalight, WDS, Excelfrax or a generic board. Search snippets (not opened, non-USD, so not in the CSV): RS PRO microporous board 595 x 495 x 20 mm (5.89 L), 950 C, 0.044 W/m.K: EUR 162.22 each (RS Ireland, ex VAT), AUD 324.55 (RS Australia), SGD 247.69 (RS Singapore) - i.e. roughly EUR 27.5/L. SPI lists Unifrax Excelfrax 1800 1.5" x 24" x 12.5" without a visible price (page refused access). eBay and Alibaba could not be opened. Pyrogel XTE: Distribution International and McMaster listings exist but prices could not be read; the only figure is a third-party guide's "$26.84 per sq ft" (thickness unstated). K-26: Smith-Sharpe "IFB 2600" is the nearest priced item.

## 9. Tools

Prices were read from Harbor Freight's shop-presses category page and a site search page (both opened); the product URLs are the links shown on those pages and were not opened individually. No 6 ton press appeared on the category page. Local store stock not confirmed.

| Item | Grade / notes | Vendor | Pack | Mass kg | Price $ | $/kg (arithmetic) | Bulk density kg/m3 | $/L (arithmetic) | Shipping | Evidence | URL |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Hydraulic shop press 12 ton | Central Machinery 12 Ton H-Frame Floor Shop Press | Harbor Freight | each |  | 169.99 |  |  |  | store stock not confirmed | opened | <https://www.harborfreight.com/12-ton-h-frame-floor-shop-press-70604.html> |
| Hydraulic shop press 20 ton | Central Machinery 20 Ton H-Frame Floor Shop Press | Harbor Freight | each |  | 269.99 |  |  |  | store stock not confirmed | opened | <https://www.harborfreight.com/20-ton-h-frame-floor-shop-press-70603.html> |
| Shop press accessory kit | Central Machinery Shop Press Accessory Kit, 6-Piece | Harbor Freight | each |  | 89.99 |  |  |  | store stock not confirmed | opened | <https://www.harborfreight.com/shop-press-accessory-kit-6-piece-70959.html> |
| Rotary tumbler (usable as small ball mill) | Central Machinery 6 lb Dual-Drum Rotary Rock Tumbler | Harbor Freight | each |  | 79.99 |  |  |  | store stock not confirmed | opened | <https://www.harborfreight.com/6-lb-dual-drum-rotary-rock-tumbler-59474.html> |
| Vibratory bowl | Central Machinery 5 lb Metal Vibratory Bowl | Harbor Freight | each |  | 69.99 |  |  |  | store stock not confirmed | opened | <https://www.harborfreight.com/5-lb-metal-vibratory-bowl-59476.html> |

## Items for which no priced retail source was found

- Explicitly undensified grey silica fume (Elkem 920U/940U/971U, Norchem, MasterLife SF 100, Eucon MSA) and Sikacrete 950DP (densified) - quote-only or no listing.
- Light-burned / feed-grade MgO (MagOx, Baymag, Premier Magnesia) at farm-supply prices.
- Sepiolite, attapulgite/palygorskite (Attagel, Min-U-Gel, Pangel) at retail; SDS-identified sepiolite or attapulgite cat litter / oil absorbent.
- Microporous insulation board in USD; Pyrogel XTE from a seller.
- SiC F1200 and 1-5 um powders; powdered ilmenite; zircon median particle size.
- Calcined pool-filter DE; perlite fines; rice hull ash; cenospheres.
- Pickling lime; colloidal silica at industrial (non-lab) prices; monoaluminum phosphate solution; sodium hexametaphosphate; aluminium chlorohydrate / PAC.
- Calcium bentonite labelled as such; basalt, silica and AES bulk fibre.
- Bulk desiccant silica gel; silica matting agent.
- 6 ton shop press; a purpose-built ball mill.

## Sites that refused access from this environment

eBay, Amazon, Walmart, Tractor Supply, Lowe's, Menards, Rural King, Ace Hardware, Zoro, Chewy, Petco, The Ceramic Shop, Seattle Pottery Supply, Laguna/Axner, Big Ceramic Store, Buddy Rhodes, Greenway Biotech, High Temp Tools, Ceramic Fiber Online, Knowde, EMS, Distribution International, SPI. `elkem-web-app-test.azurewebsites.net` did not resolve (the same datasheets were read from elkem.com instead).

## Search queries and site searches used

Web searches: "undensified silica fume buy 50 lb bag price Elkem Microsilica 920U"; "Cab-O-Sil fumed silica 10 lb bag price US Composites"; "silica fume concrete countertop supplier buy 5 lb 25 lb Fishstone Trinic Buddy Rhodes"; "\"silica fume\" \"undensified\" buy online lb bag price add to cart"; "Buddy Rhodes silica fume lb price"; "microsilica silica fume 1 lb 5 lb refractory pottery supply price ebay OR amazon"; "white silica fume GFRC pozzolan 10 lb OR 25 lb OR 50 lb bag price"; "Sikacrete 950DP OR MasterLife SF 100 OR Eucon MSA silica fume 25 lb bag price"; "Elkem Microsilica 920U product data sheet undensified bulk density"; "attapulgite OR sepiolite powder buy lb price Min-U-Gel OR Attagel"; "microporous insulation board price buy ... Promalight OR Microtherm OR WDS OR Excelfrax" (three variants); "West System 406 colloidal silica filler price"; "magnesium oxide feed grade 50 lb bag price MagOx" (three variants); "harborfreight.com ... shop press price"; "hydrated lime Type S 50 lb bag price"; "cat litter OR oil absorbent safety data sheet sepiolite OR attapulgite"; "Pyrogel XTE buy price per sq ft"; "colloidal silica 1 gallon price Ludox OR Remasol OR rigidizer"; "monopotassium phosphate 0-52-34 fertilizer price".

Store catalogue searches (store's own search or product data): Trinic, Fishstone, Kingdom Products, Direct Colors, Cornell Studio Supply, Kentucky Mudworks, Sheffield Pottery, US Pigment, Columbus Clay, Clay-King, Smith-Sharpe Fire Brick Supply (full catalogue), Kingsley North (silicon carbide grit collection), US Composites fillers page, Home Depot (perlite, vermiculite, lime, diatomaceous earth, calcium chloride, Epsom salt, crystal cat litter, oil absorbent, silica fume, concrete densifier, ceramic fiber blanket/board, sodium silicate, rice hulls, magnesium oxide, insulating fire brick, refractory castable, cenospheres, glass microspheres), PetSmart, Northern Brewer, Seven Springs Farm Supply, Custom Hydro Nutrients, Duda Diesel, Harbor Freight.

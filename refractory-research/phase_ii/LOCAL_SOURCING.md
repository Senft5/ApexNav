# Sourcing (Phase II)

The user's location is not known, so this lists the kind of shop and the price evidence for the United States, taken
from `research/notes/B_notes.md`, the Phase I price file and `data/costs.csv`. No supplier was contacted. Prices
marked *snippet* were seen only in search results because the shop's site blocked automated access (Home Depot,
Walmart, Lowe's, Tractor Supply returned bot checks on 2026-12-08); treat them as unverified.

| Ingredient | What to ask for | Where | Price used (low / mid / high, $/kg) | Basis |
|---|---|---|---|---|
| Diatomaceous earth | Natural, uncalcined, "food grade" or "feed grade", 50 lb bag | Farm and feed stores | 1.51 / 1.71 / — | Perma-Guard 50 lb (B16, opened); SDS < 0.1 % crystalline silica (B27) |
| Attapulgite clay | Non-clumping clay cat litter or floor absorbent whose data sheet says attapulgite or fuller's earth from Georgia/Florida | Supermarkets, auto parts, farm stores | 0.47 / 0.62 / — | Walmart *snippets* (B09, B11); Oil-Dri data sheet (B07, opened): heat-treated granules, 500-510 kg/m³ |
| Fumed silica | "Colloidal silica" thickener for epoxy/polyester resin; Aerosil 200 / Cab-O-Sil M-5 class | Fibreglass and boat-building suppliers | — / 22.5 / — | Phase I price file |
| Red iron oxide | Pottery-grade red iron oxide, finest grade listed; ask for the particle size | Pottery suppliers, 50 lb | 3.5 / 5.51 / 12.8 | Phase I price file (pottery, 50 lb); concrete pigment at retail $12.3-12.8/kg (B05, opened) |
| Chromite flour | Foundry chromite flour or pottery "iron chromate", finest mesh | Foundry and pottery suppliers | 0.4 / 2.0 / 6.0 | Only a China FOB listing was seen ($0.38-0.75/kg, D21, *snippet*); **US retail price ASSUMED** |
| Zircon opacifier | Zircopax-type glaze opacifier | Pottery suppliers | 7 / 9.02 / 12 | Phase I price file |
| Fibre | Chopped glass strand or bulk ceramic fibre | Fibreglass and pottery suppliers | — / 7.28 / — | Phase I price file |
| Loose perlite | Horticultural perlite, coarse | Garden centres | about $0.19 per litre | Phase I wall table |
| Hydrated lime (C-S-H route only) | Type S or agricultural hydrated lime | Farm stores | 0.83 | The Mill, 50 lb $18.75 (B12, opened) |

## Things that look like bargains and are not
- **Pool-filter diatomaceous earth**: flux-calcined, up to 70 % cristobalite, $2.9-4.0/kg (B10, B23, B24, B26).
- **Clumping cat litter**: bentonite, not attapulgite. Bentonite modelled worse (0.093 at 850 kg/m³, $0.59/L).
- **Coal-slag blasting grit** as an opacifier: the iron is dissolved in glass and does not absorb usefully
  (D04, D05); it also carries beryllium traces (B01-B04).
- **Silica fume (microsilica)** as a cheap stand-in for fumed silica: 20 m²/g against 200, and pressed silica-fume
  bodies gain 0.02-0.03 W/(m·K) on first heating (H01).
- **Stone-wool batts** behind the fill: no gain per millimetre and the binder limit is about 400 °C.

## What the cost figures do and do not include
Ingredient cost only, at bag prices; no shipping, tax, milling media, liner or shell. Cost per litre scales with fill
density, so the dense clay fill costs more per litre than DE even though the clay is the cheapest powder per kilogram.
The stretch target of $0.25 per litre is met only by loose perlite. The cheapest opacified fill is about
$0.31-0.59 per litre, and the opacifier is most of that.

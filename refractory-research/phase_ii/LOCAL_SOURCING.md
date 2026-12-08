# Sourcing (Phase II, after the independent audit)

The user's location is not known, so this lists the kind of shop and the price evidence for the United States, taken
from `research/notes/B_notes.md`, the Phase I price file, `data/costs.csv` and the independent audit. No supplier was
contacted. Prices marked *snippet* were seen only in search results because the shop's site blocked automated access
(Home Depot, Walmart, Lowe's, Tractor Supply returned bot checks on 2026-12-08); treat them as unverified.

## For the leads that survived the audit
| Ingredient | What to ask for | Where | Price used (low / mid / high, $/kg) | Basis |
|---|---|---|---|---|
| Diatomaceous earth | Natural, uncalcined, "food grade" or "feed grade", 50 lb bag | Farm and feed stores | 1.4 / 1.71 / 2.5 | Perma-Guard 50 lb (B16, opened); SDS < 0.1 % crystalline silica (B27) |
| Loose perlite | Horticultural perlite, coarse | Garden centres | about $0.19 per litre | Phase I wall table |
| Zircon opacifier | Zircopax-type glaze opacifier (zirconium silicate, about 1-2 µm; ask for the data sheet) | Pottery suppliers | 7 / 9.02 / 12 | Phase I price file |
| Fumed silica | "Colloidal silica" thickener for epoxy/polyester resin; Aerosil 200 / Cab-O-Sil M-5 class | Fibreglass and boat-building suppliers | 20 / 22.5 / 35 | Phase I price file |
| Kaolin | EPK or Georgia kaolin, 50 lb bag | Pottery suppliers | 0.9 / 1.32 / 1.6 | Phase I price file (Kentucky Mudworks 50 lb $30) |
| Fibre | Chopped glass strand or bulk ceramic fibre | Fibreglass and pottery suppliers | 5 / 7.28 / 12 | Phase I price file |

## Ingredients the first draft relied on, and what the audit found
| Ingredient | First-draft assumption | What the evidence says | Status |
|---|---|---|---|
| Attapulgite clay ("non-clumping cat litter", floor absorbent) | $0.47-0.62/kg, keeps 60 m²/g at 816 °C | Surface area falls to 10 m²/g at 800 °C (P2-02). "Non-clumping litter" is not reliably attapulgite: one common brand's data sheet lists montmorillonite with 10-15 % quartz. Heat-treated granules are hard to mill | Not for use above 750 °C |
| Chromite flour / pottery "iron chromate" | $0.4-2/kg, 2 µm | $9.5-28/kg at US pottery retail, particle size not stated (P2-03, P2-04). Chromate risk with lime, alkali or clay (P2-06) | Not recommended |
| Red iron oxide | about 1 µm | Pigment grades are about 0.17-0.22 µm (P2-05): too fine to opacify at 816 °C in the model | Not useful as bought |
| Silicon carbide grit | — | About $12/kg; the fine grades needed (1-3 µm, F1000-F1200) were not priced | Dearer and worse than zircon at 5 µm |

## Things that look like bargains and are not
- **Pool-filter diatomaceous earth**: flux-calcined, up to 70 % cristobalite, $2.9-4.0/kg (B10, B23, B24, B26).
- **Clumping cat litter**: bentonite. Modelled worse than DE and denser.
- **Coal-slag blasting grit** as an opacifier: the iron is dissolved in glass and does not absorb usefully
  (D04, D05); it also carries beryllium traces (B01-B04).
- **Silica fume (microsilica)** as a cheap stand-in for fumed silica: 20 m²/g against 200, and pressed silica-fume
  bodies gain 0.02-0.03 W/(m·K) on first heating (H01).
- **Stone-wool batts** behind the fill: no gain per millimetre and the binder limit is about 400 °C.

## What the cost figures do and do not include
Ingredient cost only, at bag prices; no shipping, tax, liner or shell. Cost per litre scales with fill density.
The stretch target of $0.25 per litre is met only by loose perlite ($0.19/L). Plain DE is $0.27/L. Any opacified
fill is $0.8/L or more, and the opacifier is most of that.

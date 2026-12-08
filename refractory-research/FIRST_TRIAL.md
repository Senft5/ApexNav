# First trial — handoff for qualified coupon testing

**Nothing in this file has been made or tested.** These are proposed compositions and a proposed test sequence derived from literature and modelling (`REPORT.md`). They are not a validated recipe, not a firing schedule and not a kiln design. A passing coupon does not certify a kiln.

## What the trial must decide

Five unknowns control the ranking of the candidates. In order of value per dollar:

1. Do fume-rich blends press into sound, handleable pieces at all? (A patent reports, in machine translation, that bodies of 100 % 80 nm silica and of 100 % 320 nm silica "could not be moulded soundly".)
2. What particle size are the retail opacifiers really, and do they opacify? (The model needs roughly 0.7–5 µm. A pigment-fine 0.3 µm powder turns a 0.058 prediction into 0.115–0.135, and a 10 µm powder into about 0.10.)
3. Does a 2 % hydrated-lime humid cure strengthen a body made with >50 nm silica fume, by how much compared with humidity alone, and does it raise conductivity? (If the bond necks triple solid conduction, T1 goes from 0.058 to 0.086.)
4. How much do the bodies shrink, and how much does their conductivity rise, after 24 h at 600, 700 and 816 °C? (A patent reports fume bodies conducting 1.3–1.6 times more after firing at 700 °C.)
5. What is the conductivity near 800 °C mean? (Lead T1 is predicted at 0.058, range 0.052–0.071. The all-fume body S2 is predicted at 0.074 by the model, but two patent datasets put bodies of this kind at about 0.08–0.10 as made and 0.12–0.14 after heating to 700 °C.)

How the answers change the ranking: S2 is expected to miss; if it nevertheless measures below 0.08 and stays there after a 700 °C soak, the all-fume body becomes the lead at about half the cost of T1 and the patent anchors do not apply to this fume. If S2 measures above 0.09, it is a backup-layer material only and T1 or T2 leads. If T1 itself measures 0.08 or above, only the fumed-silica reference class (P1z) remains and the cost goal is out of reach.

## Formulations (dry mass per cent)

| ID | Purpose | Fumed silica | Silica fume | Opacifier | Fibre | Hydrated lime | Target pressed density kg/m³ |
|---|---|---|---|---|---|---|---|
| C0 | Control: unbonded, unopacified fumed silica | 97 | — | — | 3 | — | 300 |
| P1z | Performance reference | 62 | — | 35 zircon flour | 3 | — | 320 |
| **T1** | **Lead** | 30 | 40 | 25 zircon flour | 3 | 2 | 400 |
| T1n | T1 without lime (isolates the cure) | 31 | 41 | 25 zircon flour | 3 | — | 400 |
| T2 | Cheaper lead, tests iron oxide | 18 | 55 | 22 red iron oxide | 3 | 2 | 450 |
| S2 | All-fume body: tests moulding and whether the patent data apply | — | 73 | 22 red iron oxide | 3 | 2 | 600 |
| S2z | S2 with zircon (separates opacifier from matrix) | — | 73 | 22 zircon flour | 3 | 2 | 600 |
| T3 | SiC variant | 18 | 55 | 22 SiC "1000" grit | 3 | 2 | 450 |

Commercial controls tested alongside: a rated ceramic-fibre blanket (128 kg/m³), a K-23 insulating firebrick, and a piece of commercial microporous board if one can be bought (no US retail price was found).

Fibre: use AES (bio-soluble) or RCF bulk fibre opened by hand, not glass fibre, for anything that will see more than about 550 °C. Densities are targets to weigh for, set by the mass loaded into a fixed-volume die.

Proposed process, all steps **assumed from analogues and untested**: tumble-blend the powders dry in a closed container; add the fibre last; press uniaxially at roughly 1–2 MPa in a vented die (on a 100 mm disc that is 0.8–1.6 tonnes-force, within reach of a small shop press or bottle jack); eject. For the lime bodies, hold at about 80 °C and about 90 % relative humidity for 3–6 h, then dry at about 105 °C to constant mass. The cure conditions come from a patent example on an unopacified fumed-silica/glass-fibre body (the claim covers ≤50 nm silica and ≥70 % humidity); in that example humidity alone gave part of the strength gain, and strength fell again with longer cure. The patent may still be in force; this is not legal advice. Check the lime bag: Type S hydrate can be dolomitic (contain magnesium hydroxide), which would change the chemistry.

## Materials and cost for the coupon set

Discs are 100 mm × 20 mm (157 mL). One disc of each of the eight formulations takes about 0.55 kg of mixed powder in total. The gates below need, per formulation, four discs for forming and strength, four more for the heating gates if it survives, and two for cycling for the final one or two: at most about 68 discs, 11 L and 4.7 kg of powder, of which about 1.2 kg is fumed silica.

Smallest packages found (list prices opened 2026-12-08, before shipping and tax; full listings in `research/notes/F_prices.csv`):

| Item | Package | Price | Source |
|---|---|---|---|
| Fumed silica, generic | 2 × 1 kg bag | $70.00 | US Composites |
| White silica fume | 10 lb bag | $34.00 | Fishstone |
| Zircon flour (Ultrox / Zircopax) | 5 lb | $25.00 | US Pigment |
| Red iron oxide, natural | 1 lb | $6.00 | Kentucky Mudworks |
| Red iron oxide, second source for size comparison | 1 lb | $8.50 | Cornell Studio Supply |
| SiC "1000" grit | 1 lb | $6.50 | Kingsley North |
| Hydrated lime, Type S | 50 lb bag | $34.99 | Cooper's True Value |
| Ceramic bulk fibre | 5 lb box | $20.69 | Home Depot (online) |
| Insulating firebrick, 2300 °F (K-23 class, brand not stated) | 1 brick | $4.90 | firebrick supplier |
| Ceramic fibre blanket, 1 in (control) | 1 sq ft | $10.00 | Columbus Clay |
| **Materials subtotal** | | **≈ $221** | shipping not determined |
| 12-ton shop press (optional; any 2-tonne jack frame will do) | each | $169.99 | Harbor Freight |

Not costed: the pressing die, a humidity box for the cure, laboratory furnace time and the conductivity measurement fee.

Ask each supplier for the datasheet before buying: particle-size distribution for the opacifiers, and surface area, alkali content and whether the product is densified for the silica fume. The white fume priced here (Fishstone) has no datasheet in our notes. The other retail white fume found (Trinic Z3-95) is a zirconia-process product with 85–90 % SiO₂ and 4–6 % ZrO₂, not the ferrosilicon grade most of the literature used, and its safety data sheet lists the silica under the quartz CAS number while its data sheet says amorphous; resolve that with the vendor before handling it.

Projected ingredient cost at wall scale (model densities, project-scale prices, before a 10 % loss allowance): T1 $4.14/L, T2 $3.16/L, S2 $2.09/L, P1z $5.54/L, so 50 L consumes roughly $105–275 of powder. Because powders come in fixed packages, the actual purchase for 50 L is about $226 (S2) to $411 (T1) (`results/cost_scenarios.csv`).

## Decision gates

Stop at the first failed gate for a formulation; early failures save the expensive tests.

| Gate | Test | Go | No-go |
|---|---|---|---|
| 1. Feedstock and handling | Datasheets obtained; SDS reviewed; powders handled only with dust control (below) | Opacifier median 1–5 µm; fume surface area ≥15 m²/g; alkali ≤1 % | Pigment-fine opacifier (<0.5 µm); densified or high-alkali fume |
| 2. Forming | Four discs per formulation; record die fill mass, thickness, mass, density; look for laminations, end-capping, springback cracks | Sound discs within ±10 % of target density that survive handling | Cracked or laminated discs after three attempts with adjusted pressure |
| 3. Set and strength | Lime bodies after humid cure versus T1n and uncured twins: mass change, dimensions, crushing load of a disc or cut prism | ≥0.3 MPa compressive (proposed screen) and no visible cracking | No gain over the uncured twin, or shrinkage cracks |
| 4. Moisture and first heating | Dry mass loss at 105 °C; mass regain over 7 days in room air; then a slow first heating of small coupons in a rated laboratory or commercially built furnace by a qualified operator | No cracking, spalling or bloating; mass stable | Any spalling or cracking |
| 5. Thermal exposure | 24 h soaks at 600, 700 and 816 °C in a rated furnace; linear change, mass change, colour, friability; repeat the room-temperature comparative test afterwards; X-ray diffraction for cristobalite if available | <2 % linear change and no rise in the comparative conductivity at the intended layer temperature | ≥2 %, a clear conductivity rise, or cristobalite detected |
| 6. Conductivity | Commercial laboratory measurement at 400 and 800 °C mean, guarded hot plate or calorimeter type (ASTM C177 or C201 class; confirm the applicable current edition with the lab). Hot-wire values in one study ran two to four times above guarded-hot-plate and vendor values for similar materials (a cross-source comparison, not the same specimens), so do not compare hot-wire results with this target. Measure after the gate 5 soak as well as before | <0.08 at 800 °C mean, before and after the soak | ≥0.08: candidate is a backup-layer material at best |
| 7. Cycling | Ten cycles to the intended layer temperature; strength retention and dimensions | >70 % strength retained, <2 % cumulative change | otherwise |

A cheap pre-screen before paying for gate 6: a room-temperature comparative test (a steady low-power heater plate at no more than about 60 °C between the unknown and the fibre-blanket control, with thermocouples on each face) ranks formulations against each other and against C0. It cannot stand in for a high-temperature measurement, because radiation, which the opacifier controls, is negligible at room temperature.

Sample count: gates 2–3 take four discs per formulation (two crushed as pressed, two after the cure; for bodies without lime the second pair gives the humidity-only comparison), 32 in all. Gates 4–5 take four more per surviving formulation (first heating plus one per soak temperature). Gate 7 takes two for the final one or two formulations. Gate 6 needs the laboratory's own specimen size, usually two matched pieces, made only for those finalists.

## Safety limits

- **Dust.** Fumed silica and silica fume are respirable amorphous silica; fume and natural mineral powders can contain some crystalline silica (one retail fume's safety data sheet lists quartz); ceramic fibre and SiC dust are respiratory hazards. Blend and press in closed containers or under local extraction, wear a fitted P100 respirator and eye protection, wet-wipe rather than sweep. Read each SDS first.
- **Lime** is caustic to skin and eyes.
- **After heating**, amorphous silica can partly convert to cristobalite, which is a crystalline-silica hazard when the material is cut or removed.
- **No home high-temperature testing of unqualified bodies.** Heat coupons only in rated equipment operated by someone qualified. Do not fire a full-size or wet lining in place.
- **Electrical.** SiC and iron oxides conduct to some degree. Do not place these bodies in contact with or near live heating elements; this study has no resistivity data. Do not energise a home-built kiln or bypass any electrical protection on the strength of this document.
- **No rating is implied.** Temperature limits in the report are project estimates from a screening model. The temperature a fume-bearing body tolerates is unknown; the report's wall calculations keep such layers at or below 600 °C behind a hot layer as a screening assumption, not a rating.

## Known open questions the trial does not cover

Long-term (hundreds of hours) drift of opacification and shrinkage, SiC oxidation at a hot face, behaviour of the lime bond once its hydrates dehydrate (200–700 °C), compatibility with element alloys, and humidity cycling in storage.

# Experiments that would decide the open questions

Nothing here was done. This project made no measurements. Each test lists what the model predicts and what result
would overturn it. They are ordered by information per dollar. None of this certifies a kiln lining: a first firing of
any home-built kiln needs its own electrical and fire precautions, which are outside this document.

## 1. Hold-power comparison in the kiln itself (decisive, nearly free)
The kiln is a calorimeter. With the same chamber, element, lid and set-point, the electrical power needed to hold a
steady temperature is close to proportional to the wall's effective conductivity (plus lid and floor losses, which stay
the same).
- Method: fill the wall gap with material X, bring the chamber to a fixed set-point (600 °C first, then 800 °C), wait
  for steady state (shell temperature constant within 2 °C over 30 min), and log the element duty cycle or energy
  (a plug-in energy meter) for one hour. Repeat with the next fill.
- Model predictions for a 50 mm gap at an 816 °C hot face (wall only, flat-wall equivalent):
  loose perlite about 1980 W/m² (1790-2160); loose DE + 10 % fine opacifier about 1070 (860-1270);
  loose DE + 30 % fine opacifier about 990 (800-1180).
- Falsified if: the DE fills do not reduce hold power by at least 25 % against perlite at 800 °C.
- Also shows: settling (look for a gap at the top after cooling) and smoke or smell on first heat.

## 2. Is the opacifier fine enough? (free)
Every opacifier number assumes 1-3 µm grains. Stokes settling gives a kitchen test: stir a teaspoon of the powder into a
tall glass of water with one drop of dish soap. A 2 µm grain of density 4.5-5.2 g/cm³ falls about 3 cm per hour; a
10 µm grain falls about 3 cm in 2-3 minutes; a 45 µm grain in seconds.
- Pass: most of the colour is still suspended in the top 3 cm after 30 minutes.
- Fail: the water clears in a few minutes. Then the powder needs milling (rock tumbler with steel or ceramic media,
  wet, 24-72 h - untested here) or levigation (keep what is still suspended after 10 minutes, dry it).
- Model consequence of failing: attapulgite + 30 % opacifier goes from 0.075 to 0.096; the fumed-silica lead from
  0.046-0.049 to about 0.076.

## 3. Shrinkage and sintering of each fill (cheap)
Pack a steel can with each fill, mark the level, hold at 850 °C for 24 h, cool, measure the level and whether the
powder is still free-flowing.
- Model assumption: natural DE below 871 °C and attapulgite below 900 °C keep their texture; fumed silica blends do
  not densify at 816 °C. Evidence: palygorskite keeps 61 m²/g after 4 h at 750 °C (A07, measured); all-fume discs gain
  0.02-0.03 W/(m·K) after 30 min at 700 °C (H01, patent).
- Falsified if: level drops more than 5 %, or the hot end cakes into a hard, shrunken plug. A loose fill that shrinks
  leaves a gap at the top of the wall, which is a radiative short.

## 4. Chromium(VI) check before any chromite is used hot (cheap, safety)
Chromite is a chromium(III) spinel. With lime, alkali or carbonate impurities and air at these temperatures it can
form chromate. Cat-litter clays can contain carbonate.
- Method: fire a thimble of the clay/chromite mix at 850 °C for 24 h outdoors; cool; shake a pinch in distilled water;
  test the water with a hexavalent-chromium test strip (sold for plating and leather testing). Any positive: do not use
  chromite with that clay. Handle the fired sample as hazardous until tested.
- Default until tested: use red iron oxide instead (same modelled performance, about twice the cost per litre).

## 5. Attapulgite versus diatomite in the hot layer (needs test 1's rig)
Run test 1 with (a) DE + opacifier throughout and (b) 40 mm milled attapulgite + opacifier against the pot, DE
outside. Model: (b) is 5-8 % better and keeps DE under 560 °C. The attapulgite family has no measured anchor, so a
result worse than (a) by more than 10 % would overturn lessons L020, L039 and L031 and close the clay lineage.

## 6. Does 10 % fumed silica do anything in a loose blend? (needs test 1's rig)
Compare attapulgite 70 / opacifier 30 with attapulgite 60 / fumed silica 10 / opacifier 30, both loose. Model: 0.075
against 0.062 (17 % lower). The model assumes the fumed silica is mixed intimately enough to subdivide the clay's
pores; a loose dry blend may not achieve that. No difference within 5 % would refute the mixing assumption and with it
lesson L048.

## 7. Laboratory conductivity (not available to this project)
A guarded-hot-plate or calibrated hot-wire measurement at 400, 600 and 800 °C mean on: milled attapulgite + 30 %
iron oxide at 500 kg/m³; loose DE + 30 % iron oxide; the pressed fumed-silica/attapulgite tile. Hot-wire readings on
porous refractories at ambient pressure read 4-22 % high (G03, ch. 8.2), so the method must be stated. These three
numbers would replace most of the model's uncertainty.

## 8. Smaller questions
- Red iron oxide pigment at 0.2-0.5 µm: the model treats hematite as non-absorbing below 8 µm and so predicts a poor
  opacifier at that size (0.097 against 0.076). A hot comparison of pigment-grade and 1-3 µm iron oxide would settle it.
- Dried non-autoclaved C-S-H floc powder at 100-500 °C: the model has it better than DE in the cool zone (lesson L036).
- Sheet laminates (mica flake, foil with spacers) in air: the engine cannot score them; the rigorous bound is the
  still-air value, 0.071 at 816 °C.
- Argon: a sealed jacket test is an engineering project (hot seals, pressure relief). A purge is not worth it: at
  roughly $25-35 per m³ of welding argon (ASSUMED, not priced) a 1 L/min purge costs more per hour than the heat saved.

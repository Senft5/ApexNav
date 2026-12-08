# Experiments that would decide the open questions

Nothing here was done. This project made no measurements. Each test lists what the model predicts and what result
would overturn it. They are ordered by information per dollar. None of this certifies a kiln lining: a first firing of
any home-built kiln needs its own electrical and fire precautions, which are outside this document.

Revised after the independent audit: the tests that concerned attapulgite, chromite and pigment iron oxide are closed
by evidence (REPORT.md section 9a) and listed at the end.

## 1. Hold-power comparison in the kiln itself (decisive, nearly free)
The kiln is a calorimeter. With the same chamber, element, lid and set-point, the electrical power needed to hold a
steady temperature is close to proportional to the wall's effective conductivity (plus lid and floor losses, which stay
the same).
- Method: fill the wall gap with material X, bring the chamber to a fixed set-point (600 °C first, then 800 °C), wait
  for steady state (shell temperature constant within 2 °C over 30 min), and log the element duty cycle or energy
  (a plug-in energy meter) for one hour. Repeat with the next fill.
- Model predictions for a 50 mm gap at an 816 °C hot face (wall only, flat-wall equivalent):
  loose perlite about 1980 W/m² (1790-2160); plain loose natural DE about 1190 (960-1415);
  DE + 30 % zircon opacifier about 1040 (840-1240).
- Falsified if: plain DE does not reduce the wall's share of hold power by at least 20 % against perlite at 800 °C.
  Because lid and floor losses do not change, the drop in total hold power will be smaller than the drop in wall loss.
- Also shows: settling (look for a gap at the top after cooling) and smoke or smell on first heat.

## 2. Shrinkage and sintering of the DE fill (cheap)
Pack a steel can with natural DE, mark the level, hold at 850 °C for 24 h, cool, measure the level and whether the
powder is still free-flowing.
- Model assumption: natural DE below 871 °C keeps its texture (vendor class value; one measured curve to 816 °C).
- Falsified if: the level drops more than 5 %, or the hot end cakes into a hard, shrunken plug. A loose fill that
  shrinks leaves a gap at the top of the wall, which is a radiative short.

## 3. Is an opacifier fine enough? (free; only if lead B or C is attempted)
Every opacifier number assumes 1-3 µm grains. Stokes settling gives a kitchen test: stir a teaspoon of the powder into
a tall glass of water with one drop of dish soap. A 2 µm grain of density 4.5-5.2 g/cm³ falls about 3 cm per hour; a
10 µm grain falls about 3 cm in 2-3 minutes; a 45 µm grain in seconds.
- Right size: most of the powder is still suspended in the top 3 cm after 30 minutes but has cleared after a day.
- Too coarse: the water clears in a few minutes. Model consequence: most of the opacifier's benefit is lost.
- Too fine (pigments of about 0.2 µm): still fully suspended after a day. Model consequence for iron oxide in DE:
  0.129 instead of about 0.092.

## 4. Does an opacifier pay? (needs test 1's rig)
Run test 1 with plain DE and with DE + 30 % zircon opacifier. Model: 12 % less wall loss (1190 → 1040 W/m²) for
three times the fill cost. No difference within 5 % would show that the assumed zircon optics are too generous; a
difference above 20 % would show the conservative opacifier efficiency (0.25) is too harsh.

## 5. Laboratory conductivity (not available to this project)
A guarded-hot-plate or calibrated hot-wire measurement at 400, 600 and 800 °C mean on: the natural DE as bought;
DE + 30 % zircon; the pressed fumed-silica/kaolin/zircon tile. Hot-wire readings on porous refractories at ambient
pressure read 4-22 % high (G03, ch. 8.2), so the method must be stated. These three numbers would replace most of the
model's uncertainty. The tile also needs a first-heating shrinkage measurement (kaolin loses about 13 % of its mass
as water at 500-600 °C).

## 6. Open directions that need a measurement before any modelling is worth doing
- **A cheap absorbing opacifier with a known sub-micrometre to micrometre size.** Heat-stable black pigments of
  the manganese-ferrite class are described at 0.1-1 µm (US 5,164,007, seen as a search snippet). Whether one stays
  black in air at 816 °C, what it costs at retail and how strongly it absorbs at 2-5 µm are unknown. A hot comparison
  in test 1's rig would answer all three at once.
- **Hot hematite.** The model treats hematite as non-absorbing below 8 µm, which is conservative and untested
  above 350 °C. If hot hematite absorbs in the near infrared, cheap pigment would be a better opacifier than modelled.
- Dried non-autoclaved C-S-H floc powder at 100-500 °C: the model has it better than DE in the cool zone.
- Sheet laminates (mica flake, foil with spacers) in air: the engine cannot score them; the rigorous bound for
  coarse gaps is the still-air value, 0.071 at 816 °C.
- Vacuum: a sealed jacket test is an engineering project (hot seals, pressure relief) and is not proposed for home
  construction. An argon purge is not worth it: it costs far more per hour than the heat saved.

## Closed by evidence after the audit
| First-draft test | Why it is closed |
|---|---|
| Attapulgite versus diatomite in the hot layer | Palygorskite's surface area falls from 77 m²/g (500 °C) to 10 m²/g (800 °C), source P2-02 |
| 10 % fumed silica in a loose attapulgite blend | Same |
| Chromium(VI) strip test before using chromite | Chromite is not recommended at all: $9.5-28/kg, unsized, chromate risk with any Ca-, Mg- or alkali-bearing partner |
| Pigment versus 1-3 µm iron oxide | No retail source for a 1-3 µm grade was found; see "hot hematite" above for what remains open |

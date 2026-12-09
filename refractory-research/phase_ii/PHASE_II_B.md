# Phase II-B: the search reopened (working record, 2026-12-09)

The owner rejected the Phase II stopping point and asked for different architectures, not more silica-and-clay
blends (`PHASE_II_B_DIRECTIVE.md`). This file records what was done. Nothing here was made or measured by this
project: every conductivity is a model value with a low–high band, and a candidate marked *conditional* rests on a
structure, stability or price that no opened source supports.

**Target status: not met.** No candidate that is supported by evidence reaches 0.08 W/(m·K) at 816 °C in air below
$3.5/L. Two new *conditional* candidates reach it on the central estimate and miss it on the conservative one. Both
need one simple measurement each before they are anything more than a calculation.

## 1. What is new

| | Central k at 816 °C [low–high] | Cost | Status |
|---|---|---|---|
| Aligned vermiculite sheet (flakes laid flat across the heat flow, 420 kg/m³, no opacifier) | 0.074 [0.055–0.103] | $1.10/L | conditional: lamella size, gap and alignment assumed; nothing like it has been measured |
| Same, unpressed, 280 kg/m³ | 0.078 [0.058–0.112] | $0.73/L | conditional, as above |
| Ettringite needle body from lime + aluminium sulfate, cast at 20 vol%, 30 % zircon | 0.073 [0.055–0.107] | $1.84/L | conditional: never reported as a set body; fired product contains free lime |
| Lean paste of retail rapid-setting sulfoaluminate cement, 30 % zircon | 0.087 [0.065–0.127] | $1.69/L | conditional: lean paste, needle width, shrinkage and price unverified; related to the cement the owner excluded |
| Same with 15 % zircon | 0.099 [0.074–0.138] | $0.92/L | conditional; a rigid cast body with the conductivity of loose diatomite + zircon |
| For comparison: plain diatomite / diatomite + 30 % zircon / fumed-silica tile | 0.134 / 0.099 / 0.051 | $0.27 / $0.81 / $3.53 per L | supported (Phase II) |

Two mechanisms came out of the work that the earlier phases did not have:

1. **Orientation in lamellar minerals.** Exfoliated vermiculite conducts several times better along its lamellae
   than across them. Poured flakes lie at random, so the heat runs along them (model 0.162; the powder model gives
   0.144; commercial pressed boards measure 0.29 at 800 °C). If the same flakes lie flat across the heat flow, each
   lamella is a radiation shield and the air sits in gaps of a few micrometres. No opacifier is needed. A sheet made
   like paper (flakes chopped in water, settled on a cloth, dried) and wrapped round the pot would put the lamellae
   the right way round for a cylindrical kiln.
2. **Hydrate pseudomorphs.** Needles of a water-rich hydrate set the pore size when they grow; when the water is
   fired off they keep their outline but little solid. Ettringite loses 46 % of its mass, so a body cast at 20 vol%
   needles has sub-micron pores and only about 8 vol% of true solid after firing. A denser casting is therefore
   better than a leaner one (0.073 against 0.103), which I forecast the wrong way (error −30 %).

## 2. New evaluators (`models/architectures.py`, `models/kiln.py`)

Phase II scored every candidate as a homogeneous powder body and returned `not_evaluable` for anything else. Model
2.1 adds separate analytical models, each with the same three scenarios and a ±25 % model-form band:

| Model | What it represents | Check against data | Known weakness |
|---|---|---|---|
| `fibre_felt` | fibres, shot, orientation, opacifier, gas pressure | ceramic blanket 128 kg/m³ 0.091/0.138/0.203/0.293 at 200–1000 °C (vendor 0.08/0.13/0.19/0.27); stone wool 100 kg/m³ within 5 % at three temperatures (independent check) | over-predicts dense mats (0.190 against 0.133 for a 190 kg/m³ mat) |
| `needle_network` | needles grown in place: drying collapse, firing, internal porosity, junction conduction | none direct | over-states radiation without opacifier (plain calcium-silicate board would come out far too high); drying criterion unvalidated |
| `laminate` | sheet + gap in series: gas, surface radiation, spacer contacts | none hot | dense resin-bonded mica paper is under-predicted |
| `lamellar` | thin plates with gaps, anisotropic, with an orientation distribution and plate-to-plate contacts | random flakes at 824 kg/m³: 0.247 at 800 °C against 0.29 on an opened board data sheet (750 kg/m³); loose fill at 25 °C set to 0.067 (vendor 0.063–0.07) | falls with temperature where the board rises; the aligned case has no data at all |
| `foam` | walls and struts, cell gas, radiation across cells | grade-23 firebrick within 25 % at 815 °C (wall conductivity was set on it) | one anchor |
| `kiln` | cylindrical wall by Kirchhoff transform, flat lid and floor | reduces to the flat-wall solver for a thin wall (test) | pot wall, element leads and lid gap are not modelled |

A drying criterion was derived for wet needle networks (capillary pressure against van Wyk network stiffness), and a
contact-network term for separate platelets (spreading in a thin plate in series with a constriction).

Each architecture or kiln candidate carries a **build record** (equipment, steps, hours, skill, hazard, minimum
purchase, energy, installation, maintenance, durability, and one of four classes: intrinsic material, passive
architecture, specialized manufacturing, continuously operating equipment) from which the engine computes a
complexity score. A candidate whose structure, stability or price is not backed by an opened source is marked
`conditional` and kept off the supported frontier.

## 3. Iterations IT0078–IT0116 (39, seven lineages)

Each has a hypothesis, a forecast written before evaluation, the evaluated outcome, the prediction error, a
reflection and, where earned, a lesson (L061–L074). Median absolute forecast error 7 %; 5 forecasts refuted, 8 partly
right, 2 proposals not evaluable (my error: density below the blend's poured density), 1 inconclusive. Five
forecasts were for structures whose evaluator output I had already seen in a model test; the ledger says so.

| Lineage | Best result | Verdict |
|---|---|---|
| FELT (inorganic equivalents of carbon felt) | blanket + 30 % zircon 0.115 at $1.43/L; compressed blanket 0.150; ideal opaque 1 µm fibre felt 0.094 | In air a felt is bounded by still air (0.071): the pores between fibres are 25–100 µm. Carbon felt works in vacuum or inert gas because it absorbs radiation. Diatomite + zircon is cheaper and better. |
| FOAM | hobby geopolymer foam 0.19; ideal 5 µm-cell foam 0.105; sodium-silicate foam softens near 600 °C | Connected walls conduct too much even when the cells are tiny. |
| LAM | foil stack in air 0.30; random vermiculite 0.162; aligned vermiculite 0.074 (conditional); talc stack 0.096 (changes phase at 800–900 °C); kaolin + zircon 0.093 at $2.53/L | Shield stacks belong in vacuum. Alignment is the one new lever. |
| NEEDLE | see section 1; oxysulfate whiskers 0.125 (reactive magnesia not sold at retail); lean plaster 0.130 (shrinks above 600 °C); a 60 nm needle felt would give 0.078 | A needle felt needs needles under about 100 nm, or a hydrate that leaves little solid. |
| XERO / BIO | light magnesia from gym chalk 0.092 at $5.92/L; precipitated silica 0.080 at about $2/L but limited to 800 °C; rice-husk ash 0.108 (0.092 if leaching works) at $2.5/L | Nano-pores inside grains do not help while the voids between grains are micrometres wide. |
| KILN / VAC | see section 4 | |

## 4. The owner's kiln, as a cylinder (260 mm bore × 280 mm, 55 mm wall, 816 °C, 1300 W available)

| Build | Power to hold 816 °C [low–high] | Fill cost | Complexity | Note |
|---|---|---|---|---|
| Perlite wall and floor, 50 mm blanket lid | 740 W [669–811] | $8 | 6.5 | holds on 1300 W |
| Plain diatomite wall and floor, same lid | 491 W [407–573] | $10 | 6.5 | lid and floor are 39 % of the loss |
| Diatomite, lid doubled to 100 mm | 435 W [357–513] | $14 | 6.5 | saves more than opacifier, for less |
| Diatomite + 30 % zircon | 444 W [370–518] | $21 | 6.5 | |
| Perlite + batt wrapped outside the can | 566 W [512–621] | $12 | 6.5 | **not usable**: the can reaches about 490 °C, above the batt's limit and far too hot for galvanised steel |
| Evacuated diatomite wall (10 hPa), same lid and floor | 316 W [265–366] | $10 + pump, welded shell | 69 | only the wall can be evacuated; hot sealed vessel |
| Aligned vermiculite sheets in wall, lid and floor | 342 W [259–455] | $26 | 33 | conditional on the unmeasured sheet |
| 20 mm vermiculite sheet on the pot + diatomite | 433 W [354–522] | $14 | 33 | conditional |

Vacuum is judged here as a whole system, as the directive asks: it cuts the wall's loss by 59 % but the kiln's by only 36 %,
because lid and floor stay at atmospheric pressure, and it needs a pump, a welded shell and re-pumping. A passive wall could
match it if the vermiculite sheet performs.

## 5. Independent premise checks, and what they overturned

Nine literature branches (K, M, N, W, B, F, then P, X, S; `research/notes_b/`) were run by separate agents that did
not see my reasoning, and asked to falsify. They overturned: acid-leached rice-husk ash as a high-surface silica
(two opened sources disagree 80-fold); gym chalk as a cheap magnesia source ($17–44/kg); magnesium oxysulfate bodies
(none reported below 600 kg/m³; no retail reactive magnesia); mica laminates ($33/kg); cenospheres, bone ash,
historical bricks and every macro-cellular foam (all ≥ 0.18 at 816 °C). Branch P found **no** measurement, at any
temperature, of the through-plane conductivity of binder-free aligned vermiculite: the leading new candidate is
unrefuted and unsupported. The checks started the second cycle (IT0107–IT0116). Two branches stopped early on a
usage limit; X's notes were compiled from its data file.

## 6. Search-policy comparison repeated under model 2.1

Numerical arms re-run (20 runs × 24 evaluations each): median best supported k random 0.171, evolution 0.300 (no
feasible candidate), Bayesian 0.188. The two stored language-model arms re-scored with the current evaluator: blind
0.300 (every pick now vetoed), with history and reflection 0.207. Under the corrected evaluator no policy reaches
0.105 in 24 evaluations inside the powder design space. **Fresh language-model runs were not made** (execution
budget), and the architecture candidates lie outside that benchmark's design space, so it says nothing about them.

## 7. What remains open, by kind

- **Physical constraints (not going away).** Still air conducts 0.071 at 816 °C. Any open structure with pores
  above about 10 µm (felts, foams, loose grains, foil stacks) cannot go below it. Getting under 0.08 needs nearly
  all the void in pores near 1 µm, a sparse poorly connected solid, and something that blocks 1–5 µm radiation.
- **Unavailable measurements (the real limit now).** Through-plane conductivity, lamella thickness and gap of an
  aligned vermiculite sheet; whether a lean ettringite or sulfoaluminate paste sets, what it shrinks to at 816 °C
  and whether it survives damp storage; surface area of light magnesia and silica gel after service; which source is
  right about leached rice-husk ash; hot conductivity of any loose kaolin or talc powder.
- **Insufficient computation.** Radiation in thin-plate stacks is a thin-film estimate; needle and lamellar models
  have one or two anchors; no microstructure simulation of contact networks was attempted; the search-policy
  benchmark does not cover architectures.
- **Exhausted execution resources.** Fresh language-model benchmark arms; an opened-source check of the cement
  chemistry and price; precipitated magnesium silicate from water glass and Epsom salt (not evaluated: no property
  data); acid-leached vermiculite or olivine silica (not pursued: hot mineral acid is not a home procedure).

## 8. Next concrete scientific action

Make one aligned vermiculite sheet and compare it with poured vermiculite in the hold-power test of
`EXPERIMENTS.md` (tests 1 and 7). It costs about $30 and decides the leading candidate either way. The second is
test 8 (lean cement paste: does it set, what does it weigh and shrink to). Resume the ledger with
`python3 -m phase_ii.discovery.engine resume`; the next proposal should come from whichever measurement is made.

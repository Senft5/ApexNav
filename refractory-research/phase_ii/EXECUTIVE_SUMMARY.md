# Phase II executive summary

**Nothing in this project was made or measured. Every conductivity below that is not attributed to a source is a
model result.** Conductivity k is in W/(m·K) at an 816 °C mean temperature in air, written central
[optimistic - conservative]. The target was 0.08 at a stretch cost of $0.25 per litre.

## The answer
**The target was not met. No material found is both very cheap and under 0.08 in air, and none has a measurement
behind it.** There is a physical reason: in air at 1 atm, any body with pores wider than a few micrometres conducts
at least as well as still air (0.071 at 816 °C) before radiation and solid contact are added. Getting under 0.08
needs sub-micrometre pores, and the cheapest powder that has them in bulk is fumed silica at about $22/kg.

What Phase II did find is a cheaper ladder toward the target than Phase I had, and one result that is worth acting on
now.

| Question in the protocol | Answer | k at 816 °C | Cost | Confidence |
|---|---|---|---|---|
| Best for strict k | Dry-pressed tile: fumed silica 20 / milled attapulgite 47 / red iron oxide 30 / fibre 3, 430 kg/m³ | 0.049 [0.033-0.067] | $2.9/L [2.4-5.2] | Medium-low. Same family as commercial microporous board; the clay dilution is untested |
| Best cheap whole wall | Loose natural diatomaceous earth + 10-30 % fine opacifier, optionally with 40 mm of milled attapulgite + opacifier against the hot face | wall needs 95-109 mm for 600 W/m² (perlite: 188 mm) | $34-43 per m² (perlite: $36) | Medium. Plain DE is measured (0.137); the opacifier gain is modelled |
| Cheapest credible material | Loose perlite, unchanged from Phase I | 0.16-0.26 | $0.19/L | High (vendor data) |
| Cheapest material that improves on perlite | Loose DE + 30 % fine opacifier | 0.092-0.094 [0.074-0.113] | $0.39-0.59/L | Medium |
| Best novel direction | Milled attapulgite clay + 30 % fine opacifier as a dry fill; with 10 % fumed silica blended in | 0.075 [0.058-0.091]; 0.062-0.066 [0.045-0.083] | $0.54-1.03/L; $1.0-1.2/L | Low. No measured conductivity exists for this family above 400 °C |
| Does anything qualify against 0.08 and $0.25/L? | **No** | | | |

Against Phase I: the strict-k lead is 30 % cheaper with a tighter conservative case (was 0.052 [0.037-0.090] at
$4.18/L), and a predicted 0.06-class material has come down to about $1/L. Neither is confirmed.

## Three things an experienced reader might not expect
1. **Opacifier grain size decides everything cheap.** All the numbers above assume 1-3 µm grains. A 325-mesh
   (about 10 µm) flour used as bought loses most of the benefit: the clay fill goes from 0.075 to 0.096, the pressed
   tile from 0.046-0.049 to 0.076. A glass of water and a watch can check this (EXPERIMENTS.md, test 2).
2. **The cheap optimum is about 30 % opacifier, not 10 %.** The investigator's own loop held on to "10-15 %" for
   most of the session. A random search and a language model with no history both went to 30 % at once.
3. **As a whole wall, the plainest option nearly ties the cleverest.** Opacified DE alone is within about 10 % of the
   graded and premium walls, because radiation only matters in the hottest third of the wall.

## What to do with this
- If the kiln is being filled now: natural (uncalcined, food-grade) diatomaceous earth blended with fine red iron
  oxide should roughly halve the wall loss of the same thickness of perlite. That is the one recommendation with a
  measured anchor. Do not use pool-filter DE.
- Before trusting anything else: run the hold-power comparison in the kiln itself (EXPERIMENTS.md, test 1). It is the
  cheapest decisive experiment and it replaces most of the model uncertainty.
- Chromite flour would halve the opacifier cost in the model, but it needs milling to 2 µm and a chromium(VI) check
  with the clay it is mixed with. Iron oxide is the default.

## The discovery engine
An executable, resumable propose-evaluate-reflect ledger was built and used for all 68 candidates: forecasts stored
before evaluation, hash-chained records, explicit "not evaluable" results, versioned re-evaluation, 48 lessons.
It caught four faults in its own evaluator and one wrong belief of the investigator. In a small comparison
(24 evaluations per run), closed-loop language-model agents reached the best scores, a language model without
feedback came second, and random search, differential evolution and a Gaussian-process optimiser came last; the
sample is two runs per language-model arm, so this is a demonstration, not a statistic.

## Why the work stops here
Further modelling would refine numbers that rest on unmeasured inputs: the pore structure of milled attapulgite at
temperature, the optics of the opacifier as actually bought, the behaviour of loose blends when hot. Those need
measurements this project cannot make. This is a scientific stopping point reached with resources remaining, not a
resource limit.

Files: `REPORT.md` (full account), `LEAD_FORMULATIONS.md`, `EXPERIMENTS.md`, `LOCAL_SOURCING.md`, `PRIOR_ART.md`,
`INDEPENDENT_AUDIT.md`, `discovery/README.md`, `DECISIONS.md`, `STATE.md`.

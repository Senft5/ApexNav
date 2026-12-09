# Design task (identical for every search policy)

Design a **dry powder insulation body** for a kiln wall whose mean temperature is 816 C, in air at 1 atm.
You choose:
- mass fractions (fired basis, summing to 1.0) of any of these 11 precursors:
  AT (attapulgite clay, milled), ATG (gel-grade attapulgite), DE (natural diatomaceous earth), PF (fine expanded
  perlite), KA (kaolin), FS (fumed silica), SF (silica fume / microsilica), FE (red iron oxide pigment, hematite),
  CHR (chromite flour), ZR (zircon flour), GF (glass/mineral fibre).  Their properties and prices are in
  `precursors.csv` (rho_true kg/m3, BET surface m2/g, d50 um, rho_loose kg/m3 = loose-fill bulk density, price $/kg).
- bulk density between 150 and 700 kg/m3
- bond: "loose" (poured/tapped) or "pressed" (dry-pressed or rammed)

**Score (lower is better)** = the evaluator's *conservative* thermal conductivity at 816 C (`k816_high`, W/m.K).
A candidate only counts if: status is "ok" (not "not_evaluable"), `vetoes` is empty, `ood` is empty, and
`cost_per_L` <= 1.00 $/L.  Anything else scores a penalty of 0.30.

What is publicly known about the evaluator (it is otherwise a black box): it is a physics model of
gas conduction in pores (with the Knudsen effect for sub-micron pores), solid/contact conduction and thermal
radiation (opacifiers reduce it), with low/mid/high scenarios.  It derives the pore structure from the ingredients
and density.  It returns "not_evaluable" when the bulk density is below 0.85 x the loose-fill density of the dry mix
(loose-fill density of a mix = 1 / sum(w_i / rho_loose_i)).  More than 40 wt% opacifier (FE, CHR, ZR) is out of
domain.  Cost per litre = bulk density x sum(w_i x price_i).

**Budget: exactly 24 evaluations.**

## Your arm: no feedback
You cannot run the evaluator.  Propose all 24 candidates up front, using only your own knowledge and `precursors.csv`
in this directory.  Do not read any file outside this directory and do not search the web.
Write `proposals.json` in this directory: a JSON list of exactly 24 objects, in the order they should be evaluated,
each `{"solids": {"AT": 0.9, "FE": 0.1}, "bulk_density": 450, "bond": "pressed", "forecast_k816_high": 0.12, "why": "one sentence"}`.
Fractions must sum to 1.0 (4 decimals at most).  Then stop and report the path.

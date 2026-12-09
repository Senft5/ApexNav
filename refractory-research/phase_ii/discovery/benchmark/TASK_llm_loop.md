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

## Your arm: closed loop with memory
Work only in this directory (`refractory-research/` inside your sandbox).  Do not read files outside it, do not search
the web, and do not open the model source (`models/`, `phase_ii/models/`, `phase_ii/discovery/engine.py`): use the
evaluator only through its command line, as a black box.

Repeat 24 times:
1. `python3 -m phase_ii.discovery.engine next-context`  - prints your lessons so far, recent results and the frontier.
2. Write a proposal file `work/pNN.json` with a quantitative forecast made BEFORE evaluation:
```json
{"candidate": {"name": "short description", "lineage": "BENCH", "category": "dry_body", "form": "dry powder body",
   "processing": ["dry blend", "pack"], "unknowns": [], "parents": ["<candidate id it was derived from, or empty list>"],
   "material": {"solids": {"KA": 0.95, "ZR": 0.05}, "bulk_density": 600, "bond": "pressed"}},
 "operator": "seed",
 "hypothesis": "why this should be better, in one or two sentences",
 "policy": "llm_loop",
 "forecast": {"k816_mid": 0.12, "k816_low": 0.10, "k816_high": 0.15, "cost_per_L": 0.80, "expected_failure_mode": "text", "confidence": "low"},
 "retrieved_lessons": ["L001"]}
```
   `operator` is one of: seed, add_precursor, remove_precursor, substitute_precursor, change_grade, adjust_blend,
   change_processing, change_density, merge_mechanisms, split_mechanisms, restart_family.  `retrieved_lessons` lists the
   ids of lessons (from next-context) you actually used; use [] when there are none.  `confidence` is low/medium/high.
3. `python3 -m phase_ii.discovery.engine run work/pNN.json`  - records the proposal, evaluates it and prints the result
   (`k816_low/mid/high`, `cost_per_L`, `vetoes`, `ood`, `flags`, and the breakdown `k["816"]` into conduction and radiation).
   A line starting `REFUSED:` means the proposal was malformed or a duplicate; fix it - refusals do not use budget.
4. Write `work/rNN.json` and run `python3 -m phase_ii.discovery.engine reflect ITnnnn work/rNN.json`:
```json
{"outcome": "confirmed", "cause": "why the result differed from or matched the forecast",
 "lessons": [{"text": "a reusable lesson with numbers", "scope": "BENCH", "confidence": "medium", "supersedes": []}],
 "next": "what to try next"}
```
   `outcome` is one of confirmed, refuted, partly, inconclusive, not_evaluable.  `lessons` may be an empty list.

Stop after 24 evaluated iterations (IT0001 to IT0024).  Then report: your best counting candidate (composition,
density, k816_high, cost), and in three sentences what you learned.  Do not write any other files.

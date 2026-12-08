# Phase II state (checkpoint; update after every work cycle)

Last update: 2026-12-08, after iteration IT0077 (model p2-model-1.6), independent audit received and answered,
all deliverables revised to the post-audit conclusions.

## Where things stand
- Research branches A-H and L: complete (`research/notes/`, merged into `data/sources.csv`, `data/measured_properties.csv`).
- Evaluator, whole-wall solver, discovery engine: written, tested (16 tests), used. Revisions: DECISIONS.md P2-D5, P2-D9.
- Ledger: 77 iterations, 60 lessons (43 active), every iteration evaluated with model 1.6 and reflected.
  `python3 -m phase_ii.discovery.engine resume` (from `refractory-research/`) checks integrity and names the next
  action; `replay` recomputes every stored evaluation (about 2 minutes).
- Search-policy benchmark: complete at small n; original tables kept, re-score under model 1.6 added.
- Independent audit: `INDEPENDENT_AUDIT.md` (reviewer's text, unedited); response in REPORT.md section 9a.
- Deliverables of protocol section 9: all written and revised.

## Findings (model values unless marked; nothing measured by this project)
- The 0.08 target at very low cost was not met and no new cheap superinsulation was found.
- Floor: pores above about 30 um in air cannot go below 0.071 at 816 C; 1-3 um pores still leave 0.034-0.054 of gas
  conduction.
- Cheapest improvement on perlite: plain loose natural DE, 0.137 measured (NBS 1963), $0.27/L. Wall for 600 W/m2
  (conservative): 122 mm at $33/m2 against 188 mm at $36/m2 for perlite. In a 50 mm gap: ~1190 against ~1980 W/m2.
- Opacified DE: 0.099 [0.079-0.119] with 30 % zircon opacifier at $0.81/L; poor value at wall level.
- Strict-k lead: fumed silica 20 / kaolin 47 / zircon 30 / fibre 3, pressed 430 kg/m3, 0.051 [0.035-0.078], $3.5/L.
  At the target on the conservative case, not a pass with margin; Phase I's T1 is 0.052 [0.037-0.102] at $4.18/L.
- Withdrawn after the audit: every attapulgite lead (surface area collapses above 700 C), every chromite lead
  (retail price, unknown size, chromate risk), every pigment-iron-oxide lead (0.2 um).

## Exact next action
Scientific: a measurement, not more modelling. In order (EXPERIMENTS.md): (1) hold-power comparison of perlite and
plain DE in the kiln; (2) 850 C / 24 h shrinkage test of the DE; (3) settling test and (4) hold-power test of DE with
zircon opacifier, only if a thinner wall is needed. With any measured hot k, add it to `models/validate.py`, bump
`MODEL_VERSION`, run `reevaluate-stale`, and continue from `next-context`.

Desk work, if a session continues without measurements, in order of value:
1. Find out whether a heat-stable black pigment (manganese-ferrite class, 0.1-1 um) keeps its colour in air at
   816 C, what it costs at retail, and whether optical constants exist. If yes, add it as a precursor and run
   DE + 30 % and the tile with it (forecast before evaluation).
2. Search specifically for prior art on clay-extended microporous insulation and for any measured hot k of a clay or
   kaolin powder body (the auditor's search budget ran out before this).
3. A cylindrical wall solver for the real kiln geometry, and a laminate/foil-stack model with spacer conduction
   (the engine returns `not_evaluable` for laminates now).

## Resource boundaries met
- A usage limit on the session's default model stopped the first set of research agents (2026-12-08 17:20 UTC);
  later agents ran on other models. No scientific step was skipped because of it.
- Retail sites that block automated access: prices from search snippets only, marked conditional.
- The LLM benchmark arms were not re-run under model 1.6 (four more agent sessions); their recipes were re-scored.

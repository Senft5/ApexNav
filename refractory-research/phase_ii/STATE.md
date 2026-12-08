# Phase II state (checkpoint; update after every work cycle)

Last update: 2026-12-08, after iteration IT0068 (model p2-model-1.5), report set written, independent audit commissioned.

## Where things stand
- Research branches A-H and L: complete (`research/notes/`, merged into `data/sources.csv`, `data/measured_properties.csv`).
- Evaluator, whole-wall solver, discovery engine: written, tested (15 tests), used. Revisions: DECISIONS.md P2-D5.
- Ledger: 68 iterations, 48 lessons, every iteration evaluated with model 1.5 and reflected.
  `python3 -m phase_ii.discovery.engine resume` (from `refractory-research/`) checks integrity and names the next
  action; `replay` recomputes every stored evaluation (about 2 minutes).
- Search-policy benchmark: complete at small n (`results/benchmark_summary.csv`, `discovery/benchmark/`).
- Deliverables of protocol section 9: written. `INDEPENDENT_AUDIT.md` is written by a separate reviewer; the
  investigator's response is REPORT.md section 9a. If either is missing, the audit was interrupted: rerun it from
  `research/AUDIT_BRIEF.md`.

## Findings (model values unless marked; nothing measured by this project)
- The 0.08 target at very low cost was not met. Floor: continuum pores in air cannot go below 0.071 at 816 C.
- Cheapest improvement on perlite: loose natural DE + 30 % fine opacifier, 0.092-0.094 [0.074-0.113], $0.39-0.59/L.
- New cheap direction (no measured anchor): milled attapulgite + 30 % opacifier 0.075 [0.058-0.091], $0.54-1.03/L;
  with 10 % fumed silica, loose, 0.062-0.066 [0.045-0.083], about $1.0-1.2/L.
- Strict-k lead: fumed silica 20 / attapulgite 47 / iron oxide 30 / fibre 3, pressed, 0.049 [0.033-0.067], $2.9/L.
- All opacifier results assume 1-3 um grains; at 10 um most of the gain is lost.
- Walls for 600 W/m2 (conservative): opacified DE 102-109 mm at $34-40/m2; loose perlite 188 mm at $36/m2.

## Exact next action
Scientific: a measurement, not more modelling. In order (EXPERIMENTS.md): (1) hold-power comparison of perlite and
opacified DE in the kiln; (2) opacifier settling test; (3) 850 C / 24 h shrinkage test of each fill; (4) chromium(VI)
strip test before any chromite is used hot. With one measured k for an attapulgite fill, add it to
`models/validate.py` as a new family, recalibrate the `fibrous_clay` constants in `models/material.py`, bump
`MODEL_VERSION`, run `reevaluate-stale`, and continue the CLAY lineage from `next-context --lineage CLAY`.

Computational, if a session continues without measurements: a laminate/foil-stack model with spacer conduction (the
engine returns `not_evaluable` for it now), and a cylindrical wall solver for the real kiln geometry.

## Resource boundaries met
- A usage limit on the session's default model stopped the first set of research agents (2026-12-08 17:20 UTC);
  later agents ran on other models. No scientific step was skipped because of it.
- Retail sites that block automated access: prices from search snippets only, marked conditional.

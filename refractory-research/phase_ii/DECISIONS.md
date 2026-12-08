# Phase II decision and rejection log (append-only)

Each entry: date (UTC), decision, evidence, how to undo. Phase I's log stays in `../research/decision_log.md`.

## P2-D1 (2026-12-08) Phase II lives in `refractory-research/phase_ii/`; Phase I is read-only
Phase I was re-run from a clean `git archive` snapshot of commit f55cd9b before any Phase II work: `run_all.sh` exit 0,
12 tests passed, outputs identical. Phase II imports Phase I modules (`models/air.py`, `mie.py`, `optics.py`,
`radiation.py`, `opacifier_study.py`, `wall.py`) and changes none of them. Undo: delete `phase_ii/`.

## P2-D2 (2026-12-08) Research branches re-launched on other models after a usage limit
The first launch of nine branches stopped within minutes on a usage limit (an execution boundary, not a scientific one).
All nine were re-run to completion on other models; their notes are in `research/notes/` (A-H, L). Branch L (LLMatDesign)
read the arXiv HTML and the GitHub page through a summarising fetch tool: its numbers are not checked against the PDF tables.

## P2-D3 (2026-12-08) One evaluator for all families, with bond state as a connected-skeleton fraction
Phase I's board correlation is not used for new families. `models/material.py` computes
k = contact/skeleton + coupled gas-solid conduction (Zehner-Bauer-Schluender, floored by the Hashin-Shtrikman bound)
+ Rosseland radiation, on one or two structural levels. Parameters were set on six calibration cases and tested on
45 held-out points in five families (`results/validation_by_family.csv`): held-out MAE 13.8 %, bias +1.1 % at >= 600 C.
A flat +-20 % model-form band is added to every result. Calcium-silicate boards are under-predicted by 15-22 % (their
100-um globule voids are only roughly represented); the model is not used to rank that family.

## P2-D4 (2026-12-08) Phase I corrections accepted from the skeptical branch (H) and branch E
- US 6,921,506 (Phase I E03): 30 min at 700 C added +0.020 to +0.031 W/(m.K) to all-fume discs. Phase II applies this as an
  additive fired penalty to silica-fume-dominated bodies above 650 C (blends: high scenario only, because Phase I E08 Ex12
  showed no rise after 2 h at 750 C). Phase I's "600 C limit" and its x1.14-1.39 ratio anchor are withdrawn.
- US 4,574,012: the values Phase I quoted are the unopacified comparative bodies; the opacified ones are 0.163-0.204 at 850 C.
- Phase I's opacifier efficiency band (0.5-1.0) was too narrow: E44 is consistent with 0.25-0.33. Phase II uses 0.4-1.0.

## P2-D5 (2026-12-08) Evaluator revisions 1.1 -> 1.5, each caused by a failure found in use
Every revision bumps `MODEL_VERSION`; the engine then re-evaluates all candidates and appends new evaluation records
(old ones stay in the ledger). Forecasts are never touched.
- 1.2: pooled surface area let a few percent of fine powder "subdivide" every pore of a coarse fill. Structure is now
  derived: grains, fines (only where they reach >= 0.8 x their loose density) and leftover grain-scale voids.
- 1.3: a bentonite compact came out far better than forecast. An independent check against the Johansen (1975)
  dry-soil correlation showed fine powders near loose density were too good; a fine powder now carries up to 40 vol%
  inter-agglomerate voids that vanish at 1.5-3 x loose density (agglomerate size 30 um, ASSUMED).
- 1.4: 1.3 over-predicted a granulated fumed-silica product by +360 % (radiation between opaque grains was saturated
  geometrically). Radiation is now blended between a homogeneous Rosseland medium (optically thin grains) and
  void-shorts between opaque grains. Side effect, accepted and documented: coarse loose perlite is now under-predicted
  by 27-50 % against a vendor chart, so coarse perlite is taken from the vendor table in wall calculations.
- 1.5: the benchmark's numerical optimisers found recipes scoring below the still-air bound (e.g. 64 % chromite +
  8 % fumed silica in a fibre felt at 150 kg/m3). Fix: a fibre framework (>= 10 wt% fibre) is only subdivided by powder
  where the powder reaches 0.8 x its loose density; powder zones inside any framework carry the same agglomerate-void
  rule as powder bodies; and a separate `ood` list makes a result inconclusive (not on the frontier) when the opacifier
  loading exceeds the 40 wt% maximum of the validation data or a bound is violated.
Held-out error after 1.5: MAE 16.8 %, bias -5.9 % on 24 points at >= 600 C (`results/log_validate.txt`).
To undo: `MODEL_VERSION` and the constants at the top of `models/material.py`.

## P2-D6 (2026-12-08) Ledger reset before the first recorded batch
The ingredient exclusion filter matched the word "lead" in a candidate *name* ("Phase I lead T1"). The filter was
narrowed to specific phrases in ingredient and processing fields, and the two records then in the (uncommitted) ledger
were discarded and re-entered. No evaluated forecast was altered: the ledger as committed starts at IT0001.

## P2-D7 (2026-12-08) Coarse perlite and purchased products use vendor tables, not the model
The model is under-validated for coarse expanded grains (L022). Wall calculations take loose perlite, fibre blanket,
stone wool and insulating firebrick from `models/components.py` (vendor k(T) tables).

## P2-D8 (2026-12-08) Search-policy benchmark design
One fixed task (cheap dry body, 11 precursors, score = conservative k at 816 C subject to <= $1/L, no veto, in domain),
24 evaluations per run. Random, differential evolution and a Gaussian-process optimiser: 20 seeded runs each. LLM arms:
two runs each, by separate agents in sandboxes holding only the evaluator and the precursor table (no ledgers, notes or
reports), told not to read the model source. "No feedback" agents wrote all 24 recipes before any evaluation; "closed
loop" agents used propose -> evaluate -> reflect -> next-context. Limits: n = 2 per LLM arm; the LLM arms were told the
evaluator's public rules (loose-density and 40 % opacifier limits) and the numerical arms were not; the agents share a
base model with the investigator, so isolation is of context, not of prior knowledge.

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

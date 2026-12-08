# Index of outputs

| File | What it is |
|---|---|
| `REPORT.md` | Self-contained technical report and conclusions |
| `FIRST_TRIAL.md` | Proposed coupon program: formulations, purchases, gates, safety limits |
| `PLANS.md` | Living plan, user amendments, iteration log, blockers |
| `RESEARCH_PROTOCOL.md`, `AGENTS.md` | The binding protocol and operating rules (unchanged) |
| `results/independent_audit.md` | Findings of the independent reviewer audit and what was done about each |
| `research/decision_log.md` | Decisions, hypotheses, prior-art notes, failed searches |
| `research/sources.csv` | 418 sources (documents and price listings) with access status |
| `research/notes/A…G` | Branch notes with locators, queries and caveats; `F_prices.csv` has 178 price rows |
| `data/measurements.csv` | 301 conductivity data rows with provenance |
| `data/precursors.csv` | Ingredient properties and prices; assumed values are marked |
| `data/candidates.csv` | 12 modelled candidates and 19 rejected or parked concepts with reasons |
| `data/optical_nk/`, `data/raw/` | Optical constants (refractiveindex.info, CC0), NIST WebBook and JANAF tables |
| `models/` | air, gas, mie, optics, radiation, solid, body (composition model), calibrate, validate, candidates (grid scan), analysis (named candidates, sintering, walls, cost), audit, opacifier_blend, wall, wall_opt, cost_scenarios, sinter, thermo, moisture, capillary, zbs, inverse_design, opacifier_study |
| `tests/test_core_physics.py` | 12 tests: physics limits, benchmarks, validation accuracy, verdict guards |
| `results/candidate_kT.csv` | k at 25/200/400/600/700/816 °C, envelopes, cost for each named candidate |
| `results/candidates_scan.csv`, `pareto_k816_cost.csv`, `pareto.png` | 1,290-composition scan and Pareto front |
| `results/validation_heldout.csv`, `calibration_report.json`, `calibration_fit.csv` | Model calibration and held-out validation |
| `results/audit_sensitivity.csv` | Adversarial sensitivity: single, paired and worst-case assumptions, patent anchors, anchored extrapolation |
| `results/stability_sinter.csv` | Sintering screen: hours to 2 % shrinkage |
| `results/wall_systems.csv`, `wall_optimum.csv` | Wall heat loss, interface temperatures and cheapest graded wall for a fixed heat loss, 816 °C hot face |
| `results/cost_per_resistance.csv`, `cost_scenarios.csv` | Cost per unit thermal resistance against controls; 10 L and 50 L package outlay and bulk-price scenarios |
| `results/opacifier_rosseland.csv`, `opacifier_blend.csv`, `inverse_design_*.{csv,png}` | Opacifier screening, binary-blend scan and inverse-design map |
| `results/log_*.txt` | Console output of each model from the last `run_all.sh` |
| `run_all.sh`, `requirements.txt`, `environment.txt` | Reproduction command and environment |
| `tools/build_sources.py`, `tools/build_tables.py` | Build the consolidated CSV tables |

Reproduce: `bash run_all.sh` from this directory (runs `pytest tests -q`, every model, and the table builders).

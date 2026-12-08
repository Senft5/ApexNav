# Phase II state (checkpoint; update after every work cycle)

Last update: 2026-12-08 (after iteration IT0053, model p2-model-1.5).

## Where things stand
- Research branches A-H and L are complete: `research/notes/`.
- Evaluator (`models/`), whole-wall solver (`models/system.py`) and discovery engine (`discovery/engine.py`) are
  written, tested (15 tests) and in use. Evaluator revisions and why: DECISIONS.md P2-D5.
- Ledger: 53 iterations, 41 lessons, all evaluated with model 1.5 and all reflected. `python3 -m
  phase_ii.discovery.engine resume` (run from `refractory-research/`) prints the integrity check and the next action;
  `replay` re-computes every stored evaluation (about 2 minutes).
- Search-policy benchmark: numerical arms done (`results/benchmark_summary.csv`); two no-feedback LLM arms scored
  (`discovery/benchmark/llm_blind_*`); two closed-loop LLM arms were still running at this checkpoint (their sandboxes
  are in the session scratchpad and are lost if the session ends: rerun them from DECISIONS.md P2-D8 if
  `discovery/benchmark/llm_loop_*` is missing).

## Findings so far (all model values unless marked; none measured by this project)
- No cheap material in air passes 0.08 W/(m.K) at 816 C on the conservative case.
- Cheap frontier in air: attapulgite + 30 % chromite poured at ~500 kg/m3, 0.075 [0.058-0.091], $0.54/L;
  loose diatomaceous earth + 30 % chromite, 0.092 [0.074-0.111], $0.39/L (plain DE is anchored on a measured curve).
- Strict-k leads: fumed silica 20-30 % + attapulgite + opacifier, 0.057-0.059 [0.041-0.081], $2.2-3.1/L.
- Non-air: argon in the clay body 0.060 [0.046-0.077]; 10 hPa vacuum ~0.047.
- Walls for 600 W/m2 (conservative): opacified DE 102-109 mm at $34-40/m2 vs loose perlite 188 mm at $36/m2.

## Exact next action
1. Fold the closed-loop LLM benchmark ledgers into `discovery/benchmark/` and rerun
   `python3 -m phase_ii.discovery.engine benchmark`.
2. Independent audit of the claims above (`INDEPENDENT_AUDIT.md`), then the section-9 deliverables
   (REPORT, EXECUTIVE_SUMMARY, LEAD_FORMULATIONS, LOCAL_SOURCING, PRIOR_ART, EXPERIMENTS, data tables).
3. The next *scientific* action needs a measurement, not more modelling: hot-side conductivity (or a simple
   comparative heat-flow test) of attapulgite/chromite and DE/chromite fills at 600-800 C. See EXPERIMENTS.md when written.

## Resource boundaries met so far
- Usage limit on the session's default model stopped the first set of sub-agents (2026-12-08 17:20 UTC); sub-agents
  have since run on other models.

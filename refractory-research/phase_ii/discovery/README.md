# Discovery engine

An executable, persistent, resumable propose → evaluate → reflect loop for insulation candidates.
It was used for every candidate in the Phase II report; nothing in the report was evaluated outside it.

The engine does not call a language model. A proposer (the investigator, or an isolated search-policy agent) writes a
proposal as JSON; the engine checks it, stores it, evaluates it with the physics models in `../models/`, and stores
the result. The engine's job is to make the loop honest: forecasts are stored before evaluation and cannot be changed,
every record is hash-chained, constraints are enforced in code, and the evaluator says `not_evaluable` when it has no
defensible model instead of returning a number.

## Run it
From `refractory-research/`:

```
python3 -m phase_ii.discovery.engine resume            # integrity check, pending work, next action
python3 -m phase_ii.discovery.engine next-context      # active lessons, recent results, frontier (text for the proposer)
python3 -m phase_ii.discovery.engine run proposal.json # propose + evaluate (or: propose, then evaluate ITnnnn)
python3 -m phase_ii.discovery.engine reflect ITnnnn reflection.json
python3 -m phase_ii.discovery.engine frontier          # Pareto fronts by category + threshold table
python3 -m phase_ii.discovery.engine verify            # hash chains of the three ledgers
python3 -m phase_ii.discovery.engine replay            # recompute every stored evaluation (about 2 min)
python3 -m phase_ii.discovery.engine reevaluate-stale  # after a model revision: append new evaluations
python3 -m phase_ii.discovery.engine benchmark         # search-policy comparison (see below)
python3 -m phase_ii.tools.export_results               # flat CSV/JSON tables in ../data and ../results
python3 -m pytest phase_ii/tests -q                    # 15 tests
```
`--ledger DIR` points any command at another ledger directory (the benchmark arms each have their own).
`session.py` holds the small Python helpers the investigator used; every proposal and reflection passed to the engine
is kept as a file in `proposals/` and `reflections/`.

## The loop, as implemented
1. `next-context` — retrieve the active lessons (superseded ones are dropped), recent results and the frontier.
2. Proposal — a candidate (full specification, parents, declared unknowns), the operator that produced it, a
   hypothesis, the ids of the lessons actually used (unknown ids are refused), and a quantitative forecast
   (`k816_low/mid/high`, cost, expected failure mode, confidence; walls: flux and cost per m²).
3. `propose` — schema, units, mass-fraction, exclusion and duplicate checks; the candidate gets an immutable id
   `LINEAGE-nnn-hash6`; the proposal event is appended. An evaluation is refused if no proposal exists.
4. `evaluate` — fidelity ladder:
   F0 feasibility (a density below 0.85 × the loose-fill density of the dry mix needs a declared pore-forming step,
   otherwise `not_evaluable`); F1 physics at 400/600/816/1000 °C in three scenarios, plus cost at low/mid/high prices;
   F2 independent bound (series bound with Knudsen gas); F3 process and service vetoes (carbonate decomposition,
   C-S-H shrinkage, alkali silicate with nano-silica, chromite with lime/alkali, ingredients above their temperature
   limit) and out-of-domain reasons (`ood`: opacifier above the validated 40 wt%, bound violations).
   Layered candidates go to the wall solver (flux in three scenarios, interface temperatures against each layer's
   limit, thickness and cost for 600 W/m² on the conservative case).
5. `reflect` — outcome (confirmed, refuted, partly, inconclusive, not_evaluable), cause, and lessons with scope,
   confidence and the ids they supersede. The engine computes the forecast-versus-result comparison itself.
6. The next proposal cites the lessons it used. `results/iterations_table.csv` shows the chain.

A model revision bumps `MODEL_VERSION`. `reevaluate-stale` then appends a new evaluation for every candidate; the old
evaluation, the proposal and the forecast stay in the ledger. The evaluator was revised four times this way (DECISIONS.md P2-D5).

## What counts as acceptable
A candidate is on a frontier only if its status is `ok`, it has no veto and no out-of-domain reason. Flags
(assumptions that carry the result) do not remove a candidate; they are counted and shown. Frontiers are kept
separately for bonded bodies, dry/loose bodies, whole walls and non-air systems, on conservative k at 816 °C versus
cost per litre (walls: thickness versus cost per m² at 600 W/m²). The threshold table gives the cheapest acceptable
material under each of k ≤ 0.05/0.08/0.10/0.12/0.15/0.20.

## Files
| File | Content |
|---|---|
| `engine.py` | ledgers, validation, fidelity ladder, frontier, hypervolume, resume, replay, CLI |
| `session.py` | helpers used to drive the engine from Python |
| `benchmark.py` | search-policy comparison |
| `candidates.jsonl`, `iterations.jsonl`, `lessons.jsonl` | the main ledgers (append-only, hash-chained) |
| `proposals/`, `reflections/` | the JSON inputs behind every ledger record |
| `benchmark/` | task briefs and the ledgers of the four LLM benchmark runs |
| `SCHEMAS.md` | record formats and units |

## Search-policy benchmark
One fixed task, the same for every policy: a dry powder body from 11 precursors; score = conservative k at 816 °C,
counted only if the body costs ≤ $1.00/L, has no veto and is in domain (otherwise 0.30). Budget 24 evaluations.

| Policy | Runs | Median best score | Best / worst run | Median best after 8 | Median hypervolume | Runs reaching 0.105 |
|---|---|---|---|---|---|---|
| Random (sparse recipes) | 20 | 0.122 | 0.088 / 0.166 | 0.140 | 0.095 | 4 |
| Differential evolution | 20 | 0.116 | 0.099 / 0.300 | 0.141 | 0.090 | 2 |
| Gaussian-process optimiser | 20 | 0.117 | 0.092 / 0.159 | 0.141 | 0.098 | 6 |
| LLM, no feedback (24 recipes written up front) | 2 | 0.086 | 0.084 / 0.089 | 0.097 | 0.109 | 2 |
| LLM, closed loop with lessons | 2 | 0.076 | 0.076 / 0.076 | 0.090 | 0.100 | 2 |

Source: `results/benchmark_summary.csv`, `results/benchmark_runs.csv`. Hypervolume is measured against ($1.00/L, 0.30).

What can and cannot be concluded:
- With 24 evaluations the LLM policies were clearly better than the numerical ones on this task, and feedback added
  about 0.01 W/(m·K) over no feedback. Both closed-loop runs converged on the same recipe family.
- n = 2 per LLM arm, one task, one evaluator: this is a demonstration, not a statistical result.
- The LLM arms were told the evaluator's public rules (loose-density limit, 40 % opacifier limit); the numerical
  arms had to discover them through penalties. That favours the LLM arms.
- The agents share a base model with the investigator. Their contexts were isolated (sandbox with only the
  evaluator and precursor table); their prior knowledge was not.
- The numerical optimisers were the ones that exposed an evaluator bug (a recipe scoring below the still-air bound);
  the closed-loop agents reverse-engineered the scoring ("loose bond is free", a linear fit of the conservative case).
  Both are forms of exploiting the surrogate, and both are reasons a surrogate optimum is a hypothesis, not a result.
- The investigator's own lineage, which had history and reflection, was *worse* than a fresh no-feedback LLM on one
  point: it had recorded "opacifier optimum 10–15 %" early (lesson L012) and kept applying it. Memory helps only if
  lessons carry their scope and are re-tested (lessons L039, L040).

## Limits of the engine
- The evaluator is a physics surrogate with a held-out error of about 17 % and no measured anchor for the clay family.
  Forecast accuracy in the ledger (median error 4 %) measures how well the proposer knows the surrogate, not nature.
- No experiment feeds back into the loop. The fidelity ladder stops at model checks.
- Architecture models exist only for isotropic bodies and layered walls; laminates and macro-cellular foams return
  `not_evaluable`.

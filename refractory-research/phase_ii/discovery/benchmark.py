"""Search-policy comparison on one fixed design task, equal evaluation budgets.

Task ("cheap dry body"): choose mass fractions of 11 precursors, a bulk density and a bond
state for a dry powder body.  Score J (lower is better) = conservative k at 816 C (the high
scenario) for acceptable candidates; candidates that are vetoed, not evaluable or cost more
than COST_CAP per litre score PENALTY.  Each policy gets BUDGET evaluations per run.

Policies
  random    : sparse random compositions (3-5 ingredients), log-uniform density
  evolution : differential evolution, population 8, on the same encoding
  bayes     : Gaussian-process (RBF) expected improvement, 8 random starts then sequential
  llm_blind : an isolated LLM proposes all BUDGET candidates with no evaluation feedback
  llm_loop  : an isolated LLM runs propose -> evaluate -> reflect -> next-context BUDGET times
The LLM arms are run by separate agents with their own ledgers under discovery/benchmark/;
this script only scores those ledgers.  Run:  python -m phase_ii.discovery.benchmark
"""
from __future__ import annotations

import csv
import json
import math
import statistics
from pathlib import Path

import numpy as np

from . import engine as E

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "results"
PRE = ["AT", "ATG", "DE", "PF", "KA", "FS", "SF", "FE", "CHR", "ZR", "GF"]
BUDGET = 24
COST_CAP = 1.00
PENALTY = 0.30
N_SEEDS = 20
RHO_LO, RHO_HI = 150.0, 700.0
REF = (COST_CAP, PENALTY)


def decode(x):
    """x in [0,1]^13 -> candidate dict.  Fractions below 0.04 are dropped (sparse recipes)."""
    w = np.asarray(x[:11], dtype=float) ** 2
    w[w < 0.04 * w.sum()] = 0.0
    if w.sum() <= 0:
        w[0] = 1.0
    w = w / w.sum()
    sol = {p: round(float(v), 4) for p, v in zip(PRE, w) if v > 0}
    k = max(sol, key=sol.get)
    sol[k] = round(sol[k] + 1.0 - sum(sol.values()), 4)
    rho = float(RHO_LO * (RHO_HI / RHO_LO) ** float(x[11]))
    bond = "loose" if x[12] < 0.5 else "pressed"
    return dict(name="bench", lineage="BENCH", category="dry_body", form="dry powder body", processing=["dry blend", "pack or press"],
                unknowns=[], material=dict(solids=sol, bulk_density=round(rho, 1), bond=bond))


def score_result(res):
    if res.get("status") != "ok" or res.get("vetoes") or res.get("ood"):
        return PENALTY, None
    if res["cost_per_L"] > COST_CAP:
        return PENALTY, (res["cost_per_L"], res["k816_high"])
    return res["k816_high"], (res["cost_per_L"], res["k816_high"])


def objective(x):
    try:
        res = E._evaluate_candidate(decode(x))
    except Exception:
        return PENALTY, None
    return score_result(res)


def run_random(rng):
    out = []
    for _ in range(BUDGET):
        x = np.zeros(13)
        idx = rng.choice(11, size=rng.integers(2, 6), replace=False)
        x[idx] = rng.random(len(idx)) ** 0.5
        x[11:] = rng.random(2)
        out.append(objective(x))
    return out


def run_evolution(rng, pop=8):
    X = rng.random((pop, 13))
    X[:, :11] *= (rng.random((pop, 11)) < 0.4)
    F = [objective(x) for x in X]
    out = list(F)
    while len(out) < BUDGET:
        for i in range(pop):
            if len(out) >= BUDGET:
                break
            a, b, c = X[rng.choice([j for j in range(pop) if j != i], 3, replace=False)]
            trial = np.where(rng.random(13) < 0.7, np.clip(a + 0.6 * (b - c), 0, 1), X[i])
            f = objective(trial)
            out.append(f)
            if f[0] <= F[i][0]:
                X[i], F[i] = trial, f
    return out


def _gp_ei(X, y, cand, ls=0.35, noise=1e-4):
    def k(a, b):
        d = ((a[:, None, :] - b[None, :, :]) ** 2).sum(-1)
        return np.exp(-0.5 * d / ls ** 2)
    mu0, sd0 = y.mean(), y.std() + 1e-9
    yn = (y - mu0) / sd0
    K = k(X, X) + noise * np.eye(len(X))
    L = np.linalg.cholesky(K)
    alpha = np.linalg.solve(L.T, np.linalg.solve(L, yn))
    Ks = k(cand, X)
    mu = Ks @ alpha
    v = np.linalg.solve(L, Ks.T)
    var = np.clip(1.0 - (v ** 2).sum(0), 1e-9, None)
    sd = np.sqrt(var)
    z = (yn.min() - mu) / sd
    cdf = 0.5 * (1 + np.vectorize(math.erf)(z / math.sqrt(2)))
    pdf = np.exp(-0.5 * z ** 2) / math.sqrt(2 * math.pi)
    return (yn.min() - mu) * cdf + sd * pdf


def run_bayes(rng, n0=8):
    X = rng.random((n0, 13))
    X[:, :11] *= (rng.random((n0, 11)) < 0.4)
    out = [objective(x) for x in X]
    while len(out) < BUDGET:
        cand = rng.random((600, 13))
        cand[:, :11] *= (rng.random((600, 11)) < 0.4)
        best = X[int(np.argmin([o[0] for o in out]))]
        cand[:200] = np.clip(best + 0.12 * rng.standard_normal((200, 13)), 0, 1)
        ei = _gp_ei(X, np.array([o[0] for o in out]), cand)
        x = cand[int(np.argmax(ei))]
        X = np.vstack([X, x])
        out.append(objective(x))
    return out


def metrics(trace):
    scores = [s for s, _ in trace]
    pts = [p for s, p in trace if p is not None and s < PENALTY]
    best = np.minimum.accumulate(scores)
    first = next((i + 1 for i, s in enumerate(scores) if s <= 0.105), None)
    return dict(best_final=float(best[-1]), best_at_8=float(best[min(7, len(best) - 1)]), best_at_16=float(best[min(15, len(best) - 1)]),
                n_feasible=len(pts), hypervolume=E.hypervolume(pts, REF) if pts else 0.0,
                evals_to_0p105=first, n_evals=len(scores))


def score_ledger(root):
    led = E.Ledger(root)
    trace = []
    for r in E.rows(led, "main"):
        if r["evaluation"] is None:
            continue
        res = r["evaluation"]["result"]
        if r["evaluation"].get("model_version") != E.MODEL_VERSION:
            # the stored ledger is kept as the agent wrote it; its candidates are re-scored with the current evaluator
            res = E._evaluate_candidate(r["candidate"])
        trace.append(score_result(res))
    return trace[:BUDGET]


def main():
    rows = []
    for name, fn in (("random", run_random), ("evolution", run_evolution), ("bayes", run_bayes)):
        for seed in range(N_SEEDS):
            m = metrics(fn(np.random.default_rng(1000 + seed)))
            rows.append(dict(policy=name, run=seed, **m))
    for arm in ("llm_blind", "llm_loop"):
        base = HERE / "benchmark"
        for d in sorted(base.glob(arm + "*")):
            tr = score_ledger(d)
            if tr:
                rows.append(dict(policy=arm, run=d.name, **metrics(tr)))
    OUT.mkdir(exist_ok=True)
    with open(OUT / "benchmark_runs.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    summ = []
    for pol in dict.fromkeys(r["policy"] for r in rows):
        sel = [r for r in rows if r["policy"] == pol]
        g = lambda k: [r[k] for r in sel]
        hit = [r["evals_to_0p105"] for r in sel if r["evals_to_0p105"]]
        summ.append(dict(policy=pol, runs=len(sel), budget=BUDGET, median_best=round(statistics.median(g("best_final")), 4),
                         min_best=round(min(g("best_final")), 4), max_best=round(max(g("best_final")), 4),
                         median_best_at_8=round(statistics.median(g("best_at_8")), 4),
                         median_hypervolume=round(statistics.median(g("hypervolume")), 4),
                         median_feasible=statistics.median(g("n_feasible")), runs_reaching_0p105=len(hit),
                         median_evals_to_0p105=statistics.median(hit) if hit else None))
    with open(OUT / "benchmark_summary.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(summ[0]))
        w.writeheader()
        w.writerows(summ)
    for s in summ:
        print(s)


if __name__ == "__main__":
    main()

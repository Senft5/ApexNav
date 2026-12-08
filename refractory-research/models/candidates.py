"""Candidate generator, feasibility filters, k(T), wall-averaged k, cost and Pareto front.

Composition vector (dry mass fractions, normalised): nano silica (FS fumed or PS
precipitated), silica fume SF, opacifier (ZR zircon / SC SiC / FE hematite), fibre GF 3 %,
hydrated lime CH 2 % (vapour-cure reactant).  Processing variable: pressed bulk density.

Feasibility filters (each an ASSUMPTION anchored on a cited example, not a measurement of
these mixes):
  * mouldability: rho >= rho_min(x_sf), x_sf = SF share of total silica.  Anchors: fumed
    silica boards 230-320 kg/m3 (vendors); E08 Ex12 (70 % fume share) 380 kg/m3, 0.25 MPa
    unfired; E03 all-fume bodies 600-700 kg/m3; E44: 100 % 80-320 nm silica "could not be
    moulded soundly" at their conditions.
  * 2 %/24 h shrinkage temperature T2: 950 C for all-fumed (vendors: <3-3.8 % at 1000 C /
    24 h); ~860 C once SF share >= 20 % (E22: -5.5 % at 900 C/24 h with 20 % share; C01
    dilatometry scaled, plausible range 775-900 C).  Precipitated silica: ~840 C (E22).
Outputs: results/candidates_scan.csv, results/pareto_k816_cost.csv, results/pareto.png
The count of rows is NOT evidence; all k values are model predictions.
"""
from __future__ import annotations

import csv
import itertools
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from models.body import Mix  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
C = 273.15
T25 = 300.0  # "25 C" column is evaluated at 300 K (26.85 C), the lower bound of the NIST air table; no extrapolation
E44_ANCHOR = 0.0851 / 0.0693  # reported / model-A for the one fume-majority body measured at 800 C
E03_UNFIRED_UPPER = 0.078 / 0.0561  # Microtherm E03 unfired fume bodies at 400 C / model for S2; applied at fume share >= 0.9 (see models/analysis.py)


def rho_min(x_sf):
    return 240 + 200 * x_sf if x_sf <= 0.7 else 380 + (x_sf - 0.7) / 0.3 * 220


def t2_shrink_C(x_sf, nano):
    base = 950.0 if nano == "FS" else 840.0
    if x_sf <= 0.05:
        return base
    return min(base, 950.0 - (950.0 - 860.0) * min(1.0, (x_sf - 0.05) / 0.15))


def wall_mean_k(mix, t_hot_C=816.0, t_cold_C=60.0, variant="A", n=16):
    """(1/dT) * integral of k dT between cold and hot face - the system-level effective k."""
    ts = np.maximum(np.linspace(t_cold_C, t_hot_C, n) + C, T25)
    return float(np.trapezoid([mix.k(t, variant) for t in ts], ts) / (ts[-1] - ts[0]))


def build(x_sf, nano, op, w_op, rho, w_f=0.03, w_ch=0.02):
    w_sil = 1.0 - w_op - w_f - w_ch
    fr = {"SF": w_sil * x_sf, nano: w_sil * (1 - x_sf), op: w_op, "GF": w_f, "CH": w_ch}
    fr = {k: v for k, v in fr.items() if v > 1e-9}
    return Mix(fr, rho)


def scan():
    rows = []
    for x_sf, nano, op, w_op in itertools.product(
            (0.0, 0.2, 0.4, 0.6, 0.75, 0.9, 1.0), ("FS", "PS"), ("ZR", "SC", "FE"), (0.15, 0.2, 0.25, 0.3, 0.4)):
        if x_sf == 1.0 and nano == "PS":
            continue
        for rho in (240, 280, 320, 360, 400, 450, 500, 550, 600, 700):
            if rho < rho_min(x_sf) - 1e-9:
                continue
            m = build(x_sf, nano, op, w_op, rho)
            lo, mid, hi = m.k_range(816 + C)
            fume_major = x_sf >= 0.5
            cons = mid * (E44_ANCHOR if fume_major else 1.0)
            if x_sf >= 0.9:
                cons = max(cons, mid * E03_UNFIRED_UPPER)
            cost = m.cost_per_L()
            rows.append(dict(
                x_sf=x_sf, nano=nano, opacifier=op, w_opacifier=w_op, rho=rho,
                porosity=round(m.porosity, 3), D_h_nm=round(m.d_hydraulic * 1e9, 1),
                k25=round(m.k(T25), 4), k400=round(m.k(400 + C), 4), k600=round(m.k(600 + C), 4),
                k816_A=round(mid, 4), k816_low=round(lo, 4), k816_high=round(hi, 4),
                k816_conservative=round(max(cons, hi) if fume_major else hi, 4),
                k_wall_816_to_60=round(wall_mean_k(m), 4),
                T2_shrink_C=round(t2_shrink_C(x_sf, nano)), cost_usd_per_L=round(cost, 3),
                usd_per_m2_per_RSI_at_816=round(cost * 1000 * mid, 1),
                passes_008_A=mid < 0.08, passes_008_conservative=(max(cons, hi) if fume_major else hi) < 0.08))
    return rows


def pareto(rows, kx="k816_A", ky="cost_usd_per_L"):
    front = []
    for r in sorted(rows, key=lambda r: (r[kx], r[ky])):
        if not front or r[ky] < front[-1][ky] - 1e-12:
            front.append(r)
    return front


def main():
    rows = scan()
    out = ROOT / "results"
    with open(out / "candidates_scan.csv", "w", newline="") as fh:
        wr = csv.DictWriter(fh, fieldnames=list(rows[0]))
        wr.writeheader()
        wr.writerows(rows)
    front = pareto(rows)
    with open(out / "pareto_k816_cost.csv", "w", newline="") as fh:
        wr = csv.DictWriter(fh, fieldnames=list(rows[0]))
        wr.writeheader()
        wr.writerows(front)
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        fig, ax = plt.subplots(figsize=(7.5, 5))
        for nano, mk in (("FS", "o"), ("PS", "^")):
            sel = [r for r in rows if r["nano"] == nano]
            sc = ax.scatter([r["cost_usd_per_L"] for r in sel], [r["k816_A"] for r in sel],
                            c=[r["x_sf"] for r in sel], cmap="viridis", s=14, marker=mk, alpha=0.7,
                            label=f"nano = {nano}")
        ax.plot([r["cost_usd_per_L"] for r in front], [r["k816_A"] for r in front], "r-", lw=1.5, label="Pareto front")
        ax.axhline(0.08, color="k", ls="--", lw=0.8)
        ax.set_xlabel("raw-ingredient cost, USD per litre (retail, project scale)")
        ax.set_ylabel("modelled k at 816 C mean, W/(m K)")
        ax.set_title("Model predictions only - not measurements")
        fig.colorbar(sc, label="silica-fume share of silica")
        ax.legend(fontsize=8)
        fig.tight_layout()
        fig.savefig(out / "pareto.png", dpi=130)
    except Exception as exc:
        print("plot skipped:", exc)
    return rows, front


if __name__ == "__main__":
    rows, front = main()
    print(len(rows), "combinations;", sum(r["passes_008_A"] for r in rows), "pass 0.08 (model A);",
          sum(r["passes_008_conservative"] for r in rows), "pass conservatively")
    print("Pareto front (k816_A vs cost):")
    for r in front:
        print({k: r[k] for k in ("x_sf", "nano", "opacifier", "w_opacifier", "rho", "k816_A", "k816_low", "k816_high",
                                 "k816_conservative", "k_wall_816_to_60", "T2_shrink_C", "cost_usd_per_L",
                                 "usd_per_m2_per_RSI_at_816")})

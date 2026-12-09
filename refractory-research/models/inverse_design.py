"""Inverse design at the 816 C mean-temperature target: which (pore size, density,
extinction, solid amplitude) combinations can meet k < 0.08 W/mK (and tighter levels)?

Output: results/inverse_design_maxpore.csv - the largest mono-modal pore diameter that
still meets each k level - and results/inverse_design_map.png.
The solid amplitude A (W/mK at 300 kg/m3, 300 K, exponent alpha = 1.8) is scanned over a
range because it is the least well-determined input; nothing is tuned to reach a target.
"""
from __future__ import annotations

import csv
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from models import air, gas, radiation, solid  # noqa: E402

OUT = Path(__file__).resolve().parents[1] / "results"
T = 1089.15
RHO_S = 2250.0


def k_total(D, rho, e_r, A, alpha_acc=1.0, alpha_s=1.8):
    por = 1 - rho / RHO_S
    return (solid.k_solid_powerlaw(rho, T, A, alpha_s) + por * float(gas.k_gas_pore(T, D, alpha_acc))
            + float(radiation.k_rad_rosseland(T, e_r, rho)))


def max_pore(rho, e_r, A, level, alpha_acc=1.0):
    ds = np.geomspace(5e-9, 1e-3, 600)
    ks = np.array([k_total(d, rho, e_r, A, alpha_acc) for d in ds])
    ok = ds[ks < level]
    return float(ok.max()) if ok.size else float("nan")


def main():
    OUT.mkdir(exist_ok=True)
    rows = []
    for rho in (200, 250, 300, 350, 400, 500, 600, 800):
        for e_r in (5, 15, 30, 50, 80, 120):
            for A in (0.004, 0.008, 0.015, 0.025):
                for level in (0.08, 0.06, 0.04):
                    for acc in (1.0, 0.5):
                        d = max_pore(rho, e_r, A, level, acc)
                        rows.append(dict(T_K=T, rho=rho, e_R=e_r, A_solid=A, accommodation=acc, k_level=level,
                                         max_pore_um=("" if np.isnan(d) else round(d * 1e6, 4)),
                                         k_solid=round(solid.k_solid_powerlaw(rho, T, A, 1.8), 4),
                                         k_rad=round(float(radiation.k_rad_rosseland(T, e_r, rho)), 4)))
    with open(OUT / "inverse_design_maxpore.csv", "w", newline="") as fh:
        wr = csv.DictWriter(fh, fieldnames=list(rows[0]))
        wr.writeheader()
        wr.writerows(rows)
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        fig, axes = plt.subplots(1, 2, figsize=(11, 4.2))
        ds = np.geomspace(2e-8, 1e-4, 200)
        for ax, e_r in zip(axes, (15, 60)):
            for rho, A in ((300, 0.008), (400, 0.008), (400, 0.015), (600, 0.015)):
                ax.semilogx(ds * 1e6, [k_total(d, rho, e_r, A) for d in ds],
                            label=f"rho={rho}, A={A}")
            ax.axhline(0.08, color="k", ls="--", lw=0.8)
            ax.axhline(float(air.conductivity(T)), color="grey", ls=":", lw=0.8)
            ax.set_xlabel("pore diameter (um)")
            ax.set_ylabel("k at 816 C mean (W/mK)")
            ax.set_title(f"Rosseland extinction e_R = {e_r} m2/kg")
            ax.set_ylim(0, 0.2)
            ax.legend(fontsize=7)
        fig.tight_layout()
        fig.savefig(OUT / "inverse_design_map.png", dpi=130)
    except Exception as exc:  # plotting is optional
        print("plot skipped:", exc)
    return rows


if __name__ == "__main__":
    rows = main()
    print("max pore (um) for k<0.08 at 1089 K, accommodation 1.0:")
    print("rho  e_R  " + "  ".join(f"A={a}" for a in (0.004, 0.008, 0.015, 0.025)))
    for rho in (250, 350, 500, 800):
        for e_r in (5, 15, 30, 50, 120):
            vals = [next(r["max_pore_um"] for r in rows if r["rho"] == rho and r["e_R"] == e_r and r["A_solid"] == A
                         and r["k_level"] == 0.08 and r["accommodation"] == 1.0) for A in (0.004, 0.008, 0.015, 0.025)]
            print(rho, e_r, vals)

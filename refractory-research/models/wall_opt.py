"""Cheapest wall that holds heat loss to a target with every fume-bearing layer kept <= 600 C.

Run: python3 -m models.wall_opt  ->  results/wall_optimum.csv
Hot face 816 C, room 25 C.  Target flux 600 W/m2 (about 0.6x a 114 mm K-23 firebrick wall).
Hot layer: P1z (fumed silica + zircon) or 128 kg/m3 fibre blanket.  Core: S2 block or S3
tamped fill, both with the x1.39 patent-anchored factor (E03 unfired upper bound), or T1 at its
central model value.  The 600 C limit is a SCREENING ASSUMPTION: a patent (E03) reports fume bodies
conducting 1.3-1.6x more after firing at 700 C, and no data exist for lower temperatures.  Costs are raw ingredients (project
scale) or the retail blanket price.  Model predictions only.
"""
from __future__ import annotations

import csv
import sys
import warnings
from pathlib import Path

from scipy.optimize import brentq

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from models import analysis, wall  # noqa: E402
from models.analysis import E03_UNFIRED  # noqa: E402

warnings.filterwarnings("ignore", message="The occurrence of roundoff error")
ROOT = Path(__file__).resolve().parents[1]
C = 273.15
Q_TARGET = 600.0
FUME_LIMIT_C = 600.0


def cost_L(cid):
    return next(r for r in analysis.k_table() if r["id"] == cid)["cost_usd_per_L_project"]


def main():
    ctrl = {lab.split(" (")[0]: (analysis.ctrl_k(tab), usd) for lab, tab, _, usd, _ in analysis.CONTROLS}
    hot_opts = {"P1z fumed-silica/zircon tile": (analysis.kfun("P1z"), cost_L("P1z")),
                "fibre blanket 128": ctrl["RCF blanket 128 kg/m3"]}
    core_opts = {"S2 all-fume block (x1.39)": (analysis.kfun("S2", scale=E03_UNFIRED[1]), cost_L("S2")),
                 "S3 tamped fume fill (x1.39)": (analysis.kfun("S3", scale=E03_UNFIRED[1]), cost_L("S3")),
                 "T1 tri-modal tile": (analysis.kfun("T1"), cost_L("T1"))}
    rows = []
    for hn, (hk, hc) in hot_opts.items():
        for cn, (ck, cc) in core_opts.items():
            for th in (0.0, 0.013, 0.019, 0.025, 0.038, 0.050, 0.064, 0.076):
                def flux(tc):
                    layers = ([wall.Layer("hot", th, hk)] if th > 0 else []) + [wall.Layer("core", tc, ck)]
                    return wall.solve_wall(layers, 816 + C)
                try:
                    tc = brentq(lambda t: flux(t)["q_W_m2"] - Q_TARGET, 0.01, 0.4, xtol=1e-4)
                except ValueError:
                    continue
                res = flux(tc)
                t_if = res["interface_T_K"][1 if th > 0 else 0] - C
                usd_m2 = 1000 * (th * hc + tc * cc)
                ok = t_if <= FUME_LIMIT_C   # T1 is 57 % fume by silica share, so the same screening limit applies
                rows.append(dict(hot_layer=hn if th > 0 else "none", hot_mm=round(th * 1000), core=cn, core_mm=round(tc * 1000),
                                 total_mm=round((th + tc) * 1000), core_hot_side_C=round(t_if), usd_per_m2=round(usd_m2, 0),
                                 fume_within_600C=bool(t_if <= FUME_LIMIT_C), acceptable=bool(ok)))
    # single-material references at the same flux
    for name, (kf, usd) in {"K-23 firebrick": ctrl["Insulating firebrick K-23"], "fibre blanket 128": ctrl["RCF blanket 128 kg/m3"],
                            "loose perlite 128": ctrl["Loose expanded perlite 128 kg/m3"],
                            "P1z fumed-silica/zircon tile": (analysis.kfun("P1z"), cost_L("P1z"))}.items():
        tc = brentq(lambda t: wall.solve_wall([wall.Layer("x", t, kf)], 816 + C)["q_W_m2"] - Q_TARGET, 0.01, 1.0, xtol=1e-4)
        rows.append(dict(hot_layer="none", hot_mm=0, core=name + " (single material)", core_mm=round(tc * 1000), total_mm=round(tc * 1000),
                         core_hot_side_C=816, usd_per_m2=round(1000 * tc * usd, 0), fume_within_600C="n/a", acceptable=True))
    seen, uniq = set(), []
    for r in rows:
        key = (r["hot_layer"], r["hot_mm"], r["core"])
        if key not in seen:
            seen.add(key)
            uniq.append(r)
    uniq.sort(key=lambda r: (not r["acceptable"], r["usd_per_m2"]))
    with open(ROOT / "results" / "wall_optimum.csv", "w", newline="") as fh:
        wr = csv.DictWriter(fh, fieldnames=list(uniq[0]))
        wr.writeheader()
        wr.writerows(uniq)
    return uniq


if __name__ == "__main__":
    for r in main():
        if r["acceptable"]:
            print(r["hot_mm"], r["hot_layer"], "+", r["core_mm"], r["core"], "| total mm", r["total_mm"], "| fume side C",
                  r["core_hot_side_C"], "| $/m2", r["usd_per_m2"])

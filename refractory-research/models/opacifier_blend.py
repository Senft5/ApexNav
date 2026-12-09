"""Do opacifier blends beat single opacifiers?  The Rosseland mean is a harmonic spectral
mean, so two opacifiers that cover different spectral windows can be super-additive.

Run: python3 -m models.opacifier_blend  ->  results/opacifier_blend.csv
Matrix: candidate T1 silica blend (40 SF / 30 FS), 3 % fibre, 2 % lime, 400 kg/m3, 25 wt %
total opacifier split between two species.  Model predictions only; optical constants are
room-temperature data (zircon assumed n = 1.92, k = 0; hematite modelled as a pure scatterer).
"""
from __future__ import annotations

import csv
import itertools
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from models.body import Mix  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
T = 816 + 273.15
SPECIES = {  # id -> candidate d50 values (um) that are plausibly obtainable
    "ZR": (1.5, 3.0), "FE": (1.0, 2.0), "SC": (3.0, 5.0), "RU": (2.0, 5.0),
}


def k_blend(a, da, b, db, share_a, total=0.25):
    fr = {"SF": 0.40, "FS": 0.30, "GF": 0.03, "CH": 0.02}
    wa, wb = total * share_a, total * (1 - share_a)
    for i, w in ((a, wa), (b, wb)):
        if w > 1e-9:
            fr[i] = fr.get(i, 0.0) + w
    m = Mix(fr, 400, opacifier_d50={a: da, b: db})
    p = m.parts(T)
    return p["total"], p["rad"], m.e_rosseland(T), m.cost_per_L()


def main():
    rows = []
    for (a, das), (b, dbs) in itertools.combinations(SPECIES.items(), 2):
        for da in das:
            for db in dbs:
                ka = k_blend(a, da, b, db, 1.0)
                kb = k_blend(a, da, b, db, 0.0)
                best = min(((s, k_blend(a, da, b, db, s)) for s in (0.25, 0.5, 0.75)), key=lambda x: x[1][0])
                s, (k, rad, e, cost) = best
                rows.append(dict(a=a, d50_a_um=da, b=b, d50_b_um=db, k816_a_only=round(ka[0], 4), k816_b_only=round(kb[0], 4),
                                 best_share_a=s, k816_blend=round(k, 4), e_rosseland_blend=round(e, 1),
                                 gain_vs_best_single_pct=round(100 * (min(ka[0], kb[0]) - k) / min(ka[0], kb[0]), 1),
                                 cost_usd_per_L=round(cost, 2)))
    rows.sort(key=lambda r: r["k816_blend"])
    with open(ROOT / "results" / "opacifier_blend.csv", "w", newline="") as fh:
        wr = csv.DictWriter(fh, fieldnames=list(rows[0]))
        wr.writeheader()
        wr.writerows(rows)
    return rows


if __name__ == "__main__":
    rows = main()
    for r in rows[:8]:
        print(r)
    print("max synergy:", max(rows, key=lambda r: r["gain_vs_best_single_pct"]))

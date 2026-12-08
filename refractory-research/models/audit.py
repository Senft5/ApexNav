"""Adversarial audit: one-at-a-time and worst-case sensitivity of the leading candidates.

Run: python3 -m models.audit   ->  results/audit_sensitivity.csv
Each perturbation is an assumption that could plausibly be wrong; the question asked is
"does the 0.08 W/(m K) verdict at 816 C survive?".  All values are model predictions.
"""
from __future__ import annotations

import csv
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from models.analysis import CANDS  # noqa: E402
from models.body import Mix  # noqa: E402
from models.candidates import E44_ANCHOR  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
T = 816 + 273.15
OPAC = ("ZR", "FE", "SC")


def base(c, **kw):
    return Mix(dict(c["mix"]), kw.pop("rho", c["rho"]), neck_factor=kw.pop("neck", c.get("neck", 1.0)), **kw)


def cases(c):
    op = next(i for i in c["mix"] if i in OPAC)
    fine = {"ZR": 0.7, "FE": 0.3, "SC": 10.0}[op]     # badly sized opacifier actually delivered
    best = {"ZR": 2.5, "FE": 2.0, "SC": 2.5}[op]
    out = {
        "baseline (variant A, efficiency 0.75)": base(c).k(T),
        "variant B gas-coupling form": base(c).k(T, "B"),
        "opacifier efficiency 0.5 (agglomerated)": base(c).k(T, efficiency=0.5),
        "opacifier efficiency 1.0": base(c).k(T, efficiency=1.0),
        f"opacifier badly sized ({op} d50 {fine} um)": base(c, opacifier_d50={op: fine}).k(T),
        f"opacifier ideally sized ({op} d50 {best} um)": base(c, opacifier_d50={op: best}).k(T),
        "density -15 %": base(c, rho=0.85 * c["rho"]).k(T),
        "density +15 %": base(c, rho=1.15 * c["rho"]).k(T),
        "bond necks double solid conduction": base(c, neck=2 * c.get("neck", 1.0)).k(T),
        "thermal accommodation 0.4 instead of 1": base(c).k(T, accommodation=0.4),
    }
    if "SF" in c["mix"]:
        out["silica fume BET 12 m2/g, d 0.25 um (coarse fume)"] = base(c, bet_override={"SF": 12}, sf_d_um=0.25).k(T)
        out["silica fume BET 28 m2/g, d 0.10 um (fine fume)"] = base(c, bet_override={"SF": 28}, sf_d_um=0.10).k(T)
        out["E44 anchor (x1.23, fume-majority optimism seen in validation)"] = base(c).k(T) * E44_ANCHOR
    worst = base(c, opacifier_d50={op: fine}, neck=2 * c.get("neck", 1.0),
                 bet_override={"SF": 12} if "SF" in c["mix"] else None, sf_d_um=0.25).k(T, "B", efficiency=0.5)
    out["WORST CASE: variant B + efficiency 0.5 + badly sized + necks x2 + coarse fume"] = worst
    return out


def main():
    rows = []
    for c in CANDS:
        if c["id"] not in ("P1", "P1z", "P1f", "T1", "T2", "S2", "S3"):
            continue
        for label, k in cases(c).items():
            rows.append(dict(candidate=c["id"], case=label, k816_W_mK=round(k, 4), below_0p08=bool(k < 0.08)))
    with open(ROOT / "results" / "audit_sensitivity.csv", "w", newline="") as fh:
        wr = csv.DictWriter(fh, fieldnames=list(rows[0]))
        wr.writeheader()
        wr.writerows(rows)
    return rows


if __name__ == "__main__":
    rows = main()
    cur = None
    for r in rows:
        if r["candidate"] != cur:
            cur = r["candidate"]
            print("==", cur)
        print(f"   {r['case'][:70]:70s} {r['k816_W_mK']:.4f} {'' if r['below_0p08'] else 'FAIL'}")

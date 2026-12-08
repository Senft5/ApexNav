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
from models.analysis import CANDS, E03_FIRED_700C, E03_UNFIRED, sf_share  # noqa: E402
from models.body import Mix  # noqa: E402
from models.candidates import E44_ANCHOR  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
T = 816 + 273.15
OPAC = ("ZR", "FE", "SC")


def base(c, **kw):
    return Mix(dict(c["mix"]), kw.pop("rho", c["rho"]), neck_factor=kw.pop("neck", c.get("neck", 1.0)), **kw)


def cases(c):
    op = next(i for i in c["mix"] if i in OPAC)
    best = {"ZR": 2.5, "FE": 2.0, "SC": 2.5}[op]
    fume_major = sf_share(c) >= 0.5
    anchor = E44_ANCHOR if fume_major else 1.0
    out = {
        "baseline (variant A, efficiency 0.75)": base(c).k(T),
        "variant B gas-coupling form": base(c).k(T, "B"),
        "opacifier efficiency 0.5 (agglomerated)": base(c).k(T, efficiency=0.5),
        "opacifier efficiency 1.0": base(c).k(T, efficiency=1.0),
        f"opacifier too fine ({op} d50 0.3 um, pigment grade)": base(c, opacifier_d50={op: 0.3}).k(T),
        f"opacifier fine ({op} d50 0.7 um)": base(c, opacifier_d50={op: 0.7}).k(T),
        f"opacifier too coarse ({op} d50 10 um)": base(c, opacifier_d50={op: 10.0}).k(T),
        f"opacifier ideally sized ({op} d50 {best} um)": base(c, opacifier_d50={op: best}).k(T),
        "density -15 %": base(c, rho=0.85 * c["rho"]).k(T),
        "density +15 %": base(c, rho=1.15 * c["rho"]).k(T),
        "bond necks x2 solid conduction": base(c, neck=2 * c.get("neck", 1.0)).k(T),
        "bond necks x3 solid conduction": base(c, neck=3 * c.get("neck", 1.0)).k(T),
        "bond necks x5 solid conduction (decision D7 estimate for 0.5 vol % binder at contacts)": base(c, neck=5 * c.get("neck", 1.0)).k(T),
        "thermal accommodation 0.4 instead of 1 (favourable)": base(c).k(T, accommodation=0.4),
    }
    if "SF" in c["mix"]:
        out["silica fume BET 12 m2/g, d 0.25 um (coarse fume)"] = base(c, bet_override={"SF": 12}, sf_d_um=0.25).k(T)
        out["silica fume BET 28 m2/g, d 0.10 um (fine fume)"] = base(c, bet_override={"SF": 28}, sf_d_um=0.10).k(T)
    if fume_major:
        out["x1.23 (E44 patent anchor for fume-majority bodies)"] = base(c).k(T) * E44_ANCHOR
        out["x1.23 AND opacifier efficiency 0.5"] = base(c).k(T, efficiency=0.5) * E44_ANCHOR
        out["x1.23 AND bond necks x2"] = base(c, neck=2 * c.get("neck", 1.0)).k(T) * E44_ANCHOR
    if sf_share(c) >= 0.9:
        out["x1.14-1.39 (E03 patent anchor, unfired all-fume bodies): upper"] = base(c).k(T) * E03_UNFIRED[1]
        out["x1.59-1.87 (E03 patent anchor, after firing at 700 C): lower"] = base(c).k(T) * E03_FIRED_700C[0]
        out["x1.59-1.87 (E03 patent anchor, after firing at 700 C): upper"] = base(c).k(T) * E03_FIRED_700C[1]
    worst = base(c, opacifier_d50={op: 0.7}, neck=2 * c.get("neck", 1.0),
                 bet_override={"SF": 12} if "SF" in c["mix"] else None, sf_d_um=0.25).k(T, "B", efficiency=0.5) * anchor
    out["WORST CASE: variant B + efficiency 0.5 + fine opacifier 0.7 um + necks x2 + coarse fume + anchor"] = worst
    return out


def e44_extrapolation():
    """Measured-anchored estimate: patent value 0.0851 at 800 C (E44 Ex5: 21 % 14 nm + 63 % 150 nm silica +
    16 % zircon 1 um, 580 kg/m3) plus the MODELLED change from better opacification at equal density."""
    t = 1073.15
    ref = Mix({"FS": 0.21, "SF": 0.63, "ZR": 0.16}, 580, opacifier_d50={"ZR": 1.0}, bet_override={"FS": 195, "SF": 18})
    rows = []
    for label, mix, d in (("32 % zircon 1.5 um", {"FS": 0.17, "SF": 0.51, "ZR": 0.32}, {"ZR": 1.5}),
                          ("32 % zircon 2.5 um", {"FS": 0.17, "SF": 0.51, "ZR": 0.32}, {"ZR": 2.5}),
                          ("30 % iron oxide 2 um", {"FS": 0.175, "SF": 0.525, "FE": 0.30}, {"FE": 2.0}),
                          ("25 % SiC 3 um", {"FS": 0.19, "SF": 0.56, "SC": 0.25}, {"SC": 3.0})):
        m = Mix(mix, 580, opacifier_d50=d, bet_override={"FS": 195, "SF": 18})
        dk = m.k(t) - ref.k(t)
        rows.append(dict(candidate="E44-anchored", case=f"0.0851 (patent, 800 C) + modelled change for {label} at 580 kg/m3",
                         k816_W_mK=round(0.0851 + dk, 4), below_0p08=bool(0.0851 + dk < 0.08)))
    return rows


def main():
    rows = []
    for c in CANDS:
        if c["id"] not in ("P1", "P1z", "P1f", "T1", "T2", "S2", "S3"):
            continue
        for label, k in cases(c).items():
            rows.append(dict(candidate=c["id"], case=label, k816_W_mK=round(k, 4), below_0p08=bool(k < 0.08)))
    rows += e44_extrapolation()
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
        print(f"   {r['case'][:92]:92s} {r['k816_W_mK']:.4f} {'' if r['below_0p08'] else 'FAIL'}")

"""Held-out validation of models/body.py against bodies NOT used in calibration.

Sources (see research/notes): Asahi Kasei E44 Example 5 (nano + 150 nm silica + zircon,
GHP); Wacker E08 Example 12 (63 % ferrosilicon fume blend + ilmenite); Jo et al. 2016
(A39/G19, GHP, fumed silica + 4.4 um SiC + glass fibre; density not reported -> ASSUMED
350 kg/m3); Lian 2018 (A40; 60/20/20 Aerosil 300 / glass fibre / SiC 3.3 um, 405 kg/m3).
Patent examples are assertions by the applicant, not independent measurements.
"""
from __future__ import annotations

import csv
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from models.body import Mix  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
C = 273.15
CASES = [
    # label, Mix, [(T_C, k_reported)], note
    ("E44 Ex5: 21% 14nm + 63% 150nm silica + 16% zircon 1um, 580 kg/m3 (patent, GHP)",
     Mix({"FS": 0.21, "SF": 0.63, "ZR": 0.16}, 580, opacifier_d50={"ZR": 1.0}, bet_override={"FS": 195, "SF": 18}),
     [(30, 0.0275), (800, 0.0851)], "patent example"),
    ("E08 Ex12: 63% FeSi fume + 17.8% pyrogenic + 9.2% ilmenite + 10% fibre, 380 kg/m3 (patent)",
     Mix({"SF": 0.63, "FS": 0.178, "FE": 0.092, "GF": 0.10}, 380, opacifier_d50={"FE": 2.0}, bet_override={"SF": 15}),
     [(300, 0.039)], "patent example: 45.4 g fume + 19.4 g co-agglomerate (pyrogenic silica with ~34 % ilmenite) + 7.2 g fibre, "
     "as read in research/notes/E_prior_art.md; an alternative reading with 31 % ilmenite gives 0.0376 (-3.6 %); "
     "ilmenite represented by hematite optics (ASSUMPTION); body heated 2 h at 750 C"),
    ("Jo 2016 s1: 82.67 FS(312) / 12.67 SiC 4.4um / 4.67 glass fibre (GHP; rho ASSUMED 350)",
     Mix({"FS": 0.8267, "SC": 0.1267, "GF": 0.0466}, 350, opacifier_d50={"SC": 4.4}, bet_override={"FS": 312}),
     [(400, 0.028), (600, 0.026)], "measured, density assumed"),
    ("Jo 2016 s2: 80 / 10 / 10",
     Mix({"FS": 0.80, "SC": 0.10, "GF": 0.10}, 350, opacifier_d50={"SC": 4.4}, bet_override={"FS": 312}),
     [(400, 0.034), (600, 0.041)], "measured, density assumed"),
    ("Jo 2016 s3: 82.67 / 4.67 / 12.67",
     Mix({"FS": 0.8267, "SC": 0.0467, "GF": 0.1266}, 350, opacifier_d50={"SC": 4.4}, bet_override={"FS": 312}),
     [(400, 0.039), (600, 0.056)], "measured, density assumed"),
    ("Jo 2016 s4: 80 / 2 / 18",
     Mix({"FS": 0.80, "SC": 0.02, "GF": 0.18}, 350, opacifier_d50={"SC": 4.4}, bet_override={"FS": 312}),
     [(400, 0.046), (600, 0.075)], "measured, density assumed"),
    ("Jo 2016 s5: 96 / 2 / 2",
     Mix({"FS": 0.96, "SC": 0.02, "GF": 0.02}, 350, opacifier_d50={"SC": 4.4}, bet_override={"FS": 312}),
     [(400, 0.054), (600, 0.092)], "measured, density assumed"),
    ("Lian 2018: 60 Aerosil300 / 20 SiC 3.3um / 20 glass fibre, 405 kg/m3",
     Mix({"FS": 0.60, "SC": 0.20, "GF": 0.20}, 405, opacifier_d50={"SC": 3.3}, bet_override={"FS": 300}),
     [(600, 0.031)], "measured (cyclic heat method); reported as upper bound '<0.031' 100-600 C"),
    ("NIST SRM candidate board (D04 Eq.1): 60 fumed silica / 35 ilmenite / 5 fibre, 301 kg/m3, 83.6 kPa",
     Mix({"FS": 0.60, "FE": 0.35, "GF": 0.05}, 301, opacifier_d50={"FE": 2.0}, pressure=83600.0),
     [(76.85, 0.02011), (226.85, 0.02208), (326.85, 0.02411), (426.85, 0.02686)],
     "measured (guarded hot plate, NIST); correlation evaluated inside its fitted range 321-723 K; "
     "ilmenite represented by 2 um hematite optics (ASSUMPTION)"),
    ("Min-K TE-1400 (D22 Table 3): 83.9 SiO2 / 15.8 TiO2, 320 kg/m3, ASTM C518",
     Mix({"FS": 0.84, "RU": 0.16}, 320, opacifier_d50={"RU": 1.0}),
     [(26.85, 0.025), (100, 0.027), (200, 0.029)],
     "measured (Teledyne 1979); TiO2 size ASSUMED 1 um; 20 C point evaluated at 300 K"),
]


def main():
    rows = []
    for label, mix, pts, note in CASES:
        for t_c, k_rep in pts:
            lo, mid, hi = mix.k_range(t_c + C)
            pa = mix.parts(t_c + C, "A")
            rows.append(dict(case=label, T_C=t_c, k_reported=k_rep, k_model_A=round(mid, 4),
                             k_model_low=round(lo, 4), k_model_high=round(hi, 4),
                             err_pct_A=round(100 * (mid - k_rep) / k_rep, 1),
                             within_envelope=bool(lo <= k_rep <= hi),
                             solid=round(pa["solid"], 4), gas=round(pa["gas"], 4), rad=round(pa["rad"], 4),
                             D_h_nm=round(mix.d_hydraulic * 1e9, 1), note=note))
    with open(ROOT / "results" / "validation_heldout.csv", "w", newline="") as fh:
        wr = csv.DictWriter(fh, fieldnames=list(rows[0]))
        wr.writeheader()
        wr.writerows(rows)
    err = np.array([r["err_pct_A"] for r in rows])
    summary = dict(n=len(rows), mean_abs_err_pct=float(np.mean(np.abs(err))), bias_pct=float(err.mean()),
                   within_envelope=int(sum(r["within_envelope"] for r in rows)))
    return rows, summary


if __name__ == "__main__":
    rows, summary = main()
    for r in rows:
        print(f"{r['case'][:62]:62s} T={r['T_C']:6.1f} rep={r['k_reported']:.4f} A={r['k_model_A']:.4f} "
              f"[{r['k_model_low']:.4f},{r['k_model_high']:.4f}] err={r['err_pct_A']:+6.1f}% s/g/r={r['solid']}/{r['gas']}/{r['rad']}")
    print(summary)

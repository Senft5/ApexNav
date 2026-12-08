"""Calibrate the additive k(T) model on commercial fumed-silica microporous boards and
test it on held-out products.

Calibration set (vendor datasheets, mean-temperature basis, ISO 8302 / ASTM C177):
    Promat MICROTHERM PANEL-1000R (240 kg/m3), PROMALIGHT-1000X (280), PROMALIGHT-1000R (320)
Held-out: Morgan WDS Ultra (230), WDS Nextra (275), Promat MICROTHERM MPS (320),
    SLATTED-1000R (240), Min-K TE1400 (320), Excelblok ST (320), AEROGUARD 220.
Free parameters (shared): A_solid [W/mK at 300 kg/m3, 300 K], pore-size factor c_D
    (D = c_D * hydraulic diameter from density and an assumed 200 m2/g fumed-silica
    surface diluted by opacifier), Rosseland extinction e_R (one value, grey, shared).
Fixed assumptions: alpha_solid = 1.8, accommodation = 1, s_T = 0.45, true density 2400
    kg/m3 (silica + ~25 wt% opacifier), BET_mix = 150 m2/g.
Vendor data are claims, not independent measurements; the fit shows whether a physically
sensible parameter set reproduces them, and how well-determined each parameter is.
"""
from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import least_squares

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from models import gas, radiation, solid  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "measurements.csv"
RHO_SOLID = 2400.0
BET_MIX = 150e3
ALPHA_S = 1.8

CAL = ["Promat MICROTHERM PANEL-1000R", "Promat PROMALIGHT-1000X (SiC opacified)",
       "Promat PROMALIGHT-1000R (no SiC; rutile per SDS A13)"]
HOLD = ["Morgan WDS Ultra Board", "Morgan WDS Nextra Board", "Promat MICROTHERM MPS",
        "Promat MICROTHERM SLATTED-1000R", "Morgan Min-K TE 1400",
        "ThermoDyne/Unifrax Excelblok ST", "Promat AEROGUARD 220 kg/m3",
        "Promat AEROGUARD 160 kg/m3", "Morgan WDS Shape"]


def load(samples):
    out = []
    with open(DATA, newline="") as fh:
        for r in csv.DictReader(fh):
            if r["sample"] in samples:
                try:
                    rho = float(r["density_kg_m3"].split()[0].lstrip("<>"))
                except ValueError:
                    continue
                out.append((r["sample"], rho, float(r["T_C"]) + 273.15, float(r["k_W_mK"])))
    return out


def model(rho, T, A, c_D, e_R, accommodation=1.0, s_T=0.45):
    por = 1.0 - rho / RHO_SOLID
    D = c_D * gas.hydraulic_pore_diameter(rho, RHO_SOLID, BET_MIX)
    ks = solid.k_solid_powerlaw(rho, T, A, ALPHA_S, 300.0, s_T)
    kg = por * float(gas.k_gas_pore(T, D, accommodation))
    kr = float(radiation.k_rad_rosseland(T, e_R, rho))
    return ks, kg, kr


def fit(data, **fixed):
    def resid(p):
        return [sum(model(rho, T, *p, **fixed)) - k for _, rho, T, k in data]

    sol = least_squares(resid, x0=[0.008, 1.0, 50.0], bounds=([1e-4, 0.05, 3.0], [0.05, 30.0, 500.0]))
    J = sol.jac
    dof = max(len(data) - 3, 1)
    s2 = float(np.sum(sol.fun ** 2) / dof)
    cov = s2 * np.linalg.inv(J.T @ J)
    return sol.x, np.sqrt(np.diag(cov)), float(np.sqrt(np.mean(sol.fun ** 2))), cov


def main():
    cal = [d for d in load(CAL) if 373 <= d[2] <= 1100]
    hold = [d for d in load(HOLD) if 373 <= d[2] <= 1150]
    p, se, rmse, cov = fit(cal)
    corr = cov / np.outer(se, se)
    report = {"calibration_points": len(cal), "params": {"A_solid": p[0], "c_D": p[1], "e_R": p[2]},
              "std_err": {"A_solid": se[0], "c_D": se[1], "e_R": se[2]}, "rmse_cal_W_mK": rmse,
              "param_correlation": corr.round(3).tolist(), "assumption_scans": {}}
    # sensitivity of the fit to the fixed assumptions
    for label, kw in (("accommodation=0.5", dict(accommodation=0.5)), ("s_T=0.3", dict(s_T=0.3)),
                      ("s_T=0.6", dict(s_T=0.6))):
        q, _, r, _ = fit(cal, **kw)
        report["assumption_scans"][label] = {"A_solid": q[0], "c_D": q[1], "e_R": q[2], "rmse": r}
    rows = []
    for name, rho, T, k in cal + hold:
        ks, kg, kr = model(rho, T, *p)
        rows.append(dict(set="cal" if name in CAL else "holdout", sample=name, rho=rho, T_C=round(T - 273.15, 1),
                         k_meas=k, k_model=round(ks + kg + kr, 4), k_solid=round(ks, 4), k_gas=round(kg, 4),
                         k_rad=round(kr, 4), err_pct=round(100 * (ks + kg + kr - k) / k, 1)))
    he = np.array([r["k_model"] - r["k_meas"] for r in rows if r["set"] == "holdout"])
    report["holdout_points"] = int(he.size)
    report["rmse_holdout_W_mK"] = float(np.sqrt(np.mean(he ** 2))) if he.size else None
    report["holdout_bias_W_mK"] = float(he.mean()) if he.size else None
    (ROOT / "results").mkdir(exist_ok=True)
    with open(ROOT / "results" / "calibration_fit.csv", "w", newline="") as fh:
        wr = csv.DictWriter(fh, fieldnames=list(rows[0]))
        wr.writeheader()
        wr.writerows(rows)
    with open(ROOT / "results" / "calibration_report.json", "w") as fh:
        json.dump(report, fh, indent=2)
    return report, rows


if __name__ == "__main__":
    rep, rows = main()
    print(json.dumps(rep, indent=2))
    for r in rows:
        print(r)

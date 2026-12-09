"""Named candidates: k(T) with envelopes, sintering stability, wall systems, cost.

Run:  python3 -m models.analysis
Writes results/candidate_kT.csv, results/stability_sinter.csv, results/wall_systems.csv,
results/cost_per_resistance.csv and data/candidates.csv (accepted AND rejected candidates).
Every k value here is a MODEL PREDICTION unless the row says "vendor" or "measured".
"""
from __future__ import annotations

import csv
import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from models import sinter, wall  # noqa: E402
from models.body import Mix  # noqa: E402
from models.candidates import E44_ANCHOR, T25, rho_min  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
C = 273.15
TEMPS_C = (25, 200, 400, 600, 700, 816)
# Patent anchor for (nearly) all-fume bodies: Microtherm E03 Tables 1-2, fume bodies at 600-700 kg/m3
# (compositions not in our notes): 0.064-0.078 W/mK at 400 C unfired and 0.089-0.105 after firing at
# 700 C.  Our S2 (600 kg/m3) models at 0.0561 at 400 C, so reported/model = 1.14-1.39 unfired and
# 1.59-1.87 after 700 C.  Applied (as a ratio, ASSUMED temperature-independent) to bodies whose silica
# is >= 90 % fume.  Applicant data for lower-purity ferrosilicon dust; not independent measurements.
E03_UNFIRED = (0.064 / 0.0561, 0.078 / 0.0561)
E03_FIRED_700C = (0.089 / 0.0561, 0.105 / 0.0561)

# ----------------------------------------------------------------------------------------
# Candidate definitions.  granule_factor multiplies k for loose/crushed-granule forms; it is
# anchored on vendor data at 800 C: FREEFLOW-1000R granules 0.064 vs board 0.034-0.039
# (A01 vs A-series boards) => 1.6-1.9; WDS Granulate 0.058 vs WDS Ultra 0.044 => 1.3.
# ----------------------------------------------------------------------------------------
CANDS = [
    dict(id="P1", name="Dry-pressed fumed silica + SiC '1000' + fibre tile", form="dry-pressed tile / quilted pouch",
         mix={"FS": 0.75, "SC": 0.22, "GF": 0.03}, rho=300, novelty="none (known microporous art: E08, D33, D01)"),
    dict(id="P1z", name="Dry-pressed fumed silica + zircon + fibre tile", form="dry-pressed tile",
         mix={"FS": 0.62, "ZR": 0.35, "GF": 0.03}, rho=320, novelty="none (D33-D35)"),
    dict(id="P1f", name="Dry-pressed fumed silica + red iron oxide + fibre tile", form="dry-pressed tile",
         mix={"FS": 0.67, "FE": 0.30, "GF": 0.03}, rho=320, novelty="none (D34/D35 list iron oxide)"),
    dict(id="T1", name="Tri-modal 40 SF / 30 FS / 25 zircon / 3 fibre / 2 lime, vapour-cured", form="dry-pressed tile, humid-cured",
         mix={"SF": 0.40, "FS": 0.30, "ZR": 0.25, "GF": 0.03, "CH": 0.02}, rho=400,
         novelty="partial: fume blends (E08 Ex12, E44) and humid lime cure of <=50 nm silica (E13) are each disclosed; the combination with >50 nm fume was not found"),
    dict(id="T2", name="Tri-modal 55 SF / 18 FS / 22 red iron oxide / 3 fibre / 2 lime, vapour-cured", form="dry-pressed tile, humid-cured",
         mix={"SF": 0.55, "FS": 0.18, "FE": 0.22, "GF": 0.03, "CH": 0.02}, rho=450, novelty="as T1"),
    dict(id="T3", name="Tri-modal 55 SF / 18 FS / 22 SiC '1000' / 3 fibre / 2 lime, vapour-cured", form="dry-pressed tile, humid-cured",
         mix={"SF": 0.55, "FS": 0.18, "SC": 0.22, "GF": 0.03, "CH": 0.02}, rho=450, novelty="as T1"),
    dict(id="S1", name="Fume-majority 70 SF / 5 FS / 20 zircon / 3 fibre / 2 lime", form="dry-pressed or damp-tamped block",
         mix={"SF": 0.70, "FS": 0.05, "ZR": 0.20, "GF": 0.03, "CH": 0.02}, rho=550, novelty="as T1; closest art E44 Ex5 (0.0851 W/mK at 800 C, patent)"),
    dict(id="S2", name="All-fume 73 SF / 22 red iron oxide / 3 fibre / 2 lime (cost leader)", form="dry-pressed or damp-tamped block",
         mix={"SF": 0.73, "FE": 0.22, "GF": 0.03, "CH": 0.02}, rho=600,
         novelty="E03 discloses unfired fume bodies (k only to 400 C); E44 says 100 % 80-320 nm silica could not be moulded soundly"),
    dict(id="S3", name="Loose tamped fill 76 SF / 22 red iron oxide / 2 fibre in a closed cavity", form="tamped loose fill",
         mix={"SF": 0.76, "FE": 0.22, "GF": 0.02}, rho=380, novelty="not searched specifically; fill insulation with fume is generic"),
    dict(id="R1", name="Damp-rammed 'cement-like' 60 SF / 10 FS / 20 zircon / 4 fibre / 6 lime", form="rammed monolith (the homogeneous-cement branch)",
         mix={"SF": 0.60, "FS": 0.10, "ZR": 0.20, "GF": 0.04, "CH": 0.06}, rho=600, neck=2.0,
         novelty="no wet- or damp-formed, cement-set body below 0.08 W/mK at >=600 C was found in the search (E, B)"),
    dict(id="G1", name="Crushed T1 granules (0.3-3 mm) poured and tapped", form="pourable granules",
         mix={"SF": 0.40, "FS": 0.30, "ZR": 0.25, "GF": 0.03, "CH": 0.02}, rho=400, granule=(1.3, 1.6, 1.9), fill_fraction=0.62,
         novelty="none (E22 granules)"),
    dict(id="X1", name="Precipitated silica (retail anti-caking grade) + SiC + fibre", form="dry-pressed tile",
         mix={"PS": 0.75, "SC": 0.22, "GF": 0.03}, rho=300, novelty="none"),
]

# Controls: (label, [(T_C, k)], density, USD/L, source)
CONTROLS = [
    ("Commercial microporous board (Promat PROMALIGHT-1000R, vendor)", [(200, 0.022), (400, 0.024), (600, 0.029), (800, 0.034)], 320, None, "A-series vendor datasheet"),
    ("Microporous granules (Promat FREEFLOW-1000R, vendor)", [(200, 0.026), (400, 0.036), (600, 0.049), (800, 0.064)], 240, None, "A01 vendor"),
    ("RCF blanket 128 kg/m3 (Morgan Cerablanket, vendor)", [(200, 0.05), (400, 0.08), (600, 0.13), (800, 0.19), (1000, 0.27)], 128, 1.17, "A27 vendor; price F (1 in 8 lb blanket $2.75/sq ft)"),
    ("Insulating firebrick K-23 (Morgan, vendor)", [(260, 0.13), (540, 0.17), (815, 0.20), (1100, 0.24)], 513, 2.95, "A23 vendor; price F ($4.90/brick)"),
    ("Calcium silicate board (Promat PROMASIL-1000, vendor)", [(200, 0.075), (400, 0.105), (600, 0.145), (800, 0.175)], 245, None, "A30 vendor"),
    ("Loose expanded perlite 128 kg/m3 (Perlite Institute chart)", [(93, 0.053), (316, 0.092), (538, 0.156), (760, 0.241), (816, 0.264)], 128, 0.19, "A36 digitised; price F (4 cu ft bag)"),
]


def ctrl_k(table):
    ts = np.array([t for t, _ in table], float) + C
    ks = np.array([k for _, k in table], float)
    def f(T):  # linear in T; below the first tabulated point extrapolate linearly to 300 K (stated limitation)
        if T < ts[0]:
            return float(max(ks[0] + (ks[1] - ks[0]) / (ts[1] - ts[0]) * (T - ts[0]), 0.5 * ks[0]))
        return float(np.interp(T, ts, ks))
    return f


def make(c):
    return Mix(dict(c["mix"]), c["rho"], neck_factor=c.get("neck", 1.0))


def k_candidate(c, T, variant="A", efficiency=0.75, which=1):
    m = make(c)
    k = m.k(T, variant, efficiency=efficiency)
    if "granule" in c:
        k *= c["granule"][which]
    return k


def sf_share(c):
    sil = sum(c["mix"].get(i, 0) for i in ("FS", "SF", "PS"))
    return c["mix"].get("SF", 0) / sil


def k_table():
    rows = []
    for c in CANDS:
        m = make(c)
        r = dict(id=c["id"], name=c["name"], form=c["form"], rho_kg_m3=c["rho"], porosity=round(m.porosity, 3),
                 D_h_nm=round(m.d_hydraulic * 1e9), sf_share_of_silica=round(sf_share(c), 2))
        for t in TEMPS_C:
            T = T25 if t == 25 else t + C
            r[f"k{t}"] = round(k_candidate(c, T), 4)
        lo, mid, hi = m.k_range(816 + C)
        g = c.get("granule", (1, 1, 1))
        lo, mid, hi = lo * g[0], mid * g[1], hi * g[2]
        cons = max(hi, mid * E44_ANCHOR) if sf_share(c) >= 0.5 else hi
        all_fume = sf_share(c) >= 0.9
        if all_fume:
            cons = max(cons, mid * E03_UNFIRED[1])
        if c.get("neck"):
            hi_n = Mix(dict(c["mix"]), c["rho"], neck_factor=2 * c["neck"]).k(816 + C, "B", efficiency=0.5)
            cons = max(cons, hi_n)
        pa = m.parts(816 + C)
        r.update(k816_low=round(lo, 4), k816_high=round(hi, 4), k816_conservative=round(cons, 4),
                 solid816=round(pa["solid"], 4), gas816=round(pa["gas"], 4), rad816=round(pa["rad"], 4),
                 e_rosseland_816=round(m.e_rosseland(816 + C), 1),
                 k816_after_700C_service_patent_anchor=(f"{mid * E03_FIRED_700C[0]:.3f}-{mid * E03_FIRED_700C[1]:.3f}" if all_fume else "no data"),
                 verdict_vs_008=("model miss" if mid >= 0.08 else
                                 "model central pass; patent-anchored estimates miss" if all_fume else
                                 "model pass at central and conservative estimates" if cons < 0.08 else
                                 "model pass at central estimate only"),
                 below_min_mouldable_density=bool(c["rho"] < rho_min(sf_share(c)) - 1e-9 and "fill" not in c["form"]),
                 cost_usd_per_L_project=round(m.cost_per_L() * c.get("fill_fraction", 1.0) / c.get("fill_fraction", 1.0), 2),
                 cost_usd_per_L_trial=round(m.cost_per_L("trial"), 2), novelty=c["novelty"])
        rows.append(r)
    return rows


# ----------------------------------------------------------------------------------------
# Sintering stability (Frenkel screening; calibrated per silica type; E is an assumed range)
# ----------------------------------------------------------------------------------------
def stability():
    out = []
    T_ref = 1000 + C
    cal = {
        # fumed silica boards: vendors state < 3 % (upper bound) after 24 h at 1000 C (A-series)
        "fumed silica board (d = 12 nm), calibrated on '<3 % / 24 h at 1000 C' (upper bound)":
            (12e-9, sinter.calibrate_eta(0.03, T_ref, 24.0, 12e-9)),
        # silica fume: Majling 1994 (C01): ~12 % linear in 70 min at 1000 C on a pressed compact
        "silica fume compact (d = 150 nm), calibrated on C01 '12 % / 70 min at 1000 C'":
            (150e-9, sinter.calibrate_eta(0.12, T_ref, 70.0 / 60.0, 150e-9)),
    }
    for label, (d, eta_ref) in cal.items():
        for E in (322e3, 400e3, 500e3, 600e3):   # 322 kJ/mol = 77 kcal/mol measured for OH-rich aerogel silica (C19)
            row = dict(material=label, E_kJ_mol=E / 1e3, eta_ref_Pa_s_at_1000C=f"{eta_ref:.3g}")
            for t in (600, 650, 700, 750, 816, 850, 900):
                rate = sinter.shrinkage(t + C, 1.0, d, eta_ref, T_ref, E)  # fraction per hour
                row[f"hours_to_2pct_at_{t}C"] = f"{0.02 / rate:.3g}"
            row["T_for_2pct_in_24h_C"] = round(sinter.temperature_for_shrinkage(0.02, 24.0, d, eta_ref, T_ref, E) - C)
            row["T_for_2pct_in_1000h_C"] = round(sinter.temperature_for_shrinkage(0.02, 1000.0, d, eta_ref, T_ref, E) - C)
            out.append(row)
    return out


# ----------------------------------------------------------------------------------------
# Wall systems (816 C hot face, 25 C ambient, free convection + radiation outside)
# ----------------------------------------------------------------------------------------
def kfun(cid, which=1, variant="A", efficiency=0.75, scale=1.0):
    c = next(x for x in CANDS if x["id"] == cid)
    m = make(c)
    g = c.get("granule", (1, 1, 1))[which]
    grid = np.linspace(T25, 1100.0, 33)  # tabulate once; linear interpolation keeps the wall solver fast and smooth
    vals = np.array([scale * g * m.k(t, variant, efficiency=efficiency) for t in grid])
    return lambda T: float(np.interp(T, grid, vals))


def walls():
    ctrl = {lab.split(" (")[0]: ctrl_k(tab) for lab, tab, *_ in CONTROLS}
    blanket, ifb, perl = ctrl["RCF blanket 128 kg/m3"], ctrl["Insulating firebrick K-23"], ctrl["Loose expanded perlite 128 kg/m3"]
    L = wall.Layer
    systems = {
        "W0a control: 114 mm K-23 IFB": [L("K-23 IFB", 0.114, ifb)],
        "W0b control: 76 mm RCF blanket 128": [L("blanket", 0.076, blanket)],
        "W0c control: 64 mm K-23 IFB + 25 mm blanket": [L("K-23 IFB", 0.064, ifb), L("blanket", 0.025, blanket)],
        "W1: 25 mm P1z fumed-silica/zircon tile": [L("P1z", 0.025, kfun("P1z"))],
        "W2: 50 mm P1z fumed-silica/zircon tile": [L("P1z", 0.050, kfun("P1z"))],
        "W3: 50 mm T1 tri-modal tile": [L("T1", 0.050, kfun("T1"))],
        "W4: 50 mm S2 all-fume block (x1.39), no hot layer": [L("S2", 0.050, kfun("S2", scale=E03_UNFIRED[1]))],
        "W5: 38 mm blanket hot face + 50 mm S2 (x1.39)": [L("blanket", 0.038, blanket), L("S2", 0.050, kfun("S2", scale=E03_UNFIRED[1]))],
        "W6: 19 mm P1z hot layer + 40 mm S2 (x1.39)": [L("P1z", 0.019, kfun("P1z")), L("S2", 0.040, kfun("S2", scale=E03_UNFIRED[1]))],
        "W7: 64 mm K-23 IFB hot face + 25 mm T1 backup": [L("K-23 IFB", 0.064, ifb), L("T1", 0.025, kfun("T1"))],
        "W8: 64 mm K-23 IFB hot face + 40 mm S2 (x1.39) backup": [L("K-23 IFB", 0.064, ifb), L("S2", 0.040, kfun("S2", scale=E03_UNFIRED[1]))],
        "W9: 75 mm S3 tamped loose fill (x1.39) behind 38 mm blanket": [L("blanket", 0.038, blanket), L("S3", 0.075, kfun("S3", scale=E03_UNFIRED[1]))],
        "W11: 19 mm P1z hot layer + 40 mm T1": [L("P1z", 0.019, kfun("P1z")), L("T1", 0.040, kfun("T1"))],
        "W10: 150 mm loose perlite behind 13 mm blanket": [L("blanket", 0.013, blanket), L("perlite", 0.150, perl)],
    }
    rows = []
    for name, layers in systems.items():
        res = wall.solve_wall(layers, 816 + C)
        thick = sum(l.thickness_m for l in layers)
        temps = res["interface_T_K"]
        rows.append(dict(system=name, total_thickness_mm=round(thick * 1000), q_W_m2=round(res["q_W_m2"], 1),
                         cold_face_C=round(res["cold_face_T_K"] - C, 1),
                         interface_temps_C="; ".join(f"{t - C:.0f}" for t in temps),
                         k_eff_system_W_mK=round(res["k_eff_system_W_mK"], 4),
                         flux_vs_114mm_IFB=""))
    q0 = rows[0]["q_W_m2"]
    for r in rows:
        r["flux_vs_114mm_IFB"] = round(r["q_W_m2"] / q0, 2)
    return rows


def cost_per_resistance(krows):
    rows = []
    for r in krows:
        k = r["k816"]
        kc = r["k816_conservative"]
        rows.append(dict(item=f"{r['id']} {r['name']}", basis="model", k816=k, usd_per_L=r["cost_usd_per_L_project"],
                         usd_per_m2_per_RSI_central=round(r["cost_usd_per_L_project"] * 1000 * k, 0),
                         usd_per_m2_per_RSI_conservative=round(r["cost_usd_per_L_project"] * 1000 * kc, 0),
                         thickness_mm_for_RSI_1=round(1000 * k)))
    for lab, tab, rho, usd, src in CONTROLS:
        k = ctrl_k(tab)(816 + C)
        rows.append(dict(item=lab, basis=src, k816=round(k, 3), usd_per_L=usd if usd is not None else "not priced (no USD retail listing found)",
                         usd_per_m2_per_RSI_central=round(usd * 1000 * k) if usd else "", usd_per_m2_per_RSI_conservative="",
                         thickness_mm_for_RSI_1=round(1000 * k)))
    return rows


def write(name, rows, folder="results"):
    p = ROOT / folder / name
    with open(p, "w", newline="") as fh:
        wr = csv.DictWriter(fh, fieldnames=list(rows[0]))
        wr.writeheader()
        wr.writerows(rows)
    return p


if __name__ == "__main__":
    kr = k_table()
    write("candidate_kT.csv", kr)
    for r in kr:
        print(r["id"], r["rho_kg_m3"], [r[f"k{t}"] for t in TEMPS_C], "env", r["k816_low"], r["k816_high"], "cons", r["k816_conservative"],
              "s/g/r", r["solid816"], r["gas816"], r["rad816"], "e", r["e_rosseland_816"], "$", r["cost_usd_per_L_project"], r["verdict_vs_008"], "| after 700C:", r["k816_after_700C_service_patent_anchor"])
    st = stability()
    write("stability_sinter.csv", st)
    for r in st:
        print(r["material"][:28], r["E_kJ_mol"], "eta", r["eta_ref_Pa_s_at_1000C"], "h to 2%:", {t: r[f"hours_to_2pct_at_{t}C"] for t in (600, 700, 750, 816, 850)},
              "T2(24h)", r["T_for_2pct_in_24h_C"], "T2(1000h)", r["T_for_2pct_in_1000h_C"])
    w = walls()
    write("wall_systems.csv", w)
    for r in w:
        print(r)
    cr = cost_per_resistance(kr)
    write("cost_per_resistance.csv", cr)
    for r in cr:
        print(r["item"][:60], r["k816"], r["usd_per_L"], r["usd_per_m2_per_RSI_central"], r["usd_per_m2_per_RSI_conservative"])

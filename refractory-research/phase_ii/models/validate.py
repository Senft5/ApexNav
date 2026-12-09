"""Grouped validation of the Phase II evaluator by material family.

Run:  python -m phase_ii.models.validate   (from refractory-research/)
Writes results/validation_by_family.csv and prints per-family error statistics.
Cases marked role="cal" were looked at while setting FAMILY/BOND parameters; role="test"
were not used for any parameter choice.  Reported values are measured/vendor/patent as
labelled in the source tables (Phase I data/measurements.csv; Phase II research notes).
"""
from __future__ import annotations

import csv
import statistics
from pathlib import Path

from . import material as M

ROOT = Path(__file__).resolve().parents[1]
C = 273.15
PERL = dict(bond="loose")
CASES = [
    # family, role, label, material, [(T_C, k)], source
    ("nano_aggregate", "cal", "Promat PROMALIGHT-1000R 320 (65 FS/30 ZR/5 fibre ASSUMED)",
     dict(solids={"FS": .65, "ZR": .30, "GF": .05}, bulk_density=320),
     [(200, .022), (400, .024), (600, .029), (800, .034)], "PhI A09 vendor"),
    ("nano_aggregate", "test", "Promat MICROTHERM 1000R 240 (65 FS/30 RU 1um/5 fibre ASSUMED)",
     dict(solids={"FS": .65, "RU": .30, "GF": .05}, bulk_density=240, optics_override={"RU": "mie:TiO2:1.0"}),
     [(200, .023), (400, .026), (600, .031), (800, .039)], "PhI A06 vendor"),
    ("nano_aggregate", "test", "NIST SRM board 60 FS/35 ilmenite/5 fibre 301, 83.6 kPa",
     dict(solids={"FS": .60, "FE": .35, "GF": .05}, bulk_density=301, pressure_Pa=83600.0,
          optics_override={"FE": "mie:Fe2O3_k0:2.0"}),
     [(76.85, .02011), (226.85, .02208), (426.85, .02686)], "PhI D04 measured"),
    ("nano_aggregate", "test", "Jo 2016 s1 82.67 FS312/12.67 SiC 4.4/4.67 fibre (rho 350 ASSUMED)",
     dict(solids={"FS": .8267, "SC": .1267, "GF": .0466}, bulk_density=350, bet_override={"FS": 312},
          optics_override={"SC": "mie:SiC_crystal:4.4"}), [(400, .028), (600, .026)], "PhI D01 measured"),
    ("nano_aggregate", "test", "Jo 2016 s5 96/2/2",
     dict(solids={"FS": .96, "SC": .02, "GF": .02}, bulk_density=350, bet_override={"FS": 312},
          optics_override={"SC": "mie:SiC_crystal:4.4"}), [(400, .054), (600, .092)], "PhI D01 measured"),
    ("nano_granulate", "test", "Promat FREEFLOW-1000R granules 0.3-2.5 mm, 240 tap (65 FS/30 ZR/5 fibre ASSUMED)",
     dict(solids={"FS": .65, "ZR": .30, "GF": .05}, bulk_density=240, macro=dict(void_frac=0.4, grain_d_um=1000)),
     [(200, .026), (400, .036), (600, .049), (800, .064)], "PhI A01 vendor"),
    ("dry_soil_RT", "test", "Dry mineral soil 850 kg/m3, Johansen 1975 correlation (kaolin parameters, 20 um pores)",
     dict(solids={"KA": 1.0}, bulk_density=850, pore=dict(d_nm=20000, basis="measured")), [(27, .095)],
     "Johansen 1975 as quoted in SGEM 2020 (secondary); +-20 %"),
    ("dry_soil_RT", "test", "Dry mineral soil 1300 kg/m3, Johansen",
     dict(solids={"KA": 1.0}, bulk_density=1300, pore=dict(d_nm=20000, basis="measured")), [(27, .164)], "as above"),
    ("fume_bimodal", "test", "E44 Ex5 21 FS/63 SF/16 ZR 1um, 580",
     dict(solids={"FS": .21, "SF": .63, "ZR": .16}, bulk_density=580, optics_override={"ZR": "mie:zircon_assumed:1.0"}),
     [(30, .0275), (800, .0851)], "PhI E44 patent"),
    ("fume_bimodal", "test", "E08 Ex12 63 SF/17.8 FS/9.2 ilmenite/10 fibre, 380",
     dict(solids={"SF": .63, "FS": .178, "FE": .092, "GF": .10}, bulk_density=380, bet_override={"SF": 15},
          optics_override={"FE": "mie:Fe2O3_k0:2.0"}), [(300, .039)], "PhI E08 patent"),
    ("diatomite", "cal", "Loose natural DE 150 (NBS radial flow)",
     dict(solids={"DE": 1.0}, bulk_density=150, bond="loose", macro=dict(void_frac=0.55, grain_d_um=12)),
     [(100, .0526), (500, .0989), (800, .1351), (816, .1371)], "A01 measured fit"),
    ("diatomite", "test", "Skamol Hipor moler brick 550 (bonded)",
     dict(solids={"DE": 1.0}, bulk_density=550, bond="sintered", macro=dict(void_frac=0.3, grain_d_um=12)),
     [(200, .14), (400, .15), (600, .16), (800, .17)], "PhI A33 vendor"),
    ("diatomite", "test", "J-M Sil-O-Cel 16L natural brick 545",
     dict(solids={"DE": 1.0}, bulk_density=545, bond="sintered", macro=dict(void_frac=0.3, grain_d_um=12)),
     [(260, .133), (538, .154), (816, .176)], "A06 vendor"),
    ("perlite", "cal", "Loose perlite 128 (Perlite Institute chart)",
     dict(solids={"PL": 1.0}, bulk_density=128, **PERL),
     [(93, .053), (316, .092), (538, .156), (816, .264)], "PhI A36 vendor chart"),
    ("perlite", "test", "Loose perlite 46", dict(solids={"PL": 1.0}, bulk_density=46, **PERL),
     [(93, .071), (316, .136), (538, .229), (816, .412)], "PhI A36 vendor chart"),
    ("perlite", "test", "Loose perlite 175", dict(solids={"PL": 1.0}, bulk_density=175, **PERL),
     [(93, .062), (316, .113), (538, .187), (816, .344)], "PhI A36 vendor chart"),
    ("perlite", "test", "Fine perlite P-0.14 180 (Rottmann; 400 C measured in N2, 816 C thesis model)",
     dict(solids={"PF": 1.0}, bulk_density=180, bond="loose", macro=dict(void_frac=0.4, grain_d_um=100)),
     [(400, .096), (816, .153)], "G03 measured / model"),
    ("perlite", "test", "P-0.14 + 40 wt% SiC 1-3 um, 263 (Rottmann)",
     dict(solids={"PF": .60, "SC": .40}, bulk_density=263, bond="loose", macro=dict(void_frac=0.4, grain_d_um=100),
          optics_override={"SC": "mie:SiC_crystal:2.0"}), [(400, .087), (816, .117)], "G03 measured / model"),
    ("fibre", "cal", "RCF blanket 128", dict(solids={"GF": 1.0}, bulk_density=128, bond="loose"),
     [(200, .05), (400, .08), (600, .13), (800, .19), (1000, .27)], "PhI A27 vendor"),
    ("fibre", "test", "RCF blanket 64", dict(solids={"GF": 1.0}, bulk_density=64, bond="loose"),
     [(200, .06), (400, .11), (600, .19), (800, .31)], "PhI A27 vendor"),
    ("fibre", "test", "RCF blanket 96", dict(solids={"GF": 1.0}, bulk_density=96, bond="loose"),
     [(200, .06), (400, .09), (600, .16), (800, .25)], "PhI A27 vendor"),
    ("calcium_silicate", "cal", "Xonotlite plain 200 (US 4,574,012 comp. 1; hot wire)",
     dict(solids={"XON": 1.0}, bulk_density=200, bond="bonded", macro=dict(void_frac=0.45, grain_d_um=50)),
     [(20, .056), (300, .094), (650, .151), (850, .215)], "E01 patent"),
    ("calcium_silicate", "test", "Xonotlite plain 100",
     dict(solids={"XON": 1.0}, bulk_density=100, bond="bonded", macro=dict(void_frac=0.45, grain_d_um=50)),
     [(20, .040), (300, .076), (650, .174), (850, .279)], "E01 patent"),
    ("calcium_silicate", "test", "Xonotlite + 5 parts SiC 3 um, 200",
     dict(solids={"XON": .952, "SC": .048}, bulk_density=200, bond="bonded", macro=dict(void_frac=0.45, grain_d_um=50),
          optics_override={"SC": "mie:SiC_crystal:3.0"}), [(300, .087), (650, .134), (850, .163)], "E01 patent"),
    ("calcium_silicate", "test", "PROMASIL-1000 245",
     dict(solids={"XON": 1.0}, bulk_density=245, bond="bonded", macro=dict(void_frac=0.45, grain_d_um=50)),
     [(200, .075), (400, .105), (600, .145), (800, .175)], "PhI A30 vendor"),
]


def main():
    rows = []
    for fam, role, label, mat, pts, src in CASES:
        for tc, kref in pts:
            lo, mid, hi, r = M.k_scenarios(mat, tc + C)
            rows.append(dict(family=fam, role=role, case=label, T_C=tc, k_ref=kref, k_model=round(mid, 4),
                             k_low=round(lo, 4), k_high=round(hi, 4), err_pct=round(100 * (mid / kref - 1), 1),
                             in_envelope=int(lo <= kref <= hi), conduction=round(r["conduction"], 4),
                             rad=round(r["rad"], 4), D1_nm=round(r["D1_nm"]), e=round(r["e"], 1), source=src))
    out = ROOT / "results" / "validation_by_family.csv"
    with open(out, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    print(f"{'family':17s} {'role':5s} n   MAE%  bias%  max|err|%  in-envelope")
    for fam in dict.fromkeys(r["family"] for r in rows):
        for role in ("cal", "test"):
            sel = [r for r in rows if r["family"] == fam and r["role"] == role]
            if not sel:
                continue
            e = [r["err_pct"] for r in sel]
            print(f"{fam:17s} {role:5s} {len(sel):2d} {statistics.mean(map(abs, e)):6.1f} {statistics.mean(e):6.1f} "
                  f"{max(map(abs, e)):8.1f}   {sum(r['in_envelope'] for r in sel)}/{len(sel)}")
    hot = [r for r in rows if r["T_C"] >= 600 and r["role"] == "test"]
    e = [r["err_pct"] for r in hot]
    print(f"held-out points at >= 600 C: n={len(hot)} MAE {statistics.mean(map(abs, e)):.1f} % bias {statistics.mean(e):.1f} %")
    return rows


if __name__ == "__main__":
    rows = main()
    for r in rows:
        print(f"  {r['case'][:58]:58s} {r['T_C']:6.0f} ref {r['k_ref']:.4f} model {r['k_model']:.4f} "
              f"[{r['k_low']:.3f},{r['k_high']:.3f}] {r['err_pct']:+6.1f}% cond {r['conduction']:.3f} rad {r['rad']:.3f}")

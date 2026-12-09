"""Screening study: Rosseland-mean transport specific extinction of candidate opacifiers.

Independent-scattering Mie spheres with a lognormal volume size distribution in a
medium of index ~1.  Output: results/opacifier_rosseland.csv.

Optical-constant provenance and status:
  TiO2, Fe2O3, Fe3O4, Al2O3, SiO2: refractiveindex.info tables (see models/optics.py).
      Querry-1985 tables have a k "floor" of ~0.02-0.04 where the crystal is really
      transparent, so Fe2O3 is also run with k forced to 0 below 8 um (lower bound).
  SiC_crystal: single Lorentz oscillator (eps_inf=6.7, TO=793 cm-1, LO=969 cm-1,
      damping 4.76 cm-1; Spitzer et al. 1959 parameters as tabulated in Bohren &
      Huffman) - ASSUMED from memory of the textbook, flagged for verification;
      technical grit has extra free-carrier absorption (run with k_extra as sensitivity).
  zircon_assumed: n = 1.92, k = 0 below 7 um, then the SiO2-glass k as a crude proxy
      for Si-O bands - ASSUMPTION (no tabulated data found in the database).
"""
from __future__ import annotations

import csv
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from models import mie, optics, radiation  # noqa: E402

LAM_UM = np.geomspace(1.0, 30.0, 140)
OUT = Path(__file__).resolve().parents[1] / "results"


def nk_sic_crystal(lam_um, k_extra=0.0):
    w = 1e4 / np.asarray(lam_um)  # cm-1
    eps = 6.7 * (1 + (969.0 ** 2 - 793.0 ** 2) / (793.0 ** 2 - w ** 2 - 1j * 4.76 * w))
    n = np.sqrt(eps)
    n = np.where(n.imag < 0, np.conj(n), n)
    return n + 1j * k_extra


def nk_material(name, lam_um):
    if name == "SiC_crystal":
        return nk_sic_crystal(lam_um), 3210.0
    if name == "SiC_crystal_k0.05":
        return nk_sic_crystal(lam_um, 0.05), 3210.0
    if name == "zircon_assumed":
        k = np.where(lam_um < 7.0, 0.0, optics.nk("SiO2_franta", lam_um).imag)
        return 1.92 + 1j * k, 4650.0
    if name == "Fe2O3_k0":
        v = optics.nk("Fe2O3", lam_um)
        return np.where(lam_um < 8.0, v.real + 0j, v), 5260.0
    if name == "TiO2":
        v = optics.nk("TiO2_kischkat", np.clip(lam_um, 1.54, 14.28), clamp=True)
        return v, 4230.0
    return optics.nk(name, lam_um), optics.density(name)


def spectrum(name, d50_um, gsd=1.6):
    n, rho = nk_material(name, LAM_UM)
    return mie.specific_extinction_spectrum(d50_um * 1e-6, gsd, LAM_UM * 1e-6, n, rho)


def silica_matrix_spectrum(d_um=None):
    """Nano-silica matrix: Rayleigh absorption (d_um None) or Mie spheres (silica fume)."""
    n = optics.nk("SiO2_franta", LAM_UM)
    if d_um is None:
        return np.maximum(radiation.rayleigh_specific_absorption(LAM_UM * 1e-6, n, 2200.0), 1e-4)
    return np.maximum(mie.specific_extinction_spectrum(d_um * 1e-6, 1.6, LAM_UM * 1e-6, n, 2200.0), 1e-4)


def main():
    OUT.mkdir(exist_ok=True)
    temps = [473.15, 673.15, 873.15, 1089.15, 1273.15]
    mats = ["TiO2", "SiC_crystal", "SiC_crystal_k0.05", "SiC", "Fe2O3", "Fe2O3_k0", "Fe3O4",
            "zircon_assumed", "Al2O3"]
    sizes = [0.25, 0.5, 1.0, 1.5, 2.0, 3.0, 4.0, 6.0, 10.0, 20.0, 45.0]
    rows = []
    for m in mats:
        for d in sizes:
            e = spectrum(m, d)
            for T in temps:
                er, cov = radiation.rosseland_mean(LAM_UM * 1e-6, np.maximum(e, 1e-6), T)
                rows.append(dict(kind="pure_opacifier", material=m, d50_um=d, gsd=1.6, T_K=T,
                                 eR_m2_per_kg=round(er, 2), planck_window_coverage=round(cov, 3)))
    for label, spec in [("fumed_silica_matrix_rayleigh", silica_matrix_spectrum()),
                        ("silica_fume_spheres_0.15um", silica_matrix_spectrum(0.15)),
                        ("silica_fume_spheres_0.30um", silica_matrix_spectrum(0.30))]:
        for T in temps:
            er, cov = radiation.rosseland_mean(LAM_UM * 1e-6, spec, T)
            rows.append(dict(kind="matrix", material=label, d50_um="", gsd="", T_K=T,
                             eR_m2_per_kg=round(er, 3), planck_window_coverage=round(cov, 3)))
    # mixtures: mass fraction w of opacifier in a silica matrix (per kg of mixture)
    for matrix_label, mspec in [("fumed", silica_matrix_spectrum()), ("SF0.15", silica_matrix_spectrum(0.15))]:
        for m, d in [("TiO2", 1.0), ("TiO2", 2.0), ("TiO2", 0.25), ("SiC_crystal", 2.0), ("SiC_crystal", 4.0),
                     ("SiC_crystal_k0.05", 4.0), ("Fe2O3_k0", 1.0), ("Fe2O3", 1.0), ("Fe2O3_k0", 0.3),
                     ("Fe3O4", 1.0), ("zircon_assumed", 1.5), ("zircon_assumed", 5.0)]:
            e_op = spectrum(m, d)
            for w in (0.1, 0.2, 0.3, 0.4):
                mix = w * e_op + (1 - w) * mspec
                for T in (873.15, 1089.15, 1273.15):
                    er, cov = radiation.rosseland_mean(LAM_UM * 1e-6, mix, T)
                    rows.append(dict(kind=f"mix_in_{matrix_label}", material=m, d50_um=d, gsd=1.6, T_K=T,
                                     w_opacifier=w, eR_m2_per_kg=round(er, 2),
                                     planck_window_coverage=round(cov, 3)))
    keys = ["kind", "material", "d50_um", "gsd", "w_opacifier", "T_K", "eR_m2_per_kg", "planck_window_coverage"]
    with open(OUT / "opacifier_rosseland.csv", "w", newline="") as fh:
        wr = csv.DictWriter(fh, fieldnames=keys)
        wr.writeheader()
        for r in rows:
            wr.writerow({k: r.get(k, "") for k in keys})
    return rows


if __name__ == "__main__":
    rows = main()
    print("pure opacifier e_R (m2/kg) at 1089 K by d50 (um):")
    for m in dict.fromkeys(r["material"] for r in rows if r["kind"] == "pure_opacifier"):
        vals = [(r["d50_um"], r["eR_m2_per_kg"]) for r in rows
                if r["kind"] == "pure_opacifier" and r["material"] == m and abs(r["T_K"] - 1089.15) < 1]
        print(f"  {m:18s}", " ".join(f"{d}:{e:.0f}" for d, e in vals))
    for r in rows:
        if r["kind"] == "matrix":
            print(r["material"], r["T_K"], r["eR_m2_per_kg"])
    print("mixtures at 1089 K:")
    for r in rows:
        if r["kind"].startswith("mix") and abs(r["T_K"] - 1089.15) < 1 and r["w_opacifier"] in (0.2, 0.3):
            print(f"  {r['kind']:14s} {r['material']:18s} d={r['d50_um']:<4} w={r['w_opacifier']} eR={r['eR_m2_per_kg']}")

"""Phase II material evaluator: composition + structure -> k(T) split into parts.

    k = k_contact + k_coupled(gas in pores, solid, porosity) + k_rad

* gas: Knudsen-corrected (models/gases.py) at an effective pore size.  Pore size is either
  given explicitly (measured/assumed, flagged) or derived from the TRANSPORT surface area
  of the mix:  D_h = 4 V_pore / S, D_eff = c_D * D_h  (c_D family parameter).
* coupling: Zehner-Bauer-Schluender stagnant-bed model (models/structure.py), never below
  the Hashin-Shtrikman lower bound for the same phases (rigorous for isotropic media).
* contact: k_s(T) * C * f_s^n * bond_factor  (family parameters C, n).
* two-level structure (granules / porous grains / loose fill): level-1 body inside the
  grain, level-2 ZBS bed of grains with macro-voids of size ~ grain size.
* radiation: Rosseland diffusion with a spectral sum of per-precursor extinction when grains
  are optically thin (photons cross many grains); when grains are optically thick the voids
  between them are radiative shorts (conductance 4 sigma T^3 d) in an effective medium with
  the grains.  The two pictures are blended by the optical thickness of one grain.

Every assumption that is not anchored on a measurement of the same family raises an
out-of-domain flag; flags are returned with the numbers and are part of the result.
"""
from __future__ import annotations

import csv
import math
from functools import lru_cache
from pathlib import Path

import numpy as np

from models import opacifier_study as ops  # Phase I (read-only)
from models import optics as p1optics
from models import radiation as p1rad

from . import gases, structure

ROOT = Path(__file__).resolve().parents[1]
SIGMA = 5.670374419e-8

# family -> contact C, exponent n, pore factor c_D, ZBS shape.  CAL = calibrated here
# (models/calibrate.py); ASSUMED otherwise.  Ranges are used for the low/high scenarios.
FAMILY = {
    "nano_aggregate": dict(C=0.150, n=1.8, cD=1.6, shape=1.25),
    "fine_powder":    dict(C=0.060, n=1.8, cD=3.0, shape=1.25),
    "platelet_clay":  dict(C=0.060, n=1.8, cD=3.0, shape=1.4),
    "fibrous_clay":   dict(C=0.060, n=1.8, cD=3.0, shape=2.5),
    "porous_grain":   dict(C=0.120, n=1.0, cD=2.0, shape=1.4),
    "expanded_grain": dict(C=0.200, n=1.0, cD=1.0, shape=1.4),
    "acicular":       dict(C=0.060, n=1.5, cD=2.0, shape=2.5),
    "fibre":          dict(C=0.050, n=1.5, cD=1.0, shape=2.5),
    "reactant":       dict(C=0.060, n=1.8, cD=3.0, shape=1.25),
    "filler":         dict(C=0.060, n=1.8, cD=2.0, shape=1.25),
    "binder":         dict(C=0.300, n=1.0, cD=2.0, shape=1.25),
    "transforming":   dict(C=0.060, n=1.8, cD=3.0, shape=1.25),
    "opacifier":      dict(C=0.060, n=1.8, cD=3.0, shape=1.25),
}
# Bond state -> continuous-skeleton fraction xi (low, mid, high): the share of the solid that
# conducts as a connected network, k_skeleton = k_s * f_s * xi.  Back-calculated from measured
# bodies: xonotlite board ~0.27, insulating firebrick ~0.19, moler brick ~0.16 (see
# results/validation_by_family.csv); "pressed" and "loose" bodies have none.  For a NEW
# bonded body xi is unknown before measurement, hence the wide ranges.
BOND = {
    "loose": (0.0, 0.0, 0.0), "pressed": (0.0, 0.0, 0.01), "bonded": (0.04, 0.10, 0.20),
    "cast": (0.12, 0.20, 0.30), "sintered": (0.12, 0.20, 0.30),
}
ZBS_CONTACT = {"loose": 0.0, "pressed": 0.005, "bonded": 0.03, "cast": 0.06, "sintered": 0.06}
SCEN = {  # scenario -> (opacifier efficiency, pore-factor multiplier, bond index, accommodation)
    # efficiency 0.75 fits commercial opacified boards (validation bias +2 %); the conservative 0.25 covers the one
    # hot back-calculation in the record (0.25-0.33, Phase I source E44; independent audit F4)
    "low": (1.0, 0.7, 0, 0.8), "mid": (0.75, 1.0, 1, 1.0), "high": (0.25, 1.6, 2, 1.0),
}
# Agglomerate voids in fine cohesive powders (model 1.3).  A fine powder at its loose density is a
# packing of agglomerates with ~40 % inter-agglomerate voids; pressing removes them.  The voids are
# taken to vanish at a compaction ratio rho/rho_loose = R_C (low, mid, high).  ASSUMED: commercial
# fumed-silica boards sit at 4-6 x loose density, pressed fume (E44) at ~3 x; no direct porosimetry
# was opened for clay powders.  Agglomerate size 30 um ASSUMED (10-100 um typical of air-floated clay).
AGGL_VOID0 = 0.40
AGGL_RC = {"low": 1.5, "mid": 2.0, "high": 3.0}
AGGL_D_UM = 30.0
# Fired penalty for silica-fume-dominated bodies (branch H re-read of US 6,921,506 / Phase I E03):
# 30 min at 700 C added +0.020 to +0.031 W/mK at 200-400 C to all-fume discs.  Applied additively
# (low, mid, high) when silica fume is >= 90 % of the silica and the body is used above 650 C; a
# fume/fumed blend (E08 Ex12, 2 h at 750 C, no rise) gets the penalty in the HIGH scenario only.
FIRED_PENALTY = (0.0, 0.025, 0.031)
MODEL_FORM = 0.20  # relative model-form uncertainty from grouped held-out validation (see validate.py)
E_FLOOR = 4.0  # m2/kg grey matrix floor (Phase I assumption, retained)


@lru_cache(maxsize=None)
def precursors():
    with open(ROOT / "data" / "precursors.csv", newline="") as fh:
        out = {}
        for r in csv.DictReader(fh):
            for k in ("rho_true", "bet_transport_m2_g", "d50_um", "grain_porosity", "rho_loose", "k300", "k_exp",
                      "t_limit_C", "loi", "price_low", "price_mid", "price_high"):
                r[k] = float(r[k])
            out[r["id"]] = r
        return out


@lru_cache(maxsize=None)
def _spectrum(spec: str):
    kind, *arg = spec.split(":")
    lam = ops.LAM_UM
    if kind == "grey":
        return np.full(lam.shape, float(arg[0]))
    if kind == "mie":
        return np.maximum(ops.spectrum(arg[0], float(arg[1])), 1e-4)
    if kind == "rayleigh":
        n = p1optics.nk(arg[0], lam)
        return np.maximum(p1rad.rayleigh_specific_absorption(lam * 1e-6, n, 2200.0), 1e-4)
    raise ValueError(spec)


class NotEvaluable(Exception):
    """Raised when the evaluator has no defensible model for the requested structure."""


def validate_material(m: dict):
    p = precursors()
    sol = m.get("solids") or {}
    if not sol:
        raise ValueError("material has no solids")
    for k, w in sol.items():
        if k not in p:
            raise ValueError(f"unknown precursor {k}")
        if not (isinstance(w, (int, float)) and w >= 0):
            raise ValueError(f"mass fraction of {k} is not a non-negative number")
    if abs(sum(sol.values()) - 1.0) > 1e-6:
        raise ValueError(f"mass fractions sum to {sum(sol.values()):.6f}, not 1")
    rho = m.get("bulk_density")
    if not (isinstance(rho, (int, float)) and 20 <= rho <= 3000):
        raise ValueError("bulk_density (kg/m3, as fired) missing or outside 20-3000")
    if m.get("bond", "pressed") not in BOND:
        raise ValueError(f"bond must be one of {sorted(BOND)}")
    if m.get("gas", "air") not in gases.GASES:
        raise ValueError("gas must be air or argon")
    mac = m.get("macro")
    if mac and not (mac.get("grain_d_um", 0) > 0 and 0 <= mac.get("void_frac", 0.4) < 0.9):
        raise ValueError("macro needs grain_d_um > 0 (and void_frac in [0,0.9) for granulated fine bodies)")


def k_solid(pid_fracs: dict, T):
    """Volume-weighted bulk conductivity of the skeleton-forming solids at T (W/mK).

    Dispersed opacifier grains are excluded: at a few vol % they do not form the heat path.
    """
    p = precursors()
    vol = {i: w / p[i]["rho_true"] for i, w in pid_fracs.items() if p[i]["family"] != "opacifier"}
    if not vol:  # a body made only of opacifier: use it as its own skeleton
        vol = {i: w / p[i]["rho_true"] for i, w in pid_fracs.items()}
    tot = sum(vol.values())
    return sum(v / tot * p[i]["k300"] * (300.0 / T) ** p[i]["k_exp"] for i, v in vol.items())


def e_rosseland(m: dict, T, efficiency=0.75):
    if m.get("e_override") is not None:
        return float(m["e_override"])
    p = precursors()
    spec = np.full(ops.LAM_UM.shape, E_FLOOR)
    oov = m.get("optics_override") or {}
    for i, w in m["solids"].items():
        s = _spectrum(oov.get(i, p[i]["optics"]))
        spec = spec + w * s * (efficiency if p[i]["family"] == "opacifier" else 1.0)
    e, _ = p1rad.rosseland_mean(ops.LAM_UM * 1e-6, spec, T)
    return float(e)


GRAIN_FAMILIES = ("porous_grain", "expanded_grain")
FIBRE_FRAME_MIN = 0.10   # mass fraction of fibre above which the body is a fibre framework
OPACIFIER_MAX_VALIDATED = 0.40  # largest opacifier mass fraction in the validation set (Rottmann SiC, fumed boards)


def _level1(sol, rho_app, T, gas, press, alpha, pore_mult, bond, bidx, m, flags):
    """Conduction of a single-texture body of solids `sol` at apparent density rho_app."""
    p = precursors()
    tot = sum(sol.values())
    sol = {i: w / tot for i, w in sol.items()}
    rho_s = 1.0 / sum(w / p[i]["rho_true"] for i, w in sol.items())
    if rho_app >= rho_s:
        raise ValueError("apparent density exceeds true density")
    phi = 1.0 - rho_app / rho_s
    bov = m.get("bet_override") or {}
    area = {i: w * float(bov.get(i, p[i]["bet_transport_m2_g"])) * 1e3 for i, w in sol.items()}
    S = sum(area.values())
    fam = {k: sum(w * FAMILY[p[i]["family"]][k] for i, w in sol.items()) for k in ("C", "n", "shape")}
    cD = sum(a * FAMILY[p[i]["family"]]["cD"] for i, a in area.items()) / S
    ks = k_solid(sol, T)
    pore = m.get("pore") or {}
    if pore.get("d_nm"):
        D = pore["d_nm"] * 1e-9 * (pore_mult if pore.get("basis", "assumed") != "measured" else 1.0)
        if not any("pore size supplied" in f for f in flags):
            flags.append("pore size supplied, not derived (" + pore.get("basis", "assumed") + ")")
    else:
        D = cD * pore_mult * 4.0 * (1.0 / rho_app - 1.0 / rho_s) / S
    kg = float(gases.k_pore(gas, T, D, press, alpha))
    fs = 1.0 - phi
    k_contact = ks * fs * (fam["C"] * fs ** (fam["n"] - 1.0) + BOND[bond][bidx])
    lo, hi = structure.hs_bounds(ks, kg, phi)
    k_cpl = max(structure.zbs(kg, ks, phi, fam["shape"]), lo) if phi > 0.02 else ks
    return dict(k=min(k_contact + k_cpl, hi), contact=k_contact, D=D, kg=kg, ks=ks, phi=phi)


def _emt3(ks, vs):
    """Symmetric effective-medium conductivity of several phases (volume fractions vs)."""
    from scipy.optimize import brentq
    f = lambda k: sum(v * (ki - k) / (ki + 2 * k) for ki, v in zip(ks, vs))
    return brentq(f, min(ks) * 0.999, max(ks) * 1.001)


def evaluate(m: dict, T, scenario="mid"):
    """Return dict(contact, conduction, rad, total, porosity, D1_nm, e, flags) at temperature T (K).

    Structure is derived from the ingredients, not asserted by the proposer:
      * fines only                         -> one texture (optional declared granulation: m["macro"])
      * grains only (perlite, DE, ...)     -> porous grains + inter-grain voids from the bulk density
      * grains + fines                     -> grains, fines at no less than ~their loose density, and
                                              whatever inter-grain volume the fines cannot fill stays
                                              as open voids of grain scale (three-phase effective medium)
    """
    validate_material(m)
    p = precursors()
    eff, pore_mult, bidx, alpha = SCEN[scenario]
    sol = m["solids"]
    rho = float(m["bulk_density"])
    gas = m.get("gas", "air")
    press = float(m.get("pressure_Pa", 101325.0))
    bond = m.get("bond", "pressed")
    flags = []
    rho_s = 1.0 / sum(w / p[i]["rho_true"] for i, w in sol.items())
    if rho >= rho_s:
        raise ValueError("bulk density exceeds true density")
    phi_tot = 1.0 - rho / rho_s
    G = {i: w for i, w in sol.items() if p[i]["family"] in GRAIN_FAMILIES and w > 0}
    F = {i: w for i, w in sol.items() if i not in G and w > 0}
    wG, wF = sum(G.values()), sum(F.values())
    mac = m.get("macro")
    L1 = lambda s_, r_: _level1(s_, r_, T, gas, press, alpha, pore_mult, bond, bidx, m, flags)
    e = e_rosseland(m, T, eff)
    rosse = lambda rho_zone: 16.0 * SIGMA * T ** 3 / (3.0 * e * rho_zone)
    gap_rad = lambda d: 4.0 * SIGMA * T ** 3 * d  # radiative conductance of a void between opaque faces
    kgas = lambda d: float(gases.k_pore(gas, T, max(d, 1e-9), press, alpha))

    def Lz(s_, r_):
        """A powder zone inside a coarser framework: same agglomerate-void rule as a powder body."""
        z = L1(s_, r_)
        tot_ = sum(s_.values())
        loose_ = 1.0 / sum(w / tot_ / p[i]["rho_loose"] for i, w in s_.items())
        rc_ = AGGL_RC[scenario]
        pv = AGGL_VOID0 * min(1.0, max(0.0, (rc_ - r_ / loose_) / (rc_ - 1.0)))
        if pv > 0.02:
            z = L1(s_, r_ / (1.0 - pv))
            d_ = AGGL_D_UM * 1e-6
            z = dict(z, k=bed(z["k"], kgas(0.4 * d_ * pv / (1.0 - pv)), pv), contact=z["contact"] * (1.0 - pv))
        return z

    def bed(k_grain, k_void, v_void):  # grains in a void phase
        if k_grain > 3.0 * k_void:
            return max(structure.zbs(k_void, k_grain, v_void, 1.4, ZBS_CONTACT[bond]), structure.hs_bounds(k_grain, k_void, v_void)[0])
        return _emt3([k_grain, k_void], [1 - v_void, v_void])

    # ---- structure: zones = (conductivity without radiation, apparent density, volume fraction), plus voids
    D2, phi2, grain_d, tau_g = None, 0.0, None, 0.0
    if not G:
        if mac:  # declared granulation of a fine body
            phi2, grain_d = mac["void_frac"], mac["grain_d_um"] * 1e-6
            D2 = mac.get("void_d_um", 0.4 * mac["grain_d_um"] * phi2 / max(1 - phi2, 0.1)) * 1e-6
        else:
            ratio = rho / loose_density(m)
            rc = AGGL_RC[scenario]
            phi2 = AGGL_VOID0 * min(1.0, max(0.0, (rc - ratio) / (rc - 1.0)))
            if phi2 > 0.02:
                grain_d = AGGL_D_UM * 1e-6
                D2 = 0.4 * grain_d * phi2 / (1 - phi2)
                flags.append(f"compaction ratio {ratio:.2f} x loose density: {100 * phi2:.0f} vol% agglomerate voids assumed "
                             f"(vanish at {rc:.1f} x)")
            else:
                phi2 = 0.0
        # A fibre framework (>= 10 wt% fibre) is held open by the fibres.  Powders mixed into it
        # subdivide its pores only where they are present at no less than ~0.8 x their own loose
        # density; otherwise they sit as filled patches and the rest stays a plain fibre felt.
        FR = {i: w for i, w in F.items() if p[i]["family"] == "fibre"}
        FP = {i: w for i, w in F.items() if i not in FR}
        fill = 1.0
        if FP and sum(FR.values()) >= FIBRE_FRAME_MIN:
            wP, wR = sum(FP.values()), sum(FR.values())
            rho_P_loose = 1.0 / sum(w / wP / p[i]["rho_loose"] for i, w in FP.items())
            fill = min(1.0, rho * wP / (0.8 * rho_P_loose))
        if fill < 0.98:
            pz = Lz(FP, rho * wP / fill)
            fz_ = L1(FR, rho * wR / (1.0 - fill))
            zones = [(pz["k"], rho * wP / fill, fill), (fz_["k"], rho * wR / (1.0 - fill), 1.0 - fill)]
            one = pz if fill >= 0.5 else fz_
            contact = pz["contact"] * fill + fz_["contact"] * (1.0 - fill)
            phi2, D2, grain_d = 0.0, None, None
            flags.append(f"powders fill only {100 * fill:.0f} % of the fibre framework: the rest conducts as plain fibre felt")
        else:
            one = L1(F, rho / (1 - phi2))
            zones = [(one["k"], rho / (1 - phi2), 1 - phi2)]
            contact = one["contact"] * (1 - phi2)
    else:
        rho_env = {i: p[i]["rho_true"] * (1 - p[i]["grain_porosity"]) for i in G}
        vG = sum(rho * w / rho_env[i] for i, w in G.items())
        d_g = (mac or {}).get("grain_d_um") or sum(w * p[i]["d50_um"] for i, w in G.items()) / wG
        grain_d = d_g * 1e-6
        if vG > 0.74:
            flags.append("bulk density above the packing limit of intact grains: grains treated as crushed/denser")
            vG = 0.70
        if not F and vG < 0.45:  # a lighter loose fill of grains means lighter grains, not more voids
            vG = 0.45
        rho_grain = sum(rho * w for w in G.values()) / vG
        gr = L1(G, rho_grain)
        inter = 1.0 - vG
        zones = [(gr["k"], rho_grain, vG)]
        fz = None
        if wF > 0:
            rho_F_loose = 1.0 / sum(w / wF / p[i]["rho_loose"] for i, w in F.items())
            fill = min(1.0, (rho * wF / inter) / (0.8 * rho_F_loose))  # fines cannot span voids below ~0.8 x loose density
            vFz = inter * fill
            fz = Lz(F, rho * wF / vFz)
            zones.append((fz["k"], rho * wF / vFz, vFz))
            phi2 = inter - vFz
            if phi2 > 0.1 * inter:
                flags.append(f"fines fill only {100 * fill:.0f} % of the inter-grain space: {100 * phi2:.0f} vol% stays as open voids")
        else:
            phi2 = inter
        if phi2 > 1e-6:
            D2 = 0.4 * grain_d * (phi2 / max(vG, 0.1))
        one = fz if (fz and zones[1][2] >= vG) else gr
        contact = gr["contact"] * vG + (fz["contact"] * zones[1][2] if fz else 0.0)

    def combine(with_rad):
        ks_, vs_ = [], []
        for kz, rz, vz in zones:
            add = min(rosse(rz), gap_rad(grain_d) if grain_d else 1e9) if with_rad else 0.0
            ks_.append(kz + add); vs_.append(vz)
        if phi2 > 1e-6:
            kv = kgas(D2) + (gap_rad(D2) if with_rad else 0.0)
            if len(ks_) == 1:
                return bed(ks_[0], kv, phi2)
            return _emt3(ks_ + [kv], vs_ + [phi2])
        return _emt3(ks_, vs_) if len(ks_) > 1 else ks_[0]

    k_cond = combine(False)
    k_hom = k_cond + rosse(rho)           # photons cross many grains: homogeneous Rosseland medium
    if grain_d and phi2 > 0.02:
        # optical thickness of one grain decides which radiation picture applies
        tau_g = e * zones[0][1] * grain_d
        w_thin = math.exp(-tau_g / 3.0)
        k_tot = w_thin * k_hom + (1.0 - w_thin) * combine(True)
        if tau_g > 3.0:
            flags.append("grains optically thick: voids act as radiative shorts between grain faces")
    else:
        k_tot = k_hom
    gap = m.get("transparent_gap_um")
    if gap:
        k_tot += gap_rad(gap * 1e-6) * 0.0  # gaps in series are handled at wall level; flagged only
        flags.append("transparent gap declared: not included in the body k (treat as a wall-level air gap)")
    k_rad = k_tot - k_cond
    w_sf, w_fs = sol.get("SF", 0.0), sol.get("FS", 0.0) + sol.get("PS", 0.0)
    service_C = float(m.get("service_C", 816.0))
    if w_sf >= 0.3 and service_C > 650.0 and bond != "loose":
        if w_sf / (w_sf + w_fs) >= 0.9:
            k_cond += FIRED_PENALTY[bidx]
            flags.append("silica-fume body above 650 C: fired penalty applied (E03, 30 min at 700 C)")
        elif scenario == "high":
            k_cond += FIRED_PENALTY[2] * w_sf
            flags.append("fume/fumed blend above 650 C: neck growth possible (E03 vs E08 disagree)")
    return dict(contact=contact, conduction=k_cond, rad=k_rad, total=k_cond + k_rad, porosity=phi_tot, phi1=one["phi"],
                D1_nm=one["D"] * 1e9, D2_um=None if D2 is None else D2 * 1e6, k_gas_pore=one["kg"], e=e,
                k_solid_bulk=one["ks"], tau_grain=tau_g, flags=flags)


def domain_flags(m: dict, T):
    """Out-of-domain / stability flags that do not depend on scenario."""
    p = precursors()
    fl = []
    Tc = T - 273.15
    for i, w in m["solids"].items():
        r = p[i]
        if w > 0.02 and Tc > r["t_limit_C"]:
            fl.append(f"{i} above its limit {r['t_limit_C']:.0f} C at {Tc:.0f} C: {r['property_basis'][:70]}")
        if w >= 0.05 and ("ASSUMED" in r["property_basis"] or "PROXY" in r["property_basis"]):
            fl.append(f"{i}: property basis contains assumptions ({r['property_basis'][:60]})")
    fams = {p[i]["family"] for i, w in m["solids"].items() if w >= 0.2}
    if not fams & {"nano_aggregate", "expanded_grain", "porous_grain", "fibre"}:
        fl.append("no measured k(T) anchor for this matrix family: structural parameters are assumed")
    if m.get("gas", "air") != "air" or m.get("pressure_Pa", 101325.0) < 9e4:
        fl.append("NON-AIR: needs a sealed, purged or evacuated enclosure (separate category)")
    return fl


def k_scenarios(m: dict, T):
    r = {s: evaluate(m, T, s) for s in ("low", "mid", "high")}
    mid = r["mid"]["total"]
    lo = min(r["low"]["total"], mid * (1 - MODEL_FORM))
    hi = max(r["high"]["total"], mid * (1 + MODEL_FORM))
    return lo, mid, hi, r["mid"]


def cost_per_L(m: dict, which="price_mid"):
    """Dry-material cost per litre of fired body; green mass = fired mass / (1 - LOI)."""
    p = precursors()
    sol = m["solids"]  # fired-basis mass fractions
    green = {i: w / (1.0 - p[i]["loi"]) for i, w in sol.items()}
    return m["bulk_density"] / 1000.0 * sum(g * p[i][which] for i, g in green.items())


def loose_density(m: dict):
    """Loose-fill bulk density of the dry mix if powders simply share volume (kg/m3).

    rho_loose values are vendor/handbook class values (ASSUMED where no datasheet was opened).
    A body lighter than this needs a pore-forming process (foaming, floc drying, burnout,
    freeze casting) that this evaluator does not model.
    """
    p = precursors()
    return 1.0 / sum(w / p[i]["rho_loose"] for i, w in m["solids"].items())

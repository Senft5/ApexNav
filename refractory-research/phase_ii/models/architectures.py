"""Evaluators for architectures the isotropic powder model (material.py) cannot represent (Phase II-B).

Each evaluator is an analytical model built from separately stated physics, not a fit:

  needle_network  rigid felt of sub-micrometre needles or plates grown from water and then fired
                  (inherited porosity, drying-collapse criterion, Knudsen gas, sparse network conduction)
  fibre_felt      fibre mats and felts ("inorganic carbon felt"), with optional particulate opacifier
  laminate        sheets or platelets across the heat flow with gas gaps, contacts and surface radiation
  foam            cellular bodies (cell size, wall material, open or closed cells, cell-gas pressure)

All return k(T) for three scenarios (optimistic / central / conservative) in the same shape as the powder model.
Constants marked ASSUMED are handbook-class values recalled by the investigator and not re-sourced; they are inputs
to screening, not evidence.  Nothing here has been measured by this project.

Units: SI. T in kelvin, lengths in metres unless a parameter name says _um or _nm, k in W/(m K).
"""
from __future__ import annotations

import math

import numpy as np

from models import radiation as p1rad  # Phase I, read-only
from phase_ii.models import gases, material
from phase_ii.models.material import ops

SIGMA = 5.670374419e-8
GAMMA_WATER = 0.072  # N/m, surface tension of water near room temperature
SCEN = ("low", "mid", "high")
IDX = {"low": 0, "mid": 1, "high": 2}
PORE_MULT = (0.7, 1.0, 1.6)        # same pore-size scenario factors as material.SCEN
OPAC_EFF = (1.0, 0.75, 0.25)       # same opacifier efficiencies as material.SCEN
MODEL_FORM = 0.25                  # these models have fewer validation points than the powder model: wider band

# Solid conductivity k = k300 * (300/T)**k_exp, true density kg/m3, Young's modulus Pa.  ASSUMED class values.
SOLIDS = {
    "silica_glass":       dict(k300=1.38, k_exp=-0.30, rho=2200, E=70e9),
    "aluminosilicate":    dict(k300=1.40, k_exp=-0.20, rho=2600, E=80e9),   # RCF / AES fibre glass
    "basalt_glass":       dict(k300=1.20, k_exp=-0.20, rho=2800, E=85e9),
    "anhydrite":          dict(k300=4.5,  k_exp=0.70,  rho=2960, E=70e9),
    "fired_ettringite":   dict(k300=2.5,  k_exp=0.50,  rho=2900, E=50e9),   # anhydrite + lime + calcium aluminate, nanocrystalline
    "ettringite":         dict(k300=1.0,  k_exp=0.0,   rho=1770, E=22e9),   # green needle, for the drying criterion only
    "gypsum":             dict(k300=1.3,  k_exp=0.0,   rho=2320, E=40e9),
    "magnesia":           dict(k300=45.0, k_exp=1.30,  rho=3580, E=250e9),
    "transition_alumina": dict(k300=6.0,  k_exp=0.50,  rho=3600, E=150e9),
    "fired_clay":         dict(k300=1.2,  k_exp=0.10,  rho=2600, E=60e9),   # microporous brick wall; set on grade-23 firebrick
    "hydroxyapatite":     dict(k300=1.3,  k_exp=0.20,  rho=3150, E=100e9),
    "mica_through":       dict(k300=0.50, k_exp=0.0,   rho=2800, E=60e9),   # across the cleavage plane
    "mica_inplane":       dict(k300=3.5,  k_exp=0.50,  rho=2800, E=170e9),  # along the cleavage plane (flat crystal)
    "exfoliated_inplane": dict(k300=2.0,  k_exp=0.50,  rho=2500, E=60e9),   # wrinkled exfoliated lamella; set on loose vermiculite at 25 C
    "soda_silicate":      dict(k300=1.0,  k_exp=-0.30, rho=2450, E=60e9),
    "stainless":          dict(k300=15.0, k_exp=-0.35, rho=7900, E=190e9),
    "carbon_fibre":       dict(k300=8.0,  k_exp=0.0,   rho=1800, E=30e9),   # isotropic pitch/rayon felt fibre, across axis mix
}


class ArchError(ValueError):
    pass


def k_solid(sid, T):
    s = SOLIDS[sid] if isinstance(sid, str) else sid
    return s["k300"] * (300.0 / T) ** s["k_exp"]


def _solid(sid):
    if isinstance(sid, str):
        if sid not in SOLIDS:
            raise ArchError(f"unknown solid '{sid}'; known: {sorted(SOLIDS)}")
        return SOLIDS[sid]
    for key in ("k300", "k_exp", "rho"):
        if key not in sid:
            raise ArchError("a custom solid needs k300, k_exp and rho")
    return sid


def lam_rosseland_um(T):
    """Wavelength that carries the Rosseland-weighted flux, about 3600/T um (3.3 um at 816 C)."""
    return 3600.0 / T


def q_transport(d_m, T, opaque):
    """Transport (momentum-transfer) extinction efficiency of a long cylinder of diameter d, random orientation.

    Dielectric fibres: forward-peaked scattering, plateau 0.35 for d above the wavelength, Rayleigh fall-off (x^3)
    below.  The plateau is calibrated on one point (128 kg/m3 ceramic-fibre blanket at 800 C) and checked on stone
    wool at 600 C (tests).  Opaque fibres (carbon, metals, SiC): absorption, about x/(0.7+x).
    """
    x = math.pi * d_m / (lam_rosseland_um(T) * 1e-6)
    return x / (0.7 + x) if opaque else 0.35 * x ** 3 / (1.0 + x ** 3)


def e_particles(opacifier, T, eff, base=material.E_FLOOR):
    """Rosseland-mean specific extinction (m2 per kg of body) of dispersed opacifier grains plus a grey base."""
    p = material.precursors()
    spec = np.full(ops.LAM_UM.shape, float(base))
    for i, w in (opacifier or {}).items():
        if i not in p or p[i]["family"] != "opacifier":
            raise ArchError(f"opacifier '{i}' is not an opacifier in data/precursors.csv")
        spec = spec + w * material._spectrum(p[i]["optics"]) * eff
    e, _ = p1rad.rosseland_mean(ops.LAM_UM * 1e-6, spec, T)
    return float(e)


def k_rad(e_m2_kg, rho, T):
    return 16.0 * SIGMA * T ** 3 / (3.0 * e_m2_kg * rho)


def _gas(arch, T, D_m):
    return float(gases.k_pore(arch.get("gas", "air"), T, D_m, arch.get("pressure_Pa", gases.P_ATM)))


def _maxwell_gas_continuous(kg, ks, phi_s):
    """Maxwell-Eucken, gas continuous, solid dispersed: the no-contact part of the conduction."""
    return kg * (ks + 2 * kg + 2 * phi_s * (ks - kg)) / (ks + 2 * kg - phi_s * (ks - kg))


# ------------------------------------------------------------------------------------------------------------------
# drying-collapse criterion for a wet needle or fibre network (derived; DECISIONS.md P2-D10)
# ------------------------------------------------------------------------------------------------------------------
VAN_WYK = (0.3, 0.1, 0.03)  # network stiffness constant k in P = k E phi^3: cemented 3-D / typical / weak planar


def phi_dry_stable(d_m, E_Pa, kvw, gamma=GAMMA_WATER):
    """Smallest solid fraction at which a random needle network resists the capillary pressure of drying.

    Capillary pressure of the receding water in pores of hydraulic diameter D = d(1-phi)/phi is 4 gamma / D.
    A fibre network resists compression with P = k E phi^3 (van Wyk).  Equating: phi^2 (1 - phi) = 4 gamma/(k E d).
    Below this fraction the network is squeezed until it reaches it.
    """
    rhs = 4.0 * gamma / (kvw * E_Pa * d_m)
    lo, hi = 1e-4, 0.66  # phi^2(1-phi) is increasing up to 2/3
    if rhs >= hi * hi * (1 - hi):
        return hi
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        if mid * mid * (1 - mid) < rhs:
            lo = mid
        else:
            hi = mid
    return hi


def crush_strength_kPa(phi_s, sigma_s_MPa=60.0):
    """Gibson-Ashby brittle open-cell estimate, 0.2 sigma_s phi^1.5 (order of magnitude only)."""
    return 0.2 * sigma_s_MPa * 1e3 * phi_s ** 1.5


# ------------------------------------------------------------------------------------------------------------------
# needle / plate network grown from water, then fired (pseudomorph)
# ------------------------------------------------------------------------------------------------------------------
XI = {"cemented": (0.12, 0.20, 0.30), "bonded": (0.04, 0.10, 0.20), "touching": (0.005, 0.015, 0.04)}


def needle_network(a, T, s):
    """a: dict(type='needle_network', green=dict(d_nm, phi, solid), fired=dict(solid, mass_yield, lateral_keep),
    shrink_linear=(lo, mid, hi), junction='cemented'|'bonded'|'touching', opacifier={id: w}, ...)"""
    i = IDX[s]
    g, f = a["green"], a["fired"]
    gs, fs = _solid(g["solid"]), _solid(f["solid"])
    d_g = g["d_nm"] * 1e-9
    # 1. drying: the wet network is squeezed to the stable fraction if it was set leaner than that
    phi_stable = phi_dry_stable(d_g, gs.get("E", 30e9), VAN_WYK[i])
    phi_g = max(g["phi"], phi_stable) if a.get("dried_from_water", True) else g["phi"]
    # 2. firing: each needle keeps its outline less a lateral shrink; mass yield and densities give its porosity
    keep = f.get("lateral_keep", 1.0)                       # fired needle diameter / green diameter
    d_f = d_g * keep
    solid_vol_ratio = f["mass_yield"] * gs["rho"] / fs["rho"]   # true solid volume fired / green needle volume
    p_int = max(0.0, 1.0 - solid_vol_ratio / keep ** 2)        # nanoporosity inside the fired needle
    sh = a.get("shrink_linear", (0.0, 0.03, 0.10))[i]          # macroscopic linear firing shrinkage
    phi_env = min(0.9, phi_g * keep ** 2 / (1.0 - sh) ** 3)    # volume fraction of needle envelopes, fired
    phi_true = phi_env * (1.0 - p_int)
    w_op = sum((a.get("opacifier") or {}).values())
    rho = phi_true * fs["rho"] / (1.0 - w_op)
    # 3. gas in the spaces between needles (hydraulic diameter), Knudsen-limited
    D = PORE_MULT[i] * d_f * (1.0 - phi_env) / phi_env
    kg = _gas(a, T, D)
    k_needle = k_solid(fs, T) * (1.0 - p_int) ** 1.5
    k_nc = _maxwell_gas_continuous(kg, k_needle, phi_env)
    # 4. conduction through the connected network
    xi = XI[a.get("junction", "bonded")][i]
    k_net = xi * phi_env * k_needle
    # 5. radiation: sub-wavelength needles scatter almost nothing; opacifier grains do the work
    e_needle = q_transport(d_f, T, False) / (fs["rho"] * (1 - p_int) * d_f) * (1.0 - w_op)
    e = e_particles(a.get("opacifier"), T, OPAC_EFF[i], base=material.E_FLOOR + e_needle)
    kr = k_rad(e, rho, T)
    return dict(total=k_nc + k_net + kr, conduction=k_nc + k_net, rad=kr, contact=k_net, rho=rho, D_nm=D * 1e9,
                phi_env=phi_env, phi_true=phi_true, p_int=p_int, phi_stable=phi_stable, phi_green=phi_g, e=e,
                strength_kPa=crush_strength_kPa(phi_true))


# ------------------------------------------------------------------------------------------------------------------
# fibre felt / mat
# ------------------------------------------------------------------------------------------------------------------
XI_FELT = {"planar": (0.003, 0.008, 0.02), "random": (0.01, 0.03, 0.08), "bonded": (0.04, 0.10, 0.20)}


def fibre_felt(a, T, s):
    """a: dict(type='fibre_felt', fibre=dict(d_um, solid, shot_frac, opaque), bulk_density, orientation, opacifier)"""
    i = IDX[s]
    fb = a["fibre"]
    so = _solid(fb["solid"])
    d = fb["d_um"] * 1e-6
    w_op = sum((a.get("opacifier") or {}).values())
    rho = a["bulk_density"]
    shot = fb.get("shot_frac", 0.0)
    phi = rho * (1.0 - w_op) / so["rho"]
    phi_f = phi * (1.0 - shot)                       # shot is ballast: it adds mass, not surface
    D = PORE_MULT[i] * d * (1.0 - phi) / max(phi_f, 1e-6)
    kg = _gas(a, T, D)
    ks = k_solid(so, T)
    k_nc = _maxwell_gas_continuous(kg, ks, phi)
    k_net = XI_FELT[a.get("orientation", "planar")][i] * phi * ks
    e_f = q_transport(d, T, bool(fb.get("opaque", False))) / (so["rho"] * d) * (1.0 - shot) * (1.0 - w_op)
    e = e_particles(a.get("opacifier"), T, OPAC_EFF[i], base=e_f)
    kr = k_rad(e, rho, T)
    return dict(total=k_nc + k_net + kr, conduction=k_nc + k_net, rad=kr, contact=k_net, rho=rho, D_nm=D * 1e9,
                phi_true=phi, e=e)


# ------------------------------------------------------------------------------------------------------------------
# laminate: sheets or platelets across the heat flow
# ------------------------------------------------------------------------------------------------------------------
def laminate(a, T, s):
    """a: dict(type='laminate', sheet=dict(t_um, solid, emissivity=(lo, mid, hi)), gap_um,
    contact=dict(area_frac=(lo, mid, hi), k=...)): one period = sheet + gap; the gap carries gas conduction (Knudsen
    in the gap width), surface-to-surface radiation and conduction through the touching area fraction."""
    i = IDX[s]
    sh = a["sheet"]
    so = _solid(sh["solid"])
    t = sh["t_um"] * 1e-6
    gap = a["gap_um"] * 1e-6 * PORE_MULT[i]
    eps = sh.get("emissivity", (0.3, 0.5, 0.8))
    eps = eps[i] if isinstance(eps, (tuple, list)) else eps
    c = a.get("contact", {})
    af = c.get("area_frac", (0.002, 0.01, 0.03))
    af = af[i] if isinstance(af, (tuple, list)) else af
    ks = k_solid(so, T)
    k_c = c.get("k", ks)                                    # spacer or asperity material
    h_gas = _gas(a, T, gap) / gap * (1.0 - af)
    h_rad = 4.0 * SIGMA * T ** 3 / (2.0 / eps - 1.0) * (1.0 - af)
    h_con = af * k_c / gap
    r = t / ks + 1.0 / (h_gas + h_rad + h_con)
    k = (t + gap) / r
    rho = (t * so["rho"] + af * gap * c.get("rho", so["rho"])) / (t + gap)
    part = (t + gap) / (t / ks + 1.0 / max(h_rad, 1e-12))
    return dict(total=k, conduction=(t + gap) / (t / ks + 1.0 / (h_gas + h_con)), rad=part, contact=h_con * (t + gap),
                rho=rho, D_nm=gap * 1e9, phi_true=t / (t + gap), e=float("nan"))


# ------------------------------------------------------------------------------------------------------------------
# lamellar bodies: stacks of thin plates with gaps, anisotropic, with an orientation distribution
# ------------------------------------------------------------------------------------------------------------------
def lamellar(a, T, s):
    """Anisotropic stack of thin plates (exfoliated flakes, mica or clay platelets) separated by gas gaps.

    a: dict(type='lamellar',
            sheet=dict(t_um, through='mica_through', inplane='mica_inplane', n=1.6, absorb=(lo, mid, hi)),
            gap_um,                                  # mean gap between plates inside a grain
            path=dict(L_um=(lo, mid, hi), contact_nm=(lo, mid, hi) | None),
                # solid route from plate to plate: distance L along a plate between its support above and its
                # support below; contact_nm = radius of a touching contact (None = plates joined, as in a fold)
            misalign_deg=(lo, mid, hi) | orientation='random',
            bed=dict(void_frac, void_um))            # optional voids between grains

    Through the stack: plate and gap in series (gas with Knudsen confinement in the gap), plus the solid route
    plate -> contact -> plate (spreading in a thin plate in series with a constriction), plus radiation crossing N
    partly reflecting, partly absorbing plates per metre.  Along the stack: solid fraction x in-plane conductivity
    plus gas.  A plate tilted by theta carries k_perp cos^2 + k_par sin^2 (upper, Voigt, estimate over the
    orientation distribution).  ASSUMED: contact radius, thin-film reflectance law, slot radiation along the plates.
    """
    i = IDX[s]
    pick = lambda v: v[i] if isinstance(v, (tuple, list)) else v
    sh = a["sheet"]
    th, ip = _solid(sh.get("through", "mica_through")), _solid(sh.get("inplane", "mica_inplane"))
    t = sh["t_um"] * 1e-6
    g = a["gap_um"] * 1e-6 * PORE_MULT[i]
    p = t + g
    f = t / p
    k_th, k_in = k_solid(th, T), k_solid(ip, T)
    kg = _gas(a, T, g)
    # solid route through contacts or folds
    path = a.get("path", {})
    L = pick(path.get("L_um", (200.0, 100.0, 50.0))) * 1e-6
    rc = path.get("contact_nm", (10.0, 30.0, 100.0))
    if rc is None:
        G = k_in * t                                   # joined plates: conductance per unit depth k t / L, area L
        k_bridge = G * p / L ** 2
    else:
        rc = pick(rc) * 1e-9
        G = 1.0 / (math.log(max(L / rc, 2.0)) / (2.0 * math.pi * k_in * t) + 1.0 / (2.0 * k_th * rc))
        k_bridge = G * p / L ** 2
    k_perp = p / (t / k_th + g / kg) + k_bridge
    # radiation across the plates: each plate a partial shield
    n = sh.get("n", 1.6)
    r1 = ((n - 1.0) / (n + 1.0)) ** 2
    x = 4.0 * n * t / (lam_rosseland_um(T) * 1e-6)
    R = 2.0 * r1 / (1.0 + r1) * x ** 2 / (1.0 + x ** 2) * OPAC_EFF[i]
    A = pick(sh.get("absorb", (0.0, 0.0, 0.0)))
    res = (R + 0.5 * A) / max(1.0 - R - 0.5 * A, 1e-3)
    k_rad_perp = 4.0 * SIGMA * T ** 3 * p / max(res, 1e-4)
    # along the plates
    wall = max(A + R, 0.05)
    k_rad_par = 4.0 * SIGMA * T ** 3 * g * (2.0 - wall) / wall
    # along the plates: continuous lamellae conduct over their whole length; separate platelets must hand the heat
    # from plate to plate through the gas over the overlap (shear lag), which throttles the in-plane route
    lag = 1.0 if path.get("contact_nm", 0) is None else 1.0 / (1.0 + k_in * t * g / (kg * L ** 2))
    k_par = f * k_in * lag + (1.0 - f) * kg
    if a.get("orientation") == "random":
        s2 = 2.0 / 3.0
    else:
        s2 = math.sin(math.radians(pick(a.get("misalign_deg", (5.0, 12.0, 25.0))))) ** 2
    cond = k_perp * (1.0 - s2) + k_par * s2
    rad = k_rad_perp * (1.0 - s2) + min(k_rad_par, 4.0 * SIGMA * T ** 3 * L) * s2
    rho = f * th["rho"]
    contact = k_bridge * (1.0 - s2) + f * k_in * lag * s2
    bed = a.get("bed")
    if bed:
        ev, dv = bed["void_frac"], bed["void_um"] * 1e-6 * PORE_MULT[i]
        k_void = _gas(a, T, dv) + 4.0 * SIGMA * T ** 3 * dv
        tot = (cond + rad) ** (1.0 - ev) * k_void ** ev      # geometric mean of grains and voids (ASSUMED)
        scale = tot / (cond + rad)
        cond, rad, contact, rho = cond * scale, rad * scale, contact * scale, rho * (1.0 - ev)
    return dict(total=cond + rad, conduction=cond, rad=rad, contact=contact, rho=rho, D_nm=g * 1e9, phi_true=f,
                e=float("nan"), k_perp=k_perp + k_rad_perp, k_par=k_par + k_rad_par, sin2=s2)


# ------------------------------------------------------------------------------------------------------------------
# cellular foam
# ------------------------------------------------------------------------------------------------------------------
def foam(a, T, s):
    """a: dict(type='foam', solid, bulk_density, cell_um, strut_frac=0.8, walls='opaque'|'clear', opacifier,
    cell_pressure_Pa (closed cells only))"""
    i = IDX[s]
    so = _solid(a["solid"])
    rho = a["bulk_density"]
    w_op = sum((a.get("opacifier") or {}).values())
    rel = rho * (1.0 - w_op) / so["rho"]
    d = a["cell_um"] * 1e-6 * PORE_MULT[i]
    fs = a.get("strut_frac", 0.8)
    press = a.get("cell_pressure_Pa", a.get("pressure_Pa", gases.P_ATM))
    kg = float(gases.k_pore(a.get("gas", "air"), T, d, press)) * (1.0 - rel)
    ks = k_solid(so, T) * rel * (2.0 / 3.0 - fs / 3.0) * (0.8, 1.0, 1.25)[i]     # Glicksman
    beta = 4.10 * math.sqrt(fs * rel) / d                                         # struts (Glicksman)
    if a.get("walls", "opaque") == "opaque":
        beta = max(beta, 2.5 / d)                                                 # each wall crossing stops the ray
    e_op = e_particles(a["opacifier"], T, OPAC_EFF[i], base=1e-3) if a.get("opacifier") else 0.0
    beta += e_op * rho
    kr = 16.0 * SIGMA * T ** 3 / (3.0 * beta)
    return dict(total=kg + ks + kr, conduction=kg + ks, rad=kr, contact=ks, rho=rho, D_nm=d * 1e9, phi_true=rel,
                e=beta / rho, strength_kPa=crush_strength_kPa(rel))


TYPES = {"needle_network": needle_network, "fibre_felt": fibre_felt, "laminate": laminate, "lamellar": lamellar, "foam": foam}


def k_at(a, T, scenario="mid"):
    if a.get("type") not in TYPES:
        raise ArchError(f"architecture type must be one of {sorted(TYPES)}")
    return TYPES[a["type"]](a, float(T), scenario)


def k_scenarios(a, T):
    r = {s: k_at(a, T, s) for s in SCEN}
    mid = r["mid"]["total"]
    lo = min(r["low"]["total"], mid * (1 - MODEL_FORM))
    hi = max(r["high"]["total"], mid * (1 + MODEL_FORM))
    return lo, mid, hi, r


def cost_per_L(a, which="mid"):
    """Ingredient cost per litre of finished body.  a['ingredients'] = [dict(name, kg_per_kg_body, usd_kg=(lo, mid, hi),
    basis)], with kg_per_kg_body counted on the finished (fired) mass at the central density."""
    rho = k_at(a, 1089.15, "mid")["rho"]
    j = IDX[{"low": "low", "mid": "mid", "high": "high"}[which]]
    tot = 0.0
    for ing in a.get("ingredients", []):
        price = ing["usd_kg"]
        tot += ing["kg_per_kg_body"] * (price[j] if isinstance(price, (tuple, list)) else price)
    return rho / 1000.0 * tot


def validate(a):
    if not isinstance(a, dict) or a.get("type") not in TYPES:
        raise ArchError(f"arch.type must be one of {sorted(TYPES)}")
    if "t_limit_C" not in a or "t_limit_basis" not in a:
        raise ArchError("arch needs t_limit_C and t_limit_basis (where the service limit comes from)")
    if not a.get("ingredients"):
        raise ArchError("arch needs ingredients (name, kg_per_kg_body, usd_kg, basis) so that cost can be stated")
    for ing in a["ingredients"]:
        for key in ("name", "kg_per_kg_body", "usd_kg", "basis"):
            if key not in ing:
                raise ArchError(f"ingredient missing '{key}'")
    k_at(a, 1089.15, "mid")  # raises on missing or wrong parameters


# ------------------------------------------------------------------------------------------------------------------
# equilibrium CO2 pressure over carbonates (for self-gettering closed cells).  ASSUMED textbook fits.
# ------------------------------------------------------------------------------------------------------------------
def p_co2_Pa(carbonate, T):
    """CaCO3: log10 p(atm) = 7.079 - 8308/T (1 atm near 895 C).  SrCO3: van't Hoff with dH = 234 kJ/mol and 1 atm at
    1485 K.  Both recalled, not re-sourced; good to a factor of about two."""
    if carbonate == "CaCO3":
        return 101325.0 * 10 ** (7.079 - 8308.0 / T)
    if carbonate == "SrCO3":
        return 101325.0 * math.exp(-234e3 / 8.314 * (1.0 / T - 1.0 / 1485.0))
    raise ArchError(carbonate)

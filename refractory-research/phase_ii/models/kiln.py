"""Cylindrical kiln heat loss: radial wall by the Kirchhoff transform, flat lid and floor (Phase II-B).

Wall: for each annular layer, heat per unit height Q' = 2 pi [Theta(T_in) - Theta(T_out)] / ln(r_out / r_in), with
Theta(T) the integral of k dT.  The shell loses heat by natural convection and radiation (Phase I exterior_flux).
Lid and floor: flat walls (Phase I solver) over the mean of the chamber and shell cross-sections; corner effects
are not resolved, so the end losses are approximate.  The hot face is the outer surface of the chamber (pot).
"""
from __future__ import annotations

import math

import numpy as np
from scipy.optimize import brentq

from models import wall as p1wall  # Phase I, read-only
from phase_ii.models import system

T_AMB = 298.15


def _theta(kf):
    grid = np.linspace(290.0, 1500.0, 122)
    kv = np.array([kf(float(t)) for t in grid])
    cum = np.concatenate([[0.0], np.cumsum(0.5 * (kv[1:] + kv[:-1]) * np.diff(grid))])
    return (lambda T: float(np.interp(T, grid, cum))), (lambda th: float(np.interp(th, cum, grid)))


def radial(layers, r_in_m, T_hot, scenario, emissivity=0.8):
    """layers: [dict(thickness_mm, material|component|arch)], hot to cold.  Returns W per metre height and radii."""
    th = [_theta(system._layer_k(s, scenario)) for s in layers]
    radii = [r_in_m]
    for s in layers:
        radii.append(radii[-1] + s["thickness_mm"] / 1000.0)

    def profile(qp):
        T, temps = T_hot, [T_hot]
        for (f, inv), a, b in zip(th, radii[:-1], radii[1:]):
            target = f(T) - qp * math.log(b / a) / (2 * math.pi)
            if target <= f(T_AMB):
                return None
            T = inv(target)
            temps.append(T)
        return temps

    def resid(qp):
        temps = profile(qp)
        if temps is None:
            return -1.0
        return p1wall.exterior_flux(temps[-1], T_AMB, emissivity) * 2 * math.pi * radii[-1] - qp

    qp = brentq(resid, 1e-3, p1wall.exterior_flux(T_hot, T_AMB, emissivity) * 2 * math.pi * radii[-1], xtol=1e-4)
    return qp, profile(qp), radii


def _end_area(k, r1, r_out):
    """Area through which lid and floor lose heat: mean of chamber and outer radius, or the radius given as
    end_r_mm (use it when an outer wrap does not cover the lid and floor)."""
    if k.get("end_r_mm"):
        return math.pi * (k["end_r_mm"] / 1000.0) ** 2
    return math.pi * ((r1 + r_out) / 2) ** 2


def evaluate(k):
    """k: dict(r_chamber_mm, height_mm, wall=[layers], lid=[layers], floor=[layers], t_hot_C=816, power_W)."""
    T_hot = k.get("t_hot_C", 816.0) + 273.15
    r1 = k["r_chamber_mm"] / 1000.0
    H = k["height_mm"] / 1000.0
    out, viol = {}, []
    for s in ("low", "mid", "high"):
        qp, temps, radii = radial(k["wall"], r1, T_hot, s)
        a_end = _end_area(k, r1, radii[-1])
        ends = {}
        for name in ("lid", "floor"):
            ls = [p1wall.Layer(x.get("name", name), x["thickness_mm"] / 1000.0, system._layer_k(x, s)) for x in k[name]]
            ends[name] = p1wall.solve_wall(ls, T_hot, T_AMB)["q_W_m2"] * a_end
        out[s] = dict(wall=qp * H, lid=ends["lid"], floor=ends["floor"], total=qp * H + ends["lid"] + ends["floor"],
                      shell_C=temps[-1] - 273.15, interface_C=[t - 273.15 for t in temps])
    for i, (layer, t) in enumerate(zip(k["wall"], out["mid"]["interface_C"])):
        lim = system.layer_limit_C(layer)
        if t > lim + 1e-6:
            viol.append(f"wall layer {i} hot side {t:.0f} C > limit {lim:.0f} C")
    for name in ("lid", "floor"):
        lim = system.layer_limit_C(k[name][0])
        if T_hot - 273.15 > lim + 1e-6:
            viol.append(f"{name} hot layer at {T_hot - 273.15:.0f} C > limit {lim:.0f} C")
    radii = [r1]
    usd = 0.0
    for layer in k["wall"]:
        r2 = radii[-1] + layer["thickness_mm"] / 1000.0
        usd += math.pi * (r2 ** 2 - radii[-1] ** 2) * H * 1000.0 * system.layer_cost_per_L(layer)
        radii.append(r2)
    a_end = _end_area(k, r1, radii[-1])
    for name in ("lid", "floor"):
        usd += sum(a_end * x["thickness_mm"] * system.layer_cost_per_L(x) for x in k[name])
    m = out["mid"]
    return dict(Q_low=out["low"]["total"], Q_mid=m["total"], Q_high=out["high"]["total"], Q_wall=m["wall"], Q_lid=m["lid"],
                Q_floor=m["floor"], shell_C=round(m["shell_C"], 1), interface_C=[round(t, 1) for t in m["interface_C"]],
                usd_total=usd, violations=viol, power_W=k.get("power_W"),
                holds_on_power=(None if not k.get("power_W") else bool(out["high"]["total"] <= k["power_W"])))

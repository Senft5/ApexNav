"""Whole-wall evaluation of multilayer candidates (hot face 816 C, room 25 C).

Layers are given hot to cold.  Each layer is either a purchased component
(models/components.py) or a modelled material (models/material.py).  The Phase I wall
solver is reused unchanged.  A layer whose hot side exceeds the lowest temperature limit
of its ingredients is reported as a violation; the system is then not acceptable.
"""
from __future__ import annotations

from functools import lru_cache
import json

import numpy as np

from models import wall as p1wall  # Phase I

from . import architectures, components, material

T_HOT = 816.0 + 273.15
T_AMB = 298.15
Q_TARGET = 600.0


_KCACHE = {}


def _layer_k(spec, scenario):
    if "component" in spec:
        f = components.kfun(spec["component"])
        mult = {"low": 0.9, "mid": 1.0, "high": 1.1}[scenario]
        return lambda T: mult * f(T)
    is_arch = "arch" in spec
    mat = spec["arch"] if is_arch else spec["material"]
    key = json.dumps(mat, sort_keys=True)
    if key not in _KCACHE:  # one grid per material, all three scenarios
        grid = np.linspace(300.0, 1400.0, 12)
        fn = architectures.k_scenarios if is_arch else material.k_scenarios
        _KCACHE[key] = (grid, np.array([fn(mat, float(T))[:3] for T in grid]))
    grid, vals = _KCACHE[key]
    col = vals[:, {"low": 0, "mid": 1, "high": 2}[scenario]]
    return lambda T: float(np.interp(T, grid, col))


def layer_limit_C(spec):
    if "component" in spec:
        return components.COMPONENTS[spec["component"]]["limit_C"]
    if "arch" in spec:
        return spec["arch"]["t_limit_C"]
    p = material.precursors()
    return min(p[i]["t_limit_C"] for i, w in spec["material"]["solids"].items() if w > 0.02)


def layer_cost_per_L(spec, which="price_mid"):
    if "component" in spec:
        return components.COMPONENTS[spec["component"]]["usd_per_L"]
    if "arch" in spec:
        return architectures.cost_per_L(spec["arch"], which.replace("price_", ""))
    return material.cost_per_L(spec["material"], which)


def solve(layers, scenario="mid", scale=1.0):
    ls = [p1wall.Layer(s.get("name", f"L{i}"), scale * s["thickness_mm"] / 1000.0, _layer_k(s, scenario))
          for i, s in enumerate(layers)]
    return p1wall.solve_wall(ls, T_HOT, T_AMB)


def evaluate(layers):
    """Flux as drawn (three scenarios), limits, cost, and the uniform scale that gives 600 W/m2."""
    out = {}
    res = {s: solve(layers, s) for s in ("low", "mid", "high")}
    mid = res["mid"]
    temps = [t - 273.15 for t in mid["interface_T_K"]]
    viol = []
    for i, s in enumerate(layers):
        lim = layer_limit_C(s)
        if temps[i] > lim + 1e-6:
            viol.append(f"layer {i} ({s.get('name', '')}) hot side {temps[i]:.0f} C > limit {lim:.0f} C")
    thick = sum(s["thickness_mm"] for s in layers)
    cost = sum(s["thickness_mm"] * layer_cost_per_L(s) for s in layers)  # mm * $/L = $/m2
    out.update(q_low=res["low"]["q_W_m2"], q_mid=mid["q_W_m2"], q_high=res["high"]["q_W_m2"],
               interface_C=[round(t, 1) for t in temps], cold_face_C=round(temps[-1], 1), thickness_mm=thick,
               usd_per_m2=cost, k_eff_system=mid["k_eff_system_W_mK"], violations=viol)
    # uniform scale to reach the target flux on the conservative (high-k) scenario
    lo, hi = 0.05, 20.0
    for _ in range(40):
        m = (lo * hi) ** 0.5
        if solve(layers, "high", m)["q_W_m2"] > Q_TARGET:
            lo = m
        else:
            hi = m
    out.update(scale_for_600=hi, thickness_mm_for_600=thick * hi, usd_per_m2_for_600=cost * hi)
    return out

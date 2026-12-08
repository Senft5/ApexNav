"""Tests for the physics modules.  Run from the workspace root:  pytest tests -q"""
import math
import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from models import air, gas, mie, radiation, wall  # noqa: E402


def test_air_conductivity_against_independent_table():
    # Independent check values (Incropera & DeWitt, Table A.4, air at 1 atm, older NBS
    # data): 300 K 0.0263, 600 K 0.0469, 1000 K 0.0667 W/mK.  The NIST-WebBook-based
    # N2/O2/Ar mixture is 1-3 % lower at mid temperatures; 4 % tolerance documents that
    # the two independent sources agree to that level (air k is known to ~3 %).
    for T, k in ((300, 0.0263), (600, 0.0469), (1000, 0.0667)):
        assert float(air.conductivity(T)) == pytest.approx(k, rel=0.04)


def test_air_no_silent_extrapolation():
    with pytest.raises(ValueError):
        air.conductivity(1500.0)


def test_mean_free_path_scale():
    assert float(air.mean_free_path(300.0)) == pytest.approx(67e-9, rel=0.03)
    assert float(air.mean_free_path(1089.15)) > 4.0 * float(air.mean_free_path(300.0))


def test_kaganer_limits():
    T = 1089.15
    assert float(gas.k_gas_pore(T, 1.0)) == pytest.approx(float(air.conductivity(T)), rel=1e-5)
    assert float(gas.k_gas_pore(T, 1e-9)) < 1e-3 * float(air.conductivity(T)) * 10
    # parallel bound >= series bound
    d, f = gas.lognormal_pores(300e-9, 3.0)
    assert gas.k_gas_distribution(T, d, f, mode="parallel") >= gas.k_gas_distribution(T, d, f, mode="series")


def test_mie_reference_and_limits():
    q_ext, q_sca, g = mie.mie_q(10.0, 1.5)
    assert q_ext == pytest.approx(2.8820, abs=2e-4)      # Bohren & Huffman / Wiscombe benchmark
    assert q_sca == pytest.approx(q_ext, rel=1e-9)        # no absorption -> energy conservation
    assert g == pytest.approx(0.7429, abs=5e-4)
    x, m = 0.05, 1.5 + 0j                                  # Rayleigh limit
    q_ext, q_sca, _ = mie.mie_q(x, m)
    a = (m * m - 1) / (m * m + 2)
    assert q_sca == pytest.approx(8 / 3 * x ** 4 * abs(a) ** 2, rel=0.01)
    q_ext, _, _ = mie.mie_q(2000.0, 1.5 + 0.01j)          # geometric-optics limit -> 2
    assert q_ext == pytest.approx(2.0, abs=0.03)


def test_rosseland_grey_medium_and_krad():
    lam = np.geomspace(0.3e-6, 200e-6, 3000)
    e, cov = radiation.rosseland_mean(lam, np.full(lam.shape, 42.0), 1089.15)
    assert e == pytest.approx(42.0, rel=1e-9) and cov > 0.99
    # hand value: 16*sigma*T^3/(3*e*rho) at 1089.15 K, e=50 m2/kg, rho=300 kg/m3
    T = 1089.15
    assert float(radiation.k_rad_rosseland(T, 50.0, 300.0)) == pytest.approx(
        16 * 5.670374419e-8 * T ** 3 / (3 * 50 * 300), rel=1e-12)


def test_wall_constant_k_analytic():
    k = 0.05
    res = wall.solve_wall([wall.Layer("slab", 0.1, lambda T: k)], 1089.15, 298.15)
    tc = res["cold_face_T_K"]
    assert res["q_W_m2"] == pytest.approx(k * (1089.15 - tc) / 0.1, rel=1e-5)
    assert res["q_W_m2"] == pytest.approx(wall.exterior_flux(tc, 298.15, 0.9), rel=1e-5)
    assert res["k_eff_system_W_mK"] == pytest.approx(k, rel=1e-5)


def test_wall_two_layers_flux_continuity():
    layers = [wall.Layer("a", 0.05, lambda T: 0.03 + 4e-5 * (T - 300)),
              wall.Layer("b", 0.05, lambda T: 0.10)]
    res = wall.solve_wall(layers, 1089.15, 298.15)
    t0, t1, t2 = res["interface_T_K"]
    qa = (0.03 * (t0 - t1) + 2e-5 * ((t0 - 300) ** 2 - (t1 - 300) ** 2)) / 0.05
    qb = 0.10 * (t1 - t2) / 0.05
    assert qa == pytest.approx(res["q_W_m2"], rel=1e-4)
    assert qb == pytest.approx(res["q_W_m2"], rel=1e-4)

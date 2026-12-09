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


# ---- composition model, validation and analysis guards (added iteration 3) ----
def test_body_bookkeeping_and_monotonic_trends():
    from models.body import Mix
    T = 1089.15
    m = Mix({"FS": 0.75, "ZR": 0.22, "GF": 0.03}, 300)
    p = m.parts(T)
    assert abs(p["solid"] + p["gas"] + p["rad"] - p["total"]) < 1e-12
    assert 0.8 < m.porosity < 0.9
    # more opacifier -> less radiation; unopacified body is radiation dominated at 816 C
    bare = Mix({"FS": 0.97, "GF": 0.03}, 300).parts(T)
    assert bare["rad"] > 2 * p["rad"] and bare["total"] > 0.08
    # pigment-fine opacifier is far weaker than ~1.5 um opacifier (Mie)
    fine = Mix({"FS": 0.75, "ZR": 0.22, "GF": 0.03}, 300, opacifier_d50={"ZR": 0.2}).parts(T)
    assert fine["rad"] > 1.5 * p["rad"]
    # coarser silica (fume) at equal density -> larger pores -> more gas conduction
    fume = Mix({"SF": 0.75, "ZR": 0.22, "GF": 0.03}, 300).parts(T)
    assert fume["gas"] > p["gas"]
    # lower pressure lowers the gas term only
    lowp = Mix({"FS": 0.75, "ZR": 0.22, "GF": 0.03}, 300, pressure=2.0e4).parts(T)
    assert lowp["gas"] < p["gas"] and abs(lowp["solid"] - p["solid"]) < 1e-12


def test_model_reproduces_calibration_boards_and_heldout_accuracy():
    from models.body import Mix
    from models import validate
    # commercial 320 kg/m3 board class at 800 C mean is 0.033-0.046 W/mK (vendor range); a generic
    # well-opacified fumed-silica body must land inside a +-35 % band of that range
    k = Mix({"FS": 0.62, "ZR": 0.35, "GF": 0.03}, 320).k(1073.15)
    assert 0.033 * 0.65 < k < 0.046 * 1.35
    _, summary = validate.main()
    assert summary["n"] >= 20
    assert summary["mean_abs_err_pct"] < 20.0      # documented accuracy claim: about +-20 %
    assert abs(summary["bias_pct"]) < 12.0


def test_candidate_verdicts_are_not_overstated():
    from models import analysis
    rows = {r["id"]: r for r in analysis.k_table()}
    # the fume-majority cost leaders must NOT be labelled robust passes
    assert "conservative estimates" not in rows["S2"]["verdict_vs_008"]
    assert "patent-anchored estimates miss" in rows["S3"]["verdict_vs_008"]
    assert rows["R1"]["verdict_vs_008"] == "model miss"
    for r in rows.values():
        assert r["k816_low"] <= r["k816"] <= r["k816_conservative"] + 1e-9
        assert r["k25"] < r["k816"]


def test_sinter_screen_orders_fume_below_fumed_silica():
    from models import analysis
    st = analysis.stability()
    fumed = [r for r in st if r["material"].startswith("fumed")]
    fume = [r for r in st if r["material"].startswith("silica fume")]
    assert max(r["T_for_2pct_in_24h_C"] for r in fume) < min(r["T_for_2pct_in_24h_C"] for r in fumed)

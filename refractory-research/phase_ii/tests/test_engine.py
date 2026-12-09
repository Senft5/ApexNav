"""Engine and model tests.  Run from refractory-research/:  pytest phase_ii/tests -q"""
import copy
import json

import pytest

from phase_ii.discovery import engine as E
from phase_ii.models import gases, material, structure

MAT = dict(solids={"DE": 1.0}, bulk_density=150, bond="loose", macro=dict(void_frac=0.55, grain_d_um=12))
FC = dict(k816_mid=0.14, k816_low=0.11, k816_high=0.17, cost_per_L=0.26, expected_failure_mode="radiation", confidence="medium")


def prop(mat=MAT, name="loose DE", **kw):
    c = dict(name=name, lineage="DE", category="dry_body", form="loose fill", material=copy.deepcopy(mat),
             processing=["pour dry"], unknowns=[])
    c.update(kw.pop("cand", {}))
    p = dict(candidate=c, operator="seed", hypothesis="h", forecast=dict(FC), policy="test", retrieved_lessons=[])
    p.update(kw)
    return p


@pytest.fixture
def led(tmp_path):
    return E.Ledger(tmp_path)


def test_invalid_mass_fractions(led):
    with pytest.raises(E.EngineError, match="sum"):
        E.propose(led, prop(dict(solids={"DE": 0.7, "KA": 0.2}, bulk_density=300)))
    with pytest.raises(E.EngineError, match="non-negative"):
        E.propose(led, prop(dict(solids={"DE": 1.2, "KA": -0.2}, bulk_density=300)))


def test_schema_units_and_missing_inputs(led):
    with pytest.raises(E.EngineError, match="bulk_density"):
        E.propose(led, prop(dict(solids={"DE": 1.0}, bulk_density=0.15)))  # g/cm3 given instead of kg/m3
    with pytest.raises(E.EngineError, match="unknown precursor"):
        E.propose(led, prop(dict(solids={"UNOBTAINIUM": 1.0}, bulk_density=150)))
    bad = prop()
    del bad["candidate"]["unknowns"]
    with pytest.raises(E.EngineError, match="unknowns"):
        E.propose(led, bad)
    bad = prop()
    del bad["forecast"]["k816_mid"]
    with pytest.raises(E.EngineError, match="forecast"):
        E.propose(led, bad)
    with pytest.raises(E.EngineError, match="thickness_mm"):
        E.propose(led, prop(cand=dict(category="whole_wall", layers=[dict(component="K23_IFB", thickness_mm=-5)]), mat=None)
                  if False else _wall(-5))


def _wall(th):
    c = dict(name="w", lineage="SYS", category="whole_wall", form="wall", processing=[], unknowns=[],
             layers=[dict(name="ifb", component="K23_IFB", thickness_mm=th)])
    return dict(candidate=c, operator="seed", hypothesis="h", policy="test", retrieved_lessons=[],
                forecast=dict(q_W_m2=900, usd_per_m2=300, expected_failure_mode="cost", confidence="high"))


def test_excluded_ingredient(led):
    with pytest.raises(E.EngineError, match="excluded"):
        E.propose(led, prop(cand=dict(form="cast with calcium aluminate cement")))


def test_duplicate_rejected(led):
    E.propose(led, prop())
    with pytest.raises(E.EngineError, match="duplicate"):
        E.propose(led, prop(name="same thing renamed"))


def test_forecast_before_evaluation_and_immutable(led):
    with pytest.raises(E.EngineError, match="no proposal"):
        E.evaluate(led, "IT0001")
    it, _ = E.propose(led, prop())
    E.evaluate(led, it)
    with pytest.raises(E.EngineError, match="already evaluated"):
        E.evaluate(led, it)
    # tampering with the stored forecast is detected
    lines = led.f_iter.read_text().splitlines()
    rec = json.loads(lines[0])
    rec["forecast"]["k816_mid"] = 0.01
    lines[0] = json.dumps(rec, sort_keys=True, separators=(",", ":"))
    led.f_iter.write_text("\n".join(lines) + "\n")
    assert any("changed after writing" in p for p in led.verify())


def test_deterministic_replay(led):
    it, _ = E.propose(led, prop())
    a = E.evaluate(led, it)
    assert E.replay(led) == []
    assert a == E._evaluate_candidate(led.candidate(led.iteration(it)["proposal"]["candidate"]))


def test_crash_resume(led):
    it, _ = E.propose(led, prop())
    assert E.resume(led)["next_action"] == f"evaluate {it}"
    E.evaluate(led, it)
    with open(led.f_iter, "a") as fh:  # simulate a crash in the middle of a write
        fh.write('{"event":"reflection","iteration":"IT0001","cand')
    st = E.resume(E.Ledger(led.root))
    assert st["integrity"] == "ok" and st["next_action"] == f"reflect on {it}"
    E.reflect(led, it, dict(outcome="confirmed", cause="c", lessons=[dict(text="t", scope="DE", confidence="low")]))
    assert E.Ledger(led.root).verify() == []
    assert E.resume(led)["pending_reflection"] == []


def test_model_selection_not_evaluable(led):
    # kaolin at 150 kg/m3 without a pore-forming step: the engine must not guess
    it, _ = E.propose(led, prop(dict(solids={"KA": 1.0}, bulk_density=150, bond="pressed"), name="impossible kaolin"))
    r = E.evaluate(led, it)
    assert r["status"] == "not_evaluable" and "pore-forming" in r["reason"]
    # declared pore former: evaluated, but flagged out of domain
    it, _ = E.propose(led, prop(dict(solids={"KA": 1.0}, bulk_density=150, bond="bonded"), name="foamed kaolin",
                                cand=dict(processing=["foam with surfactant", "dry"])))
    r = E.evaluate(led, it)
    assert r["status"] == "ok" and any("OOD" in f for f in r["flags"])


def test_lessons_and_supersession(led):
    it, _ = E.propose(led, prop())
    E.evaluate(led, it)
    _, ids = E.reflect(led, it, dict(outcome="partly", cause="c", lessons=[dict(text="a", scope="DE", confidence="low")]))
    it2, _ = E.propose(led, prop(dict(solids={"DE": 0.8, "FE": 0.2}, bulk_density=190, bond="loose",
                                      macro=dict(void_frac=0.55, grain_d_um=12)), name="DE+FE", operator="add_precursor",
                                 retrieved_lessons=ids, cand=dict(parents=[led.candidates()[0]["id"]])))
    E.evaluate(led, it2)
    E.reflect(led, it2, dict(outcome="refuted", cause="c", lessons=[dict(text="b", scope="DE", confidence="medium", supersedes=ids)]))
    act = E.active_lessons(led, "DE")
    assert [x["text"] for x in act] == ["b"]
    with pytest.raises(E.EngineError, match="does not exist"):
        E.propose(led, prop(dict(solids={"DE": 0.9, "FE": 0.1}, bulk_density=170, bond="loose"), retrieved_lessons=["L999"]))


def test_physics_bounds_never_violated():
    T = 1089.15
    for mat in (MAT, dict(solids={"FS": 0.6, "FE": 0.35, "GF": 0.05}, bulk_density=300),
                dict(solids={"KA": 0.8, "CHR": 0.2}, bulk_density=600), dict(solids={"PL": 1.0}, bulk_density=100, bond="loose",
                                                                              macro=dict(void_frac=0.4, grain_d_um=400))):
        r = material.evaluate(mat, T)
        kg = float(gases.k_pore("air", T, r["D1_nm"] * 1e-9))
        assert r["conduction"] >= structure.series(r["k_solid_bulk"], kg, r["phi1"]) - 1e-9 or "macro" in mat
        assert r["total"] > r["rad"] > 0


def test_continuum_air_floor():
    """No body with pores >> 1 um can be below still air at 816 C (Wiener bound), whatever the solid."""
    T = 1089.15
    k_air = gases.k0("air", T)
    for phi in (0.5, 0.8, 0.95, 0.99):
        assert structure.series(2.0, float(gases.k_pore("air", T, 1e-3)), phi) >= 0.995 * k_air


def test_gas_and_pressure():
    T = 1089.15
    assert abs(gases.k0("argon", T) - 0.0462) < 0.002  # Hanley 1973 value quoted in G01
    assert gases.k_pore("air", T, 1e-4, p=1000.0) < 0.6 * gases.k0("air", T)
    assert gases.k_pore("air", T, 3e-7) < 0.3 * gases.k0("air", T)


def test_frontier_and_hypervolume(led):
    for mat, nm in ((MAT, "a"), (dict(solids={"DE": 0.8, "FE": 0.2}, bulk_density=190, bond="loose",
                                      macro=dict(void_frac=0.55, grain_d_um=12)), "b")):
        it, _ = E.propose(led, prop(mat, name=nm))
        E.evaluate(led, it)
    fr = E.frontier(led)
    assert fr["fronts"]["dry_body"]["n_evaluated"] == 2 and len(fr["fronts"]["dry_body"]["front"]) >= 1
    assert E.hypervolume([(1.0, 0.2)]) == pytest.approx(0.1)
    assert E.hypervolume([(1.0, 0.2), (0.5, 0.25)]) > E.hypervolume([(1.0, 0.2)])


def test_fibre_framework_guard_and_ood_gate():
    """A little nano-powder in a fibre felt must not 'subdivide' the whole felt (model 1.5)."""
    from phase_ii.discovery import engine as E
    from phase_ii.models import gases
    c = lambda m: dict(name="x", lineage="BENCH", category="dry_body", form="p", processing=[], unknowns=[], material=m)
    felt = E._evaluate_candidate(c(dict(solids={"GF": 0.7, "CHR": 0.3}, bulk_density=180.0, bond="loose")))
    assert felt["k"]["816"]["conduction"] >= gases.k0("air", 816 + 273.15) - 1e-6
    assert any("fibre framework" in f for f in felt["flags"])
    heavy = E._evaluate_candidate(c(dict(solids={"DE": 0.42, "CHR": 0.58}, bulk_density=430.0, bond="loose")))
    assert heavy["ood"] and "opacifier" in heavy["ood"][0]
    ok = E._evaluate_candidate(c(dict(solids={"DE": 0.70, "CHR": 0.30}, bulk_density=210.0, bond="loose")))
    assert ok["ood"] == [] and ok["vetoes"] == []


def test_benchmark_encoding_is_always_valid_and_seeded():
    import numpy as np
    from phase_ii.discovery import benchmark as B
    from phase_ii.models import material as M
    rng = np.random.default_rng(0)
    for _ in range(200):
        m = B.decode(rng.random(13))["material"]
        M.validate_material(m)
        assert abs(sum(m["solids"].values()) - 1.0) < 1e-9 and 150.0 <= m["bulk_density"] <= 700.0
    a = B.metrics(B.run_random(np.random.default_rng(7)))
    b = B.metrics(B.run_random(np.random.default_rng(7)))
    assert a == b
    assert B.score_result(dict(status="ok", vetoes=[], ood=["x"], cost_per_L=0.1, k816_high=0.05))[0] == B.PENALTY
    assert B.score_result(dict(status="ok", vetoes=[], ood=[], cost_per_L=1.5, k816_high=0.05))[0] == B.PENALTY


def test_audit_rules_model_1_6():
    """Rules added after the independent audit: attapulgite limit, chromate partners, proposer overrides."""
    c = lambda m: dict(name="x", lineage="BENCH", category="dry_body", form="p", processing=[], unknowns=[], material=m)
    ev = lambda m: E._evaluate_candidate(c(m))
    at = ev(dict(solids={"AT": 0.7, "ZR": 0.3}, bulk_density=500.0, bond="loose"))
    assert any("AT" in v or "ttapulgite" in v for v in at["vetoes"])            # surface area collapses above 750 C
    cr = ev(dict(solids={"AT": 0.7, "CHR": 0.3}, bulk_density=500.0, bond="loose"))
    assert any("hexavalent" in v for v in cr["vetoes"])                         # Ca/Mg-bearing clay + chromite
    de = ev(dict(solids={"DE": 0.7, "CHR": 0.3}, bulk_density=210.0, bond="loose"))
    assert not de["vetoes"] and any("leach test" in f for f in de["flags"])     # allowed, flagged
    for key, val in (("e_override", 300.0), ("bet_override", {"DE": 150.0}), ("pore", {"d_nm": 200.0})):
        o = ev(dict(solids={"DE": 1.0}, bulk_density=150.0, bond="loose", **{key: val}))
        assert any(key in x for x in o["ood"]), key                              # never on the frontier
    assert material.SCEN["high"][0] <= 0.25                                      # conservative opacifier efficiency


# ---------------------------------------------------------------- Phase II-B: architecture models
def _arch(a, **kw):
    base = dict(t_limit_C=1000, t_limit_basis="test", ingredients=[dict(name="x", kg_per_kg_body=1.0, usd_kg=(1, 2, 3), basis="test")])
    return dict(base, **a, **kw)


def test_fibre_felt_against_vendor_points():
    """Fibre model: one constant fitted on ceramic blanket at 800 C, checked on the rest and on stone wool."""
    from phase_ii.models import architectures as A
    rcf = dict(type="fibre_felt", fibre=dict(d_um=3.0, solid="aluminosilicate", shot_frac=0.45), bulk_density=128)
    for tc, vendor in ((400, .08), (600, .13), (800, .19), (1000, .27)):
        assert abs(A.k_at(rcf, tc + 273.15)["total"] / vendor - 1) < 0.20
    rw = dict(type="fibre_felt", fibre=dict(d_um=5.0, solid="basalt_glass", shot_frac=0.30), bulk_density=100)
    for tc, vendor in ((200, .060), (400, .107), (600, .175)):
        assert abs(A.k_at(rw, tc + 273.15)["total"] / vendor - 1) < 0.15       # independent of the fit


def test_architecture_bounds_and_limits():
    from phase_ii.models import architectures as A
    k_air = gases.k0("air", 1089.15)
    # a foil stack with wide gaps can never beat still air: conduction equals the gas, radiation adds
    lam = dict(type="laminate", sheet=dict(t_um=20, solid="stainless", emissivity=0.65), gap_um=1000, contact=dict(area_frac=0.0))
    r = A.k_at(lam, 1089.15)
    assert r["conduction"] >= 0.99 * k_air and r["total"] > 0.15
    # wide-cell foam: gas term is the free gas times porosity
    f = dict(type="foam", solid="fired_clay", bulk_density=513, cell_um=400, strut_frac=0.5)
    assert abs(A.k_at(f, 815 + 273.15)["total"] / 0.20 - 1) < 0.25             # grade-23 firebrick, vendor 0.20
    # needle network: finer needles at the same fraction give smaller pores and less gas conduction
    def nn(d):
        return dict(type="needle_network", green=dict(d_nm=d, phi=0.2, solid="ettringite"),
                    fired=dict(solid="fired_ettringite", mass_yield=0.536, lateral_keep=0.75), junction="bonded")
    assert A.k_at(nn(100), 1089.15)["conduction"] < A.k_at(nn(1000), 1089.15)["conduction"]
    # drying criterion: thinner needles need a denser network to survive capillary pressure
    assert A.phi_dry_stable(50e-9, 22e9, 0.1) > A.phi_dry_stable(500e-9, 22e9, 0.1)


def test_engine_architecture_candidate_is_conditional(led):
    a = _arch(dict(type="fibre_felt", fibre=dict(d_um=3.0, solid="aluminosilicate", shot_frac=0.45), bulk_density=128))
    b = dict(build_class="intrinsic_material", equipment=[], steps=1, active_hours=0.5, elapsed_hours=0.5, skill=0, hazard=1,
             min_purchase_usd=60, process_kWh_per_L=0.0, install=1, maintenance=0, durability=3)
    c = dict(name="blanket", lineage="FELT", category="architecture", form="mat", processing=[], unknowns=[], arch=a, build=b)
    res = E._evaluate_candidate(c)
    assert res["status"] == "ok" and res["conditional"] and res["complexity"] > 0     # no evidence block -> conditional
    c2 = copy.deepcopy(c)
    c2["arch"]["evidence"] = dict(structure="sourced:X", stability="sourced:X", price="sourced:X")
    assert E._evaluate_candidate(c2)["conditional"] == []
    c3 = copy.deepcopy(c); del c3["build"]
    with pytest.raises(E.EngineError):
        E.validate_candidate(c3)


def test_kiln_cylinder_reduces_to_flat_wall_when_thin():
    from phase_ii.models import kiln, system
    layer = [dict(thickness_mm=10, component="RCF_BLANKET_128")]
    qp, temps, radii = kiln.radial(layer, 5.0, 816 + 273.15, "mid", emissivity=0.9)   # 5 m radius: nearly flat
    flat = system.solve(layer, "mid")["q_W_m2"]
    assert abs(qp / (2 * 3.14159265 * 5.005) / flat - 1) < 0.02


def test_lamellar_orientation_and_board_anchor():
    """Phase II-B lamellar model: random flakes near an opened vermiculite-board data sheet at 800 C (P10: 0.29 at
    750 kg/m3); the same lamellae laid across the heat flow conduct far less; small separate plates are throttled."""
    from phase_ii.models import architectures as A
    ing = [dict(name="v", kg_per_kg_body=1.0, usd_kg=(1, 2, 3), basis="test")]
    sh = dict(t_um=0.5, through="mica_through", inplane="exfoliated_inplane", absorb=(0.3, 0.2, 0.1))
    base = dict(type="lamellar", sheet=sh, path=dict(L_um=(1000, 500, 250), contact_nm=None), t_limit_C=1000, t_limit_basis="t", ingredients=ing)
    board = A.k_at(dict(base, gap_um=1.2, orientation="random"), 800 + 273.15)
    assert 700 < board["rho"] < 900 and abs(board["total"] - 0.29) / 0.29 < 0.20
    loose = A.k_at(dict(base, gap_um=7.0, orientation="random", bed=dict(void_frac=0.4, void_um=600)), 298.15)
    assert 0.055 < loose["total"] < 0.080                      # loose vermiculite at 25 C: 0.063-0.07 (vendor)
    al = A.k_at(dict(base, gap_um=2.8, misalign_deg=(5, 12, 25)), 1089.15)
    rnd = A.k_at(dict(base, gap_um=2.8, orientation="random"), 1089.15)
    assert al["total"] < 0.5 * rnd["total"] and al["conduction"] > 0.045   # never below the confined-gas series limit
    lo, mid, hi, _ = A.k_scenarios(dict(base, gap_um=2.8, misalign_deg=(5, 12, 25)), 1089.15)
    assert lo < mid < hi and hi > 0.08                         # the conservative case does not meet the target


def test_kiln_end_radius_option():
    from phase_ii.models import kiln
    wall = [dict(name="p", thickness_mm=55, component="PERLITE_LOOSE_128")]
    k = dict(r_chamber_mm=130, height_mm=280, wall=wall, lid=[dict(name="l", thickness_mm=50, component="RCF_BLANKET_128")],
             floor=[dict(name="f", thickness_mm=60, component="PERLITE_LOOSE_128")], t_hot_C=816, power_W=1300)
    a, b = kiln.evaluate(k), kiln.evaluate(dict(k, end_r_mm=130))
    assert b["Q_lid"] < a["Q_lid"] and abs(b["Q_wall"] - a["Q_wall"]) < 1e-6
    assert 600 < a["Q_mid"] < 900 and a["holds_on_power"] is True

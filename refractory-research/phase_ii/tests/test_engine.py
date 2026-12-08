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

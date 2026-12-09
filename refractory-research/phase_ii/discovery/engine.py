"""Phase II discovery engine: an executable, persistent, resumable propose-evaluate-reflect loop.

Run from refractory-research/:   python -m phase_ii.discovery.engine <command> ...

Ledgers (JSON lines, append-only, hash-chained; never edited by hand):
  candidates.jsonl  immutable candidate records (id, parents, full specification)
  iterations.jsonl  events: proposal (hypothesis + forecast, written BEFORE evaluation),
                    evaluation (model output), reflection (comparison, cause, lessons)
  lessons.jsonl     lessons with scope, evidence iteration and supersession

Commands: propose, evaluate, run, reflect, next-context, frontier, benchmark, resume, verify, replay,
reevaluate-stale, show.
The engine never calls an LLM.  Proposals and reflections are written by the investigator
(or by an isolated search-policy agent) as JSON and passed in; the engine enforces order,
immutability, schema, exclusions and the fidelity ladder, and returns `not_evaluable`
instead of guessing when it has no defensible model for a structure.
"""
from __future__ import annotations

import argparse
import copy
import datetime as _dt
import hashlib
import json
import os
import sys
from pathlib import Path

from phase_ii.models import material, system, structure, gases, components, architectures, kiln

HERE = Path(__file__).resolve().parent
MODEL_VERSION = "p2-model-2.1"
T816 = 816.0 + 273.15
EVAL_T_C = (400.0, 600.0, 816.0, 1000.0)
LINEAGES = ("REF", "FS", "CLAY", "CSH", "OXD", "RAD", "DE", "LAM", "SYS", "NONAIR", "BENCH",
            "NEEDLE", "FELT", "FOAM", "BIO", "XERO", "HYB", "VAC", "KILN")  # second row: Phase II-B
CATEGORIES = ("bonded_body", "dry_body", "whole_wall", "non_air", "architecture", "kiln")
OPERATORS = ("seed", "add_precursor", "remove_precursor", "substitute_precursor", "change_grade", "adjust_blend",
             "change_binder", "transform_precursor", "change_processing", "change_particle_geometry",
             "change_architecture", "localise_function", "merge_mechanisms", "split_mechanisms", "restart_family",
             "change_density", "change_atmosphere")
EXCLUDED = {"calcium aluminate": "user constraint", "ciment fondu": "user constraint", "asbestos": "hazard",
            "chromate": "hazard", "lead oxide": "hazard", "litharge": "hazard", "red lead": "hazard", "lead frit": "hazard"}
CHROMATE_PARTNERS = ("HL", "SS", "LS", "GY", "MGO", "MGC", "CSI", "XON", "WO", "AT", "ATG", "BT", "BC")
PORE_FORMERS = ("foam", "floc_dry", "burnout", "freeze_cast", "in_situ_decomposition")
K_THRESH = (0.05, 0.08, 0.10, 0.12, 0.15, 0.20)
COST_BANDS = (0.10, 0.25, 0.50, 1.0, 2.0, 4.0)


class EngineError(Exception):
    pass


def _canon(obj) -> str:
    return json.dumps(obj, sort_keys=True, separators=(",", ":"))


def _sha(text: str) -> str:
    return hashlib.sha256(text.encode()).hexdigest()


class Ledger:
    def __init__(self, root: Path | str = HERE):
        self.root = Path(root)
        self.root.mkdir(parents=True, exist_ok=True)
        self.f_cand = self.root / "candidates.jsonl"
        self.f_iter = self.root / "iterations.jsonl"
        self.f_less = self.root / "lessons.jsonl"

    # ---- storage
    @staticmethod
    def _read(path):
        if not path.exists():
            return []
        out = []
        with open(path) as fh:
            for n, line in enumerate(fh, 1):
                line = line.strip()
                if not line:
                    continue
                try:
                    out.append(json.loads(line))
                except json.JSONDecodeError:
                    # a torn last line after a crash is dropped; anything else is corruption
                    if n == sum(1 for _ in open(path)):
                        break
                    raise EngineError(f"{path.name}: corrupt line {n}")
        return out

    def _append(self, path, rec):
        rows = self._read(path)
        rec = dict(rec)
        rec["prev_hash"] = rows[-1]["hash"] if rows else "genesis"
        rec["hash"] = _sha(_canon({k: v for k, v in rec.items() if k != "hash"}))
        if path.exists():  # repair a torn tail before appending
            good = "".join(_canon(r) + "\n" for r in rows)
            if open(path).read() != good:
                tmp = path.with_suffix(".tmp")
                tmp.write_text(good)
                os.replace(tmp, path)
        with open(path, "a") as fh:
            fh.write(_canon(rec) + "\n")
            fh.flush()
            os.fsync(fh.fileno())
        return rec

    def candidates(self):
        return self._read(self.f_cand)

    def events(self):
        return self._read(self.f_iter)

    def lessons(self):
        return self._read(self.f_less)

    def verify(self):
        problems = []
        for path in (self.f_cand, self.f_iter, self.f_less):
            prev = "genesis"
            for i, r in enumerate(self._read(path)):
                if r.get("prev_hash") != prev:
                    problems.append(f"{path.name} record {i}: chain broken")
                if _sha(_canon({k: v for k, v in r.items() if k != "hash"})) != r.get("hash"):
                    problems.append(f"{path.name} record {i}: content changed after writing")
                prev = r.get("hash")
        return problems

    # ---- helpers
    def iteration(self, it_id):
        """Latest event of each kind for an iteration (older evaluations stay in the ledger)."""
        out = {}
        for n, e in enumerate(self.events()):
            if e["iteration"] == it_id:
                out[e["event"]] = dict(e, _order=n)
        return out

    def candidate(self, cid):
        for c in self.candidates():
            if c["id"] == cid:
                return c
        raise EngineError(f"unknown candidate {cid}")


# ------------------------------------------------------------------ schema
def validate_candidate(c: dict):
    for key in ("name", "lineage", "category", "form", "processing", "unknowns"):
        if key not in c:
            raise EngineError(f"candidate missing '{key}' (unknowns must be listed explicitly, [] if none)")
    if c["lineage"] not in LINEAGES:
        raise EngineError(f"lineage must be one of {LINEAGES}")
    if c["category"] not in CATEGORIES:
        raise EngineError(f"category must be one of {CATEGORIES}")
    text = _canon({k: c.get(k) for k in ("form", "processing", "wet", "material", "layers", "arch", "kiln")}).lower()
    for word, why in EXCLUDED.items():
        if word in text:
            raise EngineError(f"excluded ingredient or term '{word}' ({why})")
    if sum(k in c for k in ("material", "layers", "arch", "kiln")) != 1:
        raise EngineError("give exactly one of 'material' (powder body), 'arch' (architecture model), 'layers' "
                          "(flat assembly, hot to cold) or 'kiln' (cylindrical kiln)")
    mats = [c["material"]] if "material" in c else []
    archs = [c["arch"]] if "arch" in c else []
    all_layers = list(c.get("layers", []))
    if "kiln" in c:
        for key in ("r_chamber_mm", "height_mm", "wall", "lid", "floor"):
            if key not in c["kiln"]:
                raise EngineError(f"kiln missing '{key}'")
        all_layers = c["kiln"]["wall"] + c["kiln"]["lid"] + c["kiln"]["floor"]
    for i, layer in enumerate(all_layers):
        if not isinstance(layer.get("thickness_mm"), (int, float)) or layer["thickness_mm"] <= 0:
            raise EngineError(f"layer {i}: thickness_mm (millimetres) must be positive")
        if sum(k in layer for k in ("component", "material", "arch")) != 1:
            raise EngineError(f"layer {i}: give exactly one of 'component', 'material' or 'arch'")
        if "component" in layer and layer["component"] not in components.COMPONENTS:
            raise EngineError(f"layer {i}: unknown component {layer['component']}")
        if "material" in layer:
            mats.append(layer["material"])
        if "arch" in layer:
            archs.append(layer["arch"])
    for a in archs:
        try:
            architectures.validate(a)
        except (architectures.ArchError, KeyError, TypeError) as exc:
            raise EngineError(f"arch: {exc!r}") from None
    if c["category"] in ("architecture", "kiln") or "build" in c:
        validate_build(c.get("build"))
    if ("arch" in c) != (c["category"] == "architecture") or ("kiln" in c) != (c["category"] == "kiln"):
        raise EngineError("category 'architecture' goes with 'arch', category 'kiln' with 'kiln'")
    for m in mats:
        try:
            material.validate_material(m)
        except ValueError as exc:
            raise EngineError(str(exc)) from None
    if "layers" in c and c["category"] not in ("whole_wall", "non_air"):
        raise EngineError("a layered candidate must be category whole_wall (or non_air)")
    wet = c.get("wet")
    if wet is not None and not isinstance(wet.get("water_per_100_dry", 0), (int, float)):
        raise EngineError("wet.water_per_100_dry must be a number (parts water per 100 parts dry solids)")


BUILD_CLASSES = ("intrinsic_material", "passive_architecture", "specialized_manufacturing", "continuous_equipment")
BUILD_KEYS = ("build_class", "equipment", "steps", "active_hours", "elapsed_hours", "skill", "hazard", "min_purchase_usd",
              "process_kWh_per_L", "install", "maintenance", "durability")


def validate_build(b):
    """Practical-feasibility record.  Scores are 0 (none/trivial) to 3 (severe/expert); durability is 0 (poor) to 3
    (good) or None when unknown.  equipment lists anything beyond bucket, scale, drill mixer, oven and the kiln."""
    if not isinstance(b, dict):
        raise EngineError("this category needs a 'build' record (see SCHEMAS.md): " + ", ".join(BUILD_KEYS))
    for k in BUILD_KEYS:
        if k not in b:
            raise EngineError(f"build missing '{k}'")
    if b["build_class"] not in BUILD_CLASSES:
        raise EngineError(f"build_class must be one of {BUILD_CLASSES}")
    for k in ("skill", "hazard", "install", "maintenance"):
        if b[k] not in (0, 1, 2, 3):
            raise EngineError(f"build.{k} must be 0, 1, 2 or 3")
    if b["durability"] not in (None, 0, 1, 2, 3):
        raise EngineError("build.durability must be 0-3 or null (unknown)")


def complexity(b):
    """One number for 'how hard is this to make and live with'; lower is better.  The weights are a judgment call
    (DECISIONS.md P2-D10): hazards and continuously running equipment dominate, then skill, then hours."""
    if not b:
        return None
    return round(b["steps"] + b["active_hours"] + 0.1 * b["elapsed_hours"] + 2 * b["skill"] + 4 * b["hazard"] + b["install"]
                 + 2 * b["maintenance"] + 2 * len(b["equipment"]) + (15 if b["build_class"] == "continuous_equipment" else 0)
                 + (6 if b["build_class"] == "specialized_manufacturing" else 0), 1)


def validate_forecast_kiln(f: dict):
    for k in ("Q_W", "usd_total", "expected_failure_mode", "confidence"):
        if k not in f:
            raise EngineError(f"kiln forecast missing '{k}'")


def validate_forecast(f: dict):
    need = ("k816_mid", "k816_low", "k816_high", "cost_per_L", "expected_failure_mode", "confidence")
    for k in need:
        if k not in f:
            raise EngineError(f"forecast missing '{k}' (assembly forecasts use q_W_m2/usd_per_m2 instead of k816/cost_per_L)")
    if not (f["k816_low"] <= f["k816_mid"] <= f["k816_high"]):
        raise EngineError("forecast needs k816_low <= k816_mid <= k816_high")


def validate_forecast_wall(f: dict):
    for k in ("q_W_m2", "usd_per_m2", "expected_failure_mode", "confidence"):
        if k not in f:
            raise EngineError(f"wall forecast missing '{k}'")


# ------------------------------------------------------------------ commands
def propose(led: Ledger, p: dict):
    """Register a candidate with its hypothesis and quantitative forecast. Returns iteration id."""
    for key in ("candidate", "operator", "hypothesis", "forecast", "policy", "retrieved_lessons"):
        if key not in p:
            raise EngineError(f"proposal missing '{key}'")
    if p["operator"] not in OPERATORS:
        raise EngineError(f"operator must be one of {OPERATORS}")
    c = p["candidate"]
    validate_candidate(c)
    (validate_forecast_kiln if "kiln" in c else validate_forecast_wall if "layers" in c else validate_forecast)(p["forecast"])
    known = {x["id"] for x in led.candidates()}
    parents = c.get("parents", [])
    for par in parents:
        if par not in known:
            raise EngineError(f"parent {par} does not exist")
    if p["operator"] != "seed" and p["operator"] != "restart_family" and not parents:
        raise EngineError("a modification needs at least one parent candidate")
    known_lessons = {x["id"] for x in led.lessons()}
    for lid in p["retrieved_lessons"]:
        if lid not in known_lessons:
            raise EngineError(f"retrieved lesson {lid} does not exist")
    spec = {k: v for k, v in c.items() if k not in ("id",)}
    spec_hash = _sha(_canon({k: v for k, v in spec.items() if k not in ("name", "parents", "unknowns", "form", "processing", "lineage")}))
    for x in led.candidates():
        if x["spec_hash"] == spec_hash and x.get("ledger_scope") == p.get("scope", "main"):
            raise EngineError(f"duplicate of candidate {x['id']} (same composition, structure and layers)")
    n = sum(1 for x in led.candidates() if x["lineage"] == c["lineage"]) + 1
    cid = f"{c['lineage']}-{n:03d}-{spec_hash[:6]}"
    it = f"IT{len([e for e in led.events() if e['event'] == 'proposal']) + 1:04d}"
    led._append(led.f_cand, dict(id=cid, spec_hash=spec_hash, ledger_scope=p.get("scope", "main"), **spec))
    led._append(led.f_iter, dict(event="proposal", iteration=it, candidate=cid, operator=p["operator"],
                                 hypothesis=p["hypothesis"], forecast=p["forecast"], policy=p["policy"],
                                 retrieved_lessons=p["retrieved_lessons"], time=_now()))
    return it, cid


def _now():
    return _dt.datetime.now(_dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _material_eval(m: dict, processing, max_fidelity=3):
    """Fidelity ladder for one material. Returns dict with status and results."""
    out = dict(status="ok", fidelity=0, flags=[])
    # F0: feasibility and domain
    rho_loose = material.loose_density(m)
    declared = " ".join(processing).lower()
    if m["bulk_density"] < 0.85 * rho_loose and not any(k in declared for k in PORE_FORMERS):
        return dict(status="not_evaluable", fidelity=0, flags=[], reason=(
            f"bulk density {m['bulk_density']:.0f} kg/m3 is below the loose-fill density of the dry mix "
            f"({rho_loose:.0f} kg/m3) and no pore-forming step ({', '.join(PORE_FORMERS)}) is declared"))
    if m["bulk_density"] < 0.85 * rho_loose:
        out["flags"].append("density reached only through a declared pore-forming step whose pore size is NOT modelled: "
                            "result is valid only if the pores stay as fine as the hydraulic estimate (OOD)")
    if m.get("bond") in ("pressed",) and m["bulk_density"] < 1.15 * rho_loose and "press" not in declared:
        out["flags"].append("bond 'pressed' but density is near loose fill")
    out["flags"] += material.domain_flags(m, T816)
    if max_fidelity < 1:
        return out
    # F1: physics at four temperatures, three scenarios
    kT = {}
    for tc in EVAL_T_C:
        lo, mid, hi, r = material.k_scenarios(m, tc + 273.15)
        kT[f"{tc:.0f}"] = dict(low=round(lo, 4), mid=round(mid, 4), high=round(hi, 4), conduction=round(r["conduction"], 4),
                               rad=round(r["rad"], 4), contact=round(r["contact"], 4))
        if tc == 816.0:
            parts = r
    out.update(fidelity=1, k=kT, k816_low=kT["816"]["low"], k816_mid=kT["816"]["mid"], k816_high=kT["816"]["high"],
               porosity=round(parts["porosity"], 3), D1_nm=round(parts["D1_nm"]), e_rosseland=round(parts["e"], 1),
               cost_per_L=round(material.cost_per_L(m), 3), cost_per_L_low=round(material.cost_per_L(m, "price_low"), 3),
               cost_per_L_high=round(material.cost_per_L(m, "price_high"), 3), loose_density=round(rho_loose))
    out["flags"] += [f for f in parts["flags"] if f not in out["flags"]]
    if max_fidelity < 2:
        return out
    # F2: independent bounds (a different calculation, not the same model re-run)
    gas = m.get("gas", "air")
    press = m.get("pressure_Pa", 101325.0)
    kg_free = gases.k0(gas, T816) if press > 9e4 else float(gases.k_pore(gas, T816, 1.0e-3, press))
    kg_pore = float(gases.k_pore(gas, T816, parts["D1_nm"] * 1e-9, press))
    wiener = structure.series(parts["k_solid_bulk"], kg_pore, parts["phi1"])
    out.update(fidelity=2, bound_wiener_knudsen=round(wiener, 4), k_gas_free=round(kg_free, 4),
               bound_check="ok" if parts["conduction"] >= wiener - 1e-9 else "VIOLATION: conduction below the series bound")
    # F3: process and service checks that can veto a thermally good candidate
    vetoes = []
    p = material.precursors()
    sol = m["solids"]
    if sol.get("LS", 0) > 0.05:
        vetoes.append("calcite decomposes in air at 816 C and the lime rehydrates: body disintegrates on cycling")
    if sol.get("CSI", 0) >= 0.3:
        vetoes.append("C-S-H(I) matrix shrinks >11 % linear between 715 and 815 C (E05): cracks or must be pre-shrunk")
    if sol.get("SS", 0) > 0.03 and (sol.get("FS", 0) + sol.get("SF", 0)) > 0.3:
        vetoes.append("alkali silicate with nano-silica: k rose 1.5-2x in Jo 2016 (C10) and alkali fluxes silica")
    cr_partners = [i for i in CHROMATE_PARTNERS if sol.get(i, 0) > 0]
    if sol.get("CHR", 0) > 0 and cr_partners:
        vetoes.append("chromite with a lime-, alkali-, carbonate- or Ca/Mg-bearing ingredient (" + ", ".join(cr_partners) +
                      ") in hot air can form hexavalent chromium: excluded")
    elif sol.get("CHR", 0) > 0:
        out["flags"].append("chromite: fired body needs a chromium(VI) leach test before use; retail grain size is not stated")
    for i, w in sol.items():
        if w > 0.02 and p[i]["t_limit_C"] < 816.0:
            vetoes.append(f"{i} is above its {p[i]['t_limit_C']:.0f} C limit at an 816 C mean (usable only in a cooler layer)")
    # out-of-domain reasons that make a result inconclusive (kept apart from process vetoes)
    ood = []
    w_op = sum(w for i, w in sol.items() if p[i]["family"] == "opacifier")
    if w_op > material.OPACIFIER_MAX_VALIDATED + 1e-9:
        ood.append(f"opacifier loading {100 * w_op:.0f} wt% exceeds the {100 * material.OPACIFIER_MAX_VALIDATED:.0f} wt% maximum of the "
                   "validation data; the model also leaves opacifier grains out of the solid path")
    if out["bound_check"] != "ok":
        ood.append(out["bound_check"])
    if press > 9e4 and parts["conduction"] < 0.98 * kg_free and parts["D1_nm"] > 30000.0:
        ood.append("conduction below the free-gas value with pores wider than 30 um: outside what any structure can do")
    for key, what in (("e_override", "extinction"), ("bet_override", "surface area"), ("pore", "pore size")):
        if m.get(key):
            ood.append(f"proposer-supplied {what} ({key}): the result is only as good as that input and is not on the frontier")
    if m.get("optics_override"):
        out["flags"].append("proposer-supplied opacifier grade (optics_override): a what-if, not a purchasable grade unless sourced")
    if m.get("bond") == "loose" and m["bulk_density"] > 1.5 * rho_loose:
        out["flags"].append("bond 'loose' at more than 1.5 x the loose-fill density: a poured powder does not reach this without pressing")
    out.update(fidelity=3, vetoes=vetoes, ood=ood)
    return out


def evaluate(led: Ledger, it_id: str, max_fidelity: int = 3):
    rec = led.iteration(it_id)
    if "proposal" not in rec:
        raise EngineError(f"{it_id}: no proposal on record; a forecast must exist before evaluation")
    if "evaluation" in rec and rec["evaluation"]["model_version"] == MODEL_VERSION:
        raise EngineError(f"{it_id}: already evaluated with {MODEL_VERSION} (evaluations are immutable; "
                          "a new evaluation is only appended when the model version has changed)")
    c = led.candidate(rec["proposal"]["candidate"])
    result = _evaluate_candidate(c, max_fidelity)
    led._append(led.f_iter, dict(event="evaluation", iteration=it_id, candidate=c["id"], model_version=MODEL_VERSION,
                                 supersedes_model=rec["evaluation"]["model_version"] if "evaluation" in rec else None,
                                 result=result, time=_now()))
    return result


def reevaluate_stale(led: Ledger):
    """Append a new evaluation, with the current model, to every iteration last evaluated with an older one."""
    done = []
    for it in dict.fromkeys(e["iteration"] for e in led.events()):
        rec = led.iteration(it)
        if "evaluation" in rec and rec["evaluation"]["model_version"] != MODEL_VERSION:
            old = rec["evaluation"]["result"]
            new = evaluate(led, it)
            done.append(dict(iteration=it, candidate=rec["proposal"]["candidate"], old_k816=old.get("k816_mid", old.get("q_mid", old.get("Q_mid"))),
                             new_k816=new.get("k816_mid", new.get("q_mid", new.get("Q_mid"))), status=new.get("status")))
    return done


SUPPORTED_ARCH = (None, "isotropic", "layered_wall")


def _arch_eval(a: dict):
    """Architecture models (models/architectures.py): k(T) in three scenarios, cost, limits, evidence status."""
    kT, parts = {}, None
    for tc in EVAL_T_C:
        lo, mid, hi, r = architectures.k_scenarios(a, tc + 273.15)
        m = r["mid"]
        kT[f"{tc:.0f}"] = dict(low=round(lo, 4), mid=round(mid, 4), high=round(hi, 4), conduction=round(m["conduction"], 4),
                               rad=round(m["rad"], 4), contact=round(m["contact"], 4))
        if tc == 816.0:
            parts = r
    m = parts["mid"]
    out = dict(status="ok", fidelity=2, flags=[], k=kT, k816_low=kT["816"]["low"], k816_mid=kT["816"]["mid"],
               k816_high=kT["816"]["high"], bulk_density=round(m["rho"]), D1_nm=round(m["D_nm"]),
               solid_fraction=round(m["phi_true"], 4), cost_per_L=round(architectures.cost_per_L(a, "mid"), 3),
               cost_per_L_low=round(architectures.cost_per_L(a, "low"), 3),
               cost_per_L_high=round(architectures.cost_per_L(a, "high"), 3), arch_type=a["type"])
    if "strength_kPa" in m:
        out["strength_kPa"] = round(m["strength_kPa"], 1)
        if m["strength_kPa"] < 20.0:
            out["flags"].append(f"estimated crushing strength {m['strength_kPa']:.0f} kPa: must be made in place, not handled")
    if a["type"] == "needle_network":
        out.update(needle_porosity=round(m["p_int"], 3), phi_green_used=round(m["phi_green"], 4),
                   phi_dry_stable=[round(parts[s]["phi_stable"], 4) for s in ("low", "mid", "high")])
        if a["green"]["phi"] < parts["mid"]["phi_stable"]:
            out["flags"].append("set leaner than the drying-stable fraction: the model lets it shrink to that fraction")
    vetoes = []
    if a["t_limit_C"] < 816.0:
        vetoes.append(f"service limit {a['t_limit_C']:.0f} C ({a['t_limit_basis']}) is below 816 C: cooler layer only")
    vetoes += list(a.get("vetoes", []))
    k_air = gases.k0(a.get("gas", "air"), T816)
    ood = []
    if a.get("pressure_Pa", gases.P_ATM) > 9e4 and a.get("cell_pressure_Pa", gases.P_ATM) > 9e4 \
            and m["conduction"] < 0.98 * k_air and m["D_nm"] > 30000.0:
        ood.append("conduction below the free-gas value with gaps wider than 30 um")
    cond = []
    ev = a.get("evidence", {})
    for key in ("structure", "stability", "price"):
        v = ev.get(key, "assumed")
        if not str(v).startswith("sourced:"):
            cond.append(f"{key} is {v}: not backed by an opened source")
    out.update(vetoes=vetoes, ood=ood, conditional=cond)
    return out


def _kiln_eval(c: dict):
    w = kiln.evaluate(c["kiln"])
    res = dict(status="ok", fidelity=2, flags=["lid and floor are flat-wall approximations; corners are not resolved"],
               **{k: (round(v, 1) if isinstance(v, float) else v) for k, v in w.items()})
    res["vetoes"] = list(w["violations"])
    res["ood"] = []
    return res


def _evaluate_candidate(c: dict, max_fidelity: int = 3):
    if c.get("architecture") not in SUPPORTED_ARCH:
        k_air = gases.k0("air", T816)
        return dict(status="not_evaluable", fidelity=0, reason=(
            f"no validated model for architecture '{c['architecture']}'. Only a bound can be stated: in air at 1 atm any "
            f"structure whose gaps or pores are wider than ~10 um conducts at least the still-air value "
            f"{k_air:.4f} W/mK at 816 C (Wiener series bound), before radiation and solid paths."),
            bound_k816_min=round(k_air, 4))
    try:
        if "arch" in c:
            res = _arch_eval(c["arch"])
        elif "kiln" in c:
            res = _kiln_eval(c)
        elif "material" in c:
            res = _material_eval(c["material"], c["processing"], max_fidelity)
        else:
            lay = []
            for i, layer in enumerate(c["layers"]):
                if "material" in layer:
                    le = _material_eval(layer["material"], c["processing"], 1)
                    if le["status"] != "ok":
                        return dict(status="not_evaluable", fidelity=0, reason=f"layer {i}: {le['reason']}")
                    lay.append(dict(layer=i, flags=le["flags"], k816_mid=le["k816_mid"], cost_per_L=le["cost_per_L"]))
            w = system.evaluate(c["layers"])
            res = dict(status="ok", fidelity=2, layers=lay, flags=sum((x["flags"] for x in lay), []),
                       **{k: (round(v, 3) if isinstance(v, float) else v) for k, v in w.items()})
            res["vetoes"] = list(w["violations"])
        if c.get("build"):
            res["complexity"] = complexity(c["build"])
            res["build_class"] = c["build"]["build_class"]
    except material.NotEvaluable as exc:
        return dict(status="not_evaluable", fidelity=0, reason=str(exc))
    except (ValueError, ZeroDivisionError, OverflowError, KeyError) as exc:
        return dict(status="not_evaluable", fidelity=0, reason=f"model could not run: {exc}")
    return res


def reflect(led: Ledger, it_id: str, r: dict):
    rec = led.iteration(it_id)
    if "evaluation" not in rec:
        raise EngineError(f"{it_id}: evaluate before reflecting")
    if "reflection" in rec and rec["reflection"]["_order"] > rec["evaluation"]["_order"]:
        raise EngineError(f"{it_id}: reflection already recorded for the latest evaluation")
    for key in ("outcome", "cause", "lessons"):
        if key not in r:
            raise EngineError(f"reflection missing '{key}'")
    if r["outcome"] not in ("confirmed", "refuted", "partly", "inconclusive", "not_evaluable"):
        raise EngineError("outcome must be confirmed, refuted, partly, inconclusive or not_evaluable")
    f, res = rec["proposal"]["forecast"], rec["evaluation"]["result"]
    cmp_ = {}
    if res.get("status") == "ok" and "k816_mid" in res and "k816_mid" in f:
        cmp_ = dict(forecast_k816=f["k816_mid"], model_k816=res["k816_mid"],
                    error_pct=round(100 * (res["k816_mid"] / f["k816_mid"] - 1), 1),
                    inside_forecast_range=bool(f["k816_low"] <= res["k816_mid"] <= f["k816_high"]),
                    forecast_cost=f["cost_per_L"], model_cost=res["cost_per_L"])
    elif res.get("status") == "ok" and "Q_mid" in res:
        cmp_ = dict(forecast_Q=f["Q_W"], model_Q=res["Q_mid"], error_pct=round(100 * (res["Q_mid"] / f["Q_W"] - 1), 1),
                    forecast_usd=f["usd_total"], model_usd=res["usd_total"])
    elif res.get("status") == "ok" and "q_mid" in res:
        cmp_ = dict(forecast_q=f["q_W_m2"], model_q=res["q_mid"], error_pct=round(100 * (res["q_mid"] / f["q_W_m2"] - 1), 1),
                    forecast_usd_m2=f["usd_per_m2"], model_usd_m2=res["usd_per_m2"])
    ids = []
    known = {x["id"] for x in led.lessons()}
    for les in r["lessons"]:
        for key in ("text", "scope", "confidence"):
            if key not in les:
                raise EngineError(f"lesson missing '{key}'")
        sup = les.get("supersedes", [])
        for s in sup:
            if s not in known:
                raise EngineError(f"lesson supersedes unknown {s}")
        lid = f"L{len(led.lessons()) + 1:03d}"
        led._append(led.f_less, dict(id=lid, iteration=it_id, text=les["text"], scope=les["scope"],
                                     confidence=les["confidence"], supersedes=sup, time=_now()))
        ids.append(lid)
        known.add(lid)
    led._append(led.f_iter, dict(event="reflection", iteration=it_id, candidate=rec["proposal"]["candidate"],
                                 outcome=r["outcome"], comparison=cmp_, cause=r["cause"], lessons=ids,
                                 next=r.get("next", ""), time=_now()))
    return cmp_, ids


def active_lessons(led: Ledger, scope=None):
    less = led.lessons()
    dead = {s for x in less for s in x.get("supersedes", [])}
    out = [x for x in less if x["id"] not in dead]
    if scope:
        out = [x for x in out if x["scope"] in ("global", scope)]
    return out


def rows(led: Ledger, scope="main"):
    """One row per evaluated iteration (joined proposal, evaluation, reflection)."""
    cands = {c["id"]: c for c in led.candidates()}
    by = {}
    for e in led.events():
        by.setdefault(e["iteration"], {})[e["event"]] = e  # the latest event of each kind wins
    out = []
    for it, rec in by.items():
        c = cands[rec["proposal"]["candidate"]]
        if c.get("ledger_scope", "main") != scope:
            continue
        out.append(dict(iteration=it, candidate=c, proposal=rec.get("proposal"), evaluation=rec.get("evaluation"),
                        reflection=rec.get("reflection")))
    return out


def frontier(led: Ledger, scope="main"):
    """Pareto fronts (conservative k816 vs mid cost; walls: $/m2 at 600 W/m2 vs thickness) by category."""
    pts = {c: [] for c in CATEGORIES}
    for r in rows(led, scope):
        ev = r["evaluation"]
        if not ev or ev["result"].get("status") != "ok":
            continue
        res, c = ev["result"], r["candidate"]
        ok = not res.get("vetoes") and not res.get("ood") and not res.get("conditional")
        if "k816_high" in res:
            pts[c["category"]].append(dict(id=c["id"], name=c["name"], x=res["cost_per_L"], y=res["k816_high"],
                                           k816_mid=res["k816_mid"], acceptable=ok, n_flags=len(res.get("flags", []))))
        elif "usd_per_m2_for_600" in res:
            pts[c["category"]].append(dict(id=c["id"], name=c["name"], x=res["usd_per_m2_for_600"],
                                           y=res["thickness_mm_for_600"], q_mid=res["q_mid"], acceptable=ok,
                                           n_flags=len(res.get("flags", []))))
    fronts = {}
    for cat, P in pts.items():
        good = [p for p in P if p["acceptable"]]
        front = [p for p in good if not any((q["x"] <= p["x"] and q["y"] <= p["y"]) and (q["x"] < p["x"] or q["y"] < p["y"])
                                            for q in good)]
        fronts[cat] = dict(front=sorted(front, key=lambda p: p["x"]), n_evaluated=len(P), n_acceptable=len(good))
    table = []
    mat_pts = [p for cat in ("bonded_body", "dry_body") for p in pts[cat] if p["acceptable"]]
    for kth in K_THRESH:
        best = min((p for p in mat_pts if p["y"] <= kth), key=lambda p: p["x"], default=None)
        table.append(dict(k816_conservative_max=kth, cheapest_id=best["id"] if best else None,
                          cost_per_L=best["x"] if best else None))
    return dict(fronts=fronts, threshold_table=table)


def hypervolume(points, ref=(2.0, 0.30)):
    """2-D hypervolume (cost $/L, conservative k816) dominated relative to a reference point."""
    P = sorted({(min(x, ref[0]), min(y, ref[1])) for x, y in points})
    hv, best_y = 0.0, ref[1]
    for x, y in P:
        if y < best_y:
            hv += (ref[0] - x) * (best_y - y)
            best_y = y
    return hv


def next_context(led: Ledger, lineage=None, n_recent=6, scope="main"):
    R = rows(led, scope)
    if lineage:
        R_l = [r for r in R if r["candidate"]["lineage"] == lineage]
    else:
        R_l = R
    fr = frontier(led, scope)
    lines = [f"# Discovery context ({'lineage ' + lineage if lineage else 'all lineages'}; model {MODEL_VERSION})", ""]
    lines.append("## Active lessons")
    for x in active_lessons(led, lineage):
        lines.append(f"- {x['id']} [{x['scope']}, {x['confidence']}] {x['text']} (from {x['iteration']})")
    lines.append("")
    lines.append("## Recent iterations")
    for r in R_l[-n_recent:]:
        ev = r["evaluation"]["result"] if r["evaluation"] else {}
        f = r["proposal"]["forecast"]
        if ev.get("status") == "ok" and "k816_mid" in ev:
            got = f"k816 {ev['k816_mid']:.3f} [{ev['k816_low']:.3f}-{ev['k816_high']:.3f}], ${ev['cost_per_L']:.2f}/L, vetoes {len(ev.get('vetoes', []))}"
            fc = f"forecast {f['k816_mid']:.3f}"
        elif ev.get("status") == "ok" and "Q_mid" in ev:
            got = f"kiln holds on {ev['Q_mid']:.0f} W [{ev['Q_low']:.0f}-{ev['Q_high']:.0f}], fill ${ev['usd_total']:.0f}, violations {len(ev.get('vetoes', []))}"
            fc = f"forecast {f.get('Q_W')} W"
        elif ev.get("status") == "ok":
            got = f"q {ev['q_mid']:.0f} W/m2, {ev['thickness_mm']:.0f} mm, ${ev['usd_per_m2']:.0f}/m2, violations {len(ev.get('vetoes', []))}"
            fc = f"forecast q {f.get('q_W_m2')}"
        else:
            got, fc = ev.get("status", "pending") + ": " + ev.get("reason", ""), ""
        lines.append(f"- {r['iteration']} {r['candidate']['id']} ({r['proposal']['operator']}): {r['candidate']['name']} -> {got}; {fc}"
                     + (f"; outcome {r['reflection']['outcome']}" if r["reflection"] else "; NOT REFLECTED"))
    lines.append("")
    lines.append("## Frontier (acceptable candidates only)")
    for cat, f in fr["fronts"].items():
        for p in f["front"]:
            lines.append(f"- {cat}: {p['id']} {p['name']}: x={p['x']:.2f}, y={p['y']:.3f}")
    return "\n".join(lines)


def resume(led: Ledger):
    problems = led.verify()
    by = {}
    for e in led.events():
        by.setdefault(e["iteration"], set()).add(e["event"])
    pend_eval = [it for it, s in by.items() if "evaluation" not in s]
    pend_refl = [it for it, s in by.items() if "evaluation" in s and "reflection" not in s]
    stale = [it for it in by if led.iteration(it).get("evaluation", {}).get("model_version", MODEL_VERSION) != MODEL_VERSION]
    nxt = (f"evaluate {pend_eval[0]}" if pend_eval else f"reflect on {pend_refl[0]}" if pend_refl
           else "propose the next candidate (see next-context)")
    return dict(integrity="ok" if not problems else problems, candidates=len(led.candidates()), iterations=len(by),
                lessons=len(led.lessons()), pending_evaluation=pend_eval, pending_reflection=pend_refl,
                evaluated_with_older_model=stale, model_version=MODEL_VERSION, next_action=nxt)


def replay(led: Ledger):
    """Recompute every stored evaluation with the current models; report any difference."""
    diffs = []
    for it in dict.fromkeys(e["iteration"] for e in led.events()):
        e = led.iteration(it).get("evaluation")
        if not e or e["model_version"] != MODEL_VERSION:
            continue  # older-model evaluations are history; `resume` lists them
        new = _evaluate_candidate(led.candidate(e["candidate"]))
        if _canon(new) != _canon(e["result"]):
            diffs.append(dict(iteration=e["iteration"], stored_model=e["model_version"], current_model=MODEL_VERSION))
    return diffs


def main(argv=None):
    ap = argparse.ArgumentParser(prog="engine", description=__doc__.split("\n")[0])
    ap.add_argument("--ledger", default=str(HERE), help="ledger directory (default: phase_ii/discovery)")
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("propose"); a.add_argument("file")
    a = sub.add_parser("evaluate"); a.add_argument("iteration"); a.add_argument("--max-fidelity", type=int, default=3)
    a = sub.add_parser("reflect"); a.add_argument("iteration"); a.add_argument("file")
    a = sub.add_parser("run"); a.add_argument("file", help="proposal JSON: propose and evaluate in one step")
    a = sub.add_parser("next-context"); a.add_argument("--lineage"); a.add_argument("--scope", default="main")
    a = sub.add_parser("frontier"); a.add_argument("--scope", default="main")
    sub.add_parser("resume"); sub.add_parser("verify"); sub.add_parser("replay"); sub.add_parser("reevaluate-stale")
    a = sub.add_parser("show"); a.add_argument("iteration")
    sub.add_parser("benchmark", help="search-policy comparison (random, evolution, Bayesian, LLM ledgers); see benchmark.py")
    args = ap.parse_args(argv)
    led = Ledger(args.ledger)
    try:
        if args.cmd == "propose":
            it, cid = propose(led, json.load(open(args.file)))
            print(json.dumps(dict(iteration=it, candidate=cid)))
        elif args.cmd == "evaluate":
            print(json.dumps(evaluate(led, args.iteration, args.max_fidelity), indent=1))
        elif args.cmd == "run":
            it, cid = propose(led, json.load(open(args.file)))
            print(json.dumps(dict(iteration=it, candidate=cid, result=evaluate(led, it)), indent=1))
        elif args.cmd == "reflect":
            cmp_, ids = reflect(led, args.iteration, json.load(open(args.file)))
            print(json.dumps(dict(comparison=cmp_, lessons=ids)))
        elif args.cmd == "next-context":
            print(next_context(led, args.lineage, scope=args.scope))
        elif args.cmd == "frontier":
            print(json.dumps(frontier(led, args.scope), indent=1))
        elif args.cmd == "resume":
            print(json.dumps(resume(led), indent=1))
        elif args.cmd == "verify":
            pr = led.verify(); print("ok" if not pr else "\n".join(pr)); return 0 if not pr else 1
        elif args.cmd == "replay":
            d = replay(led); print("deterministic: all stored evaluations reproduced" if not d else json.dumps(d, indent=1))
            return 0 if not d else 1
        elif args.cmd == "reevaluate-stale":
            print(json.dumps(reevaluate_stale(led), indent=1))
        elif args.cmd == "benchmark":
            from . import benchmark as _b
            _b.main()
        elif args.cmd == "show":
            print(json.dumps(led.iteration(args.iteration), indent=1))
    except EngineError as exc:
        print(f"REFUSED: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())

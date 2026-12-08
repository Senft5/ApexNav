"""Small helpers used by the investigator to drive the engine from Python.

Every proposal and reflection is saved as a JSON file (proposals/, reflections/) before it is
passed to the engine, so the inputs that produced the ledgers are kept beside them.
"""
from __future__ import annotations

import json
from pathlib import Path

from . import engine as E

HERE = Path(__file__).resolve().parent


def cand(name, lineage, category, form, processing, unknowns, parents=(), wet=None, material=None, layers=None):
    c = dict(name=name, lineage=lineage, category=category, form=form, processing=list(processing), unknowns=list(unknowns),
             parents=list(parents))
    if wet is not None:
        c["wet"] = wet
    if material is not None:
        c["material"] = material
    if layers is not None:
        c["layers"] = layers
    return c


def run(candidate, operator, hypothesis, forecast, lessons=(), policy="PI: LLM with history and reflection", root=HERE):
    led = E.Ledger(root)
    p = dict(candidate=candidate, operator=operator, hypothesis=hypothesis, forecast=forecast, policy=policy,
             retrieved_lessons=list(lessons))
    it, cid = E.propose(led, p)
    (Path(root) / "proposals").mkdir(exist_ok=True)
    (Path(root) / "proposals" / f"{it}.json").write_text(json.dumps(p, indent=1))
    res = E.evaluate(led, it)
    if res.get("status") != "ok":
        print(f"{it} {cid}: {res['status']}: {res.get('reason')}")
    elif "k816_mid" in res:
        k = res["k"]
        print(f"{it} {cid}: k816 {res['k816_mid']:.3f} [{res['k816_low']:.3f}-{res['k816_high']:.3f}] (forecast {forecast['k816_mid']:.3f}) "
              f"cond {k['816']['conduction']:.3f} rad {k['816']['rad']:.3f} | k400 {k['400']['mid']:.3f} k600 {k['600']['mid']:.3f} "
              f"| D {res['D1_nm']} nm e {res['e_rosseland']} | ${res['cost_per_L']:.2f}/L [{res['cost_per_L_low']:.2f}-{res['cost_per_L_high']:.2f}] "
              f"| loose {res['loose_density']} | vetoes {res['vetoes']} | flags {len(res['flags'])}")
    else:
        print(f"{it} {cid}: q {res['q_mid']:.0f} [{res['q_low']:.0f}-{res['q_high']:.0f}] W/m2 (forecast {forecast['q_W_m2']}) "
              f"{res['thickness_mm']:.0f} mm ${res['usd_per_m2']:.0f}/m2 | interfaces {res['interface_C']} | for 600 W/m2 (conservative): "
              f"{res['thickness_mm_for_600']:.0f} mm ${res['usd_per_m2_for_600']:.0f}/m2 | violations {res['vetoes']}")
    return it, cid, res


def refl(it, outcome, cause, lessons=(), nxt="", root=HERE):
    led = E.Ledger(root)
    r = dict(outcome=outcome, cause=cause, lessons=[dict(text=t, scope=s, confidence=c, supersedes=list(sup))
                                                    for (t, s, c, *rest) in lessons for sup in [rest[0] if rest else []]], next=nxt)
    (Path(root) / "reflections").mkdir(exist_ok=True)
    (Path(root) / "reflections" / f"{it}.json").write_text(json.dumps(r, indent=1))
    cmp_, ids = E.reflect(led, it, r)
    print(f"{it} reflected: {outcome}; {cmp_.get('error_pct', '')} % vs forecast; lessons {ids}")
    return ids


def fc(mid, lo, hi, cost, fail, conf="medium"):
    return dict(k816_mid=mid, k816_low=lo, k816_high=hi, cost_per_L=cost, expected_failure_mode=fail, confidence=conf)


def fcw(q, usd, fail, conf="medium"):
    return dict(q_W_m2=q, usd_per_m2=usd, expected_failure_mode=fail, confidence=conf)

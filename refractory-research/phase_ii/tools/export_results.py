"""Write flat tables from the discovery ledgers.  Run from refractory-research/:
    python3 -m phase_ii.tools.export_results
Outputs: data/candidates.csv, results/iterations_table.csv, results/frontier.json,
results/threshold_table.csv, results/lessons.csv, results/forecast_accuracy.csv,
results/pareto_complexity.csv, results/kiln_table.csv
"""
from __future__ import annotations

import csv
import json
import statistics
from pathlib import Path

from phase_ii.discovery import engine as E

ROOT = Path(__file__).resolve().parents[1]
COST_BANDS = E.COST_BANDS
K_THRESH = E.K_THRESH


def main():
    led = E.Ledger(ROOT / "discovery")
    R = E.rows(led, "main")
    cand_rows, it_rows, acc = [], [], []
    for r in R:
        c, p = r["candidate"], r["proposal"]
        ev = (r["evaluation"] or {}).get("result", {})
        rf = r["reflection"] or {}
        mat = c.get("material")
        cand_rows.append(dict(id=c["id"], name=c["name"], lineage=c["lineage"], category=c["category"], parents=";".join(c.get("parents", [])),
                              form=c.get("form", ""), solids=json.dumps(mat["solids"]) if mat else "", bulk_density=mat["bulk_density"] if mat else "",
                              bond=mat.get("bond", "") if mat else "", gas=mat.get("gas", "air") if mat else "",
                              pressure_Pa=mat.get("pressure_Pa", 101325) if mat else "", optics_override=json.dumps(mat.get("optics_override", {})) if mat else "",
                              layers=json.dumps([{k: v for k, v in L.items() if k != "material"} for L in c.get("layers", [])]) if c.get("layers") else "",
                              processing="; ".join(c.get("processing", [])), unknowns="; ".join(c.get("unknowns", []))))
        row = dict(iteration=r["iteration"], candidate=c["id"], name=c["name"], lineage=c["lineage"], category=c["category"],
                   operator=p["operator"], policy=p.get("policy", ""), lessons_used=";".join(p.get("retrieved_lessons", [])),
                   model_version=(r["evaluation"] or {}).get("model_version", ""), status=ev.get("status", ""), fidelity=ev.get("fidelity", ""),
                   k400_mid=(ev.get("k") or {}).get("400", {}).get("mid", ""), k600_mid=(ev.get("k") or {}).get("600", {}).get("mid", ""),
                   k816_low=ev.get("k816_low", ""), k816_mid=ev.get("k816_mid", ""), k816_high=ev.get("k816_high", ""),
                   k1000_mid=(ev.get("k") or {}).get("1000", {}).get("mid", ""),
                   conduction_816=(ev.get("k") or {}).get("816", {}).get("conduction", ""), radiation_816=(ev.get("k") or {}).get("816", {}).get("rad", ""),
                   cost_per_L_low=ev.get("cost_per_L_low", ""), cost_per_L=ev.get("cost_per_L", ""), cost_per_L_high=ev.get("cost_per_L_high", ""),
                   q_W_m2_low=ev.get("q_low", ""), q_W_m2=ev.get("q_mid", ""), q_W_m2_high=ev.get("q_high", ""), thickness_mm=ev.get("thickness_mm", ""),
                   usd_per_m2=ev.get("usd_per_m2", ""), thickness_mm_for_600=ev.get("thickness_mm_for_600", ""), usd_per_m2_for_600=ev.get("usd_per_m2_for_600", ""),
                   interface_C=json.dumps(ev.get("interface_C", "")) if ev.get("interface_C") else "",
                   forecast_k816_mid=p["forecast"].get("k816_mid", ""), forecast_q_W_m2=p["forecast"].get("q_W_m2", ""),
                   forecast_confidence=p["forecast"].get("confidence", ""), vetoes=" | ".join(ev.get("vetoes", [])), ood=" | ".join(ev.get("ood", [])),
                   n_flags=len(ev.get("flags", [])), reason=ev.get("reason", ""), outcome=rf.get("outcome", ""), basis="MODEL (no measurement by this project)",
                   conditional=" | ".join(ev.get("conditional", [])), arch_type=ev.get("arch_type", ""), bulk_density=ev.get("bulk_density", ""),
                   pore_nm=ev.get("D1_nm", ""), complexity=ev.get("complexity", ""), build_class=ev.get("build_class", ""),
                   kiln_W_low=ev.get("Q_low", ""), kiln_W=ev.get("Q_mid", ""), kiln_W_high=ev.get("Q_high", ""), kiln_fill_usd=ev.get("usd_total", ""),
                   forecast_kiln_W=p["forecast"].get("Q_W", ""))
        it_rows.append(row)
        if "Q_mid" in ev:
            f, m = p["forecast"].get("Q_W"), ev.get("Q_mid")
        else:
            f, m = (p["forecast"].get("k816_mid"), ev.get("k816_mid")) if "k816_mid" in ev else (p["forecast"].get("q_W_m2"), ev.get("q_mid"))
        if f and m:
            acc.append(dict(iteration=r["iteration"], candidate=c["id"], forecast=f, model=round(m, 4), error_pct=round(100 * (m - f) / f, 1),
                            outcome=rf.get("outcome", ""), policy=p.get("policy", "")))

    def w(path, rows):
        path.parent.mkdir(exist_ok=True)
        with open(path, "w", newline="") as fh:
            wr = csv.DictWriter(fh, fieldnames=list(rows[0]))
            wr.writeheader()
            wr.writerows(rows)

    w(ROOT / "data" / "candidates.csv", cand_rows)
    w(ROOT / "results" / "iterations_table.csv", it_rows)
    w(ROOT / "results" / "forecast_accuracy.csv", acc)
    w(ROOT / "results" / "lessons.csv", [dict(id=x["id"], iteration=x["iteration"], scope=x["scope"], confidence=x["confidence"],
                                             supersedes=";".join(x.get("supersedes", [])), superseded=x["id"] not in {a["id"] for a in E.active_lessons(led)},
                                             text=x["text"]) for x in led.lessons()])
    fr = E.frontier(led)
    (ROOT / "results" / "frontier.json").write_text(json.dumps(fr, indent=1))
    # threshold x cost-band table: cheapest acceptable in-air material per conservative-k threshold, for mid and conservative k
    ok = [r for r in it_rows if r["status"] == "ok" and not r["vetoes"] and not r["ood"] and r["category"] in ("bonded_body", "dry_body") and r["k816_high"] != ""]
    tt = []
    for basis in ("k816_high", "k816_mid"):
        for kth in K_THRESH:
            best = min((r for r in ok if r[basis] <= kth), key=lambda r: r["cost_per_L"], default=None)
            tt.append(dict(basis="conservative" if basis == "k816_high" else "central", k816_max=kth, cheapest=best["candidate"] if best else "none",
                           name=best["name"] if best else "", cost_per_L=best["cost_per_L"] if best else "",
                           cost_band=next((f"<= ${b}/L" for b in COST_BANDS if best and best["cost_per_L"] <= b), "> $4/L" if best else "")))
    w(ROOT / "results" / "threshold_table.csv", tt)
    # complexity-adjusted frontier (Phase II-B): material-level candidates on conductivity, cost and how hard they are
    # to make.  Powder-model candidates carry no build record; they get the default for their category (P2-D10).
    DEFAULT_CX = {"dry_body": (6.5, "intrinsic_material"), "bonded_body": (22.0, "intrinsic_material"), "non_air": (69.4, "continuous_equipment")}
    mats = []
    for r in it_rows:
        if r["status"] != "ok" or r["k816_mid"] == "" or r["category"] not in ("dry_body", "bonded_body", "non_air", "architecture"):
            continue
        cx, bc = (r["complexity"], r["build_class"]) if r["complexity"] != "" else DEFAULT_CX[r["category"]]
        hypo = r["name"].startswith("What-if") or "hypothetical" in r["name"].lower()
        status = "hypothetical_bound" if hypo else "vetoed" if r["vetoes"] else "out_of_domain" if r["ood"] else "conditional" if r["conditional"] else "supported"
        mats.append(dict(iteration=r["iteration"], candidate=r["candidate"], name=r["name"], lineage=r["lineage"], k816_mid=r["k816_mid"],
                         k816_conservative=r["k816_high"], cost_per_L=r["cost_per_L"], complexity=cx, build_class=bc,
                         complexity_basis="build record" if r["complexity"] != "" else "category default", status=status,
                         meets_0p08_central=r["k816_mid"] <= 0.08, meets_0p08_conservative=r["k816_high"] <= 0.08,
                         why=r["vetoes"] or r["ood"] or r["conditional"]))

    def front(pool, keys):
        out = set()
        for a in pool:
            if not any(all(b[k] <= a[k] for k in keys) and any(b[k] < a[k] for k in keys) for b in pool):
                out.add(a["candidate"])
        return out

    keys = ("k816_conservative", "cost_per_L", "complexity")
    sup = [m for m in mats if m["status"] == "supported"]
    both = [m for m in mats if m["status"] in ("supported", "conditional")]
    f_sup, f_both = front(sup, keys), front(both, keys)
    for m in mats:
        m["on_frontier_supported"] = m["candidate"] in f_sup
        m["on_frontier_with_conditional"] = m["candidate"] in f_both
    mats.sort(key=lambda m: (m["status"] != "supported", m["k816_conservative"]))
    w(ROOT / "results" / "pareto_complexity.csv", mats)
    kil = [dict(iteration=r["iteration"], candidate=r["candidate"], name=r["name"], kiln_W_low=round(r["kiln_W_low"]), kiln_W=round(r["kiln_W"]),
                kiln_W_high=round(r["kiln_W_high"]), fill_usd=round(r["kiln_fill_usd"], 1), complexity=r["complexity"], build_class=r["build_class"],
                violations=r["vetoes"], forecast_W=r["forecast_kiln_W"], outcome=r["outcome"]) for r in it_rows if r["kiln_W"] != ""]
    if kil:
        w(ROOT / "results" / "kiln_table.csv", kil)
    errs = [abs(a["error_pct"]) for a in acc]
    out = dict(iterations=len(it_rows), with_numeric_forecast=len(acc), median_abs_forecast_error_pct=statistics.median(errs),
               max_abs_forecast_error_pct=max(errs), outcomes={o: sum(1 for r in it_rows if r["outcome"] == o) for o in E.OUTCOMES} if hasattr(E, "OUTCOMES") else
               {o: sum(1 for r in it_rows if r["outcome"] == o) for o in sorted({r["outcome"] for r in it_rows})},
               not_evaluable=sum(1 for r in it_rows if r["status"] == "not_evaluable"), vetoed=sum(1 for r in it_rows if r["vetoes"]),
               lessons=len(led.lessons()), active_lessons=len(E.active_lessons(led)))
    (ROOT / "results" / "ledger_summary.json").write_text(json.dumps(out, indent=1))
    print(json.dumps(out, indent=1))
    for t in tt:
        print(t)
    print("frontier (supported):", sorted(f_sup))
    print("frontier (supported + conditional):", sorted(f_both))


if __name__ == "__main__":
    main()

"""Cost at 10 L (trial) and 50 L (project) scale: consumed material cost versus actual
package purchase outlay, plus bulk / free-feedstock scenarios.

Run: python3 -m models.cost_scenarios  ->  results/cost_scenarios.csv
Packages are list prices opened 2026-12-08 (research/notes/F_prices.csv), before shipping
and tax.  A 10 % processing loss is ASSUMED.  The scenario rows are hypothetical prices,
NOT verified supply.
"""
from __future__ import annotations

import csv
import itertools
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from models.analysis import CANDS  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
LOSS = 1.10
PACKS = {  # precursor id -> [(kg, usd)] retail packages found
    "FS": [(1.0, 35.00), (4.536, 114.00), (10.0, 225.00)],
    "SF": [(4.536, 34.00), (22.68, 78.50), (24.95, 68.75)],
    "ZR": [(0.4536, 6.00), (2.268, 25.00), (24.95, 225.00)],
    "FE": [(0.4536, 6.00), (22.68, 125.00)],
    "SC": [(0.4536, 6.50), (2.268, 27.85), (20.41, 228.05)],
    "GF": [(2.268, 20.69)],            # RCF bulk fibre 5 lb box (the 25 lb listing price looked anomalous and is not used)
    "CH": [(22.68, 34.99)],
    "PS": [(9.072, 50.00)],
}
SCENARIOS = {  # hypothetical USD/kg overrides (NOT verified)
    "verified retail (consumed cost)": {},
    "hypothetical bulk: fume $0.40/kg, opacifier $1.50/kg": {"SF": 0.40, "ZR": 1.50, "FE": 1.50, "SC": 1.50},
    "hypothetical free fume (waste stream), retail everything else": {"SF": 0.0},
    "hypothetical free fume AND opacifier $1.00/kg": {"SF": 0.0, "ZR": 1.0, "FE": 1.0, "SC": 1.0},
}


def cheapest_outlay(need_kg, packs):
    """Smallest spend on whole packages covering need_kg (exhaustive over small counts)."""
    best = None
    ranges = [range(0, int(need_kg / kg) + 2) for kg, _ in packs]
    for counts in itertools.product(*ranges):
        mass = sum(c * kg for c, (kg, _) in zip(counts, packs))
        if mass + 1e-9 >= need_kg:
            usd = sum(c * p for c, (_, p) in zip(counts, packs))
            if best is None or usd < best:
                best = usd
    return best


def best_unit_price(pid):
    return min(p / kg for kg, p in PACKS[pid])


def main():
    rows = []
    for c in CANDS:
        if c["id"] not in ("P1z", "T1", "T2", "S2", "S3"):
            continue
        for litres in (10, 50):
            need = {i: w * c["rho"] * litres / 1000.0 * LOSS for i, w in c["mix"].items()}
            outlay = sum(cheapest_outlay(kg, PACKS[i]) for i, kg in need.items())
            row = dict(candidate=c["id"], volume_L=litres, total_powder_kg=round(sum(need.values()), 2),
                       package_outlay_usd=round(outlay, 2), outlay_per_L=round(outlay / litres, 2))
            for name, over in SCENARIOS.items():
                consumed = sum(kg * over.get(i, best_unit_price(i)) for i, kg in need.items())
                row[f"usd_per_L: {name}"] = round(consumed / litres, 2)
            rows.append(row)
    with open(ROOT / "results" / "cost_scenarios.csv", "w", newline="") as fh:
        wr = csv.DictWriter(fh, fieldnames=list(rows[0]))
        wr.writeheader()
        wr.writerows(rows)
    return rows


if __name__ == "__main__":
    for r in main():
        print(list(r.values()))

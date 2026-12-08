"""Build research/sources.csv from the source tables of the branch notes (research/notes/*.md)
and the price listing file.  Run: python3 tools/build_sources.py
The notes remain the authoritative record of locators, access status and caveats.
"""
import csv
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NOTES = {"A": "A_benchmarks.md", "B": "B_binders.md", "C": "C_feedstocks.md", "D": "D_radiation.md",
         "E": "E_prior_art.md", "G": "G_forms.md"}
BRANCH = {"A": "benchmark conductivity data", "B": "binders and setting chemistry", "C": "feedstocks, silica fume, stability",
          "D": "radiation, opacifiers, model parameters", "E": "patents and prior art", "G": "alternative forms / wonder materials",
          "F": "retail prices and availability"}
rows = []
for letter, fn in NOTES.items():
    for line in (ROOT / "research" / "notes" / fn).read_text().splitlines():
        m = re.match(r"^\|\s*(" + letter + r"\d{2}[a-z]?)\s*\|(.*)\|\s*$", line)
        if not m:
            continue
        cells = [c.strip() for c in m.group(2).split("|")]
        if len(cells) < 4 or not re.search(r"\d{4}|n\.d\.|accessed|ongoing|prio", " ".join(cells[1:4])):
            continue  # not a source-table row (same ID reused in a data table)
        if any(r["source_id"] == m.group(1) for r in rows):
            continue
        if letter == "E":   # ID | number/title | assignee | priority year | URL | access
            title, authors, year, url, access = (cells + [""] * 5)[:5]
            etype = "patent / prior-art document"
        else:               # ID | title | authors | year | URL | evidence type | access
            title, authors, year, url, etype, access = (cells + [""] * 6)[:6]
        rows.append(dict(source_id=m.group(1), branch=BRANCH[letter], title=title, authors_or_vendor=authors, year=year,
                         url_or_doi=url, evidence_type=etype, access_status=access, note_file=f"research/notes/{fn}"))
# price listings: one source row per distinct vendor page
seen = {}
with open(ROOT / "research" / "notes" / "F_prices.csv", newline="") as fh:
    for r in csv.DictReader(fh):
        if r["url"] not in seen:
            seen[r["url"]] = r
for i, (url, r) in enumerate(seen.items(), 1):
    rows.append(dict(source_id=f"F{i:03d}", branch=BRANCH["F"], title=f"Retail listing: {r['item']}", authors_or_vendor=r["vendor"],
                     year=r["date_accessed"], url_or_doi=url, evidence_type="vendor price listing (list price, before shipping)",
                     access_status=r["evidence(opened|snippet)"], note_file="research/notes/F_prices.csv"))
with open(ROOT / "research" / "sources.csv", "w", newline="") as fh:
    wr = csv.DictWriter(fh, fieldnames=list(rows[0]))
    wr.writeheader()
    wr.writerows(rows)
by = {}
for r in rows:
    by[r["source_id"][0]] = by.get(r["source_id"][0], 0) + 1
print(len(rows), "sources", by)

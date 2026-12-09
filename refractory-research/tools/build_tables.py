"""Build data/measurements.csv and data/candidates.csv.  Run: python3 tools/build_tables.py

measurements.csv = branch-A benchmark rows (research/notes/A_benchmarks.csv, unchanged) + the
lab / patent / NIST rows used for held-out validation (models/validate.py).
candidates.csv   = modelled candidates (models/analysis.py) + rejected / parked concepts.
"""
import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from models import analysis  # noqa: E402

# ---------------- measurements
base = list(csv.DictReader(open(ROOT / "research" / "notes" / "A_benchmarks.csv", newline="")))
fields = list(base[0])
extra = [
    # source, material, sample, density, method, basis, T, k, evidence, locator, url, notes
    ("E44", "silica body, bimodal 14 nm + 150 nm + zircon", "Asahi Kasei Example 5 (21/63/16 wt%)", "580", "guarded hot plate (patent)", "mean (as stated in patent)", 30, 0.0275, "patent_example", "Example 5", "see research/sources.csv E44", "applicant assertion, not independent measurement; used for held-out validation"),
    ("E44", "silica body, bimodal 14 nm + 150 nm + zircon", "Asahi Kasei Example 5 (21/63/16 wt%)", "580", "guarded hot plate (patent)", "mean (as stated in patent)", 800, 0.0851, "patent_example", "Example 5", "see research/sources.csv E44", "only fume-size-majority body with k at ~800 C found; anchors the conservative x1.23 correction"),
    ("E08", "microporous body with ferrosilicon fume blend + ilmenite", "Wacker Example 12", "380", "patent (method per text)", "mean (assumed)", 300, 0.039, "patent_example", "Example 12", "see research/sources.csv E08", "63 % fume blend; heated 2 h 750 C; unfired strength 0.25 MPa"),
    ("D01", "fumed silica + SiC 4.4 um + glass fibre plate", "Jo 2016: SiC/fibre/FS 12.67/4.67/82.67", "not reported (350 assumed in model)", "guarded hot plate GHP 456", "mean", 400, 0.028, "measured_paper", "Table 2", "doi:10.4191/kcers.2016.53.4.386", "density not tabulated"),
    ("D01", "fumed silica + SiC 4.4 um + glass fibre plate", "Jo 2016: SiC/fibre/FS 12.67/4.67/82.67", "not reported (350 assumed in model)", "guarded hot plate GHP 456", "mean", 600, 0.026, "measured_paper", "Table 2", "doi:10.4191/kcers.2016.53.4.386", "k(600) < k(400): scatter of several mW/(m K)"),
    ("D01", "fumed silica + SiC 4.4 um + glass fibre plate", "Jo 2016: 10/10/80", "not reported", "guarded hot plate GHP 456", "mean", 400, 0.034, "measured_paper", "Table 2", "doi:10.4191/kcers.2016.53.4.386", ""),
    ("D01", "fumed silica + SiC 4.4 um + glass fibre plate", "Jo 2016: 10/10/80", "not reported", "guarded hot plate GHP 456", "mean", 600, 0.041, "measured_paper", "Table 2", "doi:10.4191/kcers.2016.53.4.386", ""),
    ("D01", "fumed silica + SiC 4.4 um + glass fibre plate", "Jo 2016: 4.67/12.67/82.67", "not reported", "guarded hot plate GHP 456", "mean", 400, 0.039, "measured_paper", "Table 2", "doi:10.4191/kcers.2016.53.4.386", ""),
    ("D01", "fumed silica + SiC 4.4 um + glass fibre plate", "Jo 2016: 4.67/12.67/82.67", "not reported", "guarded hot plate GHP 456", "mean", 600, 0.056, "measured_paper", "Table 2", "doi:10.4191/kcers.2016.53.4.386", ""),
    ("D01", "fumed silica + SiC 4.4 um + glass fibre plate", "Jo 2016: 2/18/80", "not reported", "guarded hot plate GHP 456", "mean", 400, 0.046, "measured_paper", "Table 2", "doi:10.4191/kcers.2016.53.4.386", ""),
    ("D01", "fumed silica + SiC 4.4 um + glass fibre plate", "Jo 2016: 2/18/80", "not reported", "guarded hot plate GHP 456", "mean", 600, 0.075, "measured_paper", "Table 2", "doi:10.4191/kcers.2016.53.4.386", ""),
    ("D01", "fumed silica + SiC 4.4 um + glass fibre plate", "Jo 2016: 2/2/96", "not reported", "guarded hot plate GHP 456", "mean", 400, 0.054, "measured_paper", "Table 2", "doi:10.4191/kcers.2016.53.4.386", "nearly unopacified"),
    ("D01", "fumed silica + SiC 4.4 um + glass fibre plate", "Jo 2016: 2/2/96", "not reported", "guarded hot plate GHP 456", "mean", 600, 0.092, "measured_paper", "Table 2", "doi:10.4191/kcers.2016.53.4.386", "nearly unopacified: shows radiation dominating without opacifier"),
    ("D03", "fumed silica / glass fibre / SiC 3.3 um compact 60/20/20", "Lian 2018 hydrophilic", "405", "k vs T in air (dissertation)", "mean", 600, 0.031, "measured_thesis_graph", "Fig. 2.3 (upper bound <0.031 for 100-600 C)", "https://doi.org/10.18910/69572", "graph reading +-0.002"),
    ("D04", "microporous fumed-silica board 60/35/5 silica/ilmenite/fibre", "NIST candidate SRM, Eq. 1 at 83.6 kPa", "301", "guarded hot plate (NIST)", "mean", 76.85, 0.02011, "measured_report_correlation", "Eq. 1 evaluated at 350 K", "https://nvlpubs.nist.gov/nistpubs/Legacy/IR/nistir88-3901.pdf", "correlation valid 321-723 K"),
    ("D04", "microporous fumed-silica board 60/35/5 silica/ilmenite/fibre", "NIST candidate SRM, Eq. 1 at 83.6 kPa", "301", "guarded hot plate (NIST)", "mean", 226.85, 0.02208, "measured_report_correlation", "Eq. 1 at 500 K", "https://nvlpubs.nist.gov/nistpubs/Legacy/IR/nistir88-3901.pdf", ""),
    ("D04", "microporous fumed-silica board 60/35/5 silica/ilmenite/fibre", "NIST candidate SRM, Eq. 1 at 83.6 kPa", "301", "guarded hot plate (NIST)", "mean", 326.85, 0.02411, "measured_report_correlation", "Eq. 1 at 600 K", "https://nvlpubs.nist.gov/nistpubs/Legacy/IR/nistir88-3901.pdf", ""),
    ("D04", "microporous fumed-silica board 60/35/5 silica/ilmenite/fibre", "NIST candidate SRM, Eq. 1 at 83.6 kPa", "301", "guarded hot plate (NIST)", "mean", 426.85, 0.02686, "measured_report_correlation", "Eq. 1 at 700 K", "https://nvlpubs.nist.gov/nistpubs/Legacy/IR/nistir88-3901.pdf", ""),
    ("D22", "Min-K TE-1400 (83.9 SiO2 / 15.8 TiO2)", "Teledyne 1979 Table 3", "320", "ASTM C518", "mean", 20, 0.025, "measured_report", "Table 3", "https://www.osti.gov/servlets/purl/5600007", "OCR quality poor"),
    ("D22", "Min-K TE-1400 (83.9 SiO2 / 15.8 TiO2)", "Teledyne 1979 Table 3", "320", "ASTM C518", "mean", 100, 0.027, "measured_report", "Table 3", "https://www.osti.gov/servlets/purl/5600007", ""),
    ("D22", "Min-K TE-1400 (83.9 SiO2 / 15.8 TiO2)", "Teledyne 1979 Table 3", "320", "ASTM C518", "mean", 200, 0.029, "measured_report", "Table 3", "https://www.osti.gov/servlets/purl/5600007", ""),
    ("C01", "pressed silica fume, lightly sintered 10 min at 1000 C", "Majling 1994", "334", "transient method (see C notes)", "room temperature", 25, 0.073, "measured_paper", "text/table; reported range 0.071-0.075", "https://www.irsm.cas.cz/materialy/cs_content/1994/Majling_CS_1994_0000.pdf", "UNOPACIFIED, sintered necks; strongest contrary datum for fume bodies; 1.2 MPa"),
]
rows = base + [dict(zip(fields, map(str, e))) for e in extra]
with open(ROOT / "data" / "measurements.csv", "w", newline="") as fh:
    wr = csv.DictWriter(fh, fieldnames=fields)
    wr.writeheader()
    wr.writerows(rows)
print("measurements:", len(rows))

# ---------------- candidates
STATUS = {
    "P1": ("retained: performance reference (known art)", "SiC grit size is the controlling unknown: '1000' lapidary grit (assumed 5 um) is coarser than the 2-3 um optimum; measured data for 3-4 um SiC suggest the Mie model is conservative"),
    "P1z": ("retained: performance leader for the hot layer", "zircon flour size assumed 1.5 um; zircon optical constants assumed (n = 1.92, k = 0)"),
    "P1f": ("retained only if the iron oxide is >= ~1 um", "pigment-fine (0.3 um) iron oxide fails outright in the model (0.145); iron oxide must be kept away from FeCrAl elements"),
    "T1": ("LEAD CANDIDATE (cost-performance)", "no measurement of any fume/fumed-silica blend at this share exists; moulding unproven; lime cure with >50 nm fume untested and its necks could raise k (x3 necks -> 0.086); zircon size and optics assumed"),
    "T2": ("LEAD CANDIDATE (lowest cost that passes conservatively) - conditional on iron oxide particle size", "as T1; verdict fails if the iron oxide is pigment-fine"),
    "T3": ("retained as SiC variant of T2", "SiC oxidation at the hot face (onset 840-1040 C in O2, D26); coarse grit"),
    "S1": ("DEMOTED to backup-layer material: model central pass, patent-anchored estimates miss", "E44 Ex5 reported 0.0851 at 800 C; E03 fume bodies ran 14-39 % above this model at 400 C and 1.6-1.9x after firing at 700 C"),
    "S2": ("DEMOTED to backup-layer material (cost leader): model central pass, patent-anchored estimates miss (0.10 unfired, 0.12-0.14 after 700 C)", "E03 (Microtherm) fume bodies: 0.064-0.078 at 400 C unfired, 0.089-0.105 after 700 C firing; E44: 100 % 80 nm or 320 nm silica 'could not be moulded soundly' (machine translation)"),
    "S3": ("DEMOTED to backup-layer material (cheapest useful form): patent-anchored 0.10-0.14; still ~1.5-2.5x better than blanket/IFB", "settling/voids in a tamped fill; dust; needs a closed cavity and a hot layer that keeps it as cool as practical (screening limit 600 C)"),
    "R1": ("REJECTED as a route to 0.08 (best homogeneous 'cement' found; model 0.10, conservative 0.19)", "binder necks and liquid-water forming raise solid conduction; drying shrinkage/cracking of nano-silica pastes"),
    "G1": ("REJECTED vs 0.08 (model 0.07-0.12); useful as void filler", "inter-granule voids restore gas conduction (vendor granules 0.058-0.064 at 800 C)"),
    "X1": ("REJECTED pending a cheap room-temperature screen", "retail precipitated silica is a 16 um anti-caking grade; 3.4x larger effective pores and 2-5x gas coupling at room temperature (D06, D09, D10); sulfate/alkali unknown"),
}
kr = analysis.k_table()
cands = []
for r in kr:
    c = next(x for x in analysis.CANDS if x["id"] == r["id"])
    st, risk = STATUS[r["id"]]
    cands.append(dict(
        id=r["id"], name=r["name"], form=r["form"],
        composition_dry_wt_pct="; ".join(f"{k} {100 * v:.0f}" for k, v in c["mix"].items()), density_kg_m3=r["rho_kg_m3"],
        wet_basis_and_process=(
            "damp-rammed: water ~40-60 wt % of dry mass ASSUMED to reach a rammable crumb (untested); air-dry, then humid cure; drying shrinkage expected"
            if "rammed" in r["form"] else
            "loose fill: dry-blended, poured and tamped into a closed cavity; no water, no set"
            if "fill" in r["form"] else
            "crushed and sieved from cured T1 tiles; poured and tapped; no water"
            if "granule" in r["form"] else
            "dry process: tumble-blend powders, open fibre, uniaxially press ~1-2 MPa in a vented die (ASSUMED pressure, from D01/D02/D03: 2 MPa); no added water; as-pressed adsorbed moisture ~1-3 wt % (estimated)"
            + ("; then 80 C / >=90 % RH for 3-6 h (per E13 for <=50 nm silica; untested with fume) and dry at 105 C" if "CH" in c["mix"] else "")),
        k25=r["k25"], k200=r["k200"], k400=r["k400"], k600=r["k600"], k700=r["k700"], k816=r["k816"],
        k816_low=r["k816_low"], k816_high=r["k816_high"], k816_conservative=r["k816_conservative"],
        k_evidence="model prediction (calibrated on 3 vendor boards; held-out MAE 13 %, n=21); NOT measured",
        verdict_vs_0p08=r["verdict_vs_008"], cost_usd_per_L_raw_project_scale=r["cost_usd_per_L_project"],
        cost_basis="retail list prices opened 2026-12-08, before shipping and tax (data/precursors.csv)",
        cac_free="yes", external_firing_over_700C_required="no",
        demould_24h="expected yes for dry-pressed forms (estimated, untested)" if "rammed" not in r["form"] else "unknown (damp body; drying time untested)",
        strength="unknown (no measurement); analogues 0.12-1.0 MPa (vendor boards; E13 vapour-cured)",
        shrinkage="unknown; Frenkel screening in results/stability_sinter.csv",
        novelty_note=r["novelty"], status=st, main_risk_or_reason=risk))
REJECTED = [
    ("N01", "Expanded perlite / vermiculite / diatomite / rice-hull-ash aggregate bodies (any binder)", "castable or loose", "REJECTED", "pores of 5-500 um do not suppress air conduction (mean free path 316 nm at 816 C): loose perlite 0.26-0.41 W/mK at 816 C (A36), vermiculite board 0.18-0.19 at 600 C (A34), calcium silicate 0.125-0.185 at 800 C (A30-A32)"),
    ("N02", "Ceramic / AES fibre blanket, board, paper as the main insulation", "blanket/board", "REJECTED vs 0.08 (kept as control and hot-face facing)", "0.16-0.31 W/mK at 800 C mean (A26-A28)"),
    ("N03", "Insulating firebrick K-23/K-26", "brick", "REJECTED vs 0.08 (kept as control / element support)", "0.20-0.26 W/mK at 815 C (A23, A25)"),
    ("N04", "Silica aerogel blanket (Pyrogel XTE class)", "blanket", "REJECTED", "0.089 W/mK already at 600 C mean (A37); 650 C limit; cost; not hobby-made"),
    ("N05", "Multi-layer foil / reflective screens in air", "layered", "REJECTED", "gas conduction (0.071 W/mK) is untouched by radiation screens at 1 atm (G)"),
    ("N06", "Electrospun / nanofibre ceramic aerogels", "sponge", "REJECTED", "0.066-0.104 W/mK at 1000 C in the literature and not hobby-manufacturable (G)"),
    ("N07", "Sodium / potassium silicate (waterglass) bonded nano-silica", "castable", "REJECTED", "alkali fluxes amorphous silica, accelerates sintering and cristobalite; liquid water collapses the pore network (B, C)"),
    ("N08", "Phosphate (MKP / aluminium phosphate) bonded bodies", "castable", "REJECTED", "dense bond phase, alkali (MKP), strength-conductivity conflict (B)"),
    ("N09", "Magnesium oxychloride / oxysulfate / gypsum binders", "castable", "REJECTED", "decompose 100-500 C with chloride/sulfate release (corrosive to FeCrAl), high bound water (B)"),
    ("N10", "Portland / white cement bonded fumed silica (Luo 2019 route)", "castable", "PARKED (not CAC, but slow and shrinks)", "4-day casting route; 7.54 % linear shrinkage after 30 min at 800 C reported; k basis at 800 C unverified, full text paywalled (A lead #4)"),
    ("N11", "Self-setting hydromagnesite / Mg(OH)2 -> nano-MgO castable", "castable", "REJECTED (speculative)", "free MgO rehydrates in room air (dG -25.9 kJ/mol, models/thermo.py); periclase k_solid high; no supporting data"),
    ("N12", "Nano-CaCO3 or other carbonate fillers", "powder body", "REJECTED", "decompose below service temperature leaving reactive CaO; rehydration and CO2 cycling"),
    ("N13", "Evacuated or argon-filled panels", "sealed panel", "REJECTED for hobby use", "no hobby-practical gas-tight seal at 800 C; argon would cut the gas term ~40 % but needs a continuous purge"),
    ("N14", "Carbon black / graphite opacifier", "additive", "REJECTED", "burns out in air above ~400-600 C"),
    ("N15", "Pigment-grade (0.2-0.3 um) TiO2 or iron oxide as the only opacifier", "additive", "REJECTED", "Mie: ~10-25x weaker than 1.5-3 um particles at 1089 K (results/opacifier_rosseland.csv); model k 0.11-0.14"),
    ("N16", "Wet dip-impregnated fibre mats with nano-silica slurry", "mat", "REJECTED", "49-79 mW/mK already at 200 C in the literature (G); slurry drying collapses the network"),
    ("N17", "Delaminated-vermiculite lamellar sheet stack", "paper / laminate", "PARKED - speculative high-novelty lead", "one patent (G37) claims flat 0.050-0.057 W/mK from 24-551 C at ~210 kg/m3; no data above 551 C; chemically exfoliated vermiculite dispersion is not a retail material"),
    ("N18", "Sepiolite / palygorskite or kaolin network as binder + alkali getter in pressed opacified silica", "dry-pressed tile", "PARKED - untested novel combination", "no close prior art found (E), but no retail source of sepiolite/attapulgite found (F) and no data on conductivity penalty"),
    ("N19", "MgO (instead of lime) humid cure; ammonium-carbonate vapour hardening", "process variant", "PARKED", "no retail feed-grade MgO price found; M-S-H kinetics slower than C-S-H; untested"),
]
blank = {k: "" for k in cands[0]}
for i, n, f, st, why in REJECTED:
    d = dict(blank)
    d.update(id=i, name=n, form=f, status=st, main_risk_or_reason=why, k_evidence="literature / vendor data cited in reason",
             cac_free="yes")
    cands.append(d)
with open(ROOT / "data" / "candidates.csv", "w", newline="") as fh:
    wr = csv.DictWriter(fh, fieldnames=list(cands[0]))
    wr.writeheader()
    wr.writerows(cands)
print("candidates:", len(cands))

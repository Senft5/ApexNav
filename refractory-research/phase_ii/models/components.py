"""Purchased components with vendor k(T) tables (used as layers, never re-modelled).

k tables are (mean temperature C, W/mK) from vendor data sheets recorded in Phase I
data/measurements.csv (A-ids) or Phase II research/notes/F_data.csv (F-ids).  Prices are
USD per litre with their basis; "limit_C" is the hot-side limit of the layer.
"""
from __future__ import annotations

import numpy as np

COMPONENTS = {
    "RCF_BLANKET_128": dict(name="Ceramic-fibre blanket 128 kg/m3", k=[(200, .05), (400, .08), (600, .13), (800, .19), (1000, .27)],
                            limit_C=1260, usd_per_L=1.17, basis="PhI A27 vendor; price PhI wall table ($145/m2 at 124 mm)"),
    "ROCKWOOL_100": dict(name="Rock wool slab 100 kg/m3 (ProRox SL 960 class)",
                         k=[(50, .039), (200, .060), (300, .081), (400, .107), (500, .140), (600, .175), (660, .200)],
                         limit_C=650, usd_per_L=0.45, basis="F01 vendor; price ASSUMED industrial board (not opened)"),
    "ROCKWOOL_BATT_40": dict(name="Stone-wool building batt ~40 kg/m3",
                             k=[(38, .039), (204, .074), (260, .089), (400, .16)], limit_C=400, usd_per_L=0.19,
                             basis="F03 vendor to 260 C; 400 C point EXTRAPOLATED (T^3); price F16/F18 snippets, conditional; "
                                   "organic binder burns out above ~230 C"),
    "K23_IFB": dict(name="Insulating firebrick grade 23", k=[(260, .13), (540, .17), (815, .20), (1100, .24)],
                    limit_C=1260, usd_per_L=2.95, basis="PhI A23 vendor; price PhI wall table"),
    "CALSIL_927": dict(name="Calcium silicate block 288 kg/m3 (927 C grade)",
                       k=[(93, .078), (204, .088), (316, .097), (427, .105), (538, .111), (800, .175)], limit_C=927,
                       usd_per_L=30.0, basis="F08 vendor to 538 C; 800 C point from Promasil-1000 (PhI A30); price PhI F_prices snippet"),
    "PERLITE_LOOSE_128": dict(name="Loose expanded perlite ~128 kg/m3 (vendor chart)",
                              k=[(93, .053), (316, .092), (538, .156), (760, .241), (816, .264)], limit_C=850,
                              usd_per_L=0.19, basis="PhI A36 chart; price PhI wall table; sinter 850-900 C (G03)"),
    # DERIVED (not vendor): parallel aluminium foils 5 mm apart, emissivity 0.10 (handbook class value for
    # lightly oxidised foil; 0.05-0.2 possible), still air in the gaps (no convection: gaps <= 5 mm),
    # k = k_air(T) + 4 sigma T^3 s / (2/eps - 1); spacer/edge conduction NOT included (lower bound).
    "ALFOIL_STACK_5MM": dict(name="Aluminium-foil stack, 5 mm gaps (derived model, cool zone only)",
                             k=[(50, .0298), (100, .0345), (200, .0452), (300, .0572), (400, .0711), (500, .0872)],
                             limit_C=450, usd_per_L=0.09, basis="derived; price B20 ($0.445/m2 per sheet, one sheet per 5 mm); "
                             "limit 450 C ASSUMED (Al melts 660 C; emissivity rises as the oxide thickens)"),
}


def kfun(cid):
    tab = COMPONENTS[cid]["k"]
    t = np.array([a + 273.15 for a, _ in tab])
    k = np.array([b for _, b in tab])

    def f(T):  # linear inside the table, flat outside (flat low side is conservative)
        return float(np.interp(T, t, k))

    return f

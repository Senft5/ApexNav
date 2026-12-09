# Brief for the independent audit (Phase II)

You are an independent, skeptical reviewer. The investigator who built the models also made the claims below; assume
they are biased toward their own work. Your job is to find what is wrong, overstated or unsupported - not to confirm.

Project: find a very cheap, hobbyist-makeable insulation for a kiln wall at an 816 C mean temperature in air.
Target (ambitious, may be impossible): thermal conductivity k <= 0.08 W/(m.K) at 816 C. No measurements were made
in this project: everything not quoted from a source is a model result.

Where things are (all under `refractory-research/phase_ii/`; run code from `refractory-research/`):
- `models/gases.py, structure.py, material.py` - the conductivity evaluator; `models/system.py` - layered wall;
  `models/validate.py` + `results/log_validate.txt`, `results/validation_by_family.csv` - validation.
- `data/precursors.csv` - ingredient properties and prices with their basis.
- `discovery/engine.py` - the discovery engine; ledgers `discovery/*.jsonl`; `results/iterations_table.csv`,
  `results/lessons.csv`, `results/threshold_table.csv`, `results/forecast_accuracy.csv`.
- `discovery/benchmark.py`, `discovery/benchmark/`, `results/benchmark_summary.csv` - search-policy comparison.
- `research/notes/` - literature branches A-H, L (notes with source tables). `DECISIONS.md` - decision log.
- To evaluate any recipe yourself:
  `python3 -c "import sys;sys.path.insert(0,'.');from phase_ii.discovery import engine as E;print(E._evaluate_candidate(dict(name='x',lineage='BENCH',category='dry_body',form='p',processing=[],unknowns=[],material=dict(solids={'AT':0.7,'CHR':0.3},bulk_density=500,bond='loose'))))"`

## Claims to attack (k at 816 C mean, W/(m.K), central [optimistic-conservative]; cost in $/L of body)
C1. Rigorous floor: in air at 1 atm, any body whose transport pores are wider than a few micrometres conducts at
    least the still-air value, 0.0708 at 816 C, before radiation and solid paths; real continuum powders sit at
    0.08-0.10 conduction. So < 0.08 in air needs sub-micrometre pores (or another gas, or vacuum).
C2. The evaluator's held-out error is MAE 16.8 %, bias -5.9 % on 24 points at >= 600 C; it under-predicts
    calcium-silicate boards by 22-28 % and coarse loose perlite by 27-50 %.
C3. Cheapest useful fill: loose natural diatomaceous earth + 30 wt% opacifier: 0.092 [0.074-0.111] at $0.39/L
    (chromite) or 0.094 [0.075-0.113] at $0.59/L (red iron oxide). Plain DE is anchored on a measured 0.137 (NBS 1963).
C4. Cheap clay route: milled attapulgite (palygorskite) + 30 wt% opacifier poured at ~500 kg/m3: 0.075 [0.058-0.091]
    at $0.54/L (chromite) or 0.076 [0.059-0.091] at $1.03/L (red iron oxide). Unmeasured; no measured anchor for this family.
C5. About $1/L: attapulgite 60 / fumed silica 10 / opacifier 30, loose at ~300 kg/m3: 0.062 [0.045-0.080].
C6. Strict-k lead: fumed silica 20 / attapulgite 47 / red iron oxide 30 / fibre 3, dry-pressed to 430 kg/m3:
    0.049 [0.033-0.067] at $2.9/L. (Phase I's lead was 0.052 [0.037-0.090] at $4.18/L.)
C7. All opacifier claims assume 1-3 um grains; with a 10 um flour C4 becomes 0.096 and C6 becomes 0.076.
C8. Chromite must not be used with lime, alkali silicate, or (suspected) carbonate-bearing clay because of
    hexavalent chromium; red iron oxide is the chromium-free alternative.
C9. Whole wall for 600 W/m2 at 816 C hot face (conservative): loose perlite 188 mm at $36/m2; opacified DE 102-109 mm
    at $34-40/m2; graded clay/DE 95-102 mm at $34-43/m2. In a 50 mm gap: perlite ~1980 W/m2, opacified DE ~1000-1070 W/m2.
C10. Non-air: argon in the clay body 0.060 [0.046-0.077]; 10 hPa vacuum ~0.047. Purging argon costs far more than the
    heat it saves unless the jacket is sealed.
C11. Nothing found passes 0.08 on the conservative case for less than about $1.6/L, and no candidate has a
    measurement behind it. The $0.25/L stretch cost is met only by loose perlite (0.16-0.26 depending on source).
C12. Benchmark (24 evaluations per run, cheap-dry-body task): closed-loop LLM agents reached the best scores, a
    no-feedback LLM came second, numerical optimisers (random, differential evolution, Gaussian process) were worse
    and also found a physically impossible recipe that exposed an evaluator bug (fixed in model 1.5). n = 2 per LLM arm.
C13. The investigator's own lineage held on to a wrong rule (opacifier optimum 10-15 %) until random search and a
    no-feedback LLM both went to 30 %.

## What to do
1. Re-derive the key physics independently (do not just re-run the code): still-air conductivity and mean free path at
   816 C, the Knudsen reduction for the pore sizes the model derives (200-350 nm), the Rosseland radiative conductivity
   for the stated specific extinction, the plausibility of ~290 m2/kg for 2 um absorbing grains, cost arithmetic.
2. Try to break the evaluator: look for recipes inside the allowed domain that give physically impossible or
   implausible results, inconsistencies between "loose" and "pressed", places where an assumption quietly carries a
   lead (pooled surface area for mixed powders, the 0.8 x loose-density rule, 30 um agglomerates, the +-20 % band,
   opacifiers left out of the solid path, optics proxies).
3. Check the leads against what is known about the materials: does attapulgite keep its surface area and pore
   structure at 800-900 C or does it sinter/shrink (the model uses a 900 C limit and BET 60 m2/g)? Does loose fumed
   silica/clay powder densify or shrink at 816 C? Is there any measured k for clay or attapulgite powders at high
   temperature that contradicts 0.075? Is the chromite/chromate concern real? Are the prices plausible at retail?
   You may search the web (free sources only; do not bypass paywalls) and must cite URLs for anything you rely on.
4. Check claims against the ledgers and CSVs: any number above that you cannot reproduce is a finding.
5. Judge the benchmark's fairness and what can honestly be concluded from it.

## Output
Write `refractory-research/phase_ii/INDEPENDENT_AUDIT.md` (and nothing else in the repository; scratch files go under
/tmp). Structure: a summary verdict; then one section per finding, ordered by severity, each with: the claim, what you
checked and how (commands or sources), what you found, and what the report should say instead. Then a table of the
thirteen claims with a verdict each: holds / holds with caveat / overstated / wrong / cannot be checked. Label every
statement of yours as measured-by-source (with URL), derived-by-you, or model output. Do not soften findings. Do not
modify models, data or ledgers. Plain English; no hype.

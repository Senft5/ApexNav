# Living execution plan

Read `AGENTS.md` and `RESEARCH_PROTOCOL.md`. This initial plan is a starting point, not a rigid sequence; revise it as evidence warrants. Preserve requirements and stopping rules.

## Current state
- Status: STOPPED AT THE EXPERIMENTAL BOUNDARY (protocol section 11, "scientific/resource boundary"), 2026-12-08. Literature, modelling, optimisation, audit and handoff are complete; every remaining ranking uncertainty needs a physical measurement. Start at `INDEX.md`, then `REPORT.md` and `FIRST_TRIAL.md`.
- No experiments performed or material certified. Everything here is literature evidence plus modelling.
- Prior conversation leads are enumerated in the protocol; all require independent verification.

## User amendments to scope (binding, recorded verbatim; protocol text itself is unchanged)
- 2026-12-08, user: "materials other than cement like materials are suitable if they are truly wonder materials like insulating mats etc. They just must basically conform to the same constraints. We need to find a new super material though."
  Interpretation (amendment 1): any form factor (mat, blanket, felt, paper, quilted/pouched panel, board, loose or rammed fill) is a valid primary answer, not only an "alternative path", provided it meets the same k / temperature / setting-readiness / no >=700 C manufacturing firing / accessibility / cost constraints. Novelty ("new super material") is now an explicit objective. CAC remains excluded. Rankings still keep monolithic-cement-like and non-cement forms distinguishable.
- 2026-12-08, user: "the .08 part could be impossible and is more insinuating that insulation is incredibly key to the material properties desired"
  Interpretation (amendment 2): k < 0.08 W/(m K) at 816 C mean is a stretch target expressing that insulating performance is the dominant objective; it is no longer a hard gate that rejects otherwise-best candidates. Every candidate is still reported against 0.08 (pass / margin / miss), conductivity at operating temperature stays the first ranking criterion after verified feasibility, and no candidate above 0.08 may be described as meeting the target.

## Milestones
- [x] Benchmark datasets with temperature basis, density, shrinkage, strength (`data/measurements.csv`, 301 rows; branch A).
- [x] Inverse feasibility model implemented, tested, calibrated and validated (`models/`, 12 tests, held-out MAE 12.8 % on 21 points, only one of them near 800 C).
- [x] Broad chemistry and architecture search with prior art and rejects (branches B, C, D, E, G; `data/candidates.csv` N01-N19).
- [x] Precursor and price database (`data/precursors.csv`; 178 listings in `research/notes/F_prices.csv`).
- [x] Coupled thermal / stability / process / cost comparison and optimisation (`models/analysis.py`, `models/candidates.py`).
- [x] Adversarial audit (`models/audit.py`; REPORT section 7) and independent reviewer audit (`results/independent_audit.md`).
- [x] Report, reproducible artifacts and coupon handoff (`REPORT.md`, `FIRST_TRIAL.md`, `run_all.sh`, `INDEX.md`).
- [ ] Physical validation - NOT STARTED and outside this agent's remit (no purchases or experiments).

## Resume checklist
1. Read this plan, protocol, last decision log and recent run results.
2. Check active goal against verified evidence, not the number of tasks checked off.
3. Select highest-information next action; execute and test it.
4. Update plan, candidate database, evidence and blockers.
5. Repeat until protocol stopping condition or a real resource boundary.

## Iteration log (append entries)
Each entry: date/time, question, method and actual commands, sources/results, changed beliefs, rejected options, uncertainties, next action.

### Iteration 1 - 2026-12-08 - What physical constraint is most restrictive?
- Method: built `models/air.py` (NIST WebBook N2/O2/Ar isobars -> dry-air k, viscosity, mean free path), `models/gas.py` (Kaganer/Knudsen), `models/mie.py` + `models/optics.py` + `models/radiation.py` (Mie + Rosseland), `models/wall.py`; `pytest tests -q` -> 8 passed. `python models/opacifier_study.py` -> `results/opacifier_rosseland.csv`.
- Result (derived): still dry air at 816 C (1089 K) conducts 0.0708 W/mK; air mean free path there is 316 nm (67 nm at 300 K). Therefore NO material with mainly >~5 um pores can meet k < 0.08 at 816 C mean (only ~0.009 W/mK would be left for solid + radiation). Perlite, vermiculite, fibre blankets, IFB, foams, intumesced waterglass are physically excluded as the homogeneous answer (may still serve as facing/backup).
- Result (derived): because the mean free path grows ~4.7x from 300 K to 1089 K, pores of 0.3-1 um already cut gas conduction to 0.017-0.037 W/mK at 816 C. The "nano" requirement relaxes with temperature: sub-micron mineral powders with ~20 m2/g (silica fume, metakaolin, micronised diatomite) have hydraulic pore sizes 0.3-0.5 um at 350-500 kg/m3. This is the working discovery hypothesis (H1): a "thermally coarse" microporous body made from ferrosilicon silica fume instead of fumed silica.
- Result (modelled, screening): opacifier optimum diameter at 1089 K is 1.5-3 um (TiO2, SiC, hematite, zircon all 170-290 m2/kg pure; 20-30 wt% gives a mixture Rosseland extinction of ~50-140 m2/kg). Pigment-grade 0.25 um TiO2 / red iron oxide are ~25x weaker: visible opacity is not IR opacity. Optical constants are room-temperature film/crystal data -> screening only.
- Parallel literature branches launched (agents A-G): benchmarks, binders, feedstocks, radiation data, prior art, prices, non-cement forms. Notes land in `research/notes/`.
- Next: calibrate solid/gas/radiation model on benchmark k(T) data; sintering model for silica fume vs fumed silica; candidate generator + cost; falsification.

### Iteration 2 - 2026-12-08 - What does the evidence say, and is the model good enough to rank candidates?
- Method: seven parallel literature branches (A benchmarks, B binders, C feedstocks, D radiation, E prior art, F prices, G forms) -> `research/notes/`. All seven were cut off once by a usage limit; A, B, C, E, G had complete notes, D and F were resumed and finished. `python3 -m models.calibrate` (3 Promat boards, RMSE 0.0005), `python3 -m models.validate` (21 held-out points, MAE 12.9 %, bias +6.3 % at the time; 12.8 % and +6.6 % after the Iteration 4 correction to one composition). Added `models/thermo.py`, `moisture.py`, `capillary.py`, `sinter.py`, `zbs.py`, `inverse_design.py`.
- Changed beliefs: (1) the target is reachable only by the opacified sub-micron-pore class (commercial boards 0.033-0.046 at 800 C); (2) my hypotheses H1 (fume substitution) and H2 (humid point bonds) are each already disclosed in patents, though not combined and not with a measured pass near 800 C; (3) the one measured fume-majority datum is 0.0851 at 800 C (patent), 18.5 % above my model, so fume-majority predictions carry a x1.23 conservative factor; (4) precipitated silica is much worse than assumed (coupling 2-5x, pores 3.4x); (5) contact binder is thermally expensive (decision D7).
- Rejected: N01-N16 in `data/candidates.csv`.

### Iteration 3 - 2026-12-08 - Which composition, form and wall are best, and do they survive an adversarial audit?
- Method: `python3 -m models.candidates` (1,290-composition scan, Pareto front), `python3 -m models.analysis` (12 named candidates: k at six temperatures, sintering screen, 13 wall systems, cost per resistance), `python3 -m models.audit` (sensitivity), `tools/build_sources.py`, `tools/build_tables.py`. `bash run_all.sh` ran clean; `pytest tests -q` -> 12 passed.
- Results (model, as believed at the time; the S2/S3 and 750 C statements are superseded by Iteration 4): T1 (40 fume / 30 fumed silica / 25 zircon / 3 fibre / 2 lime, 400 kg/m3) 0.058 at 816 C, conservative 0.071, $4.14/L; T2 (55/18/22 iron oxide) 0.058, conservative 0.072, $3.16/L, fails if the iron oxide is pigment-fine; S2 all-fume 0.074, conservative 0.091, $2.09/L; S3 tamped fill 0.075, conservative 0.096, $1.31/L; rammed cement R1 0.10 (miss); granules G1 0.092 (miss); retail precipitated silica X1 0.124 (miss). Fume reaches 2 % shrinkage in 115-2,800 h at 816 C, so it needs a hot layer or <=750 C. 50 mm of T1 loses 0.63x the heat of 114 mm of K-23 firebrick at an 816 C hot face.
- Changed beliefs: opacifier particle size, which I could not verify for any retail product, is the largest single risk; zircon flour is the most robust choice; the $0.25/L stretch cost is not reachable at verified retail prices.
- Stop decision (D13 in `research/decision_log.md`): remaining uncertainty is experimental.

### Iteration 4 - 2026-12-08 - Does the report survive an independent audit?
- Method: a separate reviewer agent, given only the files, checked every number in `REPORT.md`, `FIRST_TRIAL.md` and the decision log against `results/` and the branch notes (`results/independent_audit.md`). Also added `models/opacifier_blend.py`, `models/wall_opt.py`, `models/cost_scenarios.py`.
- Result: numbers generated by scripts matched. The audit found one omission that changes a conclusion: Microtherm patent E03 reports fume bodies 14-39 % above my model at 400 C and 1.6-1.9x after firing at 700 C. It also found the sintering activation-energy range too narrow (measured 322 kJ/mol exists), the fumed-silica stability claim too generous, the lime-neck risk under-tested, and about 20 wording or arithmetic errors.
- Changed beliefs: all-fume bodies (S1, S2, S3) are not expected to reach 0.08 and are demoted to backup-layer materials (D15); the fume temperature limit is unknown and 600 C is used as a screening value (D9); T1/T2 remain the lead but the claim is narrower: model 0.058, not independently checked above 600 C, fails if lime necks triple solid conduction or the opacifier is outside about 0.7-5 um.
- The composition scan now applies the all-fume patent anchor too: the cheapest compositions that pass conservatively are at 60-75 % fume share with 25-40 % iron oxide, $3.0-3.2/L (the T2 neighbourhood), not the 90 % fume-share point reported before.
- Wall consequence: with a 600 C screening limit and the x1.39 anchor, a fume core behind blanket saves almost nothing over blanket alone; the useful thin wall is about 50 mm of fumed-silica tile, optionally backed by T1.
- All corrections applied and results regenerated with `bash run_all.sh`.

### Next action (for whoever resumes)
Run the gate sequence in `FIRST_TRIAL.md` with qualified equipment. If measurements arrive, add them to `data/measurements.csv`, re-run `python3 -m models.validate`, drop or refit the x1.23 fume correction, and re-run `bash run_all.sh`. Open modelling items of lower value: temperature-dependent optical constants, zircon and ilmenite optical data, a bulk-price quote for undensified fume, the parked leads N17-N19.

## Decisions and blockers
- Decisions D1-D16: `research/decision_log.md`.
- Blockers (all experimental or access): measured conductivity of fume-majority bodies near 800 C; moulding soundness; shrinkage and conductivity change after heating at 600-816 C; retail opacifier and fume particle data; lime humid cure on >50 nm silica; several paywalled primary papers; no bulk price quotes; patent status of the humid-cure route unverified.
- Housekeeping: this workspace lives in the unrelated `senft5/apexnav` repository under `refractory-research/` because that is the repository this session was attached to; it touches no app code.

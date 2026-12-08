# Living execution plan

Read `AGENTS.md` and `RESEARCH_PROTOCOL.md`. This initial plan is a starting point, not a rigid sequence; revise it as evidence warrants. Preserve requirements and stopping rules.

## Current state
- Status: IN PROGRESS (started 2026-12-08). See iteration log below for the live state.
- No experiments performed or material certified. Everything here is literature evidence plus modelling.
- Prior conversation leads are enumerated in the protocol; all require independent verification.

## User amendments to scope (binding, recorded verbatim; protocol text itself is unchanged)
- 2026-12-08, user: "materials other than cement like materials are suitable if they are truly wonder materials like insulating mats etc. They just must basically conform to the same constraints. We need to find a new super material though."
  Interpretation (amendment 1): any form factor (mat, blanket, felt, paper, quilted/pouched panel, board, loose or rammed fill) is a valid primary answer, not only an "alternative path", provided it meets the same k / temperature / setting-readiness / no >=700 C manufacturing firing / accessibility / cost constraints. Novelty ("new super material") is now an explicit objective. CAC remains excluded. Rankings still keep monolithic-cement-like and non-cement forms distinguishable.
- 2026-12-08, user: "the .08 part could be impossible and is more insinuating that insulation is incredibly key to the material properties desired"
  Interpretation (amendment 2): k < 0.08 W/(m K) at 816 C mean is a stretch target expressing that insulating performance is the dominant objective; it is no longer a hard gate that rejects otherwise-best candidates. Every candidate is still reported against 0.08 (pass / margin / miss), conductivity at operating temperature stays the first ranking criterion after verified feasibility, and no candidate above 0.08 may be described as meeting the target.

## Milestones
- [ ] Establish benchmark datasets; verify conductivity temperature basis, densities, shrinkage, strength and processes.
- [ ] Implement and test inverse thermal feasibility model; calibrate with independent measurements and quantify uncertainties.
- [ ] Broad chemistry and architecture search, including non-silica families; record prior art and rejects.
- [ ] Build accessible precursor and price database; screen chemistry, thermal transitions, cost and process hazards.
- [ ] Compare candidates with coupled thermal/chemical/process constraints; optimize robust survivors.
- [ ] Independent adversarial audit; target the uncertainties that dominate rankings.
- [ ] Produce report, reproducible artifacts and controlled coupon validation handoff, or document a genuine blocker.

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

## Decisions and blockers
None recorded yet. Proposed assumptions are in the protocol.

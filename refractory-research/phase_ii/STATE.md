# Phase II state (checkpoint; update after every work cycle)

Last update: 2026-12-09, after iteration IT0116 (model p2-model-2.1). Phase II-B: the owner reopened the search
(`PHASE_II_B_DIRECTIVE.md`); working record in `PHASE_II_B.md`. The search is **not** declared complete.

## Phase II-B checkpoint (read this first)
- Ledger: 116 iterations, 74 lessons (57 active), all evaluated with model 2.1 and reflected; `engine verify` ok.
  Resume from `refractory-research/` with `python3 -m phase_ii.discovery.engine resume`.
- New code: `models/architectures.py` (felt, needle network, laminate, lamellar, foam), `models/kiln.py` (cylinder),
  engine support for `arch` and `kiln` candidates, build records, complexity score, `conditional` status. 22 Phase II
  tests + 12 Phase I tests pass.
- New evidence: `research/notes_b/` (branches K M N W B F P X S C), merged into `data/` with ids prefixed `2B-`.
- Target status: not met. Supported leads are unchanged (plain diatomite; diatomite + zircon; fumed-silica tile).
- Two conditional candidates reach 0.08 on the central estimate and miss it on the conservative one:
  aligned vermiculite sheet 0.074 [0.055-0.103] at $1.10/L (no opacifier), and an ettringite needle body cast at
  20 vol% with 30 % zircon 0.073 [0.055-0.107] at $1.84/L. A retail sulfoaluminate-cement version of the second:
  0.087-0.099 at $0.92-1.69/L. None has been made or measured.
- Owner's kiln as a cylinder: perlite 740 W, plain diatomite 491 W, diatomite + doubled lid 435 W, evacuated wall
  316 W (complexity 69), aligned vermiculite sheets 342 W (conditional). All hold 816 C on 1300 W.
- Question for the owner: does the exclusion of calcium aluminate cement also cover calcium sulfoaluminate
  (rapid-setting) cement? Candidates IT0114-IT0116 depend on the answer.

## Exact next action (Phase II-B)
Scientific: EXPERIMENTS.md test 7 (make one aligned vermiculite sheet; compare with poured vermiculite in the
hold-power rig of test 1), then test 8 (lean cement paste: set, density, shrinkage after 650 C, damp storage).
Desk work if a session continues without measurements, in order of value:
1. Open primary sources on (a) lamella thickness and gap of exfoliated vermiculite, (b) through-plane conductivity
   of any binder-free vermiculite or mica paper, (c) ettringite or sulfoaluminate paste after 800 C: pore size,
   shrinkage, re-hydration. Then re-run IT0094 and IT0113-IT0116 with `sourced:` evidence or reject them.
2. Fresh language-model benchmark arms under model 2.1, with architecture candidates allowed.
3. Evaluate precipitated magnesium silicate (water glass + Epsom salt) once property data are found.
4. Replace the thin-film radiation estimate in the lamellar model with a multilayer calculation.

## State at the end of Phase II (2026-12-08), kept for the record
## Where things stand
- Research branches A-H and L: complete (`research/notes/`, merged into `data/sources.csv`, `data/measured_properties.csv`).
- Evaluator, whole-wall solver, discovery engine: written, tested (16 tests), used. Revisions: DECISIONS.md P2-D5, P2-D9.
- Ledger: 77 iterations, 60 lessons (43 active), every iteration evaluated with model 1.6 and reflected.
  `python3 -m phase_ii.discovery.engine resume` (from `refractory-research/`) checks integrity and names the next
  action; `replay` recomputes every stored evaluation (about 2 minutes).
- Search-policy benchmark: complete at small n; original tables kept, re-score under model 1.6 added.
- Independent audit: `INDEPENDENT_AUDIT.md` (reviewer's text, unedited); response in REPORT.md section 9a.
- Deliverables of protocol section 9: all written and revised.

## Findings (model values unless marked; nothing measured by this project)
- The 0.08 target at very low cost was not met and no new cheap superinsulation was found.
- Floor: pores above about 30 um in air cannot go below 0.071 at 816 C; 1-3 um pores still leave 0.034-0.054 of gas
  conduction.
- Cheapest improvement on perlite: plain loose natural DE, 0.137 measured (NBS 1963), $0.27/L. Wall for 600 W/m2
  (conservative): 122 mm at $33/m2 against 188 mm at $36/m2 for perlite. In a 50 mm gap: ~1190 against ~1980 W/m2.
- Opacified DE: 0.099 [0.079-0.119] with 30 % zircon opacifier at $0.81/L; poor value at wall level.
- Strict-k lead: fumed silica 20 / kaolin 47 / zircon 30 / fibre 3, pressed 430 kg/m3, 0.051 [0.035-0.078], $3.5/L.
  At the target on the conservative case, not a pass with margin; Phase I's T1 is 0.052 [0.037-0.102] at $4.18/L.
- Withdrawn after the audit: every attapulgite lead (surface area collapses above 700 C), every chromite lead
  (retail price, unknown size, chromate risk), every pigment-iron-oxide lead (0.2 um).

## Next action as written at the end of Phase II (items 3 of the desk work are now done)
Scientific: a measurement, not more modelling. In order (EXPERIMENTS.md): (1) hold-power comparison of perlite and
plain DE in the kiln; (2) 850 C / 24 h shrinkage test of the DE; (3) settling test and (4) hold-power test of DE with
zircon opacifier, only if a thinner wall is needed. With any measured hot k, add it to `models/validate.py`, bump
`MODEL_VERSION`, run `reevaluate-stale`, and continue from `next-context`.

Desk work, if a session continues without measurements, in order of value:
1. Find out whether a heat-stable black pigment (manganese-ferrite class, 0.1-1 um) keeps its colour in air at
   816 C, what it costs at retail, and whether optical constants exist. If yes, add it as a precursor and run
   DE + 30 % and the tile with it (forecast before evaluation).
2. Search specifically for prior art on clay-extended microporous insulation and for any measured hot k of a clay or
   kaolin powder body (the auditor's search budget ran out before this).
3. A cylindrical wall solver for the real kiln geometry, and a laminate/foil-stack model with spacer conduction
   (the engine returns `not_evaluable` for laminates now).

## Resource boundaries met
- A usage limit on the session's default model stopped the first set of research agents (2026-12-08 17:20 UTC);
  later agents ran on other models. No scientific step was skipped because of it.
- Retail sites that block automated access: prices from search snippets only, marked conditional.
- The LLM benchmark arms were not re-run under model 1.6 (four more agent sessions); their recipes were re-scored.
- Phase II-B (2026-12-09): a usage limit stopped two of three premise-check agents; one had written its data files,
  the other all its files. Fresh language-model benchmark arms and an opened-source check of the cement price were
  not run. These are execution limits, not scientific conclusions.

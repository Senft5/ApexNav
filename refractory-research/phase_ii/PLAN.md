# Phase II plan (living document)

Protocol: `PHASE_II_AUTONOMOUS_DISCOVERY.md` (this folder, verbatim copy of the user's file, v2).
Phase I is preserved untouched in the parent folder; user amendments are recorded verbatim in `../PLANS.md`.
Current state and the exact next action are in `STATE.md`. Decisions and rejections: `DECISIONS.md` (append-only).

## Objective hierarchy (from the protocol and the user's message)
1. Insulation: k at 816 C mean in 1 atm air; 0.08 W/(m.K) is a stretch target, not a gate. Misses are labelled.
2. Service at 816 C in air (1000 C preferred); made below 700 C or by a defensible in-situ transformation.
3. Cost: stretch $0.25/L of finished insulation; also cost per unit resistance and installed wall cost.
4. Hobbyist manufacture from ordinary retail feedstocks; no CAC; minimal equipment.
5. Separate rankings: homogeneous bonded bodies, dry/modular insulation, whole-wall systems, non-air controls.

## Baseline audit (done 2026-12-08)
`bash run_all.sh` and `pytest tests -q` re-run in an isolated snapshot of commit f55cd9b
(`git archive`, outside the repository): exit 0, 12 tests pass, every file under `results/` and `data/` is
byte-identical to the committed copy except one absolute path inside a warning in `log_analysis.txt`.
Model audit by the independent reviewer: branch H notes.

## First-principles frame adopted for Phase II
Three additive channels, each attacked separately:
- Gas. Any body whose pores are all well above the mean free path (316 nm at 816 C) has k >= 0.071 in air
  whatever its geometry (solid is more conductive than air, so no arrangement goes below the gas value).
  Useful suppression starts at about 3 um (0.054) and is strong at 300 nm (0.017). Escapes: sub-micron
  transport pores, a different gas, or reduced pressure.
- Radiation. In cheap insulation this is the largest excess at 816 C. k_rad = 390.6/(e*rho). It needs
  either micron-sized scatterers or an absorber of any size, and no transparent voids larger than ~50 um.
- Solid. Point contacts, low solid fraction, low-conductivity solid, no fused necks.

Two economic regimes follow:
- Regime K (Knudsen): needs 150-400 kg/m3 of a powder with >= 15 m2/g of EXTERNAL area held open. Cost floor
  = price of the cheapest such powder. Candidates beyond Phase I: clay platelets, fibrous clays,
  calcium-silicate-hydrate grown below 100 C, nascent oxides from hydroxides/carbonates.
- Regime R (radiation-suppressed, near-continuum gas): 1-10 um mineral powders or fine fibres with a cheap
  absorber. Bound about 0.08-0.10; potentially $0.1-0.5/L.
- Systems: graded walls using each material only inside its temperature range, reflective foil in the cool
  zone, and explicit non-air controls (argon, rough vacuum) reported in their own category.

## Lineages (parent families for the discovery engine)
| Lineage | Mechanism | First question |
|---|---|---|
| REF | measured commercial references | validation only |
| FS / TRI | Phase I fumed-silica and tri-modal bodies | benchmark; can opacifier cost fall? |
| CLAY | clay platelets or needles as Knudsen matrix | can 80 % porosity be held dry; what k? |
| CSH | lime + reactive silica nano-foils, opacified | density after drying; k hot; shrinkage at 816 C |
| OXD | nascent CaO/MgO/alumina pseudomorph powders | transport pore size; rehydration |
| RAD | cheap absorbing opacifier in micron powders/fibres | stable absorber at 816 C; e in m2/kg |
| LAM | sheets, foils, platelets normal to heat flow | spacing and opacity needed |
| SYS | graded and contained-fill walls | cost per resistance inside limits |
| NONAIR | argon or rough-vacuum powder shells | what pressure; edge losses |

## Work packages
1. Research branches A-H and L (parallel agents) -> `research/notes/`.
2. Models (`models/`): gas (several Knudsen forms, gases, pressure), hierarchical pore model, family-specific
   solid conduction, absorbing and scattering radiation with thin-layer corrections, layered shields,
   stability limits, cost and water balance, cylindrical wall. Grouped validation by material family.
3. Discovery engine (`discovery/`): schema, operators, append-only ledgers, lessons, fidelity ladder,
   tests; real iterations over the lineages; search-policy comparison under equal budgets.
4. Independent audit of Phase II claims; deliverables listed in protocol section 9.

## Execution log
- 2026-12-08 17:10 UTC: protocol read; `phase_ii/` created; baseline snapshot re-run started.
- 17:20: nine research agents launched; all stopped within minutes on a usage limit of the inherited model
  before writing results (execution boundary, not a scientific one).
- 17:45: baseline re-run confirmed identical; branches relaunched on another model with tasks in
  `research/BRANCH_TASKS.md`.

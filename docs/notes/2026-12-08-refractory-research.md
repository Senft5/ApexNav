# STATE
## Session 2026-12-08 (refractory research workspace): a stand-alone research project the owner ran from this repo, nothing in the app changed (claude/focused-wright-bp4set)
- Done: `refractory-research/` holds a self-contained literature-and-modelling study of low-conductivity kiln insulation (protocol, plan, sources, data, Python models, tests, results, `REPORT.md`, `FIRST_TRIAL.md`). It imports nothing from the app and the app imports nothing from it. Its own check is `cd refractory-research && pytest tests -q` (12 pass) and `bash run_all.sh`.
- Not touched: `/core`, `/web`, `ApexKit/`, the iOS shell, the backend, schemas, CSP hashes.
- Still open: the study stops where physical measurements are needed (see `refractory-research/PLANS.md`); nothing in it has been made or tested.
- Phase II (same day, same branch): `refractory-research/phase_ii/` adds a second, self-contained stage of the study under its own protocol (`PHASE_II_AUTONOMOUS_DISCOVERY.md`): literature notes, a conductivity model validated by material family, a hash-chained propose-evaluate-reflect ledger (`discovery/`), a search-policy benchmark, an independent audit and the report set (`REPORT.md`, `EXECUTIVE_SUMMARY.md`). Its own check is `cd refractory-research && python3 -m pytest phase_ii/tests -q` (15 pass). Phase I files were not changed.
- Next task: none for the app. The study's next step is a physical measurement (`refractory-research/phase_ii/EXPERIMENTS.md`); nothing in it has been made or tested.

# CALL SHEET
## 2026-12-08 (refractory research workspace): keep the study in a top-level `refractory-research/` folder of this repo (claude/focused-wright-bp4set)
Why: the owner started the research session attached to this repository and asked for every artifact to be kept in the workspace; a separate top-level folder keeps it out of the app's code, tests and build. How to undo: delete the `refractory-research/` folder and this note, or move the folder to its own repository; nothing else refers to it.

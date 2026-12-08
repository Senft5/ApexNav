# STATE
## Session 2026-12-08 (refractory research workspace): a stand-alone research project the owner ran from this repo, nothing in the app changed (claude/focused-wright-bp4set)
- Done: `refractory-research/` holds a self-contained literature-and-modelling study of low-conductivity kiln insulation (protocol, plan, sources, data, Python models, tests, results, `REPORT.md`, `FIRST_TRIAL.md`). It imports nothing from the app and the app imports nothing from it. Its own check is `cd refractory-research && pytest tests -q` (12 pass) and `bash run_all.sh`.
- Not touched: `/core`, `/web`, `ApexKit/`, the iOS shell, the backend, schemas, CSP hashes.
- Still open: the study stops where physical measurements are needed (see `refractory-research/PLANS.md`); nothing in it has been made or tested.
- Next task: none for the app. If the study continues, follow the gate sequence in `refractory-research/FIRST_TRIAL.md`.

# CALL SHEET
## 2026-12-08 (refractory research workspace): keep the study in a top-level `refractory-research/` folder of this repo (claude/focused-wright-bp4set)
Why: the owner started the research session attached to this repository and asked for every artifact to be kept in the workspace; a separate top-level folder keeps it out of the app's code, tests and build. How to undo: delete the `refractory-research/` folder and this note, or move the folder to its own repository; nothing else refers to it.

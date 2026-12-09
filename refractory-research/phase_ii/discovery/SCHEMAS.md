# Record formats and units

All ledgers are JSON lines. Every record carries `prev_hash` and `hash` (SHA-256 over the canonical JSON of the record
and the previous hash); `verify` recomputes the chain. Units are SI unless stated: k in W/(m·K), density in kg/m³,
temperature in °C in file fields named `_C` and kelvin inside the models, cost in US dollars per litre of body
(`cost_per_L`) or per square metre of wall (`usd_per_m2`), thickness in millimetres, heat flux in W/m², pressure in Pa.

## Candidate (`candidates.jsonl`)
| Field | Meaning |
|---|---|
| `id` | `LINEAGE-nnn-hash6`, assigned by the engine; the hash is over the specification, so a duplicate is refused |
| `name`, `form` | free text |
| `lineage` | REF, FS, CLAY, CSH, OXD, RAD, DE, LAM, SYS, NONAIR, BENCH |
| `category` | `bonded_body`, `dry_body`, `whole_wall`, `non_air` |
| `parents` | ids of the candidates it was derived from |
| `processing` | list of steps; a pore-forming step must be declared here to go below loose-fill density |
| `unknowns` | list of things the proposer knows are unknown (required, may be empty) |
| `material` | single body (below) — or — |
| `layers` | list, hot to cold: `{name, thickness_mm, component}` or `{name, thickness_mm, material}` |
| `wet` | optional wet-mix data (`water_per_100_dry`) |

`material`: `solids` (fired-basis mass fractions of precursor ids from `data/precursors.csv`, summing to 1),
`bulk_density` (kg/m³), `bond` (`loose`, `pressed`, `bonded`, `cast`, `sintered`), optional `gas` (`air`, `argon`),
`pressure_Pa`, `macro` (declared granulation: `grain_d_um`, `void_frac`), `pore` (`d_nm`, `basis`),
`optics_override` (per-precursor optical model, e.g. a different grain size), `service_C`.

## Iteration events (`iterations.jsonl`)
- `proposal`: `iteration` (ITnnnn), `candidate`, `operator`, `hypothesis`, `policy`, `retrieved_lessons`,
  `forecast` = `{k816_mid, k816_low, k816_high, cost_per_L, expected_failure_mode, confidence}` or, for walls,
  `{q_W_m2, usd_per_m2, expected_failure_mode, confidence}`.
- `evaluation`: `model_version`, `supersedes_model`, `result`. For a material: `status` (`ok` / `not_evaluable`),
  `fidelity` (0–3), `k` (per temperature: low, mid, high, conduction, rad, contact), `k816_low/mid/high`,
  `porosity`, `D1_nm` (transport pore size), `e_rosseland` (m²/kg), `cost_per_L` and `_low/_high`, `loose_density`,
  `bound_wiener_knudsen`, `bound_check`, `vetoes`, `ood`, `flags`, and `reason` when not evaluable.
  For a wall: `q_low/mid/high`, `interface_C`, `cold_face_C`, `thickness_mm`, `usd_per_m2`,
  `thickness_mm_for_600`, `usd_per_m2_for_600`, `vetoes` (layer limit violations).
- `reflection`: `outcome`, `cause`, `comparison` (computed by the engine), `lessons` (ids), `next`.

Operators: seed, add_precursor, remove_precursor, substitute_precursor, change_grade, adjust_blend, change_binder,
transform_precursor, change_processing, change_particle_geometry, change_architecture, localise_function,
merge_mechanisms, split_mechanisms, restart_family, change_density, change_atmosphere.

## Lesson (`lessons.jsonl`)
`id` (Lnnn), `iteration` (evidence), `text`, `scope` (a lineage or a topic), `confidence` (low/medium/high),
`supersedes` (ids). A superseded lesson stays in the ledger but is no longer returned by `next-context`.

## Scenarios
`low` / `mid` / `high` = optimistic / central / conservative: opacifier efficiency 1.0 / 0.75 / 0.25, pore-size
multiplier 0.7 / 1.0 / 1.6, bond state index, compaction needed to remove agglomerate voids 1.5 / 2.0 / 3.0 × loose
density. The reported range is widened to at least ±20 % of the central value for model form.

## Phase II-B additions (model 2.x)

A candidate carries exactly one of `material` (powder body), `layers` (flat wall), `arch` (architecture model) or
`kiln` (cylindrical kiln). Categories `architecture` and `kiln` also need a `build` record.

- `arch`: `type` (`fibre_felt`, `needle_network`, `laminate`, `lamellar`, `foam`; parameters in the docstrings of
  `models/architectures.py`), `t_limit_C`, `t_limit_basis`, `ingredients` (list of `name`, `kg_per_kg_body`,
  `usd_kg` as low/mid/high, `basis`), optional `opacifier` ({precursor id: mass fraction}), optional `evidence`
  ({`structure`, `stability`, `price`}: a value that does not start with `sourced:` makes the result `conditional`).
- `kiln`: `r_chamber_mm`, `height_mm`, `wall`, `lid`, `floor` (lists of layers, hot to cold; a layer has
  `thickness_mm` and one of `component`, `material`, `arch`), optional `t_hot_C`, `power_W`, `end_r_mm`.
  Forecast keys: `Q_W`, `usd_total`, `expected_failure_mode`, `confidence`.
- `build`: `build_class` (`intrinsic_material`, `passive_architecture`, `specialized_manufacturing`,
  `continuous_equipment`), `equipment` (list beyond bucket, scale, mixer, oven, kiln), `steps`, `active_hours`,
  `elapsed_hours`, `skill`, `hazard`, `install`, `maintenance` (each 0-3), `min_purchase_usd`,
  `process_kWh_per_L`, `durability` (0-3 or null when unknown).
- Evaluation adds `conditional` (list), `complexity`, `build_class`, and for kilns `Q_low`, `Q_mid`, `Q_high`,
  `Q_wall`, `Q_lid`, `Q_floor`, `shell_C`, `usd_total`, `holds_on_power`.
- Lineages added: NEEDLE, FELT, FOAM, BIO, XERO, HYB, VAC, KILN.

# Independent audit of REPORT.md, FIRST_TRIAL.md and the decision log

Performed 2026-12-08 by a separate reviewer agent that was given only the workspace files and asked to be adversarial. It edited nothing. This file records its findings (condensed) and what was done about each. The audit read commit `89f20f8`; line references in its original report are to that version.

Reviewer's own checks: `pytest tests -q` 12 passed; `models.validate` and `models.audit` reproduced the committed CSVs byte for byte.

## A. Confirmed errors

| # | Finding | Disposition |
|---|---|---|
| 1 | "Seven bodies … three lab studies" in the validation description; the script has ten bodies from six sources (two lab studies) | Corrected |
| 2 | "S2 fails under three single assumptions"; the CSV shows four | Corrected; S2 demoted (see B3) |
| 3 | P1z "badly sized" case shown as 0.080 without flagging it as a failure (0.0801) | Corrected; audit cases made symmetric in size |
| 4 | Extrapolation "0.064–0.074" not produced by a script and inconsistent with "0.065–0.075" elsewhere | Now computed in `models/audit.py`: 0.069–0.074 |
| 5 | "Unopacified fumed silica 0.092 at 600 °C": the sample had 2 % SiC and 2 % fibre | Corrected; unopacified datum (0.119 at 500 °C, abstract) added |
| 6 | "Two to five times stronger coupling" misstates the notes (f 0.96–3.91 vs 0.53; gas term 1.3–3.2×; pores 3.2–3.5×) | Corrected |
| 7 | Cost-stretch sentence contradicted its own table (bulk column never reaches $0.25/L) | Corrected |
| 8 | "No wet-cast cement-set body below 0.08 was found" contradicts the report's own Luo 2019 entry | Corrected in report and decision D10 |
| 9 | FREEFLOW value described as "poured"; it applies at vibration-filled tap density | Corrected |
| 10 | "8 / 20 / 40 mW … independently reproduced": those are branch D's numbers; this project's model gives 6.9 / 17.3 / 36.7 | Corrected |
| 11 | "Conservative" defined inconsistently (R1 uses a neck ×4 case; wall tables use ×1.23 where the table value was higher) | Definition restated; wall tables put on one stated basis |
| 12 | First wall table kept a case with the fume at 774 °C | Cases rebuilt with thicker hot layers |
| 13 | "Cheapest body that might pass" named S2, but S3 had the same verdict | Superseded: both demoted |
| 14 | Perlite "3.5–4.5× the thickness"; P1z is 5.1× | Corrected to 3.5–5× |
| 15 | FIRST_TRIAL T1 range 0.052–0.072; CSV gives 0.071 | Corrected |
| 16 | Blanket priced at $2.75 per sq ft is a roll's unit price; smallest listing is $10.00 per sq ft | Corrected; subtotal updated |
| 17 | Fume composition quoted for the wrong vendor's product | Corrected |
| 18 | "$105–275 for 50 L" is consumed cost; package outlay is $226–411 | Corrected |
| 19 | Three discs per formulation cannot cover the gates | Disc count and quantities redone |
| 20 | "≤0.08" vs "<0.08" inconsistency | Corrected to "<0.08" |
| 21 | D14 placed before D13; PLANS said D1–D13 | Corrected |

## B. Claims the notes do not support, or support only weakly

| # | Finding | Disposition |
|---|---|---|
| 1 | Fumed silica "stable to 950–1000 °C / continuous ≤900 °C": branch C says about 800–850 °C for plain fumed silica; only the vendor 1000 °C classification supports the higher figure | Restated |
| 2 | Sintering activation energy 400–600 kJ/mol excludes the measured 322 kJ/mol (C19); at 322 the fume reaches 2 % in about 33 h at 816 °C; calibration point outside the model's validity | Range widened to 322–600; caveats added; limit restated as unknown |
| 3 | **Omitted contrary evidence**: Microtherm patent E03 fume bodies, 0.064–0.078 at 400 °C unfired and 0.089–0.105 after 700 °C firing, against 0.056 modelled for S2 | Added as a patent anchor in `models/analysis.py`; S1/S2/S3 demoted (decision D15) |
| 4 | Nichias E13 details overstated (wording of the conductivity statement, humidity, part of the gain is from humidity alone, strength later falls, body unopacified, no post-heating strength) | Restated everywhere |
| 5 | Alumina "threefold" shrinkage reduction rests on a snippet, an abstract and a patent | Labelled weak |
| 6 | E44: origin of the 150 nm silica not stated; quoted phrase is a machine translation; comparatives are 80 nm and 320 nm | Restated |
| 7 | SiC "begins to oxidise at 840–1040 °C" is a ramp onset in O₂; other sources report slow oxidation at 500–850 °C | Restated |
| 8 | Water re-adsorption 5–19 % is from two patents at 93 % RH; a board with 11 % water burst on fast heating; the 12 % case gives 15–215 kPa | Restated |
| 9 | "2.2 µm best" is a thermography ranking; a conflicting model exists | Restated |
| 10 | Hot-wire "two to four times high" is a cross-source comparison | Restated |
| 11 | Phosphates "rejected": branch B says monoaluminium phosphate is deprioritised | Restated |
| 12 | "Liquid water destroys the structure" stated as fact | Softened |
| 13 | E08 Example 12 composition in the validation script vs "63 % fume" in the notes | The script now uses the notes' reading (45.4 g fume + 19.4 g silica/ilmenite co-agglomerate + 7.2 g fibre = 63 % fume); the earlier reading gave 0.0376 against 0.0397 now and 0.039 reported, so the validation statistics barely move |
| 14 | "Mean-temperature" heading: basis unstated for several vendors; shrinkage bound wording | Caveat added |
| 15 | Class range 0.033–0.046 omits older and lighter products | Caveat added |
| 16 | "10–25 times weaker" pigment sizes; the log gives 13–57× | Corrected |
| 17 | Labels "independent expert estimate" and "read in full" | Corrected |

## C. Overclaims and missing caveats

| # | Finding | Disposition |
|---|---|---|
| 1 | "Supported by validated modelling (±20 %)": one held-out point ≥800 °C, which missed and then set the correction; 37-point vendor holdout (RMSE 0.0064, bias −0.0033) not reported | Validation claim narrowed; holdout reported |
| 2 | T1 "robust": zircon bad case was 0.7 µm while iron oxide's was 0.3 µm; perturbations applied to the central value only | Audit redone with symmetric sizes and combined cases; "robust" removed |
| 3 | Decision D7 implies about 5× solid conduction for binder necks, but lime bodies were modelled at 1× and tested only at 2× | Neck ×3 and ×5 added; T1 fails at ×3 (0.086); stated in report |
| 4 | The ×1.23 gap may not be about fume share | Caveat added |
| 5 | Pore model assumes fumed silica disperses uniformly between fume spheres | Stated |
| 6 | R1 "twice as good as K-23" only at the central value | Corrected |
| 7 | Wall tables mixed bases; 6 mm tile impractical | Rebuilt |
| 8 | "Hobbyist-accessible: demonstrated": retail fume is a different grade; its SDS lists SiO₂ under the quartz CAS number | Reclassified provisional; safety note added |
| 9 | No iron-oxide-only conductivity example exists in the prior art | Stated |
| 10 | Dolomitic Type S lime; die, humidity chamber and lab fees not costed; fibre priced as E-glass | Stated |
| 11 | "Within a factor of two of the still-air limit" confusing | Reworded |
| 12 | No sentence claimed physical validation, a rating, safety to fire, novelty or patent freedom; no body above 0.08 was called a pass | No change needed |

## D. Checked and found correct

Section 6 candidate table against `candidate_kT.csv` (all densities, conductivities, envelopes, costs recomputed from `precursors.csv`); mass fractions; the 1,290-row scan; stability, cost-per-resistance, wall and cost-scenario tables; calibration and validation statistics; the 1.23 factor; ZBS, moisture, capillary and blend outputs; row and source counts; environment versions; the vendor, patent and paper values spot-checked (Promat, Microtherm, WDS, FREEFLOW, NIST, Pyrogel, calcium silicate, blanket, K-23, perlite, E44, E22, Majling, E13 strengths and the ≤50 nm limit, half-pressures, SiC onset, Luo 2019, US5900382A, E08, G37); retail prices other than the blanket; FIRST_TRIAL arithmetic; the D7 algebra.

## E. Follow-on changes made while applying the audit

- The composition scan (`models/candidates.py`) now applies the all-fume patent anchor at fume share ≥ 0.9, so its "cheapest conservative pass" moved from a 90 % fume-share body at $2.72/L to 60–75 % fume-share bodies at $3.0–3.2/L.
- With the E08 composition reading changed (B13), the held-out statistics are 12.8 % mean absolute error and +6.6 % bias (were 12.9 % and +6.3 %); 10 of 21 points remain inside the envelope.
- Wall tables were rebuilt on a 600 °C screening limit for fume-bearing layers and the ×1.39 anchor for all-fume cores. On that basis a fume core behind fibre blanket saves almost nothing over blanket alone, which is now stated in the report.

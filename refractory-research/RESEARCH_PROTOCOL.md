# Refractory superinsulation discovery protocol

Version 1.0 — user requirements are binding; proposed screening thresholds are provisional and must not be misrepresented as user requirements.

## 1. Mission
Discover a genuinely novel, radically inexpensive, rapidly setting, hobbyist-manufacturable refractory insulating cement or closely analogous moldable inorganic composite. Develop a convincing, reproducible scientific case for the best candidates and an efficient laboratory validation path. The intended application is an electrically heated kiln in air. Seek a breakthrough in binder chemistry, pore architecture, manufacturing or their combination, not a cheaper source of calcium aluminate cement (CAC). No CAC in candidates; it may be a control.

## 2. Requirements and decision hierarchy

| Metric | Requirement or interpretation |
|---|---|
| Thermal conductivity | Strictly below 0.08 W/(m·K), treating the user's “0.08 heat transfer” as conductivity. Evaluate intrinsic material at mean temperatures 25, 200, 400, 600, 700 and 816°C. Primary conservative target: k < 0.08 at 816°C mean specimen temperature, in air near atmospheric pressure. Separately evaluate a wall with 816°C hot face and realistic exterior boundary conditions; a system-level pass is not a material-level pass. |
| Operating temperature | 816°C initial assumed target (1500°F); explore 1000, 1200, 1400°C and beyond where credible. Report continuous, intermittent, and maximum exposure separately. These are project assumptions derived from context, not certified ratings. |
| Setting | Demoldable or handleable within 24 h, ideally much faster. Target safe readiness to begin controlled first firing within 24 h, separately from set and separately from completion of firing. |
| Manufacturing | No required external manufacturing firing at or above 700°C; alternatively a justified, independently validated in-situ conversion pathway. Report precursor industrial processing separately from hobbyist processing. |
| Materials | Ordinary US hobbyist access, ideally Cincinnati-area or normal domestic shipping. Consumer, agricultural, pottery, industrial surplus or clean waste sources. Avoid hazardous synthesis and unidentified waste. |
| Economics | Minimize delivered $/liter, $/m³, labor, equipment, water and energy; stretch goal under $0.25/L raw ingredients and under $0.50/L delivered/processed at useful scale. These are proposed ambitions, not user-set price limits. |
| Mechanical function | Identify whether candidate is self-supporting, nonstructural insulation, or hot-face material. Proposed handling/compressive screening threshold 0.3 MPa for rigid insulation; use actual application loads and relevant test geometry. |
| Stability | Proposed permanent linear change <2% after conditioning and >70% strength retention after ten defined cycles; no unacceptable dusting, cracks, softening, or electrical incompatibility. |

Do not relax hard constraints to make a winner. If none passes, return separate Pareto leaders with unmet requirements. Rank hot-face and backup-insulation solutions separately. Include an alternative path with dry fill or modular graded construction, but label it as not a monolithic cement if applicable. Optimize verified feasibility first, cost second, novelty third; investigate high-novelty branches without claiming they are already feasible.

## 3. Research loop
Repeat while further work can materially change the conclusion:
1. Identify the largest uncertainty or most restrictive physical constraint.
2. Search for relevant independent evidence and adjacent technologies; log queries and sources.
3. Generate genuinely distinct hypotheses and compare with prior art.
4. Screen using mass/charge balances, temperature/phase constraints, gas release, hazard and retail accessibility.
5. Implement only models justified by available inputs; run numerical tests and sensitivity analysis.
6. Attempt to falsify each survivor: conflicting evidence, adverse impurities, moisture, pore collapse, strength, cost and failure scenarios.
7. Refine, branch or reject; preserve negative results.
8. Choose next actions by expected information gain, feasibility and resource cost. Update the plan.

Parallelize independent branches if supported, but independently reconcile results. Do not count random variations of the same recipe as distinct chemical discoveries. Do not spend the entire budget building infrastructure; prioritize actionable evidence. After every major research branch, compare against the incumbent and assess whether further computation is useful.

## 4. Search strategy and evidence discipline
Search journals, conference proceedings, patents (Google Patents, Espacenet, USPTO), theses, institutional repositories, NIST, DOE/OSTI, technical reports, mineralogical sources, standards summaries, industrial suppliers and waste-stream characterization. Explore non-English abstracts and older terminology (microporous lagging, chemically bonded refractories, insulating masses, diatomite blocks, hydraulic ceramic bonds, dry-pressed heat shields, opacified powders). Follow citation chains backward and forward. Search exact ingredient combinations, synonyms, phase names, process classes and patent claims, not just product names. Respect access restrictions and record inaccessible sources.

For each useful source extract formulation, precursor grade, particle size, surface area, density, pore distribution, test atmosphere/pressure, specimen thickness, conditioning, measurement method and temperature definition, exposure duration, conductivity, shrinkage, strength, water content, manufacturing route, and stated uncertainties. Never equate firing temperature with conductivity measurement temperature. Identify whether values are measured, modeled, or vendor claims; distinguish independent studies from repeated citations of the same original result. Prefer primary measurements and full tables/figures. For graph digitization record method and error. Record DOI/URL, title, authors/year, page/table/figure. Do not cite a paper for a claim it does not support.

Use current retail listings and technical datasheets for actual purchase prices and grade; record package size, location, date, shipping assumptions, minimum order and availability. Waste is not automatically free or clean. Price at least a 10 L trial and 50 L project, with sensitivity to bulk price and waste recovery yield. Do not assert local availability without confirmation.

## 5. Chemistry and microstructure discovery map
Do not prematurely commit to MgO or silica. Explore each class enough to determine whether there is a credible path; skip unsafe, exotic or economically irrelevant pathways with rationale.

- Low-alkali silica sols, magnesium-activated gels, aluminum-bearing sols, phosphate and mixed oxide bonds; alternative Mg/Al/Zr/Ca inorganic setting mechanisms and non-CAC hydraulic mineral systems.
- Magnesium silicate hydrates, layered hydroxides, mineral-carbonate-derived oxides, clay and aluminosilicate networks, low-temperature synthesis and reactive interfacial coatings; examine whether these retain strength during dehydration rather than merely having stable fired phases.
- Orthophosphate or polyphosphate ceramic bonding, mixed phosphate-silicate systems, controlled hydration and dry/semi-dry compaction; assess fluxing, hygroscopicity, decomposition and precursor hazards.
- Natural fibrous mineral scaffolds (e.g. identified sepiolite), diatomite, clean rice-husk ash, precipitated silica, non-indicating recovered desiccant, undensified silica fume, perlite and other porous minerals. Compare bulk solid fraction and interparticle pores; silica chemistry alone is not evidence of microporosity. Avoid asbestos-contaminated minerals and unknown industrial residues.
- Nanopore stabilization (Al–O–Si interfaces, dispersed refractory pinning phases, morphology control); localized inorganic point bonds; graded binder and opacifier loading; bimodal particle packing without excessive solid bridges; fine-pore contact regions around cheap larger aggregates; anisotropic or lamellar structure; mechanically constrained granules or dry-filled modules.
- Infrared attenuation by stable, affordable pigments/minerals (e.g. ilmenite, titania, zircon, iron oxides, SiC). Check particle size relative to spectrum, oxidation, electrical conductivity, phase interactions, toxicity and price. Do not assume opaque visible color implies infrared extinction. Carbon-based opacifiers are generally unsuitable in hot oxidizing air unless independently justified.
- Novel compounds or reactions: generate hypotheses from phase diagrams, crystal structure, surface chemistry, acid/base and hydration reactions. Lack of literature alone is not disqualifying, but missing thermochemical data is a real uncertainty. Check accessible and safe starting materials, competing equilibria and kinetics. Do not use homemade hazardous chemical production or reactive gas generation as a shortcut.
- Consider borrowed mechanisms from catalyst supports, desiccant manufacture, ceramic gelcasting, paper ceramics, insulation boards, thermal barriers, cement-free castables and mineral processing. Seek cross-domain innovations, then search specific prior art before calling them novel.

### Initial leads (hypotheses, not validated recipes)
1. Low-water point-bonded microporous silica with stable infrared opacifier and MgO-activated silica sol or a compatible dual inorganic bond. Compare against unbonded commercial-type powder; measure how binder changes pore distribution and extinction.
2. Partial replacement of expensive fumed silica with cheap precipitated silica, silica fume, perlite, or recovered porous silica. Compare volume fractions as well as mass fractions. Assess high-temperature shrinkage of each independently.
3. Alumina-stabilized nanoporous silica; investigate whether low-cost precursors actually generate stabilizing interfaces at attainable temperatures rather than simply mixing particles.
4. Distinct non-silica or low-silica refractory networks and alternative binder chemistry; actively seek counterexamples to silica dominance.
5. Graded protective hot face plus dry or lightly bonded insulating core; examine real interface temperatures and expansion mismatch. Never assume a thin conductive facing substantially lowers core temperature.

## 6. Computational laboratory
Build modular, executable Python tools, using NumPy/SciPy and other packages only where justified. Consider Cantera, pycalphad, pymatgen, FiPy, OpenPNM and Optuna if suitable data and dependencies exist. Availability of a library does not imply availability of validated thermodynamic or kinetic databases. Use NIST-JANAF and other traceable thermochemical sources where appropriate. Do not extrapolate missing data silently. Keep a manifest of environment, licenses and limitations.

### 6.1 Mass, chemistry and thermal transitions
- Balance elements, charge, hydration and volatile products; use actual feedstock oxide assays and loss on ignition when available. Calculate wet/dry/fired mass, constituent volumes, plausible porosity and impurity effects.
- Calculate reaction free energies from compatible standard states and temperatures. Check metastable phases, competing reactions, solid solutions and liquid phases using assessed phase diagrams or databases. A restricted pure-solid minimization is a screening calculation, not CALPHAD or proof of liquid-free stability.
- Use reaction rates only with calibrated kinetic data; otherwise run sensitivity ranges and clearly label assumptions. Consider diffusion length, sintering, crystal transformations, contact-neck growth, volume change and creep. Estimate when hydration or organic bonds disappear relative to ceramic bond formation.
- Distinguish thermal decomposition, gas release, softening, sintering and melting. Reject routes with unmanageable toxic/corrosive emissions or inaccessible processing.

### 6.2 Heat transfer and inverse design
- Separate gas, solid, and radiative contributions only as a justified effective-medium approximation. Use air conductivity, pressure, temperature and mean free path with traceable data. At nanoscale evaluate Knudsen corrections and thermal accommodation sensitivity; use pore-size distributions and connectivity rather than assuming one favorable diameter.
- Model solid conduction via defensible effective-medium bounds, contact resistance, neck geometry, tortuosity and percolation. Benchmark fitted models against real specimens. Check against series/parallel bounds and appropriate porous-material limits.
- For optically thick media test Rosseland diffusion: k_rad = 16 n² sigma T³/(3 beta_R), with justified refractive-index convention and spectral extinction. For optically thin media or large cavities use appropriate radiative transfer. Verify radiation values numerically; do not double count radiation already included in fitted effective properties.
- Calculate realistic coupled parameter ranges (density, porosity, particle size, binder and opacifier fractions cannot all vary independently). Analyze distributions and worst-case larger pores, joints, cracks and heat bridges. Convection may be negligible at small pores but check relevant scales.
- Solve inverse problem for maximum allowable solid conductivity, pore-size distribution, extinction, density and binder content; do not fit arbitrary assumptions just to achieve k < 0.08.
- Model multilayer wall heat flux with temperature-dependent k: q L = integral of k(T) dT for each layer, continuity at interfaces, realistic exterior convection/radiation and thermal contact. Report effective k, U-value, heat flux and boundary conditions separately. Compare with homogeneous materials. Include transient heat capacity and thermal bridges if justified.
- Validate against measured data for commercial microporous silica, insulating firebrick, perlite and relevant published formulations at comparable temperature, pressure and density. Use held-out data if available. Report model error and parameter identifiability.

### 6.3 Setting, moisture and mechanical integrity
- Distinguish chemical setting, dry handling strength, free water removal, bound water release and safe first heating. Calculate water inventory and vapor evolution; model drying length and diffusivity ranges only with appropriate boundary conditions. Model permeability and vapor transport if data permit. Do not infer safety from elapsed time, surface dryness, or a simple diffusion estimate.
- Evaluate green strength, strength through thermal transition, hot strength, shrinkage, thermal expansion mismatch, fatigue, erosion and repeated thermal cycling. Use foam or fracture mechanics only as screening approximations; do not claim strength from density alone.
- Evaluate electrical resistivity/dielectric behavior and contaminants that might contact heating elements; recognize that refractory insulation is not automatically a certified electrical insulator. Design physical tests, not improvised live-mains experiments.

### 6.4 Economics
Compute raw cost/kg, delivered cost/L, energy, water, labor/time, processing losses, binder yield, bulk density and cost per thermal resistance at the intended temperature. Record package purchase outlay separately from consumed material cost. Compare against accessible commercial insulation and controls of equal thermal resistance and service rating. Run scenarios for clean waste at zero acquisition cost plus realistic collection, sorting and processing; do not equate hypothetical free supply with verified accessible supply.

## 7. Optimization and uncertainty
Construct constrained composition vectors (nonnegative, normalized dry mass; add water and processing variables separately). Convert to volume fractions. Use a transparent candidate generator and feasibility filters, then coarse exploration, sensitivity and targeted refinement. Evaluate hundreds/thousands of distinct parameter combinations if meaningful; do not fabricate model inputs or imply that candidate count equals scientific evidence. Use uncertainty distributions only where supported; otherwise interval or scenario analysis. Separate variability from epistemic uncertainty. Report conditional pass rates with assumptions, not probabilities of real-world success. Preserve Pareto fronts for k at operating temperature, delivered cost, drying risk, peak manufacturing temperature, dimensional stability, strength and novelty. Compare robust candidates under adverse assumptions. Use independent model checks or alternate implementations for critical calculations. If rankings are dominated by missing parameters, prioritize measurements that resolve them rather than more optimization.

## 8. Experimental validation design (proposed, not executed)
Design a small protected laboratory coupon program, with independent controls: unbonded insulating powder, commercial rated microporous insulation or firebrick, and a relevant established bonded material. Use replicated specimens, recorded water and dry masses, geometry, density, curing conditions, and randomized test order where practical. Test set/handling, moisture and thermal mass loss (TGA/DSC if available), permeability, phase evolution (XRD), pore structure (BET plus appropriate larger-pore characterization), thermal conductivity at defined mean temperatures, shrinkage, mechanical properties and thermal cycling. Select suitable standards or explain departures; e.g., ASTM C201/C177/C518 or relevant high-temperature methods, ASTM C113/C133 where applicable. Confirm applicability and current editions rather than assuming a standard applies.

Propose material-specific firing readiness criteria with qualified equipment/manufacturer or laboratory guidance. First firing can cause spalling, steam pressure, and fumes. Do not specify a guaranteed safe 24 h dryout or recommend in-situ firing of a wet full-size lining. Avoid uncontrolled high-temperature home testing, airborne fine powders, hazardous precursor synthesis, and live electrical tests. Include safe sample handling, ventilation, SDS review and qualified lab assistance. Clearly state that physical tests have not been performed by the agent.

Design sequential go/no-go gates: (1) verified accessible feedstocks and safe handling; (2) repeatable set and dimensional integrity; (3) independently qualified dryout; (4) survived temperature exposures and chemistry; (5) measured k and shrinkage; (6) mechanical cycling and application-specific qualification. Early failure saves expensive testing. Include the minimum number of samples necessary to distinguish hypotheses and estimate actual purchased quantities/cost. A passing coupon does not certify a complete kiln.

## 9. Audit earlier research rather than anchoring to it
Previous conversation suggested the following; treat all as leads requiring independent source verification, not facts imported into the database:
- White-cement/fumed-silica/SiC insulation reportedly k ~0.038 at 800°C with ~7.54% shrinkage and multi-day processing; check the exact experiment, temperature, conditioning and units.
- Commercial microporous granules reportedly k ~0.064 at 800°C and low shrinkage; locate specific datasheet and test conditions.
- Silica-sol/phosphate/MgO rapid-setting binder: US5900382A; inspect claims, examples and applicability at very low binder loading.
- MgO activation of silica-sol systems reportedly useful at small additions; verify dosage basis, purity, set conditions and strength.
- Al–Si interfacial stabilization of silica aerogels; search for high-temperature measured surface retention and whether low-cost processes reproduce it.
- Perlite/fumed silica mixtures, water-glass-derived aerogels, rice-husk ash and diatomite; distinguish room-temperature conductivity from operating-temperature performance.
- Agricultural MgO, fumed silica, ceramic pigments and waste desiccants may provide cost opportunities; reprice and check actual grade and volume requirements.
- Earlier rough pore and radiation models used inconsistent assumptions; rederive from units and reproduce results independently. No numerical value in the prior conversation should be used as a validation dataset without tracing it to its original source.

## 10. Repository outputs
Keep the repository understandable and reproducible, with minimal overhead:
- `PLANS.md`: living plan, status, decisions, next actions and blockers.
- `research/sources.csv`: source ID, title, URL/DOI, date, evidence type, relevant locator, access limitations.
- `data/measurements.csv`, `data/precursors.csv`: structured observed data, units, conditions, provenance; separate assumptions and uncertainty ranges.
- `data/candidates.csv`: IDs, formulation (dry and wet basis), manufacturing assumptions, evidence, metrics/ranges, cost and failure status. Keep rejected candidates and reasons.
- `models/`, `tests/`: executable scientific models, tests and example configurations.
- `results/`: generated tables, plots, run metadata, sensitivity analysis, Pareto fronts, calibration/validation results.
- `research/decision_log.md`: hypotheses and evidence for advancing/rejecting them; prior-art notes and failed searches.
- `REPORT.md`: self-contained technical report with citations, honest scope, benchmark comparisons and numerical outputs.
- `FIRST_TRIAL.md`: concise actionable handoff for qualified coupon testing: lead and alternatives, exact proposed dry mass fractions where justified, source links, cost/yield, key unknowns, required measurements, decision gates and safety limits. Do not present speculative process as verified.

Provide a reproducible command to regenerate results and run tests, environment/dependency manifest, and an index of important outputs. Record actual execution and failures. Keep references local enough for audit where lawful; do not redistribute copyrighted papers.

## 11. Stopping and completion criteria
A plausible recipe, polished report, arbitrary candidate count, or successful unit tests alone are insufficient. Continue meaningful research until either:

**Evidence-backed theoretical completion:** leading candidate(s) have traceable accessible ingredients, explicit mass balance and process concept; independent evidence for critical mechanisms; benchmarked thermal model; realistic thermal stability and setting/dryout analysis; cost and adverse-case sensitivity; documented prior-art and failure-mode searches; reproducible artifacts; and a decisive physical validation plan. All requirements must be classified individually as demonstrated in directly relevant measurements, supported by validated modeling, provisional, failed, or unknown. No claim of physical validation unless actual comparable measurements exist.

**Scientific/resource boundary:** remaining uncertainty is dominated by unavailable measurements, inaccessible databases, insufficient compute/access, or a genuine physical conflict. Identify the specific missing measurements or constraints, show attempted alternatives, quantify how they would change ranking, and give the cheapest decisive next test. Report incomplete rather than falsely declaring success. If interrupted by budget or session limits, checkpoint and state what remains.

Before finalizing, independently audit the most favorable numerical result, the strongest contrary evidence, and the cheapest material sourcing scenario. Check all source claims, mass fractions, units and scripts. Explicitly distinguish the best homogeneous cement candidate from the best wall-system alternative. Deliver the strongest honest conclusion, not forced optimism.

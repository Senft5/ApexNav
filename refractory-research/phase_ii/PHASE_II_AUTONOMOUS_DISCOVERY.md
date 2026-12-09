# Phase II — Autonomous discovery of ultra-low-cost refractory superinsulation

**Integrated protocol v2: LLMatDesign-inspired closed-loop discovery.** This replaces the earlier Phase II draft; Phase I research and user amendments remain intact. Intended for Claude Code or an equivalent tool-enabled research agent. No Codex-specific commands or model assumptions are required.

## Mandate

Act as the principal investigator of an autonomous computational materials-discovery program. Continue the existing refractory research workspace, but do not let its previous architecture, conclusions, candidate families, or stopping decision constrain discovery unnecessarily. The objective is a genuinely useful, radically inexpensive high-temperature insulating material that a hobbyist can manufacture. This is not a request for another literature review, more variations of commercial microporous board, or a polished report in lieu of investigation.

Execute research, derive and implement models, run them, challenge their predictions, seek better data, generate alternative mechanisms, and iterate. Scientific integrity takes precedence over finding an apparent winner. A negative result is valuable if its assumptions and scope are explicit. Never invent properties, prices, measurements, literature, or confidence levels.

## 1. Resume and preserve Phase I

Read `CLAUDE.md` if present, `AGENTS.md`, `RESEARCH_PROTOCOL.md`, `PLANS.md`, `INDEX.md`, `REPORT.md`, `FIRST_TRIAL.md`, `research/decision_log.md`, `results/independent_audit.md`, and relevant model and data files. Preserve the original user amendments in `PLANS.md`. Inspect `data/candidates.csv`, `data/measurements.csv`, `data/precursors.csv`, `research/sources.csv`, and branch notes A–G. Review source identifiers E03, E08 and any other anchors identified in the audit. Reopen primary sources for claims driving major conclusions rather than trusting summaries. Preserve Phase I results as immutable or versioned baselines; use a new `phase_ii/` subtree or clearly versioned outputs. Do not overwrite previous evidence.

Inspect `run_all.sh` and dependencies before execution. Run `bash run_all.sh` and `pytest tests -q` in a separate Phase I working copy or snapshot where dependencies are available, so generated outputs cannot overwrite the baseline. Limit changes to the refractory project directory; do not modify unrelated application code. Record commands, environment, exit status, numerical changes, and failed or unavailable steps. Check that all input and generated files needed for reproduction exist. Inspect equations and code, not just passing tests. Use independent calculations for consequential quantities.

Phase I's leading T1 (40% silica fume, 30% fumed silica, 25% zircon flour, 3% fiber, 2% hydrated lime) is a benchmark, not a discovery endpoint. Its reported 0.058 W/(m K) at 816°C mean is a model result; 0.071 is a scenario corrected by a single patent anchor, not a validated upper bound. The 21 held-out data points contain only one near 800°C, with 10/21 inside the reported envelope and MAE 12.8%. Review the model's transferability to alternative materials. The prior estimate of $3.0–3.2/L for cheapest conservative passing blends misses the stretch economic target by more than an order of magnitude. Phase I's stop at the experimental boundary applies to the evaluated hypotheses, not automatically to every other mechanism.

## 2. Design brief and objective hierarchy

- Insulation is the dominant performance objective after feasibility. Retain k < 0.08 W/(m K) at a mean material temperature of 816°C in atmospheric air as a stretch target, not a hard rejection criterion. A material missing it must be labeled as such. Report local k(T), test mean temperature and temperature span, and integrated whole-wall thermal resistance separately. Do not conflate them.
- Initial service at 816°C in air; investigate 1000°C and beyond if feasible. Consider exposure duration, thermal cycles, shrinkage, oxidation, chemistry, electrical compatibility and containment. Distinguish hot-face, backup-only and entire-wall solutions.
- If chemically bonded, set/handle within 24 hours. Target safe initial firing readiness within 24 hours, but demonstrate dryout independently; setting and drying are not equivalent. For noncement forms use equivalent time to manufacture/assemble. Fabrication below 700°C or controlled in-situ conversion, with evidence for the transition. Do not use the initial firing as a way to hide an unqualified material transformation.
- No CAC. Any form factor is admissible: cement, board, brick, mat, paper, felt, quilt, laminate, contained dry fill, mechanically assembled modules, hybrid architecture or a novel form. Retain separate rankings for monolithic materials and assemblies.
- Raw ingredients must be realistically obtainable by a US hobbyist, preferably Cincinnati-area, with no specialist industrial equipment, bulk-only purchasing or unverified waste stream as an implicit prerequisite. Online sources are acceptable if lead times, minimum orders and shipping are explicit; separate local same-day options.
- Stretch cost $0.25/L of finished insulation, preferably less. This is not a license to trade away thermal or service performance. Also report cost per unit thermal resistance, installed system cost, up-front purchase cost, time and consumables. Show the full Pareto frontier. Compare a $0.10/L candidate at k=0.10 with a $3/L candidate at k=0.06 at equal heat loss and actual space limits, not just mass or volume.
- Optimize for accessible, reproducible, reasonably safe manufacturing rather than exotic synthesis for its own sake. Do not claim safe installation or firing from theoretical results. Do not physically experiment, purchase, or contact suppliers without explicit authorization.

## 3. Start with first-principles challenges, not ingredients

Revisit the claim that only one class of material can meet the conductivity objective. Still air conductivity is not a universal lower bound for all porous bodies; it is a constituent property. In a connected, isotropic large-pore insulation in air it is a serious constraint, but geometry, pore confinement, gas composition, tortuosity, temperature gradient, solid barriers and interfaces affect effective conductivity. Derive appropriate bounds for each architecture and state assumptions. Do not assume arbitrary geometry can evade the physics either.

Separate the three primary contributions: gas, solid and radiation. Investigate how to suppress each independently with cheap mechanisms. For every proposal, ask: what is the smallest indispensable material quantity? Can a costly ingredient be localized to contacts, interfaces or a thin critical region? Is the limiting property a bulk material property, an interface property, or a geometry property? Can precursor morphology be retained rather than recreated? Can one cheap material do two jobs? Is a manufacturing step unnecessary if the material is mechanically contained?

Investigate both inverse problems: (A) given feasible material properties, which architecture minimizes k and cost? (B) given a desired structure, which accessible feedstocks and transformations could create it? Avoid defining a desired nanoarchitecture without a realistic route to produce it.

## 4. Independent discovery branches

Use independent parallel research agents if the environment supports them. Assign different search vocabularies, evidence standards and mechanisms. Require each branch to produce new hypotheses, quantitative estimates or explicit impossibility bounds, and a ranked list of practical experiments. If parallel execution is unavailable, run these branches sequentially. Branches can expand and split as discoveries warrant; these are starting points, not exhaustive limits.

### A. Natural mineral microstructures and biological minerals

Investigate diatom frustules, opaline silica, pumice, perlite fines, sepiolite, palygorskite, halloysite, vermiculite, mica and clay platelets, zeolites and other naturally porous or layered minerals. Explore low-cost mineral processing by screening, separation, wet classification, selective removal of unstable phases, and preserving existing pore morphology. Distinguish internal pores from interparticle pores and adsorption/BET pore size from transport-effective size. Quantify dehydration, dehydroxylation, recrystallization, phase stability, shrinkage, dust hazards, and impurity levels. Do not assume zeolite micropores survive at 816°C or that nominal porosity establishes k.

Explore biomineralization and bio-derived morphology: diatomaceous filtration materials, biogenic silica, rice husk and other agricultural residues, mineralized cellulose, natural fiber templating, and biological mineral architectures. Separate inorganic mineral residue from organic material that burns away. Determine whether a pre-existing mineral skeleton can be recovered safely and cheaply. Seek examples in filtration, catalysts, sorbents, paper coatings, pigments, agriculture and ceramics. Avoid using uncharacterized spent filtration media or contaminated ashes.

### B. Waste and overlooked supply chains

Work backward through industrial processes that produce low-value high-surface-area powders, opacifying minerals, aluminosilicate fines, clay fines, clean perlite fines, precipitated silica, undensified silica fume, and ceramic scraps. Search industrial manuals, trade literature, patent examples, production and disposal figures, mineral producer specifications, commercial byproduct exchanges, MSDS/SDS and technical data sheets. Investigate clean recovered desiccant and unused production rejects. Distinguish waste generated in quantity from waste realistically accessible to an individual. Do not count a speculative supplier or free waste as available; present conditional economics and qualification costs. Exclude unknown hazardous wastes, asbestos, contaminated refractory tear-outs, lead/chromium-bearing residues and combustible dust processing routes without suitable professional controls. Search Cincinnati/Ohio/nearby regional sources without claiming stock or permission unless verified.

### C. New chemical bonding mechanisms

Expand beyond conventional MgO/silica and lime contacts. Investigate aluminum/iron/titanium/zirconium/calcium/magnesium phosphates and hydroxides where appropriate, reactive transition alumina from accessible precursors, sol-gel systems, low-alkali aluminosilicate gels, mineral crystallization at contacts, layered hydroxide precursors, ligand-directed mineral precipitation, condensation bonds, ion exchange and controlled carbonation. Explore chemistry from first principles even without direct precedent. Identify room-temperature bond formation, transition-temperature strength, and final fired bond separately. Use atom and charge balances, phase diagrams, activities, hydration/dehydration, Gibbs energies and kinetics where data permit. Track water, CO2 and other volatile products; evaluate compatibility with silica, opacifiers, aggregate and heating elements. Favor minimal binder localized at contacts over massive conversion of insulating material. Check whether proposed cold-sintering methods require pressure, corrosive solvents or industrial equipment incompatible with the brief. Prioritize low-hazard consumer-accessible chemistry. Do not propose hazardous synthesis as a practical home procedure.

### D. Anisotropic architectures and radiation control

Investigate platelets aligned transverse to heat flux, thin ceramic paper, corrugated or staggered mineral sheets, sparse ceramic supports, layered powder beds, radiation baffles, multi-scale laminates, separated reflective or absorbing layers, heterogeneous opacifier placement, and thermal-break interfaces. Explore whether the useful spectral extinction can be provided by a cheap barrier rather than high fractions of micron-sized dispersed pigment. Model emissivity, oxidation, spectral transmission, view factors, thickness and conductivity of sheets, supports, edge leakage and contact resistance. No assumption of perfect reflectors, transparent gas with zero conduction, stable metallic reflectivity in hot oxidizing air, or unlimited layers. Examine whether small pores can be produced between aligned particles without expensive nanosilica. Compare radiation shields with dispersed opacifiers at the same mass, temperature and installed thickness. Benchmark against commercial microporous board and fiber blanket. Consider electrically insulating, nonconductive alternatives near elements.

### E. Pore engineering and thermal transformations

Investigate inexpensive creation or preservation of submicron and hierarchical pores through controlled particle packing, mineral precipitation, low-water granulation, capillary segregation, mechanically stabilized gels, selective coating, porous shells, sacrificial templates, and mineral transformations that create porosity. Quantify pore-size distribution, connectivity, neck size, density, humidity and sintering. A high internal BET area is not proof of a low transport pore size. Test the sensitivity to unresolved agglomerates and continuous larger-pore channels. Look at low-temperature xerogel synthesis, ambient drying, freeze drying only if practical, and naturally nanoporous minerals. Do not confuse ambient drying or an aerogel name with demonstrated preservation of nanoporosity. Consider whether an expensive nanopowder can be used only in interstices at very small fractions. Investigate whether staged transformation below 700°C can produce a thermally stable skeleton without full sintering. Account for off-gassing and safe dryout separately.

### F. System-level thermal design and cost

Investigate graded, modular and contained-fill systems, reusable shells, separately supported hot faces, compacted powder pockets, thin laminated layers and low-binder architectures. Treat a thin hot face as mechanical protection, not a guarantee of a cool insulation interface. Solve for interface temperatures and k(T) consistently. Optimize geometry and material selection jointly; include cylindrical wall geometry, top/bottom loss, joints, settlement, penetrations and thermal bridges. For the user's small electric kiln, report performance against plausible chamber sizes and thickness constraints; clearly mark assumed geometry and power. Do not advise electrical wiring changes or substitute a thermal model for electrical qualification. Evaluate realistic exterior boundary conditions rather than prescribing ambient temperature directly at the outer surface. Include uncertainty due to seams and aging.

### G. Cross-domain discovery and radical alternatives

Search technical literature in aerospace thermal protection, cryogenic insulation (identify which mechanisms require vacuum), kiln and furnace historical design, ceramic paper, porous catalysts, battery separators, gas filtration, mineral beneficiation, thermal barrier coatings, geopolymers, colloid science, powder metallurgy, refractories, and biomineralization. Explore alternatives that do not resemble familiar cement or commercial silica boards. For each idea, explicitly identify the physical mechanism, accessible materials, temperature stability, cost and a numerical test. An analogy is a hypothesis source, not validation. A vacuum enclosure or inert gas may be useful as a theoretical control, but must not be quietly assumed for the air-service design.

### H. Skeptical independent review and red team

Assign a reviewer who is not tasked with advocating a candidate. They should both identify overlooked feasible mechanisms and invalidate false positives. Ask them to derive independent bounds, search contrary evidence, challenge cost estimates and measurement basis, inspect code and source data, and identify decisions that prematurely exclude an entire class. Require specific reproducible objections and candidate responses. Repeat after major discoveries, not only at the end.

## 5. Evidence acquisition and source discipline

Search historical patents including expired documents, international patent families, citation networks, dissertations, older ceramics and insulation proceedings, government/industry technical reports, primary papers, supplier specifications and raw-material listings. Start with references from Phase I's 418-source catalog, but seek genuinely new evidence. Use alternate terminology (superinsulation, microporous insulation, fine-pore bodies, radiative extinction, dry-pressed thermal insulation, ceramic paper, gas-conduction suppression, thermal barrier laminates, porous mineral byproducts, low-density refractory boards). Search both positive and negative results, failure data, post-firing measurements and long-term aging.

For each consequential source capture title, author/assignee, year, DOI/patent number, URL, exact table/figure/page, measurement method, composition, density, temperature basis, atmosphere, pressure, heating history, dwell, replicates and reported uncertainty when available. Label measured, vendor, patent, derived, model, assumption and unknown independently. Do not silently infer missing information. Mark inaccessible sources as such. Avoid counting duplicate patent family publications or reviews citing the same experiment as independent corroboration. Record contradictions rather than average incomparable measurements. Check claims against original experimental tables rather than abstracts wherever possible. Verify source links before finalizing. Record full bibliographic details and lawful access limits; never fabricate a citation.

For novelty, distinguish novel-to-this-project from plausibly underexplored, prior-art overlap, and legally established novelty (not available from a cursory search). Search claim language and relevant patent classes. A combination of known mechanisms may be useful even if not patentable. Do not optimize for novelty at the expense of cost, feasibility and usefulness.

## 6. Computational work packages

Implement and actually execute models. Use Python with NumPy/SciPy and compatible packages for numerical methods, thermochemistry, optics and optimization. Use validated databases with appropriate licenses; do not rely on a package name as evidence it contains the needed data. If internet or dependencies are unavailable, document the limit and use transparent bounded approximations. Preserve units, inputs, outputs, tests, and commands. Prefer interpretable models over expensive black boxes unless a higher-fidelity model materially changes a decision.

### 6.1 Gas conduction and porous structure

Calculate temperature- and pressure-dependent gas properties with sourced data. Model Knudsen suppression with uncertainty in accommodation coefficients, effective pore lengths and geometry. Compare multiple credible formulations of the correction. Extend beyond a single hydraulic pore diameter: use pore distributions, network connectivity, open/closed porosity, serial and parallel pathways, tortuosity and macropore bypasses. Investigate sensitivity to agglomeration, cracks and packing. Use pore-network or resistor-network models for heterogeneous structures where appropriate. Benchmark ideal limits and representative experimental data. Do not infer all transport pore dimensions from BET alone.

### 6.2 Solid conduction and contact bonding

Audit the Phase I density power law and correlated gas/solid fit. Test alternative effective medium bounds, resistor networks, contact/constriction models, platelet orientation and fiber models. Include realistic contact areas, neck growth, binder fraction, conductivity of bond phases, contact resistance, temperature dependence, compression and anisotropy. For sparse necks derive the relationship between approximate strength and conductivity; explore limits of load-bearing geometry rather than optimizing k by assigning zero bond area. Validate against data for the relevant microstructure, not only commercial fumed-silica boards. Identify when model parameters cannot be estimated separately from measurements.

### 6.3 Radiation

Audit spectral optical constants, particle morphology, size distributions, transport scattering and Rosseland assumptions. Check temperature dependence and phase/oxidation changes of opacifiers. Compare absorption and transport scattering rather than visible pigment opacity. Where optical thickness is small, use appropriate surface-to-surface, two-flux, discrete ordinates or simplified radiative transfer models rather than extending Rosseland diffusion blindly. Investigate distributed versus localized opacifiers, thickness, supports and cracks. Separate any near-infrared assumptions from the thermal spectrum at target temperature. Verify energy conservation and limiting cases. Treat uncertainties in optical properties jointly with pore changes.

### 6.4 Phase chemistry and kinetics

Build balanced reactions and mass/volume balances. Use temperature-dependent thermochemical data for plausible products, competing phases and gas release. Perform equilibrium minimization with explicit phase coverage; when available use appropriate multicomponent phase and liquid models. Report missing species and databases, uncertainties and non-equilibrium behavior. Do not infer reaction kinetics from negative Gibbs energy or use a pure-phase melting point as a refractory service rating. Investigate diffusion distance, particle size, precursor reactivity, plausible kinetic ranges, solid-state reactions and low-temperature transformations. Anchor rates to experiments where possible; otherwise treat them as sensitivity scenarios. Compare thermal expansion, dehydration, binder degradation and sintering. Use separate models for different mechanisms instead of one Arrhenius exponent across unrelated materials.

### 6.5 Shrinkage, aging, moisture and durability

Model capillary pressures, water demand, diffusion-limited drying, evaporation, reaction-bound water, other evolved gases, permeability and shrinkage sensitivity. Do not equate constant dry mass with absence of chemically bound water. Distinguish a small coupon from a full kiln wall. Treat safety as a qualification gate: never certify a first firing schedule for an untested wet refractory. Evaluate sintering onset, dwell, repeated cycles, chemical changes, pore evolution, crack networks, settling and compression. Quantify how combined deterioration changes heat loss and cost. Use data-driven bounds rather than precise invented service lives. Report initial and aged properties separately.

### 6.6 Wall-scale analysis

For planar slabs use the integral of local k(T) for homogeneous material and solve continuity of heat flux across layers. For cylindrical and other geometry, solve the appropriate radial/2D/3D equations, including external convection and radiation and realistic geometry. Model seams, supports, lid, base and penetrations separately. Verify against analytical constant-property limiting cases and mesh convergence for numerical methods. Output heat flux, interface temperatures, whole-wall effective k, thermal resistance, transient energy and estimated heat loss; do not equate these with certified kiln power requirements. Compare alternatives at equal thickness, equal heat loss and equal cost. Keep intrinsic material rankings separate from wall-system rankings.

### 6.7 Economics and supply

Use actual package prices, usable purity, shipping, minimum order, waste recovery yield, bulk density and finished-volume yield. Distinguish material cost consumed versus initial cash outlay. Include processing energy, labor time, consumables, tools, waste treatment and reject rates as explicit scenarios. Treat free waste as a conditional scenario until availability is verified. Quantify storage and transport burden. Show break-even prices for expensive components and cost targets per unit thermal resistance. Use matched benchmark prices for conventional insulation, including small quantities and regional availability; compare lifecycle degradation and replacement scenarios without inventing lifetime data. If a $0.25/L target is infeasible in retail quantities, identify which input price, quantity, density or mechanism must change and by how much. Consider avoiding unnecessary binders rather than just finding a cheap binder.

### 6.8 Uncertainty and optimization

Use global sensitivity analysis, robust multi-objective optimization and uncertainty propagation where warranted. Quantify correlated uncertainties; avoid sampling physically impossible independent parameter combinations. Distinguish aleatory variation, epistemic uncertainty, and model-form discrepancy. If distributions cannot be justified, use transparent interval/scenario analysis instead of fake probabilities. Validate on material/source-grouped held-out sets rather than random points from the same specimen. Report bias, absolute error, range coverage and extrapolation distance. Compare models with independent data and report if there are too few observations for meaningful validation. Do not label arbitrary safety factors or quantiles as proven confidence bounds. Seek Pareto-optimal candidates at thresholds k=0.05, 0.08, 0.10, 0.12, 0.15 and 0.20 W/(m K), with initial and aged values where supported, plus cost bands $0.10, $0.25, $0.50, $1, $2 and $4/L. Report empty regions and why. Do not create thousands of fictional candidates by sweeping material properties that have no relationship to manufacturable compositions. Use sweeps to answer a physical question, then map results back to candidate feedstocks and processes.

## 7. Discovery loop and decision rules

Maintain a living `phase_ii/PLAN.md` and `phase_ii/STATE.md` with active hypotheses, commands, sources, intermediate results, uncertainties, next actions and resource boundaries. Update after each substantive work cycle and before long operations or context compaction. Keep a candidate ledger with immutable IDs, composition, manufacturing pathway, structure, evidence level, status and reason for rejection. Reopen candidates when a new mechanism or evidence changes the reason for rejection. Preserve negative results and model failures.

In each cycle: (1) choose a distinct mechanism or unresolved limitation, (2) find new evidence and candidate pathways, (3) derive a testable physical hypothesis and quantitative model, (4) execute and verify the model, (5) try to falsify it using competing explanations and contrary data, (6) translate surviving hypotheses into realistic accessible formulations or architectures, (7) calculate cost and performance uncertainty, (8) prioritize the next research action by expected information gain. Alternate breadth and depth. If one family repeatedly fails, shift resources rather than indefinitely tuning it. If a model cannot discriminate candidates because data are missing, seek an independent observable or analytical bound; if those fail, record a physical measurement requirement.

Do not set an arbitrary search-count target and call it success. Broad branch coverage is required, but substance matters more than quantity. Do not keep running identical low-information searches just to appear persistent. Periodically synthesize mechanisms across branches to generate genuinely different architectures, not merely new ratios.

## 7A. LLMatDesign-inspired closed-loop discovery engine (required)

### 7A.1 Evidence and transferability

Study Jia, Zhang and Fung, *LLMatDesign: Autonomous Materials Discovery with Large Language Models*, arXiv:2406.13163v1 (19 June 2024), https://arxiv.org/abs/2406.13163 and https://arxiv.org/pdf/2406.13163 . Read Figure 1, Figures 2–3, Algorithm 1, Tables 1–4, Figure 4, Section 2.3 and the methods/limitations. Inspect the research implementation at https://github.com/Fung-Lab/LLMatDesign if accessible; inspect provenance and licensing before reusing anything, and do not execute untrusted code. If the workspace contains `2406.13163.pdf`, use it as the local source. Add the paper and repository to the source ledger.

The original experiment uses a language model to propose discrete atomic modifications, a force field to relax crystal structures, a learned property predictor to evaluate them, and numerical feedback plus reflection to guide the next modification. On its specific band-gap task, GPT-4o averaged 10.8 modifications with history/reflection, 23.4 with history but no reflection, 26.6 without history, and 27.4 for random sampling; a refined prompt averaged 8.69. These are reported results for that study, not estimates of efficiency for our project. The study's random baseline is weak, and neither LLM improved the starting materials' formation energies in the reported aggregate comparison. The formation-energy verification uses DFT for selected structures and has incomplete job convergence. These limitations motivate stronger baselines and independent validation here. The paper does not demonstrate physical synthesis or refractory performance. Do not use its electronic band-gap or formation-energy predictors as thermal-conductivity predictors. Negative formation energy is not convex-hull stability or proof of a feasible synthesis. Treat atomistic calculations as optional tools for specific chemical questions, not a substitute for modeling porous microstructure.

### 7A.2 Persistent state and candidate representation

Build a minimal, working research engine under `phase_ii/discovery/`. It must support interactive Claude Code proposal generation via local files and commands, so it remains usable without an API key or additional paid service. Do not spin up paid services, external API calls that incur charges, GPU instances, or large downloads without authorization. If subagents are available, let them propose independent hypotheses; do not make the system depend on undocumented model APIs. The agent is the hypothesis generator; numerical tools are the evaluator. No need to build a general-purpose autonomous platform when a transparent local loop suffices.

Define immutable candidate IDs and parent IDs (multiple parents permitted). Candidate schema must represent form/architecture, spatial zones, dry precursor masses and wet additions, phase/impurity assumptions, supplier grades, processing operations and conditions, geometric and transport constraints, intended reaction sequence, density and morphology with provenance, service limits, and target application. Include missing fields explicitly as unknown. A multilayer system must store the properties and costs of each layer and interface; do not collapse it into a fictitious chemical composition. Distinguish controlled recipe/process variables from uncertain material responses, fitted model coefficients and aspirational microstructure targets. Do not mutate uncertain properties to make an optimizer pass. Preserve all predecessor records, including unsuccessful and unevaluable candidates. Store numerical results separately from prose.

Record every substantive decision in an append-only JSONL ledger or equivalent durable structured table. Each proposal record includes:

- iteration ID, timestamp, branch, parent(s), operator, before/after candidate representation, model version and source IDs;
- hypothesis and physical mechanism, a *pre-evaluation* quantitative expectation (range or direction when data are sparse), a falsification criterion, and predicted side effects;
- feasible synthesis/assembly pathway, procurement and safety constraints; which quantities are controllable and which need measurement;
- actual evaluation commands, seeds, inputs, outputs, missing quantities, solver failures, convergence checks, evaluation cost and time;
- predicted versus evaluated outcome, changes in each objective, confidence/uncertainty basis and sensitivity to assumptions;
- post-evaluation reflection, competing explanations, evidence level of each lesson, applicability domain, what would overturn it, next action(s), and status.

Write the pre-evaluation record before running the evaluator, then append the outcome; do not retrospectively rewrite the forecast. A reflection is not evidence of the mechanism unless the evaluator or independent data discriminate it. Include successful, unsuccessful, inconclusive and infeasible outcomes. Explicitly distinguish a failed hypothesis, a failed model, missing data, and a failed solver.

### 7A.3 Modification operators

Implement explicit, composable operators and schema validation. Operators should modify recipes/processes or architectures, not directly assign a desirable k, pore diameter, extinction or strength without a physical mapping. Start with:

| Operator | Intended scope |
|---|---|
| Add/remove/substitute precursor | Change accessible ingredients while closing mass balance |
| Change precursor grade | Different size distribution, purity, morphology, supplier or source |
| Adjust blend | Bounded fraction changes with nonnegative normalized dry mass |
| Change binder chemistry/loading | Change setting reaction, contact density or bonding pathway |
| Transform precursor | A sourced or chemically balanced reaction, phase or surface treatment |
| Change processing | Dry pressing, low-water mixing, classification, cure, orientation or staged conversion |
| Change particle geometry | Shape, packing and size selection supported by a manufacturing route |
| Change architecture | Laminate, graded structure, contact-bonded body, fiber or contained fill |
| Localize functional material | Move binder or opacifier to interfaces, interstices or zones |
| Merge or split mechanisms | Combine independently evidenced features or remove a redundant function |
| Restart / new family | Enter a distinct physical mechanism from an evidence-backed parent or new hypothesis |

Use chemically meaningful atomic substitutions only when an atomistic problem merits them, and constrain by charge balance, competing phases, accessible precursor sources, process temperature, hazards and environmental stability. A mutation may deliberately target a trade-off or an uncertain assumption rather than predicted immediate improvement. Validate all candidates before evaluation; an infeasible mutation stays in the log, not in the Pareto set.

### 7A.4 Executable loop and fidelity ladder

Implement a runnable interface with equivalents of `propose`, `evaluate`, `record_reflection`, `next_context`, `frontier`, `benchmark` and `resume`. These may be separate scripts or one CLI; document commands and examples. `propose` can ingest JSON written by Claude rather than call an LLM programmatically. The engine must validate input, call appropriate existing or new numerical models, save inputs/results, and compute deltas. If a model is unsuitable, return an explicit `not_evaluable` with reason and missing evidence. Never quietly route a novel architecture through a calibrated silica-board correlation.

Use a fidelity ladder:

0. Hard constraints, material/energy balances, analytical bounds and feasibility/availability checks.
1. Mechanism-specific low-cost numerical screening; label assumptions and applicability range.
2. Independent or more detailed model for contenders: coupled network/FEM or spectral radiation where justified, process-aware structural constraints, thermochemical equilibria and kinetics where warranted, joint degradation/cost scenarios.
3. Independent measured literature anchors, validation by held-out material family, and decisive physical tests proposed for the user. This last level is planning only; never claim that an unevaluated coupon passed. DFT or other atomistic methods may be used only when necessary, available, and relevant to a concrete phase or defect question.

At each iteration retrieve a small, relevant subset of past outcomes and their lessons plus the current frontier and uncertainty, not merely a dump of all records. Include negative results and contrary evidence. Maintain an indexed `lessons.jsonl` or equivalent with source records, evidence strength, domain, conflicting observations and supersession links. A lesson from a fumed silica compact is not automatically applicable to a platelet laminate. Periodically audit lessons for circularity and remove unsupported generalizations from active context without deleting history.

Pseudocode (conceptual, adapt to local execution):

```text
resume persistent state and diverse parent archive
while meaningful next action exists and resources permit:
    choose mechanism, candidate, or unresolved uncertainty
    retrieve relevant evidence + scoped past lessons + contrary results
    propose modification and commit predicted outcome/falsification test
    validate candidate and manufacturing constraints
    run appropriate evaluator(s) and persist raw outcomes
    compare forecast with numerical result and independent evidence
    record reflection, limits, and possible alternative explanations
    update candidate archive, frontier, and lessons with evidence labels
    escalate promising or ambiguous cases to higher fidelity
    allocate next evaluations to exploration, refinement, or data acquisition
    checkpoint state and exact next action
```

Do not stop the loop merely because a surrogate returns k < 0.08 or a cost below $0.25/L. Retain target misses as useful candidates; use independent checks, aged performance and the stopping criteria in Section 10.

### 7A.5 Search policy, diversity and comparison experiments

Maintain several parent families and an archive of feasible but nondominated solutions. Include measured reference insulation, Phase I T1/T2 and inexpensive fills, several qualitatively distinct alternatives, and newly discovered plausible mechanisms. Keep separate frontiers for homogeneous bonded bodies, dry/modular insulation and whole-wall systems. Archive rejected candidates and allow reopening only if the limiting mechanism, process or evidence changes. Deduplicate identical candidates and detect oscillating modifications. Periodically force exploration of poorly sampled physical mechanisms rather than relying only on local composition changes.

Compare at least the following search policies where a shared evaluable domain exists: physically constrained random search, conventional numerical optimizer (evolutionary, Bayesian or other justified method), LLM-guided proposals with numerical feedback but no retrieved history, and LLM-guided proposals with relevant history and reflection. If resources permit, distinguish history-only from history-plus-reflection, and test a hybrid LLM + optimizer strategy. For LLM ablations use genuinely isolated contexts/subagents or clearly label contamination if isolation is unavailable. Do not simulate a missing LLM by inventing responses and label it as such. Hold starting candidates, admissible moves, evaluator versions, evaluation budgets and target definitions comparable. Use identical seeds where appropriate, multiple trials where feasible and report actual compute/time and evaluation counts. Compare feasible evaluations, cost/thermal Pareto improvement, dominated hypervolume with stated reference point, best conservative performance, diversity, failure rates, and information gained; report limitations where comparisons are not fair or the sample is too small. This benchmark should guide search allocation, not consume the project budget merely to replicate the paper's benchmark.

Use constrained multiobjective optimization to explore realistic recipe/process variables; prefer robust dominance or explicit scenario comparison over an unexplained weighted score. Use acquisition criteria appropriate to evidence quality (expected improvement, uncertainty reduction, value of information, or bounded scenario analysis). Avoid assigning probabilities without justified distributions. Treat manufacturing feasibility as an independent gate; a model's optimal property combination is not a recipe. Compare alternatives at equal thickness/heat loss and across cost/temperature thresholds defined earlier.

### 7A.6 Prevent optimization of model error

Separate calibration, optimization and final validation. Group measurements by source/material/batch before splitting. Preserve a holdout untouched by candidate tuning; if too few independent high-temperature observations exist, say so and use interval bounds or explicitly exploratory models. Stress-test transferability, fitted-parameter covariance, high-temperature extrapolation, model-form errors, physically constrained input correlations, binder-neck changes and post-firing pore collapse. Test numerical convergence, limiting cases, dimensional consistency, energy conservation and monotonicity only where physics demands it. Keep failed evaluations visible. A conservative scenario factor is not a confidence bound without calibration.

Every frontier member must have a provenance map and applicability assessment. Flag out-of-distribution cases instead of awarding false precision. Where models disagree, report both and pursue measurements that discriminate them. A second LLM agreeing with a first is not independent numerical or physical verification; require an independent model/data or transparent derivation for consequential claims. Independent reviewer agents must be able to inspect raw records and reproduce calculations.

### 7A.7 Minimum functional demonstration and exit outputs

Before finalizing, run the actual loop on meaningful parent-to-child modifications across multiple distinct mechanisms, not merely a synthetic toy objective. Include at least one failure, one inconclusive or out-of-domain case if encountered, and trace how a supported reflection changed a later proposal. Do not force a favorable outcome. If no mechanism can be evaluated without missing data, show that failure honestly and what would resolve it. Report actual completed loops, strategy comparisons performed, budget and results; no arbitrary count is a success criterion. Run tests for invalid mass fractions, schema/units, duplicate candidates, missing inputs, immutable forecasts, deterministic replay, crash/resume, and appropriate model selection; validate science separately from software functionality.

Deliver `phase_ii/discovery/README.md` (run instructions), schemas, executable engine and tests, `iterations.jsonl`, `lessons.jsonl`, archive/frontier, strategy benchmark outputs and a brief explanation of how the process learned or failed to learn from earlier predictions. Keep it small enough to resume reliably. The purpose is an evidence-constrained materials discovery engine that actually advances the candidate search, not another software deliverable masquerading as material progress.

## 8. Physical validation design (planning only)

Design a staged, low-cost validation program with controls: conventional commercial reference, unbonded parent powder, binder-free and binder variants, and relevant alternative architecture. Choose coupons with comparable density, size and test history. Include replicates and a measurement uncertainty plan. Specify measurable endpoints for setting/handling, dryout/mass loss, dimensions, cracking, thermal conductivity across a calibrated temperature range, thermal cycling, long exposure, settling, and electrical compatibility. For heterogeneous specimens include orientation and joints. Use suitable ventilated protected laboratory firing and measurement equipment and appropriate dust/chemical handling controls. Avoid home procedures involving hazardous chemicals, uncharacterized powders, pressurized systems, or unsafe first firing. Distinguish screening from qualification; a coupon surviving a firing is not a safe kiln lining. If laboratory equipment is necessary, identify what is required and investigate accessible university/shared facilities without assuming access. Estimate test costs and rank experiments by how much uncertainty they resolve per dollar. Do not execute physical experiments or purchases.

## 9. Deliverables

Produce all of these, with links or paths in a concise final summary:

- `phase_ii/REPORT.md`: scientific results, key discoveries, conclusions, constraints, comparisons, contradictory evidence and limitations. Separate measured precedents, calculations and hypotheses.
- `phase_ii/EXECUTIVE_SUMMARY.md`: direct practical answer, best candidate for strict k, best for cheap whole-wall insulation, cheapest credible material and best novel research direction. State if no candidate qualifies.
- `phase_ii/PLAN.md`, `phase_ii/STATE.md`, and append-only decision/rejection log.
- `phase_ii/data/`: machine-readable candidate, precursor, source, measured-property and cost tables. Include provenance, units, measurement conditions and uncertainty. Preserve links to Phase I evidence.
- `phase_ii/models/`, `phase_ii/tests/`, `phase_ii/results/`: executable model code, validation, sensitivity, Pareto and comparison tables/plots, plus a reproducible run command and environment specification.
- `phase_ii/LEAD_FORMULATIONS.md`: several genuinely distinct lead systems if justified; exact dry mass fractions and liquid mass balances when known, target density/morphology, source grades, cost per liter, evidence-backed manufacturing concept, predicted ranges, risks and failure criteria. Never fill unknown quantities with invented precision.
- `phase_ii/LOCAL_SOURCING.md`: actionable supplier/package data, verified vs conditional prices, actual purchase quantities and shipping/availability caveats; distinguish low-cost future bulk sources from accessible trials.
- `phase_ii/discovery/`: executable LLMatDesign-inspired engine, iteration and lesson records, candidate genealogy, search-strategy comparisons, replay/resume instructions and actual discovery results (Section 7A).
- `phase_ii/PRIOR_ART.md`: what is established, what combinations may be underexplored, counterexamples and uncertainties.
- `phase_ii/EXPERIMENTS.md`: prioritized physical validation plan, controls, instrumentation, budget, acceptance/rejection criteria, and the smallest decisive next tests. No unqualified firing instructions.
- `phase_ii/INDEPENDENT_AUDIT.md`: adversarial reviewer findings, corrections, remaining weaknesses, and independent arithmetic/model checks. Audit new claims as well as the Phase I assumptions.

## 10. Stopping and resource boundaries

Do not stop solely because Phase I stopped, a promising formulation is found, a report is written, a script passes its unit tests, a numerical sweep is complete, or one class of materials requires physical validation. A local experimental boundary is not a global discovery boundary. Continue exploring other materially different mechanisms when they could change the answer.

A legitimate scientific stopping point is reached when multiple fundamentally distinct architectures have been investigated with appropriate quantitative models or defensible bounds, relevant contrary evidence and obtainable precursor economics have been examined, the strongest candidates have survived independent review as far as available evidence allows, and no identified next theoretical action has reasonable expected information value without new data or unavailable resources. If a specific branch is exhausted, document why. If a usage/time/context/tool/resource limit interrupts work, explicitly label this an execution boundary, save the state, and identify the next concrete action. Do not falsely claim scientific completion. Resume from the saved state on the next run rather than restarting the literature review.

It is permissible to conclude that no candidate meets all targets. Do not fabricate near-certainty to satisfy the user. Do not present a model as physical confirmation, assign patentability, or certify an untested kiln lining. The desired outcome is a cheap, practical, evidence-constrained lead and a short path to decisive physical validation, not perfection by assertion.

Begin execution immediately. Read the workspace and LLMatDesign paper, audit the baseline, establish independent branches, implement the smallest useful closed loop and carry out their research using it. Build and run progressively rather than spending the entire session constructing infrastructure. Planning is a tool for execution, not the final deliverable.

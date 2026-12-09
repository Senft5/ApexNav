# L. LLMatDesign study

Read-only web study. No code was downloaded or run; no git commands used.
Verification caveat: the PDF could not be parsed. The paper text (arXiv HTML) and the repo page were read through a
summarising fetch tool, so numbers below are as relayed by it and are NOT checked against the original tables. Anything
marked [UNVERIFIED] was not confirmed. Re-check against the PDF before citing any number externally.

## 1. Bibliographic details and licence
- Jia, S., Zhang, C., Fung, V. "LLMatDesign: Autonomous Materials Discovery with Large Language Models", arXiv:2406.13163
  (cond-mat.mtrl-sci), submitted 19 June 2024, v1. DOI (arXiv-issued) 10.48550/arXiv.2406.13163. No journal reference
  found; treat as a preprint. Affiliations not retrieved [UNVERIFIED].
- Repo: https://github.com/Fung-Lab/LLMatDesign. Licence: MIT; LICENSE file begins "MIT License / Copyright (c) 2024 Fung Group".
- Repo page: top-level assets/, checkpoints/matdeeplearn/, llmatdesign/, notebooks/, requirements.txt, setup.py. README says
  to follow the MatDeepLearn installation guide, then `pip install -r requirements.txt` and `pip install -e .`. Page showed
  28 stars, 5 forks, 6 commits (snapshot at fetch time). Contents of requirements.txt, prompt files and LLM-call code were
  not seen [UNVERIFIED]. Whether the repo's prompts equal the paper's Figs 2-3 is unchecked.
- Paper's data availability statement (as relayed): available "upon the publication of this manuscript".

## 2. Algorithm 1 (paper Sec. 2.1), as relayed
Inputs: starting composition, target property y_target, max modifications N, tolerance eps. History set M starts empty.
For i = 1..N:
1. LLM receives x_{i-1}, y_{i-1}, y_target and history M; returns a modification s_i and a hypothesis h_i.
2. perform_modification applies s_i to give x~_i (composition-level edit).
3. Machine-learning force field (MLFF) relaxes x~_i to x_i.
4. Machine-learning property predictor (MLPP) predicts y_i for x_i.
5. If |y_i - y_target| / |y_target| <= eps, return (x_i, y_i).
6. Else the LLM writes a self-reflection r_i.
7. History message m_i built from s_i, h_i, r_i is added to M.

## 3. Prompt structure
- Modification prompt (Fig. 2, GPT-4o): gives composition and current property value, states the objective, offers four
  operations (exchange, substitute, remove, add), and requires a Python-dict output
  `{Hypothesis: $HYPOTHESIS, Modification: [$TYPE, $ELEMENT_1, $ELEMENT_2]}` (two elements for exchange/substitute, one for
  remove/add). Modification history appended when enabled.
- Self-reflection prompt (Fig. 3): states previous and current composition and property value, asks for a brief reflection
  on how successful the modification was and why, given hypothesis and modification.
- Variants: Gemini-1.0-pro template with an example output format (Fig. A.1; Gemini was inconsistent in output format);
  GPT-4o "Refined" prompt rewritten by GPT-4o, adds "Take a deep breath and work on this problem step-by-step." (Fig. A.2);
  Persona prompt opening by declaring the LLM a materials design expert (Fig. A.3).
- Sampling temperature: not reported (per fetch relay) [UNVERIFIED].

## 4. Setup (Sec. 2.2, as relayed)
- 10 starting materials, randomly selected from Materials Project; 30 repeats per starting material.
- Band-gap task: target 1.4 eV, max 50 modifications, 10 % relative tolerance as convergence.
- Formation-energy task: fixed budget of 50 modifications; average and minimum recorded.
- Random baseline: random modifications.
- LLMs: GPT-4o (128K context, cutoff Oct 2023), Gemini-1.0-pro (32K context).
- Surrogates: TorchMD-Net via MatDeepLearn. MLFF trained on 187,687 Materials Project structures (energies, forces,
  stresses), 400 epochs, one A100 80GB. MLPP band gap trained on MatBench mp_gap (106,113 structures), formation energy on
  mp_form (132,752), 200 epochs each. DFT: VASP with pymatgen MPRelaxSet settings.

## 5. Reported numbers (locators as relayed)
Table 1, band gap to 1.4 eV, mean over 10 materials (avg modifications to converge / avg final band gap eV):
| Method | Mods | Final gap |
|---|---|---|
| Gemini-1.0-pro, history | 13.7 | 1.35 |
| Gemini-1.0-pro, historyless | 14.8 | 1.37 |
| GPT-4o, history | 10.8 | 1.39 |
| GPT-4o, historyless | 26.6 | 1.59 |
| Random | 27.4 | 1.06 |
Per-material rows exist in Table 1 (relayed examples: CdCu2GeS4 with GPT-4o history 3.3 mods; SrTiO3 12.0); full per-material
values not retrieved [UNVERIFIED]. Gemini historyless failed to reach target within budget for some materials; GPT-4o historyless
oscillated between a few moves (Fig. 4). Random did not reach 1.4 eV within 50 modifications (Fig. 4) while its Table 1 mean
of 27.4 modifications is relayed as well; how non-converged runs are counted in that mean is not resolved [UNVERIFIED].

Table 2, formation energy (avg / min eV/atom, 50 modifications): Gemini history -0.56 / -2.39; Gemini historyless -0.17 / -2.28;
GPT-4o history -1.97 / -2.72; GPT-4o historyless -1.99 / -2.50; Random -0.05 / -1.90. Text: neither LLM beat the starting
materials' formation energies (relayed; wording unverified).

Table 3 (GPT-4o, band gap, reflection ablation): history + reflection 10.8; historyless 26.6; history without reflection 23.4.
Table 4 (prompt variants, GPT-4o): original 10.8; GPT-4o Refined 8.69; Persona 9.11.
Table 5 (constrained design, SrTiO3, GPT-4o): "do not use Ba or Ca" 100 %; "do not modify Sr" 100 %; "no more than 4 distinct
elements" 99.02 % (4 of 509 modifications had 5 distinct elements).
DFT (Sec. 2.2, Table E.1): GPT-4o with history, minimum-energy structures about -2.31 eV/atom in Table E.1 (text relayed as
-2.32; discrepancy unresolved), job success rate 73.3 %; random -1.51 eV/atom, job success 40.0 %.
Element usage: LLM suggestions concentrated in the first four periods, avoiding noble metals and actinides (Fig. 5); Gemini
sometimes proposed noble gases, GPT-4o did not (Fig. C.1). Worked example Fig. 6 (CdCu2GeS4): S->Se lowered gap, Ge->Si
raised it, Cu->Zn reached target.

## 6. Limitations
Stated or implied: evaluation is purely in silico; ML surrogates, not DFT, in the loop (DFT only on final minimum-energy
structures); edits are composition-only (no lattice/structure/synthesis); four edit types; zero-shot; 10 starting materials;
Gemini format inconsistency and chemically infeasible suggestions; LLMs did not beat starting formation energies.
My additional observations (not from the paper): no confidence intervals relayed; surrogate error not propagated; no
comparison against a non-LLM optimiser (Bayesian optimisation, genetic algorithm) beyond random; the history-vs-historyless gap
is large for GPT-4o but nearly absent for Gemini, so results are model-dependent; closed, versioned models (gpt-4o) limit
reproducibility.

## 7. What transfers to porous-ceramic recipes judged by physics models
- Loop is generic: propose edit + hypothesis, evaluate with a model, stop on tolerance, reflect, append to history. Replace
  MLFF+MLPP with the Phase I thermal model (effective k at 816 C mean) plus a sintering/strength screen.
- Edit vocabulary must be redefined: recipe moves (change opacifier fraction, binder, density, pore size, fibre content),
  each with explicit units and bounds, rather than element swaps.
- Memory with reflection was the largest measured lever (26.6 vs 10.8 modifications; 23.4 with history but no reflection);
  keep it, and log physics-model outputs (k breakdown solid/gas/radiation) in the reflection prompt.
- Hard constraints worked well in natural language (99-100 % compliance) but not perfectly; enforce excluded ingredients,
  cost floor and family exclusions (where the model must NOT be used) in code, not only in the prompt.
- The paper's loop trusts surrogate outputs; physics models have known out-of-domain failures (see Phase I audit), so add a
  validity-domain check and a second independent model before accepting a "converged" recipe, analogous to the paper's DFT check.
- Random baselines and ablations should be reproduced; use a non-LLM optimiser baseline too.
- Output parsing must be strict (structured dict); Gemini-style format drift would corrupt a loop.

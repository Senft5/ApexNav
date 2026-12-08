# Prior art and novelty position (Phase II)

No patentability or novelty claim is made anywhere in this project. This file says what is already known, with the
source ids of `data/sources.csv`, and where a Phase II lead goes beyond what was found. "Not found" means not found
in the searches recorded in `research/notes/`; it does not mean it does not exist.

## Known and commercial
| Idea | Status | Evidence |
|---|---|---|
| Opacified microporous fumed-silica boards and panels (0.03-0.04 W/(m·K) at 800 °C) | Commercial for decades | C11 (NICHIAS ROSLIM), C16/C17 (Promat Microtherm), C12 (Morgan WDS, snippets) |
| Dry-pressing fumed silica + opacifier + fibre; heat treatment raises k | Patent, expired family | H01 (US 6,921,506): 30 min at 700 °C added 0.020-0.031 to all-fume discs |
| Binders in fumed-silica boards cost conductivity | Measured | C10 (Jo 2016): phosphate +0.004, alkali silicate +0.025 to +0.043 |
| Opacified expanded perlite powder, also evacuated | Measured, thesis | G03 (Rottmann 2021): perlite + 40 % SiC 0.087 at 400 °C; model 0.117 at 816 °C, 0.045 at 10 hPa |
| Loose diatomaceous earth as high-temperature fill | Historic product; measured | A01 (NBS, Flynn 1963): 0.137 at 816 °C mean, 150 kg/m³; A04-A06 (historic Sil-O-Cel type products) |
| Opacified xonotlite / calcium-silicate boards | Patent, commercial | E01 (US 4,574,012): 0.163-0.204 at 850 °C; E04 |
| Multilayer foil insulation with fibre spacers | Measured (aerospace) | D01, H05 (NASA Langley) |
| Opacifier screening in fibre felts | Measured | D14 (McDonnell Douglas 1972) |
| LLM-driven propose-evaluate-reflect loop for materials | Published method | L01-L04 (LLMatDesign, arXiv:2406.13163) |

## Phase II leads against that background
| Lead | What is old | What was not found in the literature searched |
|---|---|---|
| Loose DE + 30 % fine opacifier | DE fill; opacified perlite | A measured k for opacified loose natural DE above 400 °C. The idea is an obvious combination; its value is that both parts are cheap and one of them is measured |
| Milled attapulgite + fine opacifier as a dry fill | Attapulgite as absorbent, drilling mud, binder; palygorskite keeps 61 m²/g after 750 °C (A07) | Any measured k of attapulgite or sepiolite powders or boards above 400 °C in air (A notes, "still unknown"). The lead is a prediction with no anchor |
| Fumed silica diluted 5:1 to 2:1 with attapulgite, 30 % opacifier | Microporous boards; clay and fibre fillers in such boards are plausible prior art that was **not searched for specifically** | A measured k for this blend. Expect prior patents on clay-extended microporous insulation; none was retrieved |
| Loose-fill version of the same blend (no pressing) | Free-flowing microporous granulate is commercial (used in validation) | A loose clay/fumed-silica/opacifier blend |
| Non-autoclaved C-S-H floc as a cool-zone layer | Non-autoclaved C-S-H powders of 93-200 kg/m³ (E notes) | k of such a powder at 100-500 °C |
| Graded dry wall (refractory clay fill hot, DE cool) | Graded linings are standard practice | — |

## Ideas examined and found to be already closed by evidence
- Dissolved iron in glass or slag as an opacifier: two to three orders of magnitude too weak (D04, D05).
- Rice-husk ash: 0.39-0.40 at 1000 °C (A02, A03).
- Calcined or flux-calcined (pool) diatomite: worse than natural, and a cristobalite hazard (A notes, B23/B24).
- Carbonates, 85 % magnesia, cold-sintered bodies for the hot zone: decomposition or temperature limits (C notes).
- CO₂ as a fill gas: worse than air at 816 °C; krypton better than argon but not cheap (G notes).
- Shuttle-type rigid fibre tiles: 0.163-0.231 at 816 °C (G05-G07).

## The LLMatDesign comparison
The published method modifies crystal compositions and scores them with machine-learned property predictors. This
project took its loop structure (history, reflection, forecast, comparison with random search) but not its
predictors, which are trained for band gap and formation energy and say nothing about porous bodies. The numbers
quoted in `research/notes/L_llmatdesign.md` for the published study (for example 10.8 modifications with history
against 27.4 for random) were read from a summary of the paper's text and were not checked against its tables.

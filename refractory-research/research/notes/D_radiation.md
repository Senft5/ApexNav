# D — Radiation / opacifier data and model parameters

Branch D literature notes for the opacified nanoporous-silica insulation project
(target: k < 0.08 W/(m·K) at 816 °C mean ≈ 1089 K in air; Planck peak ≈ 2.7 µm; band of interest 1.5–10 µm).

Date of collection: 2026-12-08. Collector: research subagent (branch D).

## How to read this file

Every number carries one of these evidence labels:

| Label | Meaning |
|---|---|
| **MEAS** | Measured by the cited authors; I opened the source and read the number there (method stated). |
| **MODEL** | Calculated by the cited authors (Mie theory, MD, fitted model). |
| **VENDOR** | Manufacturer datasheet claim; not independently verified. |
| **SECONDARY** | Number is reported in a source I opened, but that source is quoting a primary paper I could NOT open. |
| **SNIPPET** | Seen only in a search-result snippet; the page itself was not opened. Lowest confidence; do not build on it without re-checking. |
| **DERIVED** | My own arithmetic on sourced inputs (formula and inputs given). Not a literature value. |
| **GRAPH** | Read by eye from a figure; error estimate given. |
| **PATENT** | Statement in a patent specification (a claim, not a measurement). |

Important limits of this collection:

- The web-search budget for the session ran out before four planned queries could be executed (zircon dissociation; aerogel solid-conduction exponent; Fe2O3–silica–alkali fluxing; anatase→rutile primary source). Those items are listed as open gaps in section (g).
- The primary papers that hold most of the directly measured spectral specific-extinction data for opacified fumed silica (Feng 2010, Kuhn 1995, Caps & Fricke 2000, Zhao 2013, Wang 2013) are paywalled or bot-walled and were NOT opened. Their numbers appear here only as SECONDARY or SNIPPET.
- No source opened gives a directly measured Rosseland-mean specific extinction of opacified fumed silica at ~1100 K. The high-temperature e values below are DERIVED from fitted T³ terms of measured k(T), or are FTIR Rosseland means evaluated near room temperature.

---

## (a) Source table

Access status: FULL = full text opened and read; PART = only part read (stated); ABS = abstract only.

| ID | Title | Authors | Year | URL / DOI | Evidence type | Access |
|---|---|---|---|---|---|---|
| D01 | Effects of SiC Particle Size and Inorganic Binder on Heat Insulation of Fumed Silica-based Heat Insulation Plates. J. Korean Ceram. Soc. 53(4) 386–392 | Jo, Oh, Kim, Lim, Lee | 2016 | doi:10.4191/kcers.2016.53.4.386 ; https://koreascience.kr/article/JAKO201625058597713.pdf | MEAS (guarded hot plate GHP 456 Titan; thermographic surface temperature) | FULL |
| D02 | Effect of Ceramic Fibers and SiC Opacifiers on Thermal Conductivities of Fumed Silica-Based Thermal Insulation Media. J. Korean Ceram. Soc. 44(12) 747–750 | Kwon, Kwon, Park, Lee | 2007 | https://www.koreascience.or.kr/article/JAKO200706717292933.page (PDF linked there; scanned, read visually) | MEAS (transient hot-wire) | FULL (scanned; Korean text, English table/abstract) |
| D03 | Structure Control and Characterization of Nanoporous Materials Prepared by Mechanical Method (doctoral dissertation, Osaka University) | Lian Tseng-Wen | 2018 | https://doi.org/10.18910/69572 ; PDF https://ir.library.osaka-u.ac.jp/repo/ouka/all/69572/29763_Dissertation.pdf | MEAS (k vs T in air; fitted Aρ + BT³/ρ) | FULL (Ch. 2–3 used) |
| D04 | Microporous fumed-silica insulation board as a candidate standard reference material of thermal resistance. NISTIR 88-3901 | D. R. Smith, J. G. Hust | 1988 | https://nvlpubs.nist.gov/nistpubs/Legacy/IR/nistir88-3901.pdf | MEAS (guarded hot plate) | FULL |
| D05 | Microporous fumed-silica insulation as a standard reference material of thermal resistance at high temperature. NISTIR 89-3919 | D. R. Smith | 1989 | https://nvlpubs.nist.gov/nistpubs/Legacy/IR/nistir89-3919.pdf | MEAS (guarded hot plate; correlation in T, density, pressure) | FULL |
| D06 | Vacuum Insulation Panels — Study on VIP-components and panels for service life prediction of VIP in building applications (IEA/ECBCS Annex 39, Subtask A) | Simmler, Brunner et al. (operating agent M. Erb) | 2005 | https://w.iea-ebc.org/Data/publications/EBC_Annex_39_Report_Subtask-A.pdf | MEAS + fitted parameters | FULL (core-material chapters used) |
| D07 | Silica-based core materials for thermal superinsulations in various applications. Int. J. Energy Res. | Sonnick, Nirschl, Rädle | 2022 | doi:10.1002/er.8453 ; https://publikationen.bibliothek.kit.edu/1000149811/149167739 | MEAS (FTIR transmission) + model | FULL |
| D08 | Heat transport mechanisms in silica-based core materials for thermal superinsulations (PhD thesis, KIT) | S. Sonnick | 2022 | https://publikationen.bibliothek.kit.edu/1000153846/149857880 | MEAS + model | PART (pp. ~70–80 and model chapters) |
| D09 | Correlation of pore size distribution with thermal conductivity of precipitated silica and experimental determination of the coupling effect. Appl. Therm. Eng. | Sonnick, Meier, Ross-Jones, Erlbeck, Medina, Nirschl, Rädle | 2019 | doi:10.1016/j.applthermaleng.2019.01.074 ; https://publikationen.bibliothek.kit.edu/1000091066/89296653 | MEAS + model | FULL |
| D10 | Thermal accommodation in nanoporous silica for vacuum insulation panels. Int. J. Thermofluids 12, 100012 | Sonnick, Meier, Ünsal-Peter, Erlbeck, Nirschl, Rädle | 2020 | https://publikationen.bibliothek.kit.edu/1000122927/134305895 | MEAS + model | FULL |
| D11 | Methodical selection of thermal conductivity models for porous silica-based media with variation of gas type and pressure. Int. J. Heat Mass Transfer 187, 122519 | Sonnick et al. | 2022 | https://publikationen.bibliothek.kit.edu/1000142378/142803157 | MODEL vs MEAS | PART (lightly used) |
| D12 | Ultra high temperature thermal insulation materials and the significance of opacification in the suppression of radiative transport (thesis, York University) | A. Pirvaram | 2022 | https://yorkspace.library.yorku.ca/server/api/core/bitstreams/32b27138-9358-4b7a-948f-fe926265d452/content | SECONDARY review + own Mie MODEL | FULL (review chapters used) |
| D13 | (SiC-opacified silica aerogel radiative model). Gels 8(5):295 | H. Liu, J. Liu, Tian, Jiao, Wu | 2022 | doi:10.3390/gels8050295 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC9141137/ | MODEL (Mie) + SECONDARY intro | FULL |
| D14 | (SiC-opacified aerogel model). Gels 10(5):300 | Huang, Li, Gong, Dai, Zhu | 2024 | doi:10.3390/gels10050300 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11121213/ | MODEL | FULL |
| D15 | (Opacified fibre-reinforced silica aerogel, high-T conductivity). Molecules 23(9):2198 | Zhang, Zhang, Ji, Wang, Li, Tao | 2018 | doi:10.3390/molecules23092198 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC6225116/ | MEAS (Hot Disk TPS, N2) | FULL |
| D16 | (TiO2-filled silica insulation). Nanomaterials 12(22):3928 | Yang et al. | 2022 | doi:10.3390/nano12223928 ; PMC9697149 | MEAS (minor use) | PART |
| D17 | (MD model of silica aerogel solid/gas conduction). Sci. Rep. 12:21034 | J. Liu, Buahom, Lu, Yu, Park | 2022 | doi:10.1038/s41598-022-24133-5 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC9722935 | MODEL (MD) | FULL |
| D18 | (Fumed-silica nanocomposite insulation, air vs vacuum). arXiv:2006.12758 | Kodama, Shinohara, Hung, Xu, Obori, Suh, Shiomi | 2020 | https://arxiv.org/abs/2006.12758 | MEAS + fitted model | FULL |
| D19 | Combined heat transfer in high-porosity high-temperature fibrous insulations: theory and experimental validation. AIAA 2010-4660 | Daryabeigi, Cunnington et al. | 2010 | https://ntrs.nasa.gov/api/citations/20100024499/downloads/20100024499.pdf | MODEL equations (gas conduction) | PART (gas-conduction section) |
| D20 | Viscosity and Thermal Conductivity Equations for Nitrogen, Oxygen, Argon, and Air. Int. J. Thermophys. 25(1) 21–69 | Lemmon, Jacobsen | 2004 | https://trc.nist.gov/refprop/FAQ/NAO.PDF | Reference correlation | FULL (air equations and check values) |
| D21 | Thermal Conductivity of Selected Materials. NSRDS-NBS 8 | (NBS; author names not re-read from title page) | 1966 | https://nvlpubs.nist.gov/nistpubs/Legacy/NSRDS/nbsnsrds8.pdf | Recommended curve (Fig. 21, PDF p. 109) | PART (fused-quartz figure) |
| D22 | SIG Thermal Insulation Evaluation Tests. Teledyne Energy Systems TES-33009-50 | W. E. Osmeyer (program manager) | 1979 | https://www.osti.gov/servlets/purl/5600007 | MEAS (ASTM C518) + composition | PART (OCR quality poor) |
| D23 | PROMALIGHT technical data sheet | Promat | n.d. | https://media.promat.com/pi508586/original/18017477/promalight_tds_en.pdf | VENDOR | FULL |
| D24 | MICROTHERM PANEL technical data sheet | Promat | n.d. | https://media.promat.com/pi508572/original/18679114/microtherm-panel_tds_en.pdf | VENDOR | FULL |
| D25 | (Fumed alumina / ceramic fibre / SiC compacts, k to 1000 °C). J. Soc. Powder Technol. Japan 58, 596–602 | Tasaka, Ohmura, Kondo, Kozawa, Naito | 2021 | doi:10.4164/sptj.58.596 (J-STAGE PDF) | MEAS | ABS (English abstract; body Japanese) |
| D26 | Oxidation behavior of α-SiC powders at high temperature studied by TG analysis. J. Jpn. Soc. Powder Powder Metall. 51(8) 565–568 | Ito, Sano, Tsuzuki, Gotou, Shibazaki, Hayashi, Yokoyama | 2004 | https://www.jstage.jst.go.jp/article/jjspm1947/51/8/51_8_565/_pdf | MEAS (TG in O2) | FULL (scanned, read visually; figures read by eye) |
| D27 | (Review: SiC behaviour/oxidation). Nanomaterials 11(5):1351 | Biscay, Henry, Adschiri, Yoshimura, Aymonier | 2021 | doi:10.3390/nano11051351 ; PMC8161094 | Review | PART (first ~100k characters) |
| D28 | (Oxidation of SiC powder, surface analysis). Surf. Interface Anal. 35(10) | Wittberg, Wang, Hsu | 2003 | https://www.nist.gov/node/718861 | MEAS | ABS |
| D29 | The oxidation of ilmenite: a kinetic study (thesis, Virginia Tech) | L. J. Corsa | 1977 | https://vtechworks.lib.vt.edu/handle/10919/51887 | MEAS | ABS |
| D30 | (Magnetite oxidation / maghemite–hematite). RSC Adv. 9(58) 33633 | Li, Chanéac, Berger, Delaunay, Graff, Lefèvre | 2019 | doi:10.1039/c9ra03234g ; PMC9073545 | MEAS + cited literature | PART (introduction used) |
| D31 | Wikipedia: Anatase | — | accessed 2026-12 | https://en.wikipedia.org/wiki/Anatase | Tertiary | FULL |
| D32 | Wikipedia: Zircon | — | accessed 2026-12 | https://en.wikipedia.org/wiki/Zircon | Tertiary | FULL |
| D33 | US 6,773,618 B2 (microporous thermal insulation molding containing electric-arc silica) | Eyhorn, Rell (Wacker) | prio. 2001 | https://patents.google.com/patent/US6773618B2/en | PATENT | FULL |
| D34 | US 5,556,689 A (microporous thermal insulation molding) | Kratel, Stohr, Gross, Wilde (E.G.O./Wacker) | prio. 1993 | https://patents.google.com/patent/US5556689A/en | PATENT | FULL |
| D35 | US 5,532,458 A (radiant heater with microporous insulation) | Kratel, Eyhorn, Stohr, Rell (Wacker) | 1990s | https://patents.google.com/patent/US5532458A/en | PATENT | FULL |
| D36 | Optical properties of silicon carbide for astrophysical applications I. New laboratory infrared reflectance spectra and optical constants. A&A | Pitman, Hofmeister, Corman, Speck | 2008 | https://arxiv.org/abs/0803.1210 | MEAS + compiled oscillator parameters | FULL |
| D37 | Infrared properties of SiC particles. A&A | Mutschke, Andersen, Clément, Henning, Peiter | 1999 | https://arxiv.org/abs/astro-ph/9903031 | MEAS + compiled phonon data (Table 1) | FULL |
| D38 | refractiveindex.info database (YAML data files) | M. N. Polyanskiy (compiler) | ongoing | https://github.com/polyanskiy/refractiveindex.info-database | Compiled n,k (primary refs per file) | FULL (files listed in section e) |
| D39 | ARIA — Aerosol Refractive Index Archive (University of Oxford, EODG) | — | ongoing | https://eodg.atm.ox.ac.uk/ARIA/ | Compiled n,k | FULL (files listed in section e) |
| D40 | (SiC-opacified pyrogenic silica boards, evacuated). High Temp.–High Press. 33(2) 151–156 | Caps, Heinemann, Ehrmanntraut, Fricke | 2001 | https://oldcitypublishing.com/?p=14227 | MEAS | ABS |
| D41 | (Temperature-dependent diffuse reflectance / emittance of ceramic powders). arXiv:2204.06640 | Mayer, Abraham, Kinzer, Bala Chandran | 2022 | https://arxiv.org/abs/2204.06640 | MEAS (diffuse reflectance 1–20 µm) | PART |
| D42 | (Fumed-silica VIP cores). Energy Procedia 111, 490–499 | Lorenzati, Fantucci, Capozzoli, Perino | 2017 | doi:10.1016/j.egypro.2017.03.211 ; https://iris.polito.it/retrieve/handle/11583/2675384/155437 | MEAS + description | PART |
| D43 | Characterization of Min-K TE-1400 Thermal Insulation. ORNL/TM-2008/089 | Hemrick, Lara-Curzio | 2008 | https://info.ornl.gov/sites/publications/files/Pub11605.pdf | MEAS (laser flash) | PART |
| D44 | Optical constants of silica glass from extreme ultraviolet to far infrared at near room temperature. Appl. Opt. 46(33) 8118 | Kitamura, Pilon, Jonasz | 2007 | https://www.seas.ucla.edu/~pilon/Publications/AO2007-1.pdf | Compiled n,k | Downloaded; only title page read (not used for numbers) |

---

## (b) Extinction and conductivity data

Working relation used for DERIVED values: k_rad = 16 n² σ T³ / (3 e ρ). With n = 1 and σ = 5.670374e-8 W/(m²K⁴), 16σ/3 = 3.0242e-7 W/(m²K⁴). Hence, when a measured k(T) is fitted with a term B·T³/ρ, e = 3.0242e-7 / B. At T = 1089.15 K: **k_rad ≈ 390.7 / (e·ρ) W/(m·K)** with e in m²/kg and ρ in kg/m³ (DERIVED). Taking n = 1 is an assumption; an effective index above 1 for a 300–400 kg/m³ compact would raise k_rad (or, equivalently, the true e would be higher than the DERIVED effective value). Attributing the whole T³ term to radiation is also an assumption.

### b1. Rosseland-mean / effective specific extinction e (m²/kg)

| Material | Opacifier, particle size | Loading | Matrix, density | Temperature or wavelength | e (m²/kg) | Label, method | Source, locator |
|---|---|---|---|---|---|---|---|
| Pure silica powders (fumed, precipitated, gel, glass), mean | none | 0 | ~100 µm pressed platelets on PE film | Rosseland mean at radiation temperature of 45/15 °C walls (~300 K) | 12.9 | MEAS, FTIR transmission (Bruker ALPHA II) | D07 §3.2, §4.2.6; D08 pp. 77–78 |
| Commercial fumed-silica VIP core | magnetite + SiC (composition and particle size not given) | not given | fumed silica | same (~300 K) | 50.6 | MEAS, FTIR transmission | D07 §4.2.6; D08 pp. 77–78 |
| Silica aerogel | none | 0 | aerogel | not restated | 22.7 | SECONDARY (Hrubesh & Pekala, quoted in D07/D08) | D07 |
| Opacified silica aerogel | not restated | not restated | aerogel | not restated | 84.2 | SECONDARY (Hrubesh & Pekala, quoted in D07/D08) | D07 |
| NIST candidate SRM microporous board | ilmenite (size not given) | silica:ilmenite:fibre ≈ 60:35:5 by mass | fumed silica, 301 kg/m³, cured 900 °C | effective over 321–723 K | ≈ 50.7 | DERIVED from T³ coefficient 1.983e-8 mW/(m·K⁴) × 301 kg/m³ | D04 Eq. 1 |
| NIST SRM boards, five pairs | ilmenite | same family | 300–348 kg/m³ | effective over 318–733 K | ≈ 51.5 | DERIVED from T³/D coefficient 5.8703e-6 mW·kg/(m⁴K⁴) | D05 Eq. 3 |
| Fumed silica / glass fibre / SiC compact, hydrophilic silica | SiC 3.3 µm | 60/20/20 wt% (silica/fibre/SiC) | 405 kg/m³, pressed 2 MPa | effective over 100–600 °C | ≈ 108 | DERIVED from B = 2.8e-9 W·kg/(m⁴K⁴) | D03 Table 2.4 |
| Same, hydrophobic silica | SiC 3.3 µm | 60/20/20 | 395 kg/m³ | 100–600 °C | ≈ 378 (unreliable) | DERIVED from B = 0.8e-9; the fit is poorly constrained, do not use | D03 Table 2.4 |
| Same, hydrophobic silica after 400 °C | SiC 3.3 µm | 60/20/20 | 384 kg/m³ | 100–600 °C | ≈ 97.5 | DERIVED from B = 3.1e-9 | D03 Table 2.4 |
| Fumed silica VIP core 1 (CSTB) | opacified (type not given in table) | — | 175 kg/m³ | 280–500 K, 0.01 hPa | ≈ 29 | DERIVED from fitted E = 5154 m⁻¹ | D06 Table 18 |
| Fumed silica VIP core 2 (CSTB) | opacified | — | 162 kg/m³ | 280–500 K | ≈ 47 | DERIVED from E = 7632 m⁻¹ | D06 Table 18 |
| Fumed silica VIP core (ZAE) | opacified | — | 160–190 kg/m³ (density range of report; exact value for this sample not matched) | 280–500 K | ≈ 45–54 | DERIVED from E = 8589 m⁻¹ | D06 Table 18 |
| Precipitated silica (ZAE) | — | — | density not matched | 280–500 K | E = 12153 m⁻¹ (e not derived) | MEAS-fit | D06 Table 18 |
| Fumed silica + SiC | SiC 3.029 µm | 25 wt% | fumed silica composite | spectral, 2–7.5 µm | 52.7–58.8 (vs 1.9–12.6 without SiC) | SECONDARY (Feng et al. 2010, quoted in D13 intro and D12) | D13 introduction |
| Microporous insulation vs ceramic fibre | — | — | — | 700 °C | β = 32 044 m⁻¹ (microporous) vs 5 097 m⁻¹ (ceramic fibre); volumetric, not specific | SECONDARY (Spinnler et al. 2004, quoted in D12) | D12 review chapter |

Reading of b1: independent routes converge on **e ≈ 50 m²/kg** for commercial opacified fumed-silica boards (ilmenite board from GHP fits; magnetite+SiC VIP core by FTIR; Feng's 25 wt% SiC by FTIR, secondary). About **100 m²/kg** is indicated for 20 wt% of 3.3 µm SiC (one laboratory, DERIVED from a k(T) fit, n = 1 assumed). Unopacified silica is ≈ 13 m²/kg near 300 K (MEAS). Caveat: the FTIR values are Rosseland means weighted for ~300 K (peak ~10 µm, inside the Si–O band); at 1089 K the weighting moves to 2–5 µm where pure silica is nearly transparent, so pure-silica e at 1089 K will be lower than 12.9 and the opacifier matters more. No opened source gives that number directly.

### b2. Measured thermal conductivity of opacified fumed-silica compacts

D01, Table 2 (MEAS, guarded hot plate; plates 250×250×25 mm pressed at 20 atm; SiC 4.4 µm; fumed silica 312 m²/g, ~20 nm; densities not tabulated):

| SiC / fibre / fumed silica (wt%) | k at 400 °C (W/(m·K)) | k at 600 °C (W/(m·K)) |
|---|---|---|
| 12.67 / 4.67 / 82.67 | 0.028 | 0.026 |
| 10 / 10 / 80 | 0.034 | 0.041 |
| 4.67 / 12.67 / 82.67 | 0.039 | 0.056 |
| 2 / 18 / 80 | 0.046 | 0.075 |
| 2 / 2 / 96 | 0.054 | 0.092 |

Note: the first row has k(600 °C) < k(400 °C), which is physically odd and suggests measurement scatter of several mW/(m·K). The trend (more SiC → lower k, strongly at 600 °C) is robust.

D02, Table 1 (MEAS, transient hot-wire; pressed at ~2 MPa):

| Sample | Composition (wt%) | SiC size | Density (g/cm³) | k (W/(m·K)) at T |
|---|---|---|---|---|
| SF-90 | 90 fumed silica / 10 fibre | — | 0.26 | 0.171 at 624 °C |
| SF-80 | 80 / 20 | — | 0.29 | 0.133 at 624 °C |
| SF-70 | 70 / 30 | — | 0.30 | 0.121 at 623 °C |
| SSF1-75 | 75 FS / 15 SiC / 10 fibre | 10.3 µm | 0.32 | 0.094 at 637 °C |
| SSF2-75 | 75 / 15 / 10 | 22.6 µm | 0.33 | 0.114 at 625 °C |
| SSF3-75 | 75 / 15 / 10 | 31.0 µm | 0.31 | 0.128 at 625 °C |

Method caveat: these hot-wire values are 2–4 times higher than guarded-hot-plate and vendor values for similar materials. Use D02 for the ranking (finer SiC better; unopacified much worse) and not for absolute k.

D03 (MEAS; 60/20/20 Aerosil fumed silica / glass fibre 10 µm × 3 mm / SiC 3.3 µm; pressed 2 MPa):

| Quantity | Hydrophilic silica | Hydrophobic silica | Hydrophobic after 400 °C | Locator |
|---|---|---|---|---|
| Density (kg/m³) | 405 | 395 | 384 | Table 2.2 |
| Porosity | 85.5–86.3 % (range over the three) | | | Table 2.2 |
| A (W·m²/(kg·K)) | 4.3e-5 | 2.0e-5 | 2.5e-5 | Table 2.4 |
| Aρ (W/(m·K)) | 0.0170 | 0.0076 | 0.0096 | Table 2.4 |
| B (W·kg/(m⁴K⁴)) | 2.8e-9 | 0.8e-9 | 3.1e-9 | Table 2.4 |
| k in air, 100–600 °C | < 0.031 W/(m·K) for all (GRAPH, Fig. 2.3, ±0.002); hydrophobic ≈ 0.018 below 300 °C | | | Fig. 2.3 |

Chapter 3 of D03: compact with SiC 1.9 µm (5.4 m²/g), ~350 kg/m³, 87 % porosity: 0.042 W/(m·K) (0.033 with 5 % hydrophobic silica added); a porous silica layer with ~100 nm pores forms on the fibres. (MEAS; temperature of these two values not re-checked — treat as indicative.)

D04 / D05 NIST microporous board (MEAS, guarded hot plate, silica:ilmenite:fibre ≈ 60:35:5, cured at 900 °C):

- D04 Eq. 1 (301 kg/m³, 83.6 kPa air, 321–723 K): k = 18.46 + 2.283e-3·T + 1.983e-8·T³ mW/(m·K), T in K.
- D04: T³ term is 0.5 of 19.7 mW/(m·K) at 297 K (2.6 %) and 6.8 of 26.9 mW/(m·K) at 700 K (25.3 %).
- D04 pressure dependence at 318 K (40–83.5 kPa): k = 9.337 + 0.17436·P − 5.6095e-4·P² mW/(m·K), P in kPa; extrapolated 21.245 mW/(m·K) at 101.3 kPa.
- D04 quoting Tye: ~310 kg/m³ board 26.5 mW/(m·K) at 25 °C rising to 48.5 at 650 °C.
- D05 Eq. 3 (five pairs, 300–348 kg/m³, 318–733 K, 26.7–83.5 kPa; residual σ = 0.68 %): k = 5.11 + 0.1478·P − 3.6996e-4·P² + 1.2064e-2·D + 2.34402e-3·T + 5.8703e-6·T³/D, in mW/(m·K) with P in kPa, D in kg/m³, T in K.
- D05 Eq. 4: ∂k/∂D = 0.012064 − 5.8703e-6·T³/D². At D = 300 kg/m³: +10.3e-3 (300 K), −2.0e-3 (600 K), −21.3e-3 (800 K) mW/(m·K) per kg/m³. That is: above ~600 K a denser board conducts less.
- DERIVED from Eq. 3: optimum density D_opt = sqrt(5.8703e-6·T³ / 0.012064) ≈ 115 kg/m³ (300 K), 324 (600 K), 499 (800 K), and ≈ 793 kg/m³ at 1089 K. The 1089 K value is an extrapolation ~350 K beyond the fitted range and assumes the solid term stays linear in density; treat only as a direction (higher density is favoured at high temperature for e ≈ 50 m²/kg).
- DERIVED from Eq. 3, extrapolated: k(1089 K, 301 kg/m³, 101.3 kPa) ≈ 47.7 mW/(m·K), of which the T³ term ≈ 25.2 mW/(m·K) (≈ 53 %). Extrapolation outside the fitted temperature and pressure range; the board was cured at 900 °C, so 816 °C is within its thermal history, but the correlation is not validated there.

D15 (MEAS, Hot Disk TPS in N2; fibre-reinforced silica aerogel, not fumed-silica board):

| Composite | Density (kg/m³) | k (W/(m·K)) at T | Radiative share (authors' split) |
|---|---|---|---|
| 20 % SiC, fibre-mat aerogel | 202 | 0.0792 at 750 °C | — |
| 30 % ZrO2 | 276.4 | 0.0975 at 650 °C | — |
| 30.2 % SiC 3.5 µm (prior work quoted in D15) | 387.1 | 0.0474 at 700 °C | 10.6 % |
| 18.3 % SiC (prior work quoted) | 368.1 | — | 9.3 % |
| 44.2 % ZrO2 (prior work quoted) | 486.9 | 0.0516 at 650 °C | 25.7 % |

Other measured or vendor k(T):

| Material | Density | k (W/(m·K)) | Label | Source |
|---|---|---|---|---|
| PROMALIGHT-1000X (SiC opacifier) | 280 kg/m³ | 0.023 / 0.026 / 0.030 / 0.036 at 200 / 400 / 600 / 800 °C | VENDOR | D23 |
| PROMALIGHT-1000R (no SiC; "often required in glass industry") | 320 kg/m³ | 0.022 / 0.024 / 0.029 / 0.034 at 200 / 400 / 600 / 800 °C | VENDOR | D23 |
| PROMALIGHT-1200 (alumina-based) | 450 kg/m³ | 0.029 / 0.033 / 0.039 / 0.044 at 200 / 400 / 600 / 800 °C | VENDOR | D23 |
| MICROTHERM PANEL-1000R / -1000R HY | 240 / 260 kg/m³ | 0.023 / 0.026 / 0.031 / 0.039 at 200 / 400 / 600 / 800 °C (ISO 8302 / ASTM C177; axis "mean temperature") | VENDOR | D24 |
| MICROTHERM PANEL-1200 | 400 kg/m³ | 0.029 / 0.033 / 0.039 / 0.044 | VENDOR | D24 |
| Min-K TE-1400 / 1800 / 2000 (83.9 SiO2 – 15.8 TiO2 wt%) | 0.32 g/cm³ | Min-K 1400: 0.025 / 0.027 / 0.029 at 20 / 100 / 200 °C; Min-K 2000: 0.026 / 0.028 / 0.031 (air, ASTM C518) | MEAS | D22 Table 3 |
| Microtherm 20 CR (≈ 62 SiO2 – 3.2 Al2O3 – 32 Cr2O3 wt%; OCR reading, uncertain) | 0.32 g/cm³ | 0.022 / 0.023 / 0.026 at 20 / 100 / 200 °C | MEAS | D22 Table 3 |
| Min-K TE-1400 | — | 0.029 at 150 °C rising to 0.043 at 650 °C | MEAS, laser flash | D43 |
| SiC-opacified pyrogenic silica board | — | 0.004 at 1–5 mbar, room temperature; evacuated panel "well below 0.010" at 300 °C mean | MEAS | D40 abstract |
| Fumed alumina + ceramic fibre + SiC compact | — | 0.040–0.065 over 200–1000 °C; rises sharply after heat treatment at 1200 °C | MEAS | D25 abstract |
| Fumed-silica nanocomposite | 0.2 g/cm³ | ~0.020 in air, 0.009 in vacuum (room temperature); graphite opacifier gives 30–40 % reduction only in vacuum | MEAS | D18 |
| TiO2-filled silica insulation (70 wt% TiO2) | — | 0.019 at room temperature; 67 % transmittance at 3 µm | MEAS | D16 |

Decision-relevant reading: vendor boards claim **0.034–0.039 W/(m·K) at 800 °C mean** at 240–320 kg/m³, and the NIST correlation extrapolates to ≈ 0.048 W/(m·K) at 1089 K for a 301 kg/m³ ilmenite board. Both are well below the 0.08 target, which leaves roughly a factor of two of margin for a cheaper, coarser-pored material.

### b3. Optimum opacifier particle size

| Finding | Conditions | Label | Source, locator |
|---|---|---|---|
| Of SiC 1.3, 2.2, 3.9, 5.1, 8.2, 13.1, 17.5 µm, **2.2 µm** gave the best insulation (lowest cold-face temperature); 1.3 µm slightly worse; coarser progressively worse | Fumed-silica plates, hot face 400 and 600 °C | MEAS (thermography) | D01 Fig. 6 |
| SiC 10.3 µm better than 22.6 µm better than 31.0 µm | 15 wt% SiC, ~625 °C | MEAS (hot-wire) | D02 Table 1 |
| Rosseland extinction order for SiC diameter: 3 > 4 > 5 > 6 > 1 µm at 400–600 °C (fv = 3 %); at 600 °C 3 > 2 ≈ 4 > 5 > 6 > 1 µm | Mie, SiC in aerogel | SECONDARY (Zhao et al. 2013, quoted in D01) | D01 introduction |
| Optimum SiC diameter 4–6 µm (300 K), 3–4.5 µm (500 K), **~2 µm (1000 K)**, 1 µm (1500 K) | Aerogel 130 kg/m³, 30 wt% SiC | MODEL (Mie) | D13 |
| Optimum SiC mass fraction ≈ 40 % (500 K), ≈ 60 % (1000 K) | same | MODEL | D13 |
| Optimum ~2.5–3 µm at 500 K, **~2 µm at 700 and 900 K**; 1 vol% already gives a large reduction | SiC 3 vol% | MODEL | D14 |
| SiC d = 4, 3, 5, 6, 8, 2 µm give k_rad 0.0584, 0.0605, 0.0635, 0.0734, 0.0927, 0.0945 W/(m·K) at 1300 K; unopacified aerogel 0.0024 (300 K) → 0.62 W/(m·K) (1300 K); graded particle sizes 11 % better | Aerogel + SiC | SECONDARY (Wang et al. 2013 model, quoted in D12) | D12 review chapter |
| Carbon black best below 600 K, SiC above; SiC 4 µm optimum below 400 K, 3 µm above; oblate spheroids best | Mie | SECONDARY (Zhao et al. 2013, quoted in D12) | D12 |
| 20 wt% SiC, BN, ZrSiO4, K-hexatitanate compared in fumed silica: SiC best; 25 % SiC of 3.029 µm gave highest specific extinction | FTIR | SECONDARY (Feng et al. 2010, quoted in D12) | D12 |
| Own Mie screening: Fe3O4, clays, LaFeO3 rank well | Mie | MODEL | D12 |

Note the disagreement between models: Wang (via D12) puts 2 µm worst at 1300 K while D13 puts ~2 µm best at 1000 K. They use different SiC optical constants and loadings. The one direct experiment (D01) favours ~2 µm at 400–600 °C hot face. A defensible working range for 1000–1300 K is **2–4 µm median with a broad distribution**; sub-micron SiC is worse (and oxidises faster, section d).

### b4. Lowest-confidence items (search snippets only — pages NOT opened)

| Claim | Attributed to | Label |
|---|---|---|
| SiC ~3 µm at 25 % mass ratio raises effective specific extinction from < 12.6 to ~55 m²/kg in 2.5–7 µm; composite usable to 1000 °C | Feng et al. 2010, J. Non-Cryst. Solids 356:480 (abstract) | SNIPPET |
| Albedo 0.97 for TiO2 and 0.25 for B4C opacifiers; FTIR 2–20 µm | Kuhn et al. 1995, J. Non-Cryst. Solids 186:291 | SNIPPET |
| SiC F1200 best opacifier (3.94 mW/(m·K) at 0.1 Pa); 15 wt% SiC optimum; in another study carbon black best and TiO2 worst | Davraz et al. 2020, J. Therm. Anal. Calorim. 142:1377 | SNIPPET |
| SiC optimum diameter falls from 6 to 4 µm for 300 → 800 K; carbon black 4 → 2 µm | review statement | SNIPPET |
| Fumed silica + SiC / ZrO2 / TiO2 studied at 0.9–4.7 µm, 373–1173 K; Ti- and Fe-oxide compounds called promising | Mironov et al. 2021 | SNIPPET |

### b5. Other radiative data

- D41 (MEAS, diffuse reflectance 1–20 µm): total emittance of silica and alumina powders falls from ~0.9 at room temperature to ~0.43 at 1000 °C, i.e. unopacified oxide powders become weak absorbers/emitters as the Planck peak moves below 5 µm. This is the reason an opacifier is needed at 816 °C.
- D07 Eq. 20: for pure silica at 45/15 °C wall temperatures λ_r = 3.118e-4/(1 − φ) W/(m·K) (φ = porosity) (MEAS-based model).

### b6. Item 2 of the brief — cheap natural fillers

No measured IR specific-extinction data were found (in opened sources) for silica fume, precipitated silica as an opacifier host at high temperature, diatomite, perlite, vermiculite, mica or mineral fibres. Only data found: precipitated silica behaves like other silicas near 300 K (e ≈ 12.9 m²/kg group mean, D07) and kaolinite n,k (Querry 1987, section e). This is an open gap; D12's Mie screening that clays rank well is MODEL only.

---

## (c) Model parameters with provenance

### c1. Air thermal conductivity (dilute gas)

Source: D20 (Lemmon & Jacobsen 2004). I evaluated the dilute-gas equations myself; the paper's check values at 300 K (viscosity 18.5230 µPa·s, conductivity 26.3529 mW/(m·K)) were reproduced before use. Stated uncertainty of the correlation: 2 % for the dilute gas, up to 5 % at high temperature.

Equations (D20): η0 = 0.0266958·sqrt(M·T)/(σ²·Ω) in µPa·s, with M = 28.9586 g/mol, σ = 0.360 nm, ε/k = 103.3 K, T* = T/(ε/k), Ω = exp(Σ b_i·(ln T*)^i), b_0..4 = 0.431, −0.4623, 0.08406, 0.005341, −0.00331. λ0 = N1·η0 + N2·τ^t2 + N3·τ^t3 in mW/(m·K), τ = Tc/T, Tc = 132.6312 K, N1 = 1.308, N2 = 1.405 (t2 = −1.1), N3 = −1.036 (t3 = −0.3).

| T (K) | 300 | 400 | 500 | 600 | 700 | 800 | 900 | 1000 | 1089.15 | 1100 | 1200 | 1300 | 1400 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| λ0 air (mW/(m·K)) | 26.35 | 33.43 | 39.93 | 46.00 | 51.74 | 57.24 | 62.53 | 67.67 | **72.14** | 72.67 | 77.57 | 82.38 | 87.11 |

(Values are DERIVED by evaluating the published correlation.) The paper states its equations do not apply when the mean free path is comparable to the confining dimension; that regime is handled by the Knudsen correction below.

### c2. Mean free path

| Item | Value | Label | Source |
|---|---|---|---|
| Formula | l = k_B·T / (√2·π·d_g²·P) | — | D06 Eq. 6 (d_g = 3.53e-10 m for air); same form in D19 Eq. 11 |
| Air at 23 °C, 1 atm | ≈ 70 nm | stated | D06 |
| Air at 288 K | 66 nm | stated | D05 |
| Air at 300 K, 101.325 kPa | 73.8 nm | DERIVED with d_g = 3.53e-10 m | — |
| Air at 1089 K, 101.325 kPa | 268 nm | DERIVED with d_g = 3.53e-10 m | — |

The mean free path scales linearly with T at fixed pressure, so at 816 °C it is ~3.6 times the room-temperature value. A pore that only half-suppresses gas conduction at 20 °C suppresses it much more at 816 °C.

### c3. Knudsen / Kaganer gas conduction

| Parameter | Value | Label | Source, locator |
|---|---|---|---|
| Form | λ_g = λ_g0 / (1 + 2·β·Kn), Kn = l/δ (δ = pore size) | — | D06 Eq. 5; D09 |
| β for air | ≈ 1.5 | stated | D06 Eq. 5 (written as A ≈ 1.5) |
| β for air | 1.5 used; literature values 1.5, 1.6, 1.5 cited | stated | D09 |
| C_g = 2β for air (ideal) | ≈ 3.2 | stated | D17 |
| Alternative form | k_g = k_g0 / (Φ + 2Ψ·(β/Pr)·Kn), β = ((2 − α)/α)·(2γ/(γ + 1)); α = 1 assumed for air | MODEL | D19 |
| β from accommodation | β = (5π/32)·((9γ − 5)/(γ + 1))·((2 − α)/α) | reconstructed from garbled PDF text — verify against the paper before use | D10 |
| Thermal accommodation coefficient, air on silica | 0.41 (precipitated silica), 0.33 (fumed silica) | MEAS-fit (method-specific: obtained by fitting pressure-dependent k) | D10 Table 3 |
| Half-pressure form | λ = λ_evac + λ_g0 / (1 + P½/P) | — | D06 |
| P½ of fumed-silica VIP cores | 686, 665, 630 hPa | MEAS-fit | D06 Table 17 |
| P½ of precipitated silica | 198 hPa | MEAS-fit | D06 Table 17 |

Illustration (DERIVED; β = 1.5, λ_g0 = 72.14 mW/(m·K), l = 268 nm at 1089 K, 1 atm; no coupling):

| Effective pore size (nm) | 50 | 100 | 200 | 300 | 1000 |
|---|---|---|---|---|---|
| λ_g (mW/(m·K)) | 4.2 | 8.0 | 14.4 | 19.6 | 40.0 |

So even a 1 µm effective pore leaves the gas term at ~0.040 W/(m·K) at 816 °C — about half the 0.08 budget — before coupling. This is the quantitative reason a sub-micron (not necessarily nanometre) pore structure can be enough at this temperature. If α < 1 (D10: 0.33–0.41), β is larger and the gas term is smaller still; using β = 1.5 is the conservative choice.

### c4. Pore size of fumed-silica boards

| Statement | Value | Label | Source |
|---|---|---|---|
| Fitted effective pore size of fumed-silica VIP cores | δ ≈ 300 nm | MEAS-fit | D06 |
| Largest pores of fumed-silica core | ~300 nm | stated | D42 |
| Manufacturer statement for 300 kg/m³ microporous board | pores < ~100 nm | stated (manufacturer via NIST) | D05 |
| Pore size needed to suppress air conduction at 20 °C | < 65 nm | stated | D07/D08 |
| Porous silica layer formed on fibres | ~100 nm pores | MEAS | D03 Ch. 3 |

### c5. Gas–solid coupling

| Parameter | Value | Label | Source, locator |
|---|---|---|---|
| Linear coupling model | λ_c = f·λ_g (coupling term proportional to the pore-gas conductivity) | MODEL | D09, D10 (after Swimm et al.) |
| f, fumed silica | **0.53** | MEAS-fit | D10 |
| f, precipitated silica | **3.91** | MEAS-fit | D10 |
| f, precipitated silicas, range | 0.96–3.65; f(φ) = −18.68·φ + 17.94 for porosity φ = 0.76–0.92 | MEAS-fit; signs reconstructed from garbled PDF text — verify | D09 Eq. 16 |
| Qualitative | coupling "at least doubles" the gaseous contribution for precipitated silica | stated | D09 |
| Optimum porosity for fumed silica at atmospheric pressure | φ = 0.82 (~300 K) | MODEL fitted to MEAS | D07 |

Magnitude: for fumed silica the total gas-related term is ≈ (1 + 0.53)·λ_g; for precipitated silica ≈ 2–5·λ_g. All values were determined near room temperature; **no high-temperature coupling factor was found**. Applying f at 1089 K is an assumption. Combined with c3 (DERIVED): a fumed-silica-like structure with 100 nm pores gives ≈ 1.53 × 8.0 ≈ 12 mW/(m·K) gas-related at 1089 K; a precipitated-silica-like structure with f ≈ 2–4 and the same pore size gives ≈ 24–40 mW/(m·K). Coupling, not the Knudsen term alone, is what separates cheap precipitated silica from fumed silica.

### c6. Solid conduction

| Parameter | Value | Label | Source |
|---|---|---|---|
| Empirical board model | λ = A·ρ + B·T³/ρ + λ_g | fitted form | D03 |
| A (fumed silica / fibre / SiC compacts, ~390–405 kg/m³) | 2.0e-5 to 4.3e-5 W·m²/(kg·K), giving Aρ = 0.0076–0.0170 W/(m·K) | MEAS-fit | D03 Table 2.4 |
| Density coefficient in NIST correlation | 0.012064 mW/(m·K) per kg/m³ (≈ 3.6 mW/(m·K) at 300 kg/m³; the constant and T-linear terms also contain solid and gas parts) | MEAS-fit | D05 Eq. 3 |
| Solid conductivity of fumed-silica VIP cores | 0.0027–0.0032 W/(m·K) at 160–190 kg/m³ (text: ≈ 3e-3) | MEAS-fit | D06 Table 18 |
| Solid conductivity of precipitated silica core | 0.0021 W/(m·K) | MEAS-fit | D06 Table 18 |
| Density scaling of aerogel solid conduction | λ_s ∝ ρ^b, b ≈ 1.57–1.66 (MD); experimental ≈ 1.6 quoted | MODEL / SECONDARY | D17 |
| Bulk amorphous silica | 1.37–1.41 W/(m·K) (D17); 1.38 (D18), near 300 K | stated | D17, D18 |
| Fused quartz, recommended curve | ~1.38 (300 K), ~1.65 (500 K), ~1.9 (700 K), ~2.4 (900 K), ~2.9 (1000 K), ~3.5 W/(m·K) (1100 K) | GRAPH, ±10 % reading error; source uncertainty ±4 % (200–500 K), ±8 % (900 K), ±15 % (1400 K). The rise above ~700 K includes internal radiation in clear specimens and overstates lattice conduction | D21 Fig. 21 (PDF p. 109) |

Note: linear (Aρ) and power-law (ρ^1.6) density scalings coexist in the literature. Over a narrow density window (300–450 kg/m³) they are hard to tell apart; outside it the choice matters, and the D05-derived optimum density inherits the linear assumption.

### c7. Radiation (summary of what to put in the model)

| Case | e (m²/kg) | Basis |
|---|---|---|
| Unopacified silica near 300 K | 12.9 | MEAS (D07). At 1089 K expect lower; not sourced |
| Commercial opacified microporous board | ≈ 50 | DERIVED from D04/D05; MEAS FTIR 50.6 (D07); SECONDARY 52.7–58.8 (Feng via D13) |
| 20 wt% SiC ~3 µm in fumed silica | ≈ 100 | DERIVED from D03 (single lab; n = 1 assumed) |

DERIVED k_rad at 1089.15 K from k_rad = 390.7/(e·ρ):

| e (m²/kg) | ρ (kg/m³) | k_rad (mW/(m·K)) |
|---|---|---|
| 12.9 | 300 | 101 |
| 30 | 300 | 43 |
| 50 | 300 | 26 |
| 50 | 400 | 20 |
| 100 | 300 | 13 |
| 150 | 300 | 8.7 |

An unopacified 300 kg/m³ silica compact would exceed the whole 0.08 W/(m·K) budget on radiation alone (and the true figure is probably worse, because pure-silica e falls at short wavelengths). e ≥ ~30 m²/kg at 300 kg/m³ is the minimum that leaves room for gas and solid terms.

### c8. Split of measured k into contributions (item 6 of the brief)

| Material | Temperature | Split | Label | Source |
|---|---|---|---|---|
| NIST ilmenite board, 301 kg/m³ | 297 K | T³ (radiative) term 0.5 of 19.7 mW/(m·K) = 2.6 % | MEAS-fit | D04 |
| same | 700 K | 6.8 of 26.9 mW/(m·K) = 25.3 % | MEAS-fit | D04 |
| same, extrapolated | 1089 K, 101.3 kPa | ≈ 25.2 of ≈ 47.7 mW/(m·K) ≈ 53 % | DERIVED extrapolation | D05 Eq. 3 |
| SiC-opacified aerogel composite (30.2 % SiC, 387 kg/m³) | 700 °C | radiative 10.6 % of 0.0474 W/(m·K) | authors' split | D15 (quoting prior work) |
| ZrO2-opacified aerogel composite (44.2 %, 487 kg/m³) | 650 °C | radiative 25.7 % of 0.0516 W/(m·K) | authors' split | D15 (quoting prior work) |
| Fumed-silica VIP cores | ~300 K | solid ≈ 3 mW/(m·K); gas at 1 atm from P½ ≈ 630–686 hPa; radiation from E ≈ 5 000–8 600 m⁻¹ | MEAS-fit | D06 Tables 17–18 |

No opened source gives a measured three-way split at 800–1000 °C. Optimum density: only the D05-derived trend above (≈ 500 kg/m³ at 800 K for e ≈ 51 m²/kg, rising with T and falling with better opacification, since D_opt ∝ sqrt(T³/e) under the linear-solid assumption).

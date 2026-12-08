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

Chapter 3 of D03 (MEAS, laser flash + DSC near 300 K; 60/20/20 with SiC 3.3 µm; ~350 kg/m³, ~87 % porosity, Table 3.3): 0.042 W/(m·K) with hydrophilic silica only, 0.033 W/(m·K) when 5 % of the silica is hydrophobic. These are room-temperature laser-flash values and are higher than the Chapter 2 values; do not mix the two methods. Chapter 1 (p. 8): the fumed-silica layer coated on the fibres is ~2 µm thick with ~100 nm pores. Chapter 4 of D03: a 60/20/20 silica compact with SiC 1.9 µm (5.4 m²/g), ~390 kg/m³, was the test specimen for the measuring method; fumed-alumina / ceramic-fibre / SiC (15 mass%, 1.9 µm) compacts gave 0.036–0.042 W/(m·K) over 100–350 °C depending on milling conditions (MEAS, Fig. 4.11).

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
| Porous fumed-silica layer coated on glass fibres | layer thickness ~2 µm; pore size ~100 nm (microscopy, authors' earlier work) | MEAS (as cited by the author) | D03 Ch. 1 (p. 8) |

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

---

## (d) Opacifier stability in air at 800–1200 °C

### d1. Silicon carbide

Primary data, D26 (MEAS; thermogravimetry in flowing O2, 100 NmL/min, heating 10 °C/min to 1200 °C then 10 min hold; Fujimi α-SiC powders with D50 = 0.37, 5.35, 15.7, 31.7, 48.4, 248 µm). Note the atmosphere is pure O2, not air; I expect rates in dry air to be somewhat lower (my inference, not sourced).

| Observation | Value | Label |
|---|---|---|
| Free-carbon burn-off | ~700 °C | MEAS |
| Onset of SiC surface oxidation | ≈ 840 °C (0.37 µm) to ≈ 1040 °C (48.4 µm); generally 800–1000 °C | GRAPH, ±20 °C |
| Mass gain by end of run, 5.35 µm powder | ≈ +2.3 % | GRAPH, ±15 % relative |
| Mass gain by end of run, 15.7 µm powder | ≈ +0.37 % | GRAPH, ±15 % relative |
| Mass gain by end of run, 248 µm powder | ≈ 0 | GRAPH |
| Mass gain over 800 → 1200 °C (Fig. 4) | ≈ 12 % (0.37 µm), ≈ 2.5 % (5.35 µm), ≈ 0.02 % (248 µm) | GRAPH, ±15 % relative |
| Oxide layer thickness after the run | ≈ 15–45 nm; growth rate ≈ 0.8–2.3 nm/min, independent of particle size | MEAS-derived by the authors |
| Reference quoted by the authors | 172 nm after 2.5 h at 1200 °C on single crystal (Zheng) | SECONDARY |
| Apparent activation energy, 1050–1150 °C | 130.8 kJ/mol (15.7 µm), 163.3 kJ/mol (5.35 µm) | MEAS |

DERIVED: full conversion SiC → SiO2 is a mass gain of +49.85 % (molar masses 40.096 → 60.084 g/mol). A gain of 2.3 % therefore means ≈ 4.6 % of the SiC converted in a single ~40 min ramp to 1200 °C in O2 for a 5 µm powder; 12 % gain for 0.37 µm powder means ≈ 24 % converted.

Supporting sources:

- D27 (review): at 500–800 °C a porous silica scale forms; kinetics are parabolic for thick scales / long times and linear for thin scales / short times; black SiC powder parabolic activation energy 209 kJ/mol over 1000–1200 °C; cristobalite forms above ~1200 °C; wet oxidation is roughly ten times faster than dry; alkali and aluminium impurities raise the rate.
- D28 (abstract): SiC powder oxidised at 600–850 °C follows parabolic kinetics; oxide is thicker in wet air.
- D25 (abstract): in fumed-alumina/fibre/SiC compacts, the sharp rise in conductivity after heating to 1200 °C is attributed to sintering and to SiC surface oxidation (loss of opacification).
- D23 (VENDOR): the vendor sells a SiC-free 1000 °C grade "often required in glass industry", which indicates that SiC is not acceptable in some atmospheres/contacts; the datasheet does not say why.

Reading for the project: at 816 °C mean with a hot face possibly at 1000–1100 °C, 2–3 µm SiC is at the edge of its passive-oxidation onset. Oxidation is self-limiting (parabolic) and the product is silica, which is chemically compatible, but the oxidised shell no longer absorbs at 2–5 µm, so opacification on the hot face decays with time. Finer SiC (< 1 µm) oxidises several times faster per unit mass. Alkali from a silicate binder and water vapour both accelerate it (D27). No long-duration (hundreds of hours) isothermal data for 2–5 µm SiC in air at 800–1000 °C were found in opened sources — this needs a test.

### d2. Ilmenite (FeTiO3)

- D29 (abstract, MEAS): after 24 h in O2 the products are pseudorutile (Fe2Ti3O9) + hematite below ~800 °C, and pseudobrookite (Fe2TiO5) + rutile above; activation energy 50.2 ± 3.0 kcal/mol above 525 °C.
- SNIPPET (not opened): parabolic kinetics reported over 600–970 °C.
- D04: the NIST candidate SRM board with ~35 wt% ilmenite was cured at 900 °C and then showed stable, reproducible conductivity to 723 K. The opacifier in that board is therefore already the oxidised assemblage (Fe(III) titanates + hematite/rutile), and the e ≈ 51 m²/kg derived in section b applies to the oxidised product.
- D34, D35 (PATENT): ilmenite and zirconium silicate are named as the preferred opacifiers for radiant-heater insulation.

Reading: ilmenite does not stay ilmenite in air above ~600 °C, but the oxidised products remain effective opacifiers and the change is completed in a single firing. It is the cheapest opacifier with a measured board-level track record to at least 450 °C mean after a 900 °C cure.

### d3. Magnetite (Fe3O4) and hematite

- D30 (introduction, citing literature): 4 Fe3O4 + O2 → 6 γ-Fe2O3 → 6 α-Fe2O3; maghemite persists below ~300 °C, hematite forms faster above 300 °C; air oxidation of fine magnetite complete within 15 min at 180 °C (cited Swaddle & Oltmann).
- Consequence: a magnetite opacifier (k ≈ 1.1–1.3 at 2–8 µm, section e — a strong broadband absorber) converts to hematite (k ≈ 0.03 by Querry at 2–8 µm — weak absorber, high n ≈ 2.6, acts mainly by scattering) in air service at 816 °C. Magnetite's advantage is only retained in sealed/evacuated low-temperature panels (as in the VIP core of D07). For this project, model iron oxide as hematite.

### d4. Titania

- D31 (tertiary, citing Hanaor & Sorrell 2011): anatase → rutile occurs between 550 and ~1000 °C depending on dopants, impurities and morphology. At 816 °C mean, anatase opacifier will convert at least on the hot side; rutile has higher n (≈ 2.4–2.7 at 2–3 µm vs ≈ 2.3–2.4 for anatase, section e), so conversion does not hurt scattering, but the accompanying crystal growth/densification could change particle size. Specify rutile from the start.
- D22: Min-K TE-1400/1800/2000 use ≈ 15.8 wt% TiO2 as the opacifier; the Teledyne evaluation preferred titania over Cr2O3 (Microtherm 20 CR) on chemical-compatibility grounds for its application.

### d5. Zircon and zirconia

- D32 (tertiary): gives n ≈ 1.92–2.0 and describes zircon as heat resistant, but gives no dissociation temperature. **The zircon dissociation temperature was not sourced in this session** (planned query not executed).
- D33–D35 (PATENT): zirconium silicate is a preferred opacifier; D33 examples use 41.5 % / 37.5 % zirconium silicate, or 30.5 % SiC, plus 0.5 % B4C at 320 kg/m³, heat-treated 1 h at 800 °C.
- D15 (MEAS): ZrO2-opacified aerogel composites showed a higher radiative share (25.7 %) than SiC-opacified ones (9–11 %) at similar temperature — ZrO2 is a pure scatterer (k < 0.004 up to 8 µm, section e) and is less effective per unit mass than SiC.

### d6. Patent statements on opacifier choice and loading (PATENT, D33–D35)

- Opacifiers listed: ilmenite, rutile / titanium dioxide, silicon carbide, iron(II)/iron(III) mixed oxide, chromium dioxide, zirconium oxide, manganese dioxide, iron oxide, zirconium silicate.
- Preferred: SiC, rutile, ilmenite, zirconium silicate (D33: SiC "particularly"); ilmenite and zirconium silicate (D34, D35).
- Loading 5–50 wt%, preferably 20–40 wt%.
- Selection criterion: "absorption maximum in the infrared region between 1.5 and 10 µm".
- Typical moulding: 250–350 g/l, < 0.025 W/(m·K) (temperature of that figure not stated in my notes; presumably near room temperature), electrical resistance > 2000 MΩ (D34).
- Hardening 500–980 °C; use to 1200 °C (D33).
- No opacifier particle sizes are given in any of the three patents.

### d7. Not sourced in this session (open gaps — do not treat as settled)

- Fluxing of silica by iron oxide + alkali (liquid-formation temperatures in Fe2O3–SiO2–Na2O/K2O): no source opened.
- Electrical conductivity of SiC- or iron-oxide-opacified boards at temperature and risk near heating elements: only the D34 resistance requirement (> 2000 MΩ, a patent target for radiant-heater use) and the existence of SiC-free vendor grades (D23) were found. No measured high-temperature resistivity.
- Long-term (≥ 100 h) drift of e or k for SiC-opacified boards at 800–1000 °C in air.
- Zircon dissociation temperature; reaction of zircon with alkali silicate binders.
- Stability of Mn oxides, Cr2O3 (apart from the D22 compatibility remark), mica, kaolin and K2Ti6O13 as opacifiers.

---

## (e) Refractive-index (n + ik) sources, values, and verified raw-data URLs

All values below are my linear interpolation of the downloaded tables at 2, 3, 5 and 8 µm (format n / k; k omitted where the dataset gives n only). They are room-temperature data unless stated. Thin-film data differ from bulk crystal data; the specimen type is given.

### e1. URL patterns verified in this session (HTTP 200)

refractiveindex.info database, two equivalent hosts:

- `https://refractiveindex.info/database/data/main/SiC/nk/Larruquert.yml`
- `https://raw.githubusercontent.com/polyanskiy/refractiveindex.info-database/master/database/data/main/SiC/nk/Larruquert.yml`
- Catalogue of all entries: `https://raw.githubusercontent.com/polyanskiy/refractiveindex.info-database/master/database/catalog-nk.yml`

General pattern: `<host>/database/data/<shelf>/<BOOK>/nk/<PAGE>.yml`.

Files verified to return 200 on both hosts (path after `database/data/`):

| Material | Paths |
|---|---|
| SiC | `main/SiC/nk/Larruquert.yml`, `main/SiC/nk/Wang-4H-o.yml`, `main/SiC/nk/Wang-6H-o.yml`, `main/SiC/nk/Shaffer.yml` |
| TiO2 | `main/TiO2/nk/Kischkat.yml`, `main/TiO2/nk/Siefke.yml`, `main/TiO2/nk/Franta.yml`, `main/TiO2/nk/Devore-o.yml`, `main/TiO2/nk/Bond-o.yml`, `main/TiO2/nk/Bond-e.yml` |
| Fe2O3 (hematite) | `main/Fe2O3/nk/Querry-o.yml`, `main/Fe2O3/nk/Querry-e.yml` |
| Fe3O4 (magnetite) | `main/Fe3O4/nk/Querry.yml` |
| SiO2 (amorphous) | `main/SiO2/nk/Kischkat.yml`, `main/SiO2/nk/Franta.yml`, `main/SiO2/nk/Franta-300C.yml`, `main/SiO2/nk/Popova.yml`, `main/SiO2/nk/Malitson.yml` |
| Al2O3 | `main/Al2O3/nk/Querry-o.yml`, `main/Al2O3/nk/Kischkat.yml`, `main/Al2O3/nk/Franta.yml`, `main/Al2O3/nk/Malitson-o.yml` |
| MgO | `main/MgO/nk/Stephens.yml`, `main/MgO/nk/Synowicki.yml` |
| ZrO2 | `main/ZrO2/nk/Synowicki.yml`; `other/mixed crystals/ZrO2-Y2O3/nk/Wood.yml` (URL-encode the space as `%20`) |
| B4C | `main/B4C/nk/Larruquert.yml` |
| Kaolinite | `other/clays/kaolinite/nk/Querry.yml` |

URLs that do NOT work (404) — do not use: `.../database/data-nk/main/SiC/Larruquert.yml` (either host), `.../database/library.yml`, `.../main/ZrO2/nk/Wood.yml`, `.../main/C/nk/Querry-Pyrolytic-o.yml`.

The catalogue has no entries for ilmenite, zircon, K2Ti6O13, Cr2O3 or manganese oxides.

ARIA (Oxford) archive, verified 200:

- `https://eodg.atm.ox.ac.uk/ARIA/data_files/ARIA.zip` (whole archive)
- `https://eodg.atm.ox.ac.uk/ARIA/data_files/Minerals/Rutile/Rutile_o-ray_(Zeidler_et_al_2011)/rutile_O_Zeidler_2011.ri`
- `https://eodg.atm.ox.ac.uk/ARIA/data_files/Minerals/Rutile/Rutile_e-ray_(Zeidler_et_al_2011)/rutile_E_Zeidler_2011.ri`
- `https://eodg.atm.ox.ac.uk/ARIA/data_files/Minerals/Hematite/Hematite_(Triaud_2005)/hematite_Triaud_2005.ri`
- `https://eodg.atm.ox.ac.uk/ARIA/data_files/Minerals/Anatase/Anatase_(Zeidler_et_al_2011)/anatase_Zeidler_2011.ri` (this file holds k only; the separate o-ray and e-ray files inside the zip hold n and k)

ARIA has no magnetite, ilmenite, zircon or SiC files. Column order differs between ARIA files (some are wavenumber, k, n) — read each header before use. The ARIA kaolinite file had a format I could not parse and was ignored.

### e2. Values at 2, 3, 5, 8 µm (n / k)

| Material, dataset (specimen; coverage) | 2 µm | 3 µm | 5 µm | 8 µm | Notes |
|---|---|---|---|---|---|
| SiC, Larruquert 2011 (sputtered amorphous film, 2.98 g/cm³; 0.006–131.7 µm) | 3.152 / 0.0149 | 3.108 / 0.0083 | 3.038 / 0.0211 | 2.864 / 0.123 | also 1 µm 3.26 / 0.095; 10 µm 2.709 / 0.405. Amorphous film: n is ~0.6 higher than crystalline SiC; not representative of α-SiC powder |
| 4H-SiC, Wang 2013 (crystal; 0.405–5 µm; n only) | 2.554 | 2.529 | 2.444 | — | use for crystalline n below 5 µm |
| TiO2, Kischkat 2012 (sputtered film; 1.54–14.29 µm) | 2.411 / 1.7e-4 | 2.368 / 5.4e-4 | 2.24 / 3.2e-3 | 1.867 / 0.031 | 10 µm 1.388 / 0.142 |
| TiO2, Siefke 2016 (ALD film; 0.12–125 µm) | 2.265 | 2.229 | 2.119 / 1.9e-5 | 1.817 / 0.013 | |
| TiO2, Franta 2015 (film) | 2.191 | 2.157 | 2.051 / 1.1e-3 | 1.737 / 0.035 | |
| Rutile crystal, Bond 1965 (0.45–2.4 µm; n only) | n_o 2.424; n_e 2.67 | — | — | — | 1 µm: n_o 2.488, n_e 2.743. Devore 1951 covers 0.43–1.53 µm |
| Rutile, Zeidler et al. 2011, ARIA, o-ray (0.466–36.2 µm) | 2.446 / 3.8e-4 | 2.41 / 5.8e-4 | 2.304 / 1.1e-3 | 2.01 / 0.015 | 10 µm 1.468 / 0.084. **Best rutile dataset for 1–15 µm** |
| Rutile, Zeidler et al. 2011, ARIA, e-ray | 2.706 / 3.5e-4 | 2.677 / 1.1e-3 | 2.534 / 9.8e-4 | 2.141 / 0.011 | 10 µm 1.68 / 0.047 |
| Anatase, Zeidler et al. 2011, ARIA, o-ray (from 2 µm) | 2.381 / 1.8e-4 | 2.340 / 6.3e-4 | 2.205 / 3.2e-3 | 1.812 / 0.018 | |
| Anatase, Zeidler et al. 2011, ARIA, e-ray | 2.301 / 3.5e-3 | 2.277 / 5.7e-3 | 2.191 / 0.012 | 1.949 / 0.034 | |
| Hematite, Querry 1985, o-ray (0.21–90.9 µm) | 2.665 / 0.031 | 2.65 / 0.032 | 2.587 / 0.031 | 2.409 / 0.036 | |
| Hematite, Querry 1985, e-ray (0.21–55.6 µm) | 2.432 / 0.041 | 2.413 / 0.039 | 2.38 / 0.056 | 2.262 / 0.040 | |
| Hematite, Triaud 2005, ARIA | 2.6 / 0.047 | 2.571 / 0.031 | 2.506 / 0.020 | 2.338 / 0.017 | |
| Hematite, Longtin 1988, ARIA | 2.61 / ~1e-5 | 2.61 / ~1e-5 | — | — | **k disagrees with Querry and Triaud by about three orders of magnitude.** n is consistent. Hematite k in 2–5 µm is poorly known; Mie absorption results for hematite are correspondingly uncertain (scattering results are not) |
| Magnetite, Querry 1985 (0.21–55.6 µm) | 2.545 / 1.08 | 2.991 / 1.19 | 3.388 / 1.23 | 3.574 / 1.33 | strong broadband absorber; converts to hematite in air (section d3) |
| Wüstite FeO, Henning 1995, ARIA | 2.701 / 0.46 | 2.749 / 0.27 | 2.708 / 0.153 | 2.597 / 0.108 | not stable in air; for reference |
| a-SiO2, Franta 2016 (fused-silica plate; 0.025–125 µm) | 1.438 / 1.3e-8 | 1.42 / 8.9e-6 | 1.339 / 4.8e-3 | 0.380 / 0.366 | 10 µm 2.527 / 0.083. A 300 °C dataset also exists (`Franta-300C.yml`) |
| a-SiO2, Kischkat 2012 (film) | 1.438 / 4e-5 | 1.42 / 1.4e-4 | 1.347 / 7.6e-4 | 0.514 / 0.273 | film k at 2–3 µm is higher than bulk (OH, defects) |
| a-SiO2, Popova 1972 (7–50 µm) | — | — | — | 0.387 / 0.334 | 10 µm 2.551 / 0.393 |
| a-SiO2, Malitson 1965 (0.21–6.7 µm; n only) | 1.4381 | 1.4192 | 1.3405 | — | |
| Al2O3 sapphire, Querry 1985, o-ray (0.21–55.6 µm) | 1.739 / 0.018 | 1.717 / 0.021 | 1.628 / 0.032 | 1.345 / 0.056 | k at 2–5 µm looks far too high for sapphire (compare Kischkat); treat these k as upper-limit artefacts of the reflectance method |
| Al2O3, Kischkat 2012 (film) | 1.615 / 1.8e-4 | 1.595 / 6.7e-4 | 1.524 / 3.9e-3 | 1.286 / 0.035 | |
| Al2O3 sapphire, Malitson, o-ray (0.2–5 µm; n only) | 1.7377 | 1.7122 | 1.6240 | — | |
| Corundum, Zeidler et al. 2013, ARIA (from 6.67 µm; 300 / 551 / 738 / 928 K) | — | — | — | 1.33 / 0.021 (300 K); 1.357 / 0.042 (928 K) | one of the few temperature-dependent sets: k doubles from 300 to 928 K at 8 µm |
| MgO, Synowicki & Tiwald 2004 (0.13–33 µm) | 1.707 / 8.7e-6 | 1.69 / 3.1e-5 | 1.636 / 1.6e-4 | 1.48 / 9.7e-4 | Stephens (n only) also available |
| Cubic ZrO2, Synowicki (0.13–33 µm) | 2.099 | 2.078 | 2.011 / 5.6e-6 | 1.822 / 3.8e-3 | pure scatterer through 8 µm |
| YSZ, Wood & Nassau 1982 (0.361–5.135 µm; n only) | 2.1016 | 2.0799 | 2.0125 | — | |
| B4C, Larruquert 2012 (film; to 21.5 µm) | 3.199 / 0.054 | 3.157 / 0.024 | 3.114 / 0.021 | 3.031 / 0.028 | thin film; B4C oxidation in air is a known concern but was not sourced in this session |
| Kaolinite, Querry 1987 (pressed pellet; 2.5–200 µm) | — | 1.374 / 0.039 | 1.355 / 0.066 | 1.076 / 0.096 | 10 µm 2.76 / 0.845. Kaolinite dehydroxylates on firing (general knowledge, not sourced in this session), so these room-temperature constants should not be assumed for fired material |

Not found in any opened database: ilmenite, zircon, K2Ti6O13, Cr2O3, Mn oxides, mica, fired (meta)kaolin. Zircon n ≈ 1.92–2.0 (visible, D32) is the only figure.

Temperature dependence: nearly all of the above are room-temperature data. Only `SiO2/nk/Franta-300C.yml` and the ARIA corundum set (to 928 K) are elevated-temperature. Using 300 K constants in a 1089 K Mie model is an unquantified approximation (phonon-band edges broaden and shift to longer wavelength; k in the transparent window rises).

### e3. Crystalline SiC Lorentz-oscillator parameters — verification of ε∞ = 6.7, TO = 793 cm⁻¹, LO = 969 cm⁻¹, damping 4.76 cm⁻¹

Model form (standard single-oscillator expression, written from general knowledge and not copied from a source): ε(ν) = ε∞ · (1 + (ν_LO² − ν_TO²) / (ν_TO² − ν² − iΓν)).

What the opened sources say:

| Parameter set | ν_TO (cm⁻¹) | ν_LO (cm⁻¹) | Damping (cm⁻¹) | ε∞ or strength | Source |
|---|---|---|---|---|---|
| Bohren & Huffman (1983) α-SiC, as quoted by Pitman et al. | 793 | 969.2 | Γ = 4.7 | not restated in the passage read | D36 |
| Spitzer et al. (1959) 6H-SiC, E ⊥ c, as quoted by Pitman et al. | 793.9 | — | FWHM 4.8 | oscillator strength f = 3.30 | D36 |
| Pitman et al. (2008) own fits, α-SiC E ⊥ c | 797.5 | ≈ 970 | FWHM 4.0–6.0 | f = 3.3–3.45; n_o = 2.55 in the IR | D36 |
| Pitman et al., α-SiC E ∥ c | 787.8 | 968.9 | — | — | D36 |
| Pitman et al., β-SiC (3C) | 797.5 | 975 | FWHM 6.0 | f = 3.5 | D36 |
| Mutschke et al. (1999) Table 1, 3C | 795.9 | 972.3 | 1–3 for good crystals; ~5–10 for less perfect ones | ε∞ = 6.49 | D37 |
| Mutschke et al., 6H | E1(TO) 797.0; A1(TO) 788.1 | E1(LO) 969.9; A1(LO) 965.3 | same | ε∞⊥ = 6.56; ε∞∥ = 6.72 | D37 |
| Mutschke et al., 15R | — | — | — | ε∞ = 6.53 / 6.70 | D37 |
| Mutschke et al., 4H | 796.6 / 783.6 | 968.7 / 964.2 | — | ε∞ = 6.56 / 6.78 | D37 |

Verdict:

- **TO = 793 cm⁻¹ and LO = 969 cm⁻¹: verified** as the Bohren & Huffman / Spitzer-era values (D36 quotes 793 and 969.2). Pitman et al. state that the older IR analyses carry a ~4 cm⁻¹ systematic error; modern values for E ⊥ c are ≈ 797 and ≈ 970 cm⁻¹.
- **Damping: verified as 4.7 cm⁻¹** (Bohren & Huffman via D36) and 4.8 cm⁻¹ FWHM (Spitzer via D36). The exact figure 4.76 was not seen in any opened text; it is consistent to two significant figures. Bohren & Huffman's book was not opened.
- **ε∞ = 6.7: not stated explicitly for that parameter set in the text I read**, but consistent: (i) Mutschke gives ε∞∥(6H) = 6.72 and ε∞⊥ = 6.56; (ii) DERIVED cross-check via Lyddane–Sachs–Teller: f = ε∞·((ν_LO/ν_TO)² − 1), so f = 3.30 with 969.2 and 793 gives ε∞ = 3.30/0.4938 ≈ 6.68. For the ordinary ray, which dominates a randomly oriented powder (weight 2/3), ε∞ ≈ 6.5–6.56 (n ≈ 2.55–2.56) is the better-supported value; using 6.7 overstates n by ~1.5 %, immaterial for Mie screening.
- The damping constant matters more than the other three for the model's absorption in the 2–8 µm window: the single-oscillator model with Γ ≈ 5 cm⁻¹ gives very small k below 8 µm (pure scattering), whereas real SiC powders (black/green, doped, defective) absorb through free carriers and impurities. Mutschke notes damping of 5–10 cm⁻¹ for less perfect crystals. The single-oscillator model therefore gives a **lower bound on absorption** for commercial SiC grit; no opened source gave measured k for commercial black SiC at 2–5 µm.

---

## (f) Search queries used

Executed (WebSearch, standard mode):

1. specific extinction coefficient opacified fumed silica SiC TiO2 Rosseland mean m2/kg temperature measured FTIR
2. Kuhn Fricke Caps "infrared-optical properties" opacified silica aerogel powders specific extinction optimum particle size
3. Mironov fiber-reinforced fumed silica opacified SiC zirconia titania scattering absorption coefficients thermal conductivity 373-1173 K Rosseland
4. Feng fumed silica SiC opacifier composite thermal conductivity high temperature specific extinction coefficient particle size 3 µm content 25%
5. Caps Fricke "Thermal conductivity of opacified powder filler materials for vacuum insulations" specific extinction fumed silica
6. Zhao Duan Wang "Optical and radiative properties of infrared opacifier particles loaded in silica aerogels" optimal diameter SiC TiO2 ZrO2 temperature Rosseland
7. Feng Chen Zhang "fumed silica" SiC "specific extinction" 52.7 58.8 m2/kg thermal insulating composites high temperature
8. Swimm Reichenauer Vidi Ebert "gas pressure dependence" heat transport porous solids coupling effect aerogel Kaganer
9. Sonnick precipitated silica opacifier vacuum insulation panel core "extinction" SiC magnetite graphite titanium dioxide comparison temperature
10. Lian Kondo Naito fumed silica fibrous compact thermal conductivity high temperature SiC opacifier 600 °C W/mK mechanical milling Transactions of JWRI
11. Min-K OR Microtherm thermal conductivity air helium vacuum temperature 800 °C measured ORNL report microporous fumed silica titania opacified radiative contribution
12. "silica fume" OR microsilica infrared extinction coefficient Rosseland thermal insulation powder radiative opacifier measured transmittance
13. SiC powder oxidation kinetics air 800-1200 °C parabolic rate constant particle size fine powder mass gain percent oxidized silica layer thickness
14. ilmenite oxidation in air 700-1000 °C products hematite rutile pseudobrookite temperature kinetics FeTiO3 powder
15. IEA Annex 39 Subtask A vacuum insulation panels fumed silica "specific extinction" radiative conductivity SiC opacifier pore size p1/2 report pdf
16. Lemmon Jacobsen 2004 "Viscosity and thermal conductivity equations for nitrogen, oxygen, argon, and air" pdf nist thermal conductivity of air 1000 K 0.0667 W/mK table
17. microporous insulation opacifier silicon carbide oxidation above 1000 °C loses opacifying effect titanium dioxide rutile zirconium silicate preferred high temperature patent "infrared opacifier" particle size
18. microporous fumed silica board thermal conductivity contributions radiation solid gas 800 °C fraction radiative opacified model measurement guarded hot plate 1000 °C
19. thermal accommodation coefficient air nitrogen on silica aerogel fumed silica high temperature Kaganer beta 1.63 pore diameter mercury porosimetry microporous insulation board
20. oxidation of SiC particles in air silica layer thickness nm 1000 °C 1100 °C hours "oxidation degree" OR "weight gain" micron powder 3 µm SiCp preoxidation kinetics parabolic open access
21. fumed silica compact SiC opacifier repeated heating oxidation of SiC increased thermal conductivity radiation Lian Kondo Naito Journal of Asian Ceramic Societies 2017
22. magnetite oxidation to hematite in air temperature range 200-600 °C maghemite powder thermogravimetry Fe3O4 opacifier insulation stability
23. microporous insulation electrically conductive opacifier silicon carbide iron oxide heating element contact short circuit "electrically" radiant heater microporous titanium dioxide opacifier patent
24. Promat Microtherm microporous board datasheet thermal conductivity mean temperature 800 °C W/mK density 1000 grade opacifier composition SiO2 SiC

Planned but NOT executed (session web-search budget exhausted): zircon dissociation temperature; aerogel solid-conduction density exponent (primary source); Fe2O3–SiO2–alkali fluxing / eutectic temperatures; anatase→rutile primary source. No workaround (search engines via curl, proxies, archives) was used.

Direct fetches of known URLs (no search): refractiveindex.info / GitHub YAML files, ARIA archive, arXiv 0803.1210 and astro-ph/9903031, NIST/OSTI/ORNL/NASA report PDFs, KIT repository PDFs, PMC articles, Google Patents pages, OpenAlex API (bibliographic metadata only).

---

## (g) Inaccessible sources and open gaps

### g1. Sources identified but not opened (numbers from them appear above only as SECONDARY or SNIPPET)

| Source | Why it matters | Obstacle |
|---|---|---|
| Feng, Chen, Zhang et al. 2010, J. Non-Cryst. Solids 356:480 (fumed silica + SiC/BN/ZrSiO4/K-hexatitanate) | The primary measured spectral specific-extinction data for opacified fumed silica | ScienceDirect 403; peeref login wall |
| Zhao, Duan, Wang et al. 2013, Int. J. Therm. Sci. 70:54 (opacifier optical/radiative properties) | Optimum diameters by Mie for SiC, TiO2, ZrO2, carbon black | paywall |
| Wang et al. 2013, J. Non-Cryst. Solids 375:31 | k_rad vs SiC diameter to 1300 K | paywall |
| Kuhn, Gleissner, Arduini-Schuster, Korder, Fricke 1995, J. Non-Cryst. Solids 186:291 | Measured albedo and extinction of opacified aerogel powders | paywall |
| Caps & Fricke 2000, Int. J. Thermophys. 21:445 | Opacified powder fillers: measured specific extinction | Springer bot challenge (not bypassed) |
| Swimm et al. 2009, Int. J. Thermophys. 30:1329; Swimm et al. 2017 papers | Original coupling-effect measurements | Springer bot challenge |
| Davraz et al. 2020, J. Therm. Anal. Calorim. 142:1377 | Opacifier comparison in fumed-silica VIP cores | Springer |
| Mironov et al. 2021, Int. J. Heat Mass Transfer 181:122022; J. Eng. Phys. Thermophys. 94:1600 | Scattering/absorption coefficients of opacified fumed silica at 373–1173 K — closest match to the brief | paywall |
| Hrubesh & Pekala 1994 | Aerogel specific extinction 22.7 / 84.2 m²/kg | not located open |
| Caps et al. 2001, High Temp.–High Press. 33:151 (full text) | SiC-opacified boards, evacuated, to 300 °C | abstract only |
| Lian et al. 2017, J. Asian Ceram. Soc. | Journal version of D03 | doaj 403 (dissertation used instead) |
| J-STAGE Data dataset 22030787 | Underlying data for D25 | 403 |
| Brunel University theses/papers on perlite / fumed silica / SiC VIP cores | Possible extinction data for perlite and cheap fillers | bura.brunel.ac.uk connection reset |
| core.ac.uk PDFs 71145239, 188257287, 109992421 | candidate open copies | 403 |
| Querry 1985 report (DTIC) | Primary source for hematite / magnetite / sapphire n,k | 403 (values taken from refractiveindex.info transcription) |
| Jena optical-constants database (OCDB) | SiC, oxides n,k | old URLs redirect to a generic page |
| bvbvf1.bib-bvb.de; vufind-test.katalog.k.utb.cz | catalogue copies | hosts not reachable from this session's network |
| katalog.lib.cas.cz | catalogue copy | bot wall |
| pubs.rsc.org | RSC article HTML | 403 (PMC copy used) |
| uvadoc PDF | candidate thesis | returned HTML, not the PDF |
| Kadoya, Matsunaga, Nagashima 1985, J. Phys. Chem. Ref. Data (air transport properties), https://srd.nist.gov/JPCRD/jpcrd283.pdf | Independent check of air k(T) | downloaded; scanned image PDF, not read |
| US patent image PDFs | — | Google Patents text used instead |
| Bohren & Huffman 1983, Absorption and Scattering of Light by Small Particles | Original SiC oscillator parameters | book not opened; values via D36 |

### g2. Open gaps after this branch

1. No directly measured Rosseland-mean specific extinction for opacified fumed silica (or any cheap silica) at 1000–1300 K. Best available: e ≈ 50 m²/kg (DERIVED from GHP fits to 733 K and FTIR at ~300 K weighting) and ≈ 100 m²/kg (DERIVED, one lab). Mironov 2021 probably has it; not accessible.
2. No IR extinction data for silica fume, diatomite, perlite, vermiculite, mica or mineral fibre (item 2 of the brief).
3. No n,k for ilmenite (or its oxidation products pseudobrookite / pseudorutile), zircon, K2Ti6O13, Cr2O3, Mn oxides. Ilmenite cannot be Mie-modelled from sourced constants; its performance rests on the NIST board measurement.
4. Hematite k at 2–5 µm is uncertain by orders of magnitude between datasets.
5. Optical constants are room-temperature; no SiC or rutile data at ~1100 K.
6. Coupling factor f and accommodation coefficient are room-temperature fits; no high-temperature values.
7. No measured three-way (gas / solid / radiation) split at 800–1000 °C; no measured optimum density at 816 °C (only an extrapolated correlation trend).
8. Long-duration SiC oxidation in air at 800–1000 °C for 2–5 µm powder inside a silica matrix; effect on e over time.
9. Fe-oxide + silica + alkali fluxing; electrical resistivity of opacified boards at temperature; zircon dissociation temperature.
10. D02 hot-wire values disagree by a factor of 2–4 with guarded-hot-plate and vendor data for similar compositions; absolute k from hot-wire on these anisotropic pressed compacts should not be compared with GHP targets.
11. Items reconstructed from garbled PDF text (β expression in D10; signs in D09 Eq. 16) and the OCR-read Microtherm 20 CR composition in D22 need re-reading from a clean copy before being used quantitatively.

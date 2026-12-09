# A — Benchmark thermal-conductivity data for existing insulations

Branch A (literature worker), compiled 2026-12-08. Purpose: measured / vendor k(T) data to calibrate and
validate the heat-transfer model against the project target k < 0.08 W/(m·K) at 816 °C **mean** temperature in air.

Machine-readable companion: `A_benchmarks.csv` (279 k data points, same source IDs).

**Evidence rules applied.** Every number below was read from a document that was actually opened in this
session (PDF downloaded and text-extracted, or HTML/API record fetched). Nothing is filled in from memory.
"Vendor" = manufacturer datasheet claim (not independently verified). "Abstract only" = full text was
not accessible, so composition/method/temperature basis could not be checked. Temperature basis is recorded
as printed; "unstated" means the document does not say mean vs hot-face.

Unit conversion used where the source gives only imperial units: 1 Btu·in/(h·ft²·°F) = 0.1442 W/(m·K).

---

## (a) Source table

| ID | Title / document | Author / vendor | Year | URL / DOI | Evidence type | Access status |
|---|---|---|---|---|---|---|
| A01 | FREEFLOW-1000R Technical Data Sheet (EN) | Promat / Etex (Microtherm N.V.) | 2018-12 | https://www.promat.com/siteassets/industry/downloads/technical-data-sheets-tds/microporous/eng/promat-freeflow-1000r-product-data-sheet.pdf | vendor datasheet | opened, full |
| A02 | FREEFLOW-1000X Technical Data Sheet (EN) | Promat / Etex | 2018-12 | https://www.promat.com/siteassets/industry/downloads/technical-data-sheets-tds/microporous/eng/promat-freeflow-1000x-product-data-sheet.pdf | vendor datasheet | opened, full |
| A03 | MICROTHERM FREEFLOW-1000X data sheet (USA) | Promat Inc. | 2017-09 | https://www.promat.com/siteassets/industry/downloads/technical-data-sheets-tds/microporous/usa/promat-microtherm-freeflow-1000x-product-data-sheet-usa.pdf | vendor datasheet | opened, full |
| A04 | MICROTHERM FREEFLOW-1000R data sheet (USA) | Promat Inc. | 2017-09 | https://www.promat.com/siteassets/industry/downloads/technical-data-sheets-tds/microporous/usa/promat-microtherm-freeflow-1000r-product-data-sheet-usa.pdf | vendor datasheet | opened, full (same values as A01) |
| A05 | WDS Granulate Product Data Sheet, code MP.07 | Morgan Advanced Materials – Thermal Ceramics | 22 Jul 2025 | https://www.morganthermalceramics.com/media/7553/wdsgranulate_eng.pdf (identical copy: https://www.murugappamorgan.com/media/7553/wdsgranulate_eng.pdf) | vendor datasheet | opened, full |
| A06 | MICROTHERM PANEL Technical Data Sheet (-1000R / -1000R HY / -1200) | Promat / Etex | 2017-09 (US edition 2021-05, same values) | https://media.promat.com/pi508572/original/56803440/microtherm-panel_tds_en.pdf ; https://media.promat.com/pi508573/original/75705563/microtherm-panel_tds_en_us.pdf | vendor datasheet | opened, full |
| A07 | MICROTHERM SLATTED Technical Data Sheet | Promat / Etex | 2017-09 | https://media.promat.com/pi505952/original/14771687/microtherm-slatted_tds_en.pdf | vendor datasheet | opened, full |
| A08 | PROMALIGHT-1000X HD Technical Data Sheet | Promat GmbH | 2016-10 | https://www.promat.com/siteassets/industry/downloads/technical-data-sheets-tds/microporous/eng/promat-promalight-1000x-hd-product-data-sheet.pdf | vendor datasheet | opened, full |
| A09 | PROMALIGHT Technical Data Sheet (-1000X / -1000R / -1200) | Promat / Etex | 2018-04 | https://media.promat.com/pi508586/original/18017477/promalight_tds_en.pdf | vendor datasheet | opened, full |
| A10 | MICROTHERM MPS data sheet (USA) | Promat Inc. | 2017-11 | https://www.promat.com/siteassets/industry/downloads/technical-data-sheets-tds/microporous/usa/promat-microtherm-mps-product-data-sheet-usa.pdf | vendor datasheet | opened, full |
| A11 | AEROGUARD Technical Data Sheet (5 densities) | Promat / Etex | 2023-06 (older 2017-09 edition has 4 densities, same values) | https://media.promat.com/doc_217264_cz/original/-938366358/pd42422.pdf?market=cz ; https://www.promat.com/siteassets/industry/downloads/technical-data-sheets-tds/microporous/eng/promat-aeroguard-product-data-sheet.pdf | vendor datasheet | opened, full |
| A12 | Safety Data Sheet "1000X and related products" (PROMALIGHT-1000X, MICROTHERM PANEL 1000X, PROMAGUARD, AEROGUARD-1000X …) | Promat | 11 Oct 2017 | https://media.promat.com/pi11867/original/-272914817/promat-sds--1000x--related-products-en-us.pdf | vendor SDS (composition ranges) | opened, full |
| A13 | SDS GRADE 1000R (EN v1.5) and SDS GRADE 1000X (EN-US v1.6, rev. 11/09/2021) | Promat / Etex | 2021 (1000X); 1000R date not captured | https://media.promat.com/pi509073/original/-98155293/grade-1000r-en-v1.5.pdf ; https://media.promat.com/pi509083/original/668019257/grade-1000x-en-us-v1.6.pdf | vendor SDS (components named, no %) | opened, full |
| A14 | WDS Ultra Board Product Data Sheet, MP.13 | Morgan Thermal Ceramics | 20 Jun 2025 | https://www.morganthermalceramics.com/media/7563/wdsultraboard_eng.pdf | vendor datasheet | opened, full |
| A15 | WDS Shape Product Data Sheet, MP.14 | Morgan Thermal Ceramics | 03 Jul 2025 | https://morganthermalceramics.com/media/qblpt1ar/wdsshape_eng.pdf | vendor datasheet | opened, full |
| A16 | WDS Flexipor Product Data Sheet, MP.23 | Morgan Thermal Ceramics | 24 Jun 2026 | https://www.morganthermalceramics.com/media/7552/wdsflexipor_eng.pdf | vendor datasheet | opened, full |
| A17 | WDS Nextra Board Product Data Sheet, MP.10 | Morgan Thermal Ceramics | 20 Jun 2025 | https://www.murugappamorgan.com/media/fltbnz2s/wdsnextraboard_eng.pdf | vendor datasheet | opened, full |
| A18 | Safety Data Sheet No. 725, "WDS Ultra H" | Morgan Advanced Materials Industries (UAE) | first issue 29 Jun 2021, rev. 26 Feb 2025 | https://morganthermalceramics.com/media/oefpwtnl/725-ghs-uae.pdf | vendor SDS (composition ranges) | opened, full |
| A19 | Min-K Molded Microporous Boards and Shapes, datasheet 6-14-125 | Morgan Thermal Ceramics | 02/2016 | https://www.morganthermalceramics.com/media/2970/min-k_molded_microporous_boards_and_shapes.pdf | vendor datasheet | opened, full |
| A20 | Flexible Min-K Product Data Sheet, MP.22 | Morgan Thermal Ceramics | 28 Jul 2026 | https://www.morganthermalceramics.com/media/5e1juyni/min-k-flexible_eng.pdf | vendor datasheet | opened, full |
| A21 | Excelblok microporous insulation data sheet, Form E-1001 | Thermo Dyne Corp. (Excelfrax family, later Unifrax/Alkegen) | 4/2002 | https://www.militarysystems-tech.com/sites/militarysystems/files/supplier_docs//Excelblok-DataSheet.pdf | vendor datasheet (old, third-party host) | opened, full |
| A22 | Excelflex microporous insulation data sheet, Form E-1000 | Thermo Dyne Corp. | 7/2001 | https://www.militarysystems-tech.com/sites/militarysystems/files/supplier_docs//Excelflex-DataSheet.pdf | vendor datasheet (old, third-party host) | opened, full |
| A23 | K Insulating Firebrick Series Product Data Sheet, BR.02 | Morgan Thermal Ceramics | 01 Jan 2025 | https://www.morganthermalceramics.com/media/9429/k-ifb-series_eng.pdf | vendor datasheet | opened, full |
| A24 | JM Insulating Firebrick Series Product Data Sheet, BR.05 | Morgan Thermal Ceramics | 01 Jan 2025 | https://www.murugappamorgan.com/media/9428/jm-ifb-series_eng.pdf | vendor datasheet | opened, full |
| A25 | K-23, TC-23, IFB 23 Tile, K-25 datasheet 1-14-3 | Morgan Thermal Ceramics (US) | 01/2013 | https://cdn.shopify.com/s/files/1/1023/7667/files/Morgan_Thermal_Ceramics_K-23_IFB.pdf | vendor datasheet (reseller-hosted) | opened, full |
| A26 | Superwool Plus Blanket Product Data Sheet, BL.01 | Morgan Thermal Ceramics | 18 Apr 2025 | https://morganthermalceramics.com/media/5855/3-superwool-plus-blanket.pdf | vendor datasheet | opened, full |
| A27 | Cerablanket / Cerachem Blankets Product Data Sheet, BL.03 | Morgan Thermal Ceramics | 01 Jan 2025 | https://www.morganthermalceramics.com/media/3993/cerablanket_cerchem-blankets_eng.pdf | vendor datasheet | opened, full |
| A28 | Kaowool Blankets datasheet 5-14-205 | Morgan Thermal Ceramics (US) | 07/2018 | https://www.morganadvancedmaterials.com/media/2975/5-14-205_kaowoolblankets_072018.pdf | vendor datasheet | opened, full |
| A29 | Inorganic Boards (I-2300 / I-2600 / I-2800 / I-A5) Product Data Sheet, SH.06 | Morgan Thermal Ceramics | 01 Jan 2025 | https://www.morganthermalceramics.com/media/2939/inorganic-i-boards_eng.pdf | vendor datasheet | opened, full |
| A30 | PROMASIL-1000, -1000P, -1100 Technical Data Sheet | Promat / Etex | 2017-11 | https://media.promat.com/doc_682552_us/original/1850243040/promat-data-sheet--promasil-en-us.pdf?market=us (older copy with identical k: https://www.distriplac.com/media/catalog/product/3/1/31099313375.pdf) | vendor datasheet | opened, full |
| A31 | PROMASIL-1000L, -1100 SUPER Technical Data Sheet | Promat / Etex | 2017-09 | https://media.promat.com/pd36061/original/1067776668/promasil-1000l--1100-super_tds_en.pdf | vendor datasheet | opened, full |
| A32 | SKAMOL SUPER calcium silicate boards: SUPER-ISOL · SUPER-1100 E | Skamol A/S | June 2012 | https://www.stroimdom.com.ua/applications/core/interface/file/attachment.php?id=170560 | vendor datasheet (third-party host) | opened, full |
| A33 | SkamoCeramic Hipor data sheet (product name taken from PDF title metadata "SkamoCeramic Hipor - Industry (UK)"; the name is an image in the page body) | Skamol Group | rev. 7.12.2023 | https://storage.mtender.gov.md/get/841cdecb-34d5-4c6e-b05b-2f8c0013889b-1747378282730 | vendor datasheet (hosted in a public-tender archive) | opened, full |
| A34 | Vermiculite "Boards SF (1100 °C)" technical specification | Techno-Physik Engineering GmbH | 11/2019 | https://www.nakedwhiz.com/cvsfb/vermiculiteds.pdf | vendor datasheet (third-party host) | opened, full |
| A35 | Sproule WR-1200 Perlite Pipe & Block Insulation data sheet, IND-200 | Johns Manville | 04/10/2025 | https://www.jm.com/content/dam/jm/global/en/industrial-insulation/perlite/sproule-wr-1200/JM_IND_Sproule_WR_1200_DS.pdf | vendor datasheet | opened, full |
| A36 | High Temperature Applications for Perlite in the Steel and Foundry Industries | Perlite Institute | © 2023 (older text edition 2018) | https://www.perlite.org/wp-content/uploads/2023/12/HighTemp-Applications-Steel-Foundry.pdf ; https://www.perlite.org/wp-content/uploads/2018/03/high-temp-apps-foundry-industries.pdf | trade-association brochure; **graph digitized by me** | opened, full |
| A37 | Pyrogel XTE Product Data Sheet v4.2 | Aspen Aerogels | 2021 (URL date) | https://www.aerogel.com/wp-content/uploads/2021/06/Pyrogel-XTE-Datasheet-English-v4.2.pdf | vendor datasheet | opened, full |
| A38 | Synthesis of white cement bonded porous fumed silica-based composite for thermal insulation with low thermal conductivity via a facile cast-in-place approach. *Constr. Build. Mater.* 206, 620–629 | Yi Luo, Yonggang Jiang, Junzong Feng, Jian Feng | 2019 | doi:10.1016/j.conbuildmat.2019.02.032 | peer-reviewed paper, measured | **abstract only** (Crossref metadata + Semantic Scholar abstract record); full text paywalled |
| A39 | Effects of SiC Particle Size and Inorganic Binder on Heat Insulation of Fumed Silica-based Heat Insulation Plates. *J. Korean Ceram. Soc.* 53(4), 386–392 | Hye Youn Jo, Su Jung Oh, Mi Na Kim, Hyung Mi Lim, Seung-Ho Lee (KICET) | 2016 | doi:10.4191/kcers.2016.53.4.386 ; https://koreascience.kr/article/JAKO201625058597713.pdf | peer-reviewed paper, measured (GHP) | opened, full text (open access) |
| A40 | Structure Control and Characterization of Nanoporous Materials Prepared by Mechanical Method (doctoral dissertation, Osaka University) | Lian Tseng-Wen (連 増文) | 2018 | doi:10.18910/69572 ; https://ir.library.osaka-u.ac.jp/repo/ouka/all/69572/29763_Dissertation.pdf | dissertation, measured | opened, full text (open access); Chapter 2 extracted |
| A41 | Micro-nano scale heat transfer mechanisms for fumed silica based thermal insulating composite. *Int. Commun. Heat Mass Transf.* | Feng Jinpeng, Meng Liu, Shao-Jian Ma, Jin-Lin Yang, Wei Mo, Su Xiujuan | 2020 | doi:10.1016/j.icheatmasstransfer.2019.104392 | peer-reviewed paper, measured (GHP) + model | **abstract only** (Semantic Scholar record) |
| A42 | Experimental Characterization of the Thermal Conductivity and Microstructure of Opacifier-Fiber-Aerogel Composite. *Molecules* 23(9), 2198 | Hu Zhang, Chao Zhang, Wentao Ji, Xian Wang, Yueming Li, Wenquan Tao | 2018 | doi:10.3390/molecules23092198 ; https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6225116/ | peer-reviewed paper, measured (TPS) | opened, full text (open access) |
| A43 | Effect of Ceramic Fibers and SiC Opacifiers on Thermal Conductivities of Fumed Silica-Based Thermal Insulation Media. *J. Korean Ceram. Soc.* 44, 747 | Young-Pil Kwon, Hyuk-Chon Kwon, Sung Park, Jae-Chun Lee | 2007 | doi:10.4191/KCERS.2007.44.1.747 ; https://koreascience.kr/article/JAKO200706717292933.page?lang=en | peer-reviewed paper, measured | **abstract only** (PDF is an image scan with no text layer; no OCR available) |
| A44 | Effect of Al2O3 Powder on Properties of Fumed Silica Thermal Insulating Composites Using Mechanofusion Technique. *Appl. Mech. Mater.* 148–149, 1011 | Lu Han, Lei Yuan, Jia Zhan Liu, Jing Kun Yu | 2012 | doi:10.4028/www.scientific.net/AMM.148-149.1011 | conference-series paper, measured | **abstract only** |
| A45 | Study on Thermal Stability of Nano-Silica Thermal Insulating Composites. *Adv. Mater. Res.* 488–489, 588 | Jin Peng Feng, De Ping Chen, Wen Ni, Shao Jian Ma | 2012 | doi:10.4028/www.scientific.net/AMR.488-489.588 | conference-series paper | **abstract only**; qualitative (no k or shrinkage numbers in abstract) |
| A46 | Fabrication and Thermal Properties of Fumed Silica/Ceramic Wool Inorganic Composites. *J. Korea Academia-Industrial cooperation Soc.* 15, 4007 | WonSool Ahn | 2014 | doi:10.5762/KAIS.2014.15.6.4007 ; https://www.koreascience.or.kr/article/JAKO201421154209939.page?&lang=en | peer-reviewed paper, measured | **abstract only** |
| A47 | A thermal conductivity model for microporous insulations in gaseous environments. *Int. J. Heat Mass Transf.* (Min-K TE1400, TPS in air / He / vacuum) | A. Headley, M. Hileman, A. Robbins, E. Piekos, P. Fleig, A. Martinez, C. Roberts (Sandia) | year not captured | https://digitalcommons.memphis.edu/facpubs/14485 | peer-reviewed paper, measured (independent of vendor) | **abstract only; no numbers in abstract** |
| A48 | Thermal conductivity of thermal-battery insulations (SAND report; Min-K, GHP) | R. A. Guidotti, M. Moss (Sandia) | 1995 | doi:10.2172/102467 ; https://www.osti.gov/biblio/102467 | lab report, measured (independent of vendor) | PDF downloaded but it is an image scan with no text layer — **not read** |
| A49 | Thermal Insulation Performance of SiC-Doped Silica Aerogels under Large Temperature and Air Pressure Differences. *Gels* 8(5), 320 | Sheng-Nan Zhang, Hao-Qiang Pang, Ting-Hui Fan, Qing Ye, Qi-Lin Cai, Xi Wu | 2022 | doi:10.3390/gels8050320 ; https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9141499/ | peer-reviewed paper, measured (large-ΔT effective k) | opened, full text (open access); abstract + conclusions extracted |

---

## (b) Data tables

All k in W/(m·K). "Basis" = temperature basis as printed. Shrinkage / strength / limits are in the notes column
with the same locator as the k table unless stated.

### b1. Opacified microporous silica boards and panels (priority 1)

| Src | Product | ρ kg/m³ | Method (as printed) | Basis | k@200 | k@400 | k@600 | k@800 | Class. T | Shrinkage | Compressive | Composition (datasheet / SDS) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A06 | Microtherm PANEL-1000R | 240 | ISO 8302, ASTM C177 | mean (chart axis "MEAN TEMPERATURE") | 0.023 | 0.026 | 0.031 | 0.039 | 1000 °C | 1-sided 12 h 1000 °C < 0.5 %; full soak 24 h 1000 °C < 3 % | 0.15 MPa (ASTM C165) | "opacified blend of filament reinforced pyrogenic silica" |
| A06 | Microtherm PANEL-1000R HY | 260 | same | mean | 0.023 | 0.026 | 0.031 | 0.039 | 1000 °C | as above | 0.12 MPa | hydrophobic core |
| A06 | Microtherm PANEL-1200 | 400 | same | mean | 0.029 | 0.033 | 0.039 | 0.044 | 1200 °C | 12 h 1-sided 1000 °C < 0.05 %; 24 h 1000 °C < 0.1 %; 24 h 1150 °C < 3 % | 0.36 MPa | alumina based |
| A07 | Microtherm SLATTED-1000R | 240 | same | mean | 0.025 | 0.029 | 0.035 | 0.044 | 1000 °C | < 0.5 % / < 3 % (as panel) | 0.15 MPa | — |
| A09 | Promalight-1000X | 280 | same | mean | 0.023 | 0.026 | 0.030 | 0.036 | 1000 °C | < 0.5 % (12 h 1-sided 1000 °C); < 3 % (24 h full soak 1000 °C) | 0.32 MPa (0.44 with mica) | SiC opacifier; SDS A12: amorphous silica 50–90 %, SiC 10–50 %, Al2O3 0–25 %, silica fibre 0–12 %, fibrous glass 0–12 %, calcium sulphate 0–25 % |
| A08 | Promalight-1000X HD | > 300 | same | mean (rows labelled "@ T mean") | 0.023 | 0.026 | 0.030 | 0.036 | 1000 °C | < 0.5 % / < 3 % | 0.41 MPa | SiC opacifier |
| A09 | Promalight-1000R | 320 | same | mean | 0.022 | 0.024 | 0.029 | 0.034 | 1000 °C | < 0.5 % / < 3 % | 0.32 MPa | "contains no silicon carbide"; SDS A13: amorphous silica, rutile, continuous filament fibre (no %) |
| A09 | Promalight-1200 | 450 | same | mean | 0.029 | 0.033 | 0.039 | 0.044 | 1200 °C | < 0.05 % / < 0.1 % at 1000 °C; < 3 % 24 h 1150 °C | 0.54 MPa | alumina based |
| A10 | Microtherm MPS (pipe shells) | 320 | same | mean | 0.022 | 0.024 | 0.029 | 0.034 | 1000 °C | < 0.5 % / < 3 % | 0.32 MPa | — |
| A14 | WDS Ultra Board | 230 (DIN 66133) | ASTM C177 | unstated | 0.022 | 0.027 | 0.034 | 0.044 | 1000 °C | ASTM C356: 3.8 % (24 h full soak 1000 °C); 0.6 % (12 h single-side) | 0.35 MPa (ASTM C165) | SiO2 75–85 %, SiC 12–20 %, others 3–10 % |
| A17 | WDS Nextra Board | 275 | ASTM C177 | unstated | 0.022 | 0.023 | 0.027 | 0.033 | 1000 °C | 3.0 % (24 h 1000 °C); 0.6 % (12 h single-side) | 0.35 MPa | SiO2 55–75 %, SiC 25–40 %, others 3–10 % |
| A15 | WDS Shape (heat-treated / pre-shrunk) | 325 | ASTM C177 | unstated | 0.025 | 0.031 | 0.037 | 0.042 | 950 °C | 1.7 % (24 h full soak 950 °C); 0.6 % (12 h single-side) | 0.44 MPa at 10 % deformation | SiO2 40–60 %, ZrSiO4 35–55 %, others 0–5 % |
| A16 | WDS Flexipor (flexible sheet) | 375 | ASTM C177 | unstated | 0.022 | 0.027 | 0.034 | 0.046 | 1000 °C | 4.0 % (24 h 1000 °C); 1.0 % (12 h single-side) | 0.85 MPa at 10 % deformation (core) | SiO2 55–75 %, ZrSiO4 20–40 %, others 0–3 % |
| A18 | WDS Ultra H (SDS only, no k) | — | — | — | — | — | — | — | — | — | — | fumed silica 50–70 %, SiC 10–30 %, **calcium silicate 10–30 %**, silica fibre < 10 % (SDS 725, Section 3) |

Promat AEROGUARD density series (A11, p.1; ISO 8302 / ASTM C177; mean temperature; class. 1000 °C; shrinkage
< 0.5 % 12 h 1-sided and < 3 % 24 h full soak at 1000 °C; stitched flexible panel, same core family) —
**the most useful single table for calibrating density dependence of the radiative term:**

| ρ kg/m³ | k@200 | k@400 | k@600 | k@800 | Compressive (ASTM C165) MPa |
|---|---|---|---|---|---|
| 96 | 0.028 | 0.035 | 0.051 | **0.104** | 0.02 |
| 128 | 0.029 | 0.043 | 0.066 | **0.098** | 0.04 |
| 160 | 0.031 | 0.040 | 0.051 | 0.064 | 0.05 |
| 190 | 0.030 | 0.037 | 0.047 | 0.060 | 0.07 |
| 220 | 0.027 | 0.031 | 0.039 | 0.050 | 0.10 |

(Values are printed exactly so; note the 96 and 128 kg/m³ columns are not monotonic at 400–600 °C.)

Min-K molded boards (A19, p.2; nominal 320 kg/m³; method printed as "ASTM C-518"; basis printed as "Mean Temp. (between
hot surface and cold surface)"; linear shrinkage 0.5 % after 4 h at 982 °C):

| Grade | max service | 149 °C | 204 °C | 316 °C | 427 °C | 538 °C | 649 °C | 871 °C | Compressive |
|---|---|---|---|---|---|---|---|---|---|
| Min-K 1302 | 982 °C | 0.030 | 0.032 | 0.033 | 0.036 | 0.039 | 0.053 | – (Btu table: 0.52 Btu·in ≈ 0.075) | 55 psi |
| Min-K TE 1400 | 760 °C | 0.029 | 0.030 | 0.030 | 0.033 | 0.037 | 0.043 | – | 60 psi |
| Min-K TE 1800 | 982 °C | 0.033 | 0.033 | 0.035 | 0.036 | 0.040 | 0.049 | 0.072 | 50 psi |

Flexible Min-K (A20, p.3, ASTM C-177, basis unstated): F182 core, 16 pcf (256 kg/m³): 0.21 / 0.23 / 0.25 / 0.28 / 0.31 /
0.35 / 0.41 Btu·in at 200 / 400 / 600 / 800 / 1000 / 1200 / 1400 °F → 0.030 / 0.033 / 0.036 / 0.040 / 0.045 / 0.050 / 0.059 W/(m·K)
at 93–760 °C. The 1600 °F and 1800 °F rows have only five entries (0.64 0.56 0.50 0.44 0.45 and 0.75 0.66 0.59 0.60 0.61);
column assignment is ambiguous, so they are not in the CSV.

Excelfrax-family (Thermo Dyne, 2001–2002 sheets, ASTM C-177, "Mean Temp"):

| Src | Product | ρ | k values | Notes |
|---|---|---|---|---|
| A21 | Excelblok ST | 320 kg/m³ (20 pcf) | 0.014 @ −17 °C; 0.015 @ 260 °C; 0.017 @ 538 °C; 0.029 @ 816 °C | continuous use 1000 °C; linear shrinkage 0.75 % after 4 h at 982 °C. **Outlier** — 30–45 % below every other microporous datasheet and below the conductivity of still air at 260–538 °C; treat as an unverified old vendor claim, do not calibrate to it. |
| A22 | Excelflex 16 pcf (256 kg/m³), ½ in | 256 | 0.13 / 0.14 / 0.15 / 0.16 / 0.18 Btu·in at 400–1200 °F → 0.019–0.026 W/(m·K) at 204–649 °C | apparent k rises as thickness falls (⅛ in: 0.17–0.24 Btu·in) — facing/contact artefact; same outlier caveat |
| A22 | Excelflex 10 pcf (160 kg/m³), ½ in | 160 | 0.14 / 0.15 / 0.17 / 0.19 / 0.22 Btu·in → 0.020–0.032 W/(m·K) | same |

Not found / not obtained for priority 1: Microtherm "Super G", Unifrax/Alkegen Excelfrax 1800 current sheet, Elmelin Elmtherm,
Silca Silcapor, WDS Ultra Plus, WDS High. No vendor sheet found gives k at 1000 °C for a 1000 °C-class silica board (tables stop at 800 °C).

### b2. Pourable / granular microporous products (priority 2)

| Src | Product | Bulk / tap ρ kg/m³ | Method | Basis | k@200 | k@400 | k@600 | k@800 | Class. T | Shrinkage | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|
| A01, A04 | Promat FREEFLOW-1000R | 220 / 240 | "in-house cylindrical cell test method" | mean (chart axis) | 0.026 | 0.036 | 0.049 | **0.064** | 1000 °C | full soak 24 h 800 °C **< 0.5 %**; 24 h 1000 °C < 3 % | granules 0.3–2.5 mm; "opacified blend of pyrogenic silica"; k requires the specified tap density (fill under vibration); density tolerance ± 40 kg/m³; cp 0.93 / 1.02 / 1.06 / 1.10 kJ/kg·K at 200 / 400 / 600 / 800 °C |
| A02 | Promat FREEFLOW-1000X (EN, 2018-12) | 185 / 240 | same | mean | 0.026 | 0.036 | 0.049 | **0.064** | 1000 °C | same | tolerance ± 30 kg/m³ |
| A03 | Promat FREEFLOW-1000X (USA, 2017-09) | 180 / 210 | same | mean | 0.026 | 0.036 | 0.049 | **0.064** | 1000 °C | same | granules 0.5–2.5 mm; tolerance ± 40 kg/m³ |
| A05 | Morgan WDS Granulate | 150 / 180 | ASTM C 177 | unstated | 0.025 | 0.036 | 0.046 | **0.058** | 1000 °C | "negligible shrinkage" (no number) | SiO2 60–80 %, SiC 20–40 %, others 0–3 %; installed under suction/vibration with up to 10 % mechanical compression; liquids densify the pore structure |

Not found: any commercial *castable / mouldable / sprayable wet-applied* microporous product with a k(T) table.
"PROMAGUARD" appears only as a product name covered by SDS A12; no data sheet with k was opened. WDS Shape (b1) is a
heat-treated machinable board, not a mouldable mass.

### b3. Controls (priority 3)

Insulating firebrick:

| Src | Product | ρ kg/m³ | Method | Basis | k(T) | Other |
|---|---|---|---|---|---|---|
| A23 | Morgan K23 | 513 | ASTM C-182 | unstated (C182) | 0.13 @ 260; 0.17 @ 540; **0.20 @ 815**; 0.24 @ 1100 °C | class. 1315 °C; CCS 1.0 MPa; MOR 0.79 MPa; −0.1 % after 24 h at 1230 °C (ASTM C210) |
| A25 | Morgan K-23 (2013 US sheet) | 497–560 | ASTM C 201 | **mean** (table header) | 0.13 @ 260; 0.16 @ 538; **0.20 @ 815**; 0.24 @ 1093 °C | CCS 1.0 MPa; 0 to −0.1 % at 1232 °C |
| A24 | Morgan JM23 | 480 | ASTM C-182 | unstated (C182) | 0.14 @ 400; 0.16 @ 600; **0.17 @ 800**; 0.19 @ 1000 °C | class. 1260 °C; CCS 1.0 MPa; −0.4 % after 24 h at 1230 °C |
| A23 | Morgan K26 | 657 | ASTM C-182 | unstated | 0.20 @ 260; 0.23 @ 540; 0.26 @ 815; 0.29 @ 1100; 0.31 @ 1370 °C | class. 1430 °C; CCS 1.3 MPa |
| A24 | Morgan JM26 | 800 | ASTM C-182 | unstated | 0.25 @ 400; 0.27 @ 600; 0.30 @ 800; 0.33 @ 1000; 0.33 @ 1100 °C | class. 1430 °C; CCS 1.6 MPa |

Fibre blanket and board (ASTM C201 as printed; basis not labelled on the 2025 Morgan sheets):

| Src | Product | ρ kg/m³ | k@200 | k@400 | k@600 | k@800 | k@1000 | Other |
|---|---|---|---|---|---|---|---|---|
| A27 | Cerablanket (RCF) | 64 | 0.06 | 0.11 | 0.19 | 0.31 | 0.45 | class. 1260 °C |
| A27 | Cerablanket (RCF) | 96 | 0.06 | 0.09 | 0.16 | **0.25** | 0.36 | |
| A27 | Cerablanket (RCF) | 128 | 0.05 | 0.08 | 0.13 | **0.19** | 0.27 | |
| A26 | Superwool Plus (AES) | 96 | 0.05 | 0.09 | 0.14 | **0.21** | 0.30 | class. 1200 °C, continuous 1050 °C |
| A26 | Superwool Plus (AES) | 128 | 0.05 | 0.08 | 0.12 | **0.18** | 0.25 | |
| A26 | Superwool Plus (AES) | 160 | 0.04 | 0.07 | 0.11 | 0.16 | 0.23 | |
| A28 | Kaowool blanket (RCF) | 128 | 0.06 @ 260 °C | 0.12 @ 538 °C | — | **0.21 @ 816 °C** | 0.30 @ 1093 °C | 2018 sheet |
| A29 | I-2300 vacuum-formed board | 272 | 0.069 @ 260 | 0.104 @ 538 | — | **0.148 @ 816** | 0.219 @ 1093 | shrinkage 24 h: 0.3 % @ 816 °C, 1.9 % @ 982 °C; compressive 0.05 MPa @ 5 %; MOR 0.39 MPa |
| A29 | I-2600 vacuum-formed board | 256 | 0.065 @ 260 | 0.097 @ 538 | — | **0.146 @ 816** | 0.215 @ 1093 | compressive 0.13 MPa @ 5 % |

Calcium silicate:

| Src | Product | ρ kg/m³ | Method | Basis | k@200 | k@400 | k@600 | k@800 | Other |
|---|---|---|---|---|---|---|---|---|---|
| A30 | Promasil-1000 | 245 | not stated | mean (chart axis) | 0.075 | 0.105 | 0.145 | 0.175 | class. 1000 °C; CCS > 1.5 MPa; shrinkage 1.3 % (12 h 1000 °C) |
| A30 | Promasil-1000P / -1100 | 285 | not stated | mean | 0.085 | 0.105 | 0.145 | 0.185 | CCS > 2 / > 2.5 MPa |
| A31 | Promasil-1000L | 300 | not stated | mean | 0.081 | 0.099 | 0.126 | 0.163 | CCS > 2.5 MPa; 0.5 % (12 h 1000 °C); SiO2 45–47, CaO 43–45 |
| A31 | Promasil-1100 SUPER (opacified CalSil) | 300 | not stated | mean | 0.075 | 0.084 | 0.101 | **0.125** | class. 1050 °C; CCS > 2.5 MPa; < 2 % (12 h 1050 °C); "others" 9–13 % = opacifiers |
| A32 | Skamol SUPER-ISOL | 225 | ASTM C-182 | mean | 0.08 | 0.10 | 0.12 | **0.14** | max 1000 °C; compressive 2.6 MPa; porosity 91 %; reheat shrinkage 1.0 % (12 h at 950 °C) |
| A32 | Skamol SUPER-1100 E | 245 | ASTM C-182 | mean | 0.08 | 0.10 | 0.12 | **0.14** | max 1100 °C; compressive 2.7 MPa; 1.5 % (12 h at 1050 °C) |

Diatomite, vermiculite, perlite, aerogel blanket:

| Src | Product | ρ kg/m³ | Method | Basis | k(T) | Other |
|---|---|---|---|---|---|---|
| A33 | Skamol Hipor moler (diatomite) brick | 550 | ASTM C-182 | mean | 0.14 @ 200; 0.15 @ 400; 0.16 @ 600; **0.17 @ 800 °C** | max 900 °C; CCS 1.4 MPa; porosity 77 %; reheat shrinkage 1.0 % (12 h 850 °C) |
| A34 | Techno-Physik vermiculite board SF 400 | 400 | not stated | "medium temperature" | 0.14 @ 200; 0.16 @ 400; 0.18 @ 600 °C | class. 1100 °C; CCS 1.5 MPa; shrinkage < 2 % (1100 °C / 12 h) |
| A34 | Techno-Physik vermiculite board SF 450 | 475 | not stated | "medium temperature" | 0.15 @ 200; 0.17 @ 400; 0.19 @ 600 °C | CCS 2.5 MPa |
| A35 | JM Sproule WR-1200 perlite block (flat) | < 240 | ASTM C518 | mean | 0.063 @ 38; 0.069 @ 93; 0.074 @ 149; 0.080 @ 204; 0.087 @ 260; 0.093 @ 316; 0.100 @ 371 °C | max 650 °C; shrinkage < 2 % (24 h at 650 °C); compressive > 482 kPa at 5 %. (Pipe form, ASTM C335: 0.059–0.113 over the same range.) |
| A36 | Expanded perlite loose fill, 46 kg/m³ | 46 | not stated | **unstated** | ≈ 0.07 @ 93; 0.14 @ 316; 0.23 @ 538; 0.36 @ 760; **0.41 @ 816 °C** | **digitized from a chart** — see caveat below |
| A36 | Expanded perlite loose fill, 128 kg/m³ | 128 | not stated | unstated | ≈ 0.05 @ 93; 0.09 @ 316; 0.16 @ 538; 0.24 @ 760; **0.26 @ 816 °C** | digitized |
| A36 | Expanded perlite loose fill, 175 kg/m³ | 175 | not stated | unstated | ≈ 0.06 @ 93; 0.11 @ 316; 0.19 @ 538; 0.30 @ 760; **0.34 @ 816 °C** | digitized |
| A37 | Pyrogel XTE aerogel blanket | 200 | ASTM C177 at 2 psi load | mean | 0.020 @ 0; 0.023 @ 100; 0.028 @ 200; 0.035 @ 300; 0.046 @ 400; 0.064 @ 500; **0.089 @ 600 °C** | max use 650 °C; no data above 600 °C |

Caveat on A36: the brochure chart is a redrawn illustration. I rendered p.2 at 300 dpi and took the pixel-colour centroid of
each curve at the 200 / 600 / 1000 / 1400 / 1500 °F gridlines, scaled on the left (Btu·in/h·ft²·°F) axis. The right-hand
W/(m·K) axis disagrees with the left axis by +0.010 to +0.016 W/(m·K); two left-axis labels are misprinted ("3.80", "1.80");
and the legend order (128 kg/m³ lowest, 175 kg/m³ in the middle) may be swapped. Treat as ± 0.02 W/(m·K), order-of-magnitude
control only. The brochure text says the figure covers "up to 980 °C" and that conductivity "increases appreciably" above that.

Not found (searched, no primary k(T) table opened): loose exfoliated vermiculite at high temperature; loose diatomaceous-earth
powder k(T); perlite board above 371 °C; Skamol V-1100 vermiculite board table; BNZ-23 IFB (not searched).

### b4. Lab-made fumed-silica / aerogel + opacifier compacts (priorities 4 and 5)

Jo et al. 2016 (A39), Table 2 p.388 — dry-pressed plates, fumed silica 312 m²/g (Tokuyama), SiC 4.4 µm, 12 µm chopped glass
fibre (the table header says "Ceramic fiber"), mixed > 2000 rpm, pressed at 20 atm in a 300 × 300 mm mould to ~25 mm, dried
120 °C > 24 h, cut to 250 × 250 mm; guarded hot plate (GHP 456 Titan). Density of these plates is **not reported**. Basis unstated.

| Sample | SiC wt% | fibre wt% | fumed silica wt% | k @ 400 °C | k @ 600 °C |
|---|---|---|---|---|---|
| 1 | 12.67 | 4.67 | 82.67 | 0.028 | 0.026 (as printed; lower than the 400 °C value) |
| 2 | 10.00 | 10.00 | 80.00 | 0.034 | 0.041 |
| 3 | 4.67 | 12.67 | 82.67 | 0.039 | 0.056 |
| 4 | 2.00 | 18.00 | 80.00 | 0.046 | 0.075 |
| 5 | 2.00 | 2.00 | 96.00 | 0.054 | 0.092 |

Same paper: best SiC size for furnace-side surface-temperature tests was 2.2 µm out of 1.3–17.5 µm; phosphate binder kept
insulation while raising strength (abstract). The table is a direct measure of the opacifier effect: 2 → 12.7 wt % SiC cuts
k(600 °C) from 0.092 to 0.026.

Lian 2018 (A40), Chapter 2, dissertation pp. 35–50 — fumed silica : glass fibre : SiC = **60 : 20 : 20 mass %**; Aerosil 300
(300 m²/g, hydrophilic) or Aerosil R812 (250 m²/g, hydrophobic); glass fibre Ø10 µm × 3 mm; SiC 3.3 µm; dry shear-mixed
10 min at 1000 rpm; uniaxially pressed at **2 MPa** to 100 × 150 × 10 mm. k from thermal diffusivity (cyclic heat method) ×
cp (drop calorimetry) × density, 100–600 °C, in air and at ~1 Pa.

| Compact | ρ kg/m³ (SD) | Porosity % | k in air | Fracture strength (3-pt) | A (W·m²/kg·K) | A·ρ (W/m·K) | B (W·kg/m⁴·K⁴) |
|---|---|---|---|---|---|---|---|
| hydrophilic silica | 405 (4.0) | 85.5 | all values < 0.031 from 100 to 600 °C (Fig. 2.3; points not digitized) | 0.30 MPa | 4.3 × 10⁻⁵ | 0.0170 | 2.8 × 10⁻⁹ |
| hydrophobic silica | 395 (3.6) | 85.9 | 0.018 below 300 °C | 0.03 MPa | 2.0 × 10⁻⁵ | 0.0076 | 0.8 × 10⁻⁹ |
| hydrophobic, after 400 °C / 12 h | 384 (6.5) | 86.3 | slightly higher than above | 0.08 MPa | 2.5 × 10⁻⁵ | 0.0096 | 3.1 × 10⁻⁹ |

Fit form used there (Eq. 2.1): λ = A·ρ + B·T³/ρ + λ_gas, with A and B obtained from the vacuum data (Table 2.4). With the
hydrophilic coefficients the radiative term at 600 °C (873 K) is 2.8e-9 × 873³ / 405 ≈ 0.0046 W/(m·K) (my arithmetic from
their coefficients; extrapolating the same form to 816 °C = 1089 K gives ≈ 0.009 — an extrapolation beyond their 600 °C data).

Other lab data points (single values; lower evidential weight):

| Src | Material | ρ kg/m³ | Method / basis | k | Other |
|---|---|---|---|---|---|
| A38 | white-cement-bonded fumed silica + SiC + short glass fibre, cast | not in abstract | not in abstract / **basis unknown** | 0.033 @ 25 °C; 0.038 @ "800 °C" | see (c) lead #4 |
| A41 | dry-molded fumed silica + fibre composite (abstract mentions no opacifier) | not in abstract | guarded hot plate; basis unstated | 0.0205 @ 100 °C; **0.119 @ 500 °C** | abstract's model split: radiative 0.101 of 0.119 at 500 °C — benchmark for an un-opacified compact |
| A42 | silica fibre mat + aerogel + 20 % SiC (commercial sample 2) | 202.0 | TPS (Hot Disk, mica sensor, ÷1.11 correction), N2 at ~100 kPa; isothermal specimen temperature | 0.0357 @ 25 °C; **0.0792 @ 750 °C** | porosity 92.6 %; ± 5 % |
| A42 | silica fibre mat + aerogel + 30 % ZrO2 (sample 8) | 276.4 | same | 0.0975 @ 650 °C | |
| A42 | SiC 30.2 % / fibre 2.7 % / aerogel 67.1 % (cited from their ref. 18, not opened) | 387.1 | as cited | 0.0474 @ 700 °C | secondary citation |
| A43 | fumed silica + SiC + ceramic fibre | not in abstract | not in abstract | 0.171 → 0.121 at ~620 °C as fibre goes 10 → 30 wt %; 0.128 → 0.092 at ~625 °C as SiC mean size goes 31 → 10 µm | abstract only |
| A44 | fumed silica + fibre + nano-Al2O3, mechanofusion | not in abstract | not in abstract / **basis unknown** | 0.0336 @ "1000 °C" | volume shrinkage ≈ 1.1 % after 12 h at 1000 °C; fracture strength 0.26 MPa; abstract only |
| A46 | slurry-cast fumed silica (30 wt %) + ceramic wool + 3 wt % PVA, dried 150 °C | not given for this sample (0.6–0.8 g/cm³ without PVA; "remarkably lower" with PVA) | "K-factor"; basis unstated | ≈ 0.08 @ 500 °C | no thermal cracking above 800 °C; abstract only |
| A49 | SiC-doped silica aerogel composite, 5.84 % SiC, 1 atm | see paper | large-ΔT effective ("correlative") k; cold face 15 °C, ΔT 171–912 K = **hot-face basis** | 0.0365–0.0454 over that ΔT range (0 % SiC: 0.0286–0.0721) | pairing of range ends with ΔT ends is my assumption |

A45 (abstract, qualitative): volume shrinkage of fumed-silica/fibre/opacifier composites is small up to 800 °C, grows with
service time and with silica specific surface area; SiC content has little effect on shrinkage. A search-engine summary (not a
page I opened) additionally attributed to a related paper "5 wt % fumed alumina cut volume shrinkage from 10.49 % to 3.47 % at
1000 °C" — unverified, listed under inaccessible.

### b5. What the benchmarks say at ~800–816 °C mean temperature

| Class | k near 800–816 °C (source) | vs target 0.08 |
|---|---|---|
| Opacified microporous silica board, 230–375 kg/m³ | 0.033–0.046 (A06–A17, vendor) | passes with ~2× margin |
| Microporous granules, tapped 180–240 kg/m³ | 0.058–0.064 (A01–A05, vendor) | passes, margin 20–27 % |
| Low-density microporous flexible, 96–128 kg/m³ | 0.098–0.104 (A11, vendor) | fails — density too low to block radiation |
| Opacified microporous flexible 160–220 kg/m³ | 0.050–0.064 (A11) | passes |
| Aerogel blanket (Pyrogel XTE, 200 kg/m³) | 0.089 already at 600 °C (A37) | fails |
| Opacified CalSil 300 kg/m³ | 0.125 (A31) | fails |
| CalSil 225–300 kg/m³ | 0.14–0.185 (A30–A32) | fails |
| Vacuum-formed fibre board 256–272 kg/m³ | 0.146–0.148 (A29) | fails |
| IFB grade 23 | 0.17–0.20 (A23–A25) | fails |
| Moler brick 550 kg/m³ | 0.17 (A33) | fails |
| Fibre blanket 128 kg/m³ | 0.18–0.21 (A26–A28) | fails |
| Fibre blanket 96 kg/m³ | 0.21–0.25 (A26, A27) | fails |
| Loose perlite 46–175 kg/m³ | ≈ 0.26–0.41 (A36, digitized, basis unstated) | fails by 3–5× |

In the sources opened, the only material class with a stated mean-temperature k below 0.08 at 800 °C is opacified
fumed-silica microporous material at ≥ ~160 kg/m³.

---

## (c) Verification notes on earlier leads

### Lead #2 — "commercial microporous granules, k ≈ 0.064 W/mK at 800 °C with low shrinkage"

**Located; the claim matches a vendor datasheet.** Promat FREEFLOW-1000R and FREEFLOW-1000X (A01–A04) list exactly
0.064 W/(m·K) at 800 °C, with shrinkage "full soak 24 h – 800 °C: < 0.5 %" and "24 h – 1000 °C: < 3 %".

Test conditions and caveats as printed:
- Method is the vendor's own "in-house cylindrical cell test method" — not ASTM C177/C201. No uncertainty is given.
- The chart axis is labelled "MEAN TEMPERATURE (°C)", so the value is on a mean-temperature basis.
- The value applies at the specified tap density (240 kg/m³ for 1000R; 240 or 210 kg/m³ for 1000X depending on the sheet edition),
  reached "for example by filling under vibration". Loose-poured bulk density is 180–220 kg/m³; no k is given for the loose state.
- Composition is stated only as "opacified blend of pyrogenic silica", granule size 0.3–2.5 mm, "free of organic binders".
- It is a dry fill that needs a containing cavity, not a cement or self-supporting body. No strength value exists.
- A second, independent product confirms the range: Morgan WDS Granulate (A05), 0.058 W/(m·K) at 800 °C by ASTM C177
  (basis not labelled), tap density 180 kg/m³, SiO2 60–80 % / SiC 20–40 %; shrinkage only described as "negligible".
- Discrepancy seen but not resolved: a search-engine summary of the WDS Granulate sheet showed 0.027 / 0.035 / 0.049 / 0.068 at
  200–800 °C. Both copies I downloaded (morganthermalceramics.com and murugappamorgan.com, dated 22 July 2025) print
  0.025 / 0.036 / 0.046 / 0.058. The other figures probably come from an earlier edition that I could not open; use 0.058 with that caveat.
- Margin to the 0.08 target at 816 °C is small for granules (20–27 % at 800 °C) and all tables stop at 800 °C.

### Lead #4 — "white cement + fumed silica + SiC, k ≈ 0.038 W/mK at 800 °C, ≈ 7.54 % shrinkage, multi-day processing"

**The paper exists and the abstract numbers match the lead, but the formulation and the test basis could not be verified.**

- Paper: Yi Luo, Yonggang Jiang, Junzong Feng, Jian Feng, "Synthesis of white cement bonded porous fumed silica-based composite for
  thermal insulation with low thermal conductivity via a facile cast-in-place approach", *Construction and Building Materials*
  206 (2019) 620–629, doi:10.1016/j.conbuildmat.2019.02.032 (A38). Bibliographic data from the Crossref record; abstract from the
  Semantic Scholar record for that DOI.
- From the abstract (verbatim content, paraphrased): fumed silica matrix; white cement binder; SiC powder opacifier; short glass
  fibres "to increase stiffness and minimize contraction"; samples "produced within 4 days under ambient pressure with no
  complicated equipment"; white-cement amount was varied to find the optimum; k = 0.033 W/(m·K) at 25 °C and 0.038 W/(m·K) at
  800 °C; "linear shrinkage of the insulation up to 800 °C in air for 30 min was 7.54 %"; compression stress above 0.15 MPa at 3 % strain.
- **Not verified (full text is paywalled; ScienceDirect returned 403, Scholars Portal is IP-restricted):** mass fractions of each
  ingredient, water ratio, mixing/casting/curing/drying schedule within the 4 days, bulk density, the conductivity method, and
  whether "800 °C" is a mean specimen temperature or a hot-face temperature. None of these are in the abstract. I found no patent
  from the group for this recipe (one Chinese-language query, no hit).
- Honest assessment against the protocol:
  - Shrinkage 7.54 % after only 30 min at 800 °C is far outside the proposed < 2 % permanent linear change criterion, and it is a
    short exposure, not a 12–24 h soak as on commercial sheets.
  - 0.15 MPa at 3 % strain is below the proposed 0.3 MPa screening threshold.
  - 4 days of processing misses the 24 h handleability / first-firing readiness target.
  - 0.038 W/(m·K) at 800 °C would equal the best pressed commercial boards on a **mean**-temperature basis (0.033–0.044, b1), for a
    cast, cement-bonded body. That is possible only if the basis is the same; until the method section is read, the number must not
    be used as a mean-temperature calibration point. A49 shows how much lower a hot-face-referenced effective k can be
    (0.045 at ≈ 927 °C hot face). This is a caution, not a finding about the Luo paper.
  - A search-engine summary attributed "mass ratio fumed silica : glass fibre : opacifier = 5 : 1 : 0.1" to an earlier work cited in
    this context. I did not open a page containing that ratio; it is unverified and is not this paper's recipe.
- Related accessible evidence that cement/slurry routes cost insulation value: slurry-cast fumed silica + ceramic wool gave only
  ≈ 0.08 W/(m·K) at 500 °C (A46, abstract).

---

## (d) Search queries used

Web search (engine queries, in order):

1. Microtherm 1000R datasheet thermal conductivity mean temperature 200 400 600 800 °C density shrinkage
2. "fumed silica" "white cement" SiC thermal insulation composite thermal conductivity 800 °C shrinkage
3. microporous insulation granules pourable datasheet thermal conductivity 800 °C WDS Granulate OR "Microtherm" granulate OR "free flow"
4. PROMALIGHT-1000R PROMALIGHT-1200 PROMALIGHT-320 technical data sheet pdf thermal conductivity shrinkage compressive strength
5. WDS Ultra WDS High product data sheet Morgan Thermal Ceramics Porextherm thermal conductivity 800°C density chemical analysis shrinkage pdf
6. Unifrax Excelfrax 1800 board datasheet thermal conductivity 800°C ASTM C201 density; Min-K TE1400 datasheet thermal conductivity mean temperature
7. Morgan K-23 JM 23 insulating firebrick datasheet thermal conductivity ASTM C182 mean temperature 260 538 815 1093 W/m·K
8. Cerablanket OR Superwool Plus blanket datasheet thermal conductivity ASTM C201 96 kg/m3 128 kg/m3 mean temperature 600 800 1000 W/m·K pdf
9. Skamol Super-Isol OR "Super-1100 E" calcium silicate datasheet thermal conductivity 200 400 600 800 °C density compressive strength pdf
10. Pyrogel XTE datasheet thermal conductivity ASTM C177 mean temperature 0 100 200 300 400 500 600 °C mW/m-K
11. expanded perlite loose fill thermal conductivity high temperature mean temperature table W/m·K 400 600 °C Perlite Institute OR datasheet
12. "white cement" "fumed silica" "SiC" opacifier thermal insulation Construction and Building Materials 2019 "0.038" "7.54%"
13. Promasil 1000 OR "PROMASIL-1000" calcium silicate technical data sheet thermal conductivity 200 400 600 800 °C density 245 kg/m3
14. Skamol moler insulating brick datasheet thermal conductivity 200 400 600 800 °C "Hipor" OR "Poros" OR "Supra" density kg/m3
15. Jiang Feng Feng "white cement bonded porous fumed silica-based composite" cast-in-place thermal conductivity 800 °C linear shrinkage compressive strength density curing
16. Luo Yi Jiang Yonggang Feng Junzong Feng Jian fumed silica white cement SiC glass fiber cast-in-place insulation "4 days" mass ratio density hot-wire OR "water flow plate" thermal conductivity 800 °C
17. patent 国防科技大学 气相二氧化硅 白水泥 碳化硅 隔热材料 浇注 常压干燥 制备方法
18. Feng Jian "fumed silica" SiC "thermal insulating composites" thermal conductivity 200–1000 °C density 300 kg/m3 hard silica fiber pressing "Study of thermal stability" OR "thermal shrinkage inhibition" results W/(m·K)
19. site:promat.com promalight 1000R 1200 product data sheet pdf microporous
20. Excelfrax 1800 board product information sheet alkegen pdf thermal conductivity mean temperature W/mK density compressive
21. Min-K 2000 OR "Min-K TE1400" OR "Min-K 1800" datasheet Morgan thermal conductivity ASTM C177 mean temperature density pcf pdf
22. Elmtherm 1000 MPS OR Silcapor Ultra 950 OR "Silcapor" microporous datasheet thermal conductivity 800°C density shrinkage pdf
23. ORNL OR OSTI report thermal conductivity Min-K 1400TE measured temperature air helium vacuum guarded hot plate laser flash microporous fumed silica titania
24. fumed silica SiC glass fiber compact thermal conductivity measured 200 400 600 800 1000 °C open access mass ratio density "kg/m3" microporous insulation board laboratory prepared dry pressing
25. Lian Kondo Abe Naito Ohmura fumed silica fibrous compact thermal conductivity SiC opacifier 600 °C periodic heat method OR laser flash "W/mK" density
26. Skamol V-1100 vermiculite board datasheet thermal conductivity 200 400 600 800 °C ASTM C-182 density 375 475
27. Cerablanket datasheet thermal conductivity ASTM C201 W/m·K 96 128 kg/m3 260 538 816 982 °C Kaowool blanket refractory ceramic fibre pdf Morgan
28. expanded perlite insulation thermal conductivity table mean temperature 93 204 316 427 538 649 °C W/m·K "perlite block" OR "Sproule WR-1200" OR "ASTM C610" datasheet
29. diatomaceous earth powder loose fill thermal conductivity versus temperature measured W/m·K 200 400 600 800 °C kieselguhr insulating powder high temperature
30. Sproule WR-1200 perlite block data sheet Johns Manville thermal conductivity mean temperature 200 300 400 500 600 700 °F Btu·in
31. exfoliated vermiculite loose fill thermal conductivity high temperature mean temperature W/mK 400 600 800 1000 °C vermiculite association OR datasheet "loose fill" furnace insulation
32. perlite loose fill high temperature insulation thermal conductivity 500 °C 700 °C W/mK measured paper expanded perlite powder bed effective thermal conductivity temperature dependence
33. Microtherm safety data sheet composition "amorphous silica" "silicon carbide" OR "titanium dioxide" OR "zirconium silicate" % filament glass Promat MICROTHERM SDS pdf
34. "fumed silica" opacifier (SiC OR TiO2 OR ZrSiO4) glass fiber pressed board "thermal conductivity" "800 °C" "W/(m·K)" density g/cm3 mdpi OR pmc OR "open access" nano-porous insulation board preparation
35. "Effect of fumed silica properties on the thermal insulation performance of fibrous compact" Lian abstract thermal conductivity SiC 600 °C W/mK
36. "Study of thermal stability of fumed silica based thermal insulating composites at high temperatures" abstract shrinkage 1000 °C thermal conductivity
37. "Thermal shrinkage inhibition mechanism of fumed silica based thermal insulating composite" abstract alumina shrinkage 1000 °C thermal conductivity W/mK
38. Schundler perlite high temperature insulation thermal conductivity mean temperature table loose fill "Btu" 1000°F 1500°F k factor density lb/ft3
39. Schundler vermiculite high temperature insulation thermal conductivity versus mean temperature loose fill table 1000°F 1500°F 2000°F
40. Promat MICROTHERM OR PROMALIGHT safety data sheet section 3 composition "silica, amorphous, fumed" "silicon carbide" "glass, oxide" OR "glass filament" weight % pdf
41. Excelfrax 1800 OR "Excelfrax 1000" microporous board panel "thermal conductivity" W/mK 800°C 600°C unifrax product information sheet C-1820 OR "Form C" pdf

Metadata/API look-ups: Crossref `works?query.bibliographic=` (title of A38); OpenAlex title search (A38; closed access, no abstract);
Semantic Scholar Graph API by DOI (A38, A41) and by title (several; mostly rate-limited / no result).
Note: five DOIs I guessed for paywalled papers resolved to unrelated articles and were discarded; no guessed DOI is cited in this file.

---

## (e) Inaccessible / not obtained

| What | Where tried | Result | What I was looking for |
|---|---|---|---|
| Full text of Luo et al. 2019 (A38) | sciencedirect.com/science/article/abs/pii/S0950061819303174 ; journals.scholarsportal.info ; searchworks.jioinstitute.edu.in | 403 / IP-restricted / 503 | formulation mass fractions, water, curing and drying schedule, density, k method and temperature basis, shrinkage protocol |
| J. Inorg. Mater. 2021, 36(7), 673 (slip-cast silica-aerogel block with TiO2 opacifier, E-glass and white Portland cement clinker binder, per a search summary) | https://www.researching.cn/ArticlePdf/m00097/2021/36/7/673.pdf | TLS certificate failure (curl) / 503 (fetch) | a second cement-bonded nano-silica recipe with k(T) and shrinkage; title and authors **not verified** |
| Lian et al., Ceram. Int. 41 (2015) 9966–9971, "Effect of fumed silica properties on the thermal insulation performance of fibrous compact" | sciencedirect.com/science/article/pii/S0272884215008329 | 403 | k(T) points behind dissertation Fig. 2.3 |
| Feng et al., Composites Part B (2011), "Study of thermal stability of fumed silica based thermal insulating composites at high temperatures" (DOI 10.1016/j.compositesb.2011.06.023 per Semantic Scholar title match) | not opened (paywalled) | — | shrinkage vs temperature/time, k(T) |
| "Thermal shrinkage inhibition mechanism of fumed silica based thermal insulating composite", Appl. Therm. Eng. | sciencedirect abs page (paywalled); peeref.com/works/8587808 (redirect) | not opened | the "10.49 % → 3.47 % volume shrinkage at 1000 °C with 5 wt % fumed alumina" figure seen only in a search summary |
| Abe et al., J. Am. Ceram. Soc. 88 (2005) 1359; Wei et al., Int. J. Heat Mass Transf. 2011 (xonotlite–aerogel) | not opened (paywalled) | — | k(T) with composition and density |
| Kwon et al. 2007 full text (A43) | koreascience.kr PDF | image-only scan, no OCR tool | compositions, densities, method |
| Guidotti & Moss 1995, Sandia report (A48) | osti.gov/servlets/purl/102467 | image-only scan, no OCR tool | independent GHP data for Min-K |
| Headley et al., IJHMT (A47) full text | digitalcommons.memphis.edu (abstract only) | no numbers in abstract | independent TPS k(T, compression, gas) for Min-K TE1400 |
| Thermal-battery insulation studies | core.ac.uk/download/71145239.pdf ; core.ac.uk/download/185674884.pdf | 403 | Min-K TE1400 k vs temperature in He/Ar; perlite powder k(T) |
| WDS MultiFlex / WDS sheet in an NRC filing | https://www.nrc.gov/docs/ML1920/ML19206B051.pdf | 403 | shrinkage at 800 °C for a WDS product |
| WDS Ultra Plus Board sheet | murugappamorgan.com/media/e2ooggyl/wdsultraplusboard_eng.pdf | 404 | k(T), composition |
| Excelfrax 1800 board current sheet | spi-co.com listings (403); alkegen.com search (no sheet found) | not obtained | k(T) by current vendor; a listing snippet gave 17.5 pcf and 0.32 N/mm² (unverified) |
| Fiberfrax Duraboard sheet | alkegen.com/wp-content/uploads/2025/07/Fiberfrax-Duraboard-Products_A-5263_060425.pdf | 403 | second vacuum-formed board k(T) |
| Isoleika / Super-Isol catalogue | pdf.directindustry.com | 403 | covered instead by A32 |
| Peletskii & Shur 2007, Refractories and Industrial Ceramics, "Experimental study of the thermal conductivity of heat insulation materials based on expanded vermiculite" (doi:10.1007/s11148-007-0094-5) | link.springer.com | JavaScript challenge page | vermiculite k(T) 300–1100 K |
| Perlite powder high-temperature study | bura.brunel.ac.uk/bitstream/2438/27735/1/FullText.pdf | connection reset | loose perlite k(T) at ambient pressure |
| ASTM C610 sample pages | cdn.standards.iteh.ai | 404 | perlite block maximum-k table |
| Engineering ToolBox perlite page | engineeringtoolbox.com/perlite-insulation-k-values-d_1173.html | opened, but the k(T) data are only in an image chart; not digitized | — |
| DOAJ record for Lian et al. 2017 (J. Asian Ceram. Soc.) | doaj.org | 403 | k of fibrous silica compacts with hydrophobic silica |
| Not found at all | — | — | Microtherm "Super G"; Elmelin Elmtherm; Silca Silcapor; any castable/mouldable/sprayable microporous product sheet; loose vermiculite k(T); loose diatomaceous-earth powder k(T); k at 1000 °C mean for any 1000 °C-class silica microporous board |

---

## Notes for the modelling branch

- Promat sheets label the axis "MEAN TEMPERATURE"; Morgan WDS and blanket/IFB sheets give a test standard (C177 / C201 / C182)
  without the words "mean temperature". The standards are mean-temperature methods, but the sheets do not say so; the CSV records
  this as "unstated".
- Vendor microporous tables stop at 800 °C; the project target is 816 °C mean. Any value at 816 °C is an extrapolation.
- Datasheet shrinkage for silica microporous boards is quoted two ways: single-side heating 12 h (< 0.5–1.0 %) and full-soak 24 h at
  1000 °C (< 3 % to 4.0 %). Only FREEFLOW quotes an 800 °C full-soak figure (< 0.5 %).
- Cold compressive strength of commercial silica microporous boards is 0.12–0.44 MPa at 240–325 kg/m³ (ASTM C165; some at 10 %
  deformation), i.e. around the protocol's proposed 0.3 MPa screening threshold.
- Independent (non-vendor) k(T) measurements of commercial microporous products were located (A47, A48) but no numbers could be
  extracted in this session; all commercial values above are vendor claims.

# Independent audit of the Phase II claims (C1-C13)

Auditor: independent reviewer (agent), 2026-12-08. Brief: `research/AUDIT_BRIEF.md`.
Labels used on every statement of mine: **[S]** measured or stated by a source (URL given), **[D]** derived by me
(hand calculation or my own code), **[M]** output of the project's evaluator (model 1.5), run by me read-only.
Scratch scripts: `/tmp/claude-0/s/718390820281/scratchpad/audit2/` (`ev.py`, `sens.py`, `scan.py`, `rand.py`, `break.py`,
`rio.py`, `mie_check.py`). Nothing in the repository was modified except this file; `git status` was clean after
the replay.

## Summary verdict

The arithmetic is honest and reproducible: every number in C2-C10 that comes from the ledger was reproduced, and
`python3 -m phase_ii.discovery.engine replay` printed "deterministic: all stored evaluations reproduced". The gas,
mean-free-path, Knudsen and Mie/Rosseland calculations check out against my own independent calculations.

The leads do not survive. They rest on four inputs that the evidence I could find contradicts:

1. **Attapulgite surface area at service temperature.** The model takes 60 m2/g, measured after 750 C. A 2024
   study measured 65 m2/g after 700 C and **10 m2/g after 800 C** (4 h each). With 10 m2/g the cheap clay lead C4
   becomes 0.116 [0.093-0.139] [M]. That is worse than plain opacified diatomite. C4 stays below 0.08 only if at least
   ~50 m2/g survives at an 816 C mean.
2. **Chromite price and grain size.** The $2/kg mid price is an assumption. Every US retail price I found is
   $9.5-28/kg, with no stated grain size. At $9.5/kg, C4 costs $1.66/L (not $0.54), C3 costs $0.85/L (not $0.39), and
   the opacified-DE wall stops being cheaper than perlite.
3. **Red iron oxide grain size.** Pigment-grade red iron oxide is sold at 0.17-0.22 um primary size, not the 1 um
   the model uses. At 0.2 um the model's own optics give C6 = 0.084-0.092 and C4-RIO = 0.100-0.104.
4. **Opacifier efficiency.** The only measured high-temperature datum (E44) implies an efficiency of 0.25-0.33.
   That is below the model's *conservative* scenario (0.4), so the "conservative" bracket is not conservative.

Separately, the +-20 % model-form band leaves 8 of the 24 hot held-out points outside it, and 7 of those 8 are
under-predictions. The structurally closest validated family (needle-type calcium silicate) is under-predicted by
13-33 %. Nothing found by the project or by me measures any clay, attapulgite or chromite-opacified powder at high
temperature.

The honest headline:
- No candidate in this study has credible support for k < 0.08 W/(m.K) at 816 C in air for under ~$1.5/L.
- The cheapest credible improvement over loose perlite is opacified natural DE. Its gain depends on getting a
  fine (1-3 um) absorbing opacifier at a price that has not been demonstrated at retail.
- Everything still needs the hot measurement that STATE.md already names as the next action.

---

## Findings, ordered by severity

### F1 (critical). Attapulgite loses most of its surface area between 700 and 800 C, and C4 depends on it

**Claim (C4, C5; precursors.csv row AT/ATG):** milled attapulgite keeps BET 60 m2/g ("60.7 after 750 C", A07) and is
usable to 900 C. C4 = 0.075 [0.058-0.091].

**What I checked:**
- I read the A07 basis in `research/notes/A_notes.md` (A4) and `A_data.csv`.
- I looked for independent heat-treatment data (web).
- I ran the evaluator with `bet_override` on AT (`sens.py`).

**What I found:**
- [S] Su Chen et al., "Temperature-Dependent Evolution and Characterization of Heat-Treated Palygorskite Clay
  Mineral", *Cerâmica* 70 (2024), DOI 10.1590/FIUE4889, https://www.scielo.br/j/ce/a/X5BCgPHbbBZrVYHhYdwhmzG/
  - Table III, N2 BET after 4 h at each temperature: 77 m2/g (500 C), 65 (700 C), **10 (800 C)**, 10 (900 C).
  - Pore volume V0.95: 0.142 cm3/g at 700 C, 0.022 at 800 C.
  - The authors report enstatite forming above ~800 C.
- [S] The project's own source A07 (Frini-Srasra & Srasra 2008,
  https://ibn.idsi.md/sites/default/files/imag_file/51-57_36.pdf, as recorded in `A_data.csv`; I did not re-open it)
  gives 61 m2/g at 750 C and has no point above 750 C. The two sources agree up to 700-750 C; the collapse lies
  between 750 and 800 C.
- [S] A bleaching-clay patent says that above 900 C the palygorskite structure "completely collapses and results in
  very low surface area" (search snippet only:
  https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11992822).
- [M] C4 (AT 70 / CHR 30, loose, 500 kg/m3) as a function of AT BET:

  | AT BET (m2/g) | C4 k [low-high] |
  |---|---|
  | 60 | 0.075 [0.058-0.091] |
  | 45 | 0.082 [0.063-0.098] |
  | 30 | 0.091 [0.070-0.110] |
  | 10 | 0.116 [0.093-0.139] |

  At 10 m2/g C4 is worse than loose DE + 30 % chromite (0.092). C5 is less sensitive because its fumed silica sets the
  pores: 0.072 [0.053-0.089] at 10 m2/g.
- [D] At an 816 C *mean*, much of the body sits above 800 C. The evaluator's own rule (a precursor above its
  `t_limit_C` at 816 C is vetoed) would veto AT/ATG if their limit were set at the ~750 C the data support, instead of
  900 C.

**What the report should say:** attapulgite's surface area is measured to survive 750 C (one source) and to collapse
to ~10 m2/g by 800 C (another source). Attapulgite bodies are therefore not credible above ~750 C until a hot soak
test shows otherwise. Withdraw C4 as a sub-0.08 lead. C5 and C6 lose their clay contribution but keep most of their
modelled value through the fumed silica.

### F2 (critical). The chromite price and grain size behind the "cheap" claims are not available at retail

**Claim (C3, C4, C5, C9, C11, C12 cost cap):** chromite flour ~2 um at $2.0/kg mid ($0.4-6.0).

**What I checked:**
- I read the `precursors.csv` basis: "D21 FOB China $0.38-0.75/kg (listing; not US retail); US pottery iron chromate
  ASSUMED higher".
- I looked up US retail prices.

**What I found:**
- [S] US pottery retail prices for "iron chromate" (sold as iron chromite), per pound:
  - Seattle Pottery Supply: $12.87 (1 lb), $6.50 (10 lb, $64.96). https://seattlepotterysupply.com/products/iron-chromate
  - The Ceramic Shop: $8.59, falling to $4.30 at the 100 tier. The listing says it is iron chromite and that "there
    can be traces of Iron Chromate present". https://www.theceramicshop.com/product/363/iron-chromate/
  - Neither page states a particle size.
- [D] That is $9.5-28/kg, which is 5-14 times the model's mid price and above its "high" price.
- [S] The bulk listings (1 t minimum, FOB China, roughly $0.3-0.7/kg) offer 200/325/400 mesh and also
  2000-2500 mesh grades, e.g.
  https://www.echemi.com/produce/pr2410251408-chromite-flour-powder-200-325-400-600-800-2000-2500mesh.html
  (I saw search summaries only, not the page.)
- [D] Costs recomputed with chromite at $9.48/kg (the 100-tier US price), all else unchanged:

  | Item | Reported | At $9.48/kg chromite |
  |---|---|---|
  | C4 | $0.54/L | $1.66/L |
  | C3 (at 208 kg/m3) | $0.39/L | $0.85/L |
  | C5 | $0.99/L | $1.66/L |
  | DE/30 % CHR wall, 101.5 mm | $39.7/m2 | ~$87/m2 |
  | DE/10 % CHR wall, 109 mm | $33.8/m2 | ~$48/m2 |
  | Loose perlite wall (C9) | $36/m2 | unchanged |

  At these prices both opacified-DE walls cost more than the perlite wall.
- [M] With chromite at the 10 um typical of an unspecified flour:
  - C4 = 0.096 [0.076-0.115] (IT0059)
  - C3 = 0.120 (IT0061)
  - C5 = 0.101 [0.079-0.123] (my run)
- [D] Milling or levigating chromite (Mohs ~5.5) to 2 um d50 is not shown to be within a hobbyist's reach.

**What the report should say:** a 1-3 um chromite at ~$2/kg is a bulk-import assumption, not a retail fact. At US
retail prices the "$0.39-0.54/L" claims become $0.85-1.66/L, and with as-bought (unsized) flour the opacifier gain
mostly disappears.

### F3 (high). Red iron oxide is sold at ~0.2 um, where the model says it is a poor opacifier

**Claim (C4-RIO, C6, C7, lesson L043):** red iron oxide at ~1 um; L043 says "pigment-grade iron oxide is sold
sub-micron, so its particle size is less of a gamble".

**What I checked:** the published primary sizes of a standard construction red pigment, and the evaluator run with
`optics_override` on FE (`rio.py`).

**What I found:**
- [S] Primary ("predominant") particle sizes from electron micrographs:
  - Bayferrox 130 M: 0.17 um. https://coatino.com/products/pig00001473
  - Bayferrox 130 BM: ~0.22 um (datasheet as reported in search results via Palmer Holland,
    https://palmerholland.com/getmedia/28474752-5a1b-4faa-a653-2fbd1fc64120/MITM07153_1 ; I did not open it).
- [M] Evaluator results at 0.2 um (zero-absorption hematite vs measured room-temperature n,k):
  - C4-RIO: 0.104 / 0.100
  - C6: 0.092 / 0.084
  - At 0.5 um, C6 is 0.060-0.062.
  - The project's own IT0063 (0.3 um) gave 0.097 for C4-RIO.
- [D] L043's reasoning is therefore backwards. Sub-micron pigment is the *bad* side of the Mie optimum, so the
  chromium-free leads depend on a 1 um grade that the record does not show to exist at the stated price.

**What the report should say:** C6 and C4-RIO assume 1 um hematite. Standard pigment is 0.17-0.22 um, where C6 is
0.084-0.092 and C4-RIO is ~0.10. A sized 1-3 um hematite must be sourced and priced before either claim stands. C7
must cover the too-fine case, not only the too-coarse one.

### F4 (high). The only measured opacifier efficiency lies below the "conservative" scenario

**Claim:** low/mid/high efficiency 1.0/0.75/0.4 (DECISIONS P2-D4: "E44 is consistent with 0.25-0.33. Phase II uses
0.4-1.0").

**What I checked:** `research/notes/H_notes.md` item 1 (efficiency solved from E44 Ex5, 0.0851 at 800 C), and the
evaluator with all scenarios forced to 0.33 and 0.25 (`rio.py`).

**What I found:**
- [M] Mid values at efficiency 0.33 / 0.25:

  | Claim | Reported mid | At 0.33 | At 0.25 |
  |---|---|---|---|
  | C4 | 0.075 | 0.082 | 0.085 |
  | C3 | 0.092 | 0.104 | 0.108 |
  | C5 | 0.062 | 0.074 | 0.079 |
  | C6 | 0.049 | 0.057 | 0.061 |

- [D] The project's only hot evidence on efficiency sits outside its bracket on the unfavourable side, so the upper
  ("conservative") values are not conservative for radiation.

**What the report should say:** use 0.25-1.0, with the mid at or below 0.5, until a measurement exists; or state
plainly that the conservative case assumes an efficiency better than the only measured datum.

### F5 (high). The validation does not cover the leads, and the +-20 % band is not a conservative envelope

**Claim (C2):** held-out MAE 16.8 %, bias -5.9 % on 24 points at >= 600 C; calcium-silicate boards under-predicted by
22-28 %; coarse loose perlite by 27-50 %.

**What I checked:** I recomputed the statistics from `results/validation_by_family.csv`.

**What I found:**
- [M] n = 24, MAE 16.8 %, bias -5.9 %: reproduced.
- [M] Only 16 of 24 are inside the reported band. Of the 8 outside, 7 are under-predictions (2 perlite, 5 calcium
  silicate); 1 is an over-prediction (Jo 2016 s1, +48 %).
- [M] Calcium-silicate held-out errors at >= 600 C are -13.1, -17.4, -25.3, -27.7, -29.9 and -33.1 %. "22-28 %"
  misstates the range; the calibration points of that family are also 0/4 in envelope.
- [M] Two of the 24 "held-out points" (both Rottmann P-0.14 entries at 816 C) are thesis *model* values, not
  measurements (`validate.py` line 68; G_notes line 108). Most of the rest are vendor charts.
- [D] No validation point is a clay powder, attapulgite, chromite- or iron-oxide-opacified body, or a loose
  nanoporous mineral fill. The closest validated structure to attapulgite (needle-shaped nanoporous xonotlite) is the
  family the model under-predicts most. Applying that family's bias (-13 to -33 %) to C4 gives 0.087-0.11 central.

**What the report should say:**
- The numbers reproduce.
- The calcium-silicate range is -13 to -33 % at >= 600 C.
- 8/24 hot points fall outside +-20 %, mostly under-predictions.
- Two of the 24 points are model values, not measurements.
- The lead families (clay powders, chromite/hematite opacifiers) have no validation point at all.

### F6 (medium). Proposer-controlled fields can drive k anywhere without an out-of-domain mark

**What I checked:** `material.evaluate` / `_level1` accept `pore` (with `basis`), `bet_override`, `e_override`,
`optics_override` and `macro` from the candidate dict, and `engine.validate_candidate` does not restrict them
(`break.py`).

**What I found:** [M] C4 results under each override (unchanged C4: 0.075):

| Override | C4 k [low-high] | Result marked out-of-domain? |
|---|---|---|
| `pore={'d_nm':20,'basis':'measured'}` | 0.042 [0.033-0.050] | no (one flag only) |
| `bet_override AT=300` | 0.049 | no |
| `e_override=5000` | 0.070 | no |
| `macro` with `void_d_um=0.05` | 0.020 | yes (series-bound VIOLATION) |

Other observations:
- [M] Bond "loose" is accepted at 4x the loose-fill density without a flag (`scan.py`).
- [D] The engine's out-of-domain rule "conduction below the free-gas value with pores wider than 1 um" is physically
  too strict. Confined air at 1.5 um conducts 0.044 [D/M], so such a body can legitimately sit below still air.
- [D] None of the main-ledger leads uses `pore`, `bet_override` or `e_override` (grep of `candidates.jsonl`), so this
  does not change the leads. It does matter for any future or third-party search.

**What the report should say:** these overrides are trust-me inputs. Reject them, or mark any result that uses them as
out-of-domain, unless a measurement is cited.

### F7 (medium). C1's "few micrometres" is wrong by an order of magnitude

**What I checked:** my own derivation.
- [D] Air at 1089 K: k0 ≈ 0.0710 W/(m.K) (interpolating the Incropera air table, 1000 K 0.0667 / 1100 K 0.0715).
  The model gives 0.0708.
- [D] Viscosity ≈ 4.46e-5 Pa s, so the mean free path is λ = (μ/p)·sqrt(πRT/2M) ≈ 0.31 um. The model gives
  0.316 um.
- [D] With γ ≈ 1.33 and α = 1: β = (5π/32)(9γ-5)/(γ+1) ≈ 1.47, and k_pore = k0 / (1 + 0.93 um / D).

| Pore size D | k_pore (W/(m.K)) | vs still air |
|---|---|---|
| 200 nm | 0.0128 [D] / 0.0125 [M] | |
| 235 nm | 0.0143 | |
| 350 nm | 0.0197 [D] / 0.0194 [M] | |
| 1 um | 0.037 | -48 % |
| 3 um | 0.054 | -24 % |
| 8 um | 0.063 | |
| 30 um | 0.069 | -3 % |

**What I found:**
- [D] The still-air floor only applies to pores of roughly 30 um and up. A body with 2-5 um pores, very little solid
  conduction and strong opacification could in principle reach ~0.06 conduction plus radiation, under 0.08.
- [D] The Wiener series bound for the solid plus the *confined* gas is rigorous. The "still air" statement is not.
- [D] "Real continuum powders sit at 0.08-0.10 conduction" has no source in the record that I could find.

**What the report should say:** the floor equals still air only for pores ≳ 30 um. Below 0.08 in air needs pores
below roughly 3-5 um *and* low solid and radiative transfer; sub-micrometre pores make it much easier but are not
strictly required.

### F8 (medium). C11 is contradicted by C5

**What I found:** [M] IT0067 (C5) has a conservative value of 0.0798 at $0.989/L. That passes 0.08 on the
conservative case for under $1.6/L, which C11 says nothing does. (With retail-priced chromite, F2, C5 costs $1.66/L,
so C11 becomes true, but for a reason the report does not give.)

**What the report should say:** "C5 reaches 0.080 conservative at $0.99/L only at the edge, using the assumed $2/kg
fine chromite. At retail chromite prices nothing passes for under ~$1.6/L."

### F9 (medium). The chromate hazard is real, and the engine's veto is narrower than C8

**What I checked:** sources on Cr(III) to Cr(VI) with CaO; the engine's veto list.

**What I found:**
- [S] Mao et al. 2015, *Chemosphere* 138:197-204, DOI 10.1016/j.chemosphere.2015.05.097 (abstract via search
  results and https://rawdatalibrary.net/rdl/publication/the-role-of-temperature-on-crvi-formation-and-reduction-during-heating-of-chromium-containing-sludge-in-the-presence-of-cao
  ; full text not opened): from 500 to 900 C, Cr(III) reacted with CaO to form leachable CaCrO4, which was stable
  on prolonged heating. MgO is suggested as an *inhibitor*.
- [S] Industrial lime/soda chromite roasting runs at ~900-1150 C (search summaries of patents and papers; not
  opened), i.e. above 816 C.
- [D] The hazard therefore depends on temperature, CaO and alkali availability and grain size. Fine 2 um chromite
  maximises the reactive surface.
- [M/D] The engine vetoes chromite only with SS or HL. It does *not* veto chromite with MGC, MGO or ATH, or with
  attapulgite. Attapulgite LVM carries 1.6 % CaO, 1.3 % K2O and 0.25 % Na2O (B07), and Georgia attapulgite commonly
  carries dolomite.
- [S] A retail "iron chromite" listing itself warns of iron chromate traces (F2).

**What the report should say:** C8 holds. Extend the veto to any CaO-, alkali- or carbonate-bearing ingredient. Treat
chromite in clay bodies as needing a Cr(VI) leach test after firing. Prefer hematite.

### F10 (medium). The benchmark cannot support a ranking of search policies (C12)

**What I checked:** `results/benchmark_summary.csv`, `benchmark_runs.csv`, the LLM ledgers, `benchmark.py`,
`TASK_COMMON.md`.

**What I found:**
- [M] Numbers reproduce: llm_loop best 0.0759 in both runs; llm_blind 0.0841/0.0887; random min 0.0876 over 20 runs;
  GP 0.0924; differential evolution 0.0989.
- [D] Biases in the design:
  - The LLM arms were told the 0.85 x loose-density and 40 % opacifier rules; the numerical arms were not. Their
    median feasible count is 4/24 (random/DE) against 23-24/24.
  - The LLM agents share their base model, and therefore their domain priors, with the investigator who wrote the
    evaluator.
  - Differential evolution with population 8 gets three generations in 24 evaluations.
  - n = 2 per LLM arm.
- [M] Both closed-loop winners (AT 49-50 / CHR 40 / FS 10-11, loose, $0.99/L) sit exactly on two edges: the 40 %
  opacifier cap and the $1/L cap. So they exploit the domain limits and the assumed chromite price (F2), not
  physics. Blind LLM 0.0841-0.0887 overlaps random's best (0.0876).
- [D] The defensible conclusion is narrow: "with the domain rules disclosed, an LLM with feedback found the
  constraint corner within 24 evaluations twice; numerical optimisers without those rules mostly wasted
  evaluations on infeasible recipes." The record does not show that LLMs are better optimisers. The bug discovery
  (C12's last clause) is supported by P2-D5.

### F11 (low). Smaller points

- **C7 mislabel.** "C6 becomes 0.076 with a 10 um flour": 0.0765 is FS-006 (the *chromite* variant, IT0062). C6
  itself (hematite) at 10 um is 0.078 [M].
- **Radiation blend below plain Rosseland.** For C4 the blend reports radiation 0.0064. Homogeneous Rosseland
  16σT³/(3eρ) with e = 87.7, ρ = 500 gives 0.0089 [D]. The photon mean free path (1/(eρ) ≈ 23 um) is larger than
  the 8 um voids, so the homogeneous value is the more defensible one. This is a 0.0025 optimistic bias [D].
- **Opacifier extinction verified.** My independent Bohren-Huffman Mie code, with the same magnetite n,k, gives a
  Rosseland transport extinction of 280 m2/kg (monodisperse 2 um) and 317 m2/kg (lognormal, d50 2 um, gsd 1.6) at
  1089 K, matching the model's 317 [D].
  - Plausibility: e = 1.5·Q/(ρd) ≈ 167·Q m2/kg at chromite density, so ~290 m2/kg needs a Rosseland-mean transport
    efficiency of ~1.75. That is at the top of what is possible and requires strong absorption across 2-10 um. [D]
  - With a non-absorbing proxy at 2-3 um the value falls to ~120-180 m2/kg [M].
  - Chromite's own infrared n,k are not in the record. Magnetite is a proxy, and IR-reflective "cool" Cr-Fe pigments
    suggest it may be optimistic (no source opened; my judgment).
- **Opacifiers excluded from the solid path: not a bias.** Chromite's k at 1089 K (1.6 in the table) is below AT's
  1.8, so leaving it out does not flatter the leads [D].
- **Pooled surface area: tested, robust.** For C5, a segregated two-zone estimate (fumed silica at its own loose
  density, clay/chromite in the rest) gives conduction 0.049 against 0.050 pooled [M]. The pooled-area concern does
  not move C5.
- **Agglomerate voids: not carrying the leads.** Removing them lowers C4 to 0.067. A 10 or 100 um agglomerate size
  moves it by +-0.004 [M].
- **Unopacified loose fumed silica radiation implausibly high.** Pure loose fumed silica evaluates to 1.4-1.9
  W/(m.K) at 816 C [M], several times what plausible silica extinction values give. It is not lead-relevant and
  errs against fumed silica.
- **Litter identity.** "Non-clumping clay litter" is not reliably attapulgite. The Blue Ribbon clay litter SDS lists
  montmorillonite with 10-15 % quartz:
  https://s3.amazonaws.com/tai-epminerals-blue-production/assets/documents/documents/436/original/US_GHS_-_Clay_BLUE_RIBBON_CAT_LITTER.pdf?1486512464
  [S] (search summary). LVM granules are already heat-treated, hard agglomerates (B07). Dry-milling them to the
  3 um d50 in the table is not shown to be within a hobbyist's reach.
- **Argon purge cost (C10).** The purge-cost statement has no calculation in the record (only lesson L025). My
  estimate: argon cuts ~0.024 W/(m.K) (0.084 to 0.060 [M]). A wall of ~0.3 m2 at ~600 W/m2 saves ~50 W, about
  $0.008/h at $0.15/kWh. A purge leaking 1 L/min of argon at an assumed ~$0.01/L costs ~$0.6/h [D, assumed
  prices]. The claim's direction holds by roughly two orders of magnitude.
- **"816 C mean" is used two ways.** The brief defines the target as an 816 C mean, but the C9 walls use 816 C as
  the hot face. Material values "at 816 C" are hot-layer properties in C9, and a real kiln wall with an 816 C mean
  would have a hotter face, beyond attapulgite's ~750 C credibility limit (F1) and close to natural DE's 871 C.
- **Not found.** I found no measured high-temperature k for any clay or attapulgite powder. The project reports the
  same gap. My web-search budget ran out before a dedicated search for kaolin/clay powder hot k could be done, so
  this absence is not established by me.

---

## Verdict table

| # | Claim (short) | Verdict | Basis |
|---|---|---|---|
| C1 | Still-air floor; <0.08 needs sub-um pores | **overstated** | Series bound with confined gas is rigorous; "still air for pores > a few um" is not (3 um → 0.054, still air only for ≳ 30 um) [D]; F7 |
| C2 | Held-out MAE 16.8 %, bias -5.9 %, calcium silicate -22-28 %, perlite -27-50 % | **holds with caveat** | Reproduced [M]. Calcium-silicate range is -13 to -33 %; 8/24 outside +-20 %; 2 points are model values; no clay or opacified-clay point; F5 |
| C3 | Loose DE + 30 % opacifier 0.092-0.094 at $0.39-0.59/L | **overstated** | k reproduced [M]. Chromite at US retail gives $0.85/L [D/S]. At efficiency 0.33, 0.104 [M]. At 10 um, 0.120 [M]. Hematite at 0.2 um is worse [M]; F2-F4 |
| C4 | Attapulgite + 30 % opacifier 0.075 at $0.54/L | **wrong** (as a sub-0.08 cheap lead) | BET 10 m2/g after 800 C [S] gives 0.116 [M]; $1.66/L at retail chromite [D]; hematite at pigment size ~0.10 [M]; F1-F4 |
| C5 | AT 60 / FS 10 / opacifier 30, 0.062 at ~$1/L | **overstated** | Reproduced [M] (chromite only; the 35 % hematite variant is 0.066 at $1.23/L). Efficiency 0.33 gives 0.074 [0.059-0.089]. Chromite at 10 um gives 0.101. Retail gives $1.66/L; F2, F4 |
| C6 | FS 20 / AT 47 / RIO 30 / fibre 3, 0.049 at $2.9/L | **overstated** | Reproduced [M]. Hematite at the 0.17-0.22 um sold size gives 0.084-0.092 [S/M]. Efficiency 0.33 gives 0.057 [M]; F3, F4 |
| C7 | 1-3 um assumed; 10 um flour gives C4 0.096, C6 0.076 | **overstated** | C4 number reproduced; "C6 0.076" is the chromite variant (C6 itself 0.078); omits the too-fine hematite case; F3, F11 |
| C8 | No chromite with lime, alkali, carbonate clay; hematite is the Cr-free option | **holds with caveat** | CaCrO4 forms 500-900 C with CaO [S]. Engine veto omits MgO/carbonate/CaO-bearing clays; retail product warns of chromate traces [S]; F9 |
| C9 | Wall thicknesses and costs | **holds with caveat** | Ledger values reproduced [M]. At retail chromite the opacified-DE walls cost ~$48-87/m2 against perlite $36/m2 [D]. Hot face 816 C is not the "816 C mean" target |
| C10 | Argon 0.060, 10 hPa ~0.047; purge uneconomic | **holds with caveat** | Numbers reproduced (IT0031-33) [M]; the argon case is AT/CHR 90/10, not C4. Purge cost not calculated in the record; my estimate agrees [D] |
| C11 | Nothing passes 0.08 conservative for < ~$1.6/L; $0.25/L only perlite | **wrong as worded** | C5 is 0.0798 conservative at $0.99/L [M]. True at retail chromite prices, for a different reason; F8 |
| C12 | LLM closed loop best, blind second, numeric worse; bug found | **overstated** | Numbers reproduced [M]. n = 2, rules disclosed only to LLMs, winners sit on the 40 % and $1/L edges; supports no general ranking; F10 |
| C13 | Own lineage held 10-15 % optimum until random/blind went to 30 % | **holds** | Lessons L012 → L038-L040 in `results/lessons.csv` show exactly this sequence [M/record] |

## What should be done before any claim is restated

1. **Attapulgite soak test.** Soak attapulgite (identity confirmed by XRD or supplier data) for 24 h at 750, 800
   and 850 C. Measure mass, linear shrinkage and, if possible, BET. If BET is below ~45 m2/g at 800 C, drop C4.
2. **Opacifier efficiency in the real mix.** Before any thermal claim, measure the efficiency of the actual retail
   chromite and hematite as bought: hot k at 0/15/30 %, or IR transmission of a 1 mm wafer.
3. **Report costs at verified retail prices with stated grain size.** Treat the FOB-bulk price as a separate,
   labelled scenario.
4. **One comparative hot heat-flow test.** Loose perlite, plain DE and DE + 30 % opacifier, at 600-800 C mean. This
   is already the project's stated next action, and nothing in this audit changes that.

# Phase II executive summary

> **Update, 2026-12-09 (Phase II-B).** The owner reopened the search. Different architectures were modelled (felts,
> foams, laminates, needle networks, oriented platelets, the kiln as a cylinder) and 39 more iterations run. The target
> is still not met by anything supported by evidence. Two new candidates reach it on the central estimate only and
> are unmeasured: an aligned vermiculite sheet (0.074 [0.055-0.103] W/(m.K), $1.10/L) and a fired ettringite needle
> body (0.073 [0.055-0.107], $1.84/L). See `PHASE_II_B.md`. The search is not declared complete.

**Nothing in this project was made or measured. Every conductivity below that is not attributed to a source is a
model result.** Conductivity k is in W/(m·K) at an 816 °C mean temperature in air, written central
[optimistic - conservative]. The target was 0.08 at a stretch cost of $0.25 per litre.

This summary was rewritten after an independent audit (`INDEPENDENT_AUDIT.md`) overturned the cheap leads of the
first draft. What the audit changed is listed below and in REPORT.md section 9a.

## The answer
**The target was not met, and no new cheap superinsulation was found.** No material is both very cheap and under 0.08
in air, and none has a measurement behind it. There is a physical reason: in air at 1 atm a body whose pores are wider
than about 30 µm conducts at least as well as still air (0.071 at 816 °C) before radiation and solid contact are
added, and even 1-3 µm pores only bring the gas term to 0.034-0.054. Getting under 0.08 needs pores well under a
micrometre, and the cheapest powder that has them in bulk and keeps them at 816 °C is fumed silica at about $22/kg.

| Question in the protocol | Answer | k at 816 °C | Cost | Confidence |
|---|---|---|---|---|
| Best for strict k | Dry-pressed tile: fumed silica 20 / kaolin 47 / zircon opacifier 30 / fibre 3, 430 kg/m³ | 0.051 [0.035-0.078] | $3.5/L [2.9-5.1] | Low-medium. At the target on the conservative case, not a pass with margin. Essentially Phase I's lead (0.052 [0.037-0.102], $4.18/L), 15 % cheaper |
| Best cheap whole wall | Plain loose natural diatomaceous earth (DE), no opacifier | 122 mm for 600 W/m² (perlite: 188 mm) | $33 per m² (perlite: $36) | Medium-high. Rests on a measured k(T) curve (0.137 at 816 °C, NBS 1963) |
| Cheapest credible material | Loose perlite, unchanged from Phase I | 0.16-0.26 | $0.19/L | High (vendor data) |
| Cheapest material that improves on perlite | Plain loose natural DE | 0.137 measured (model 0.134 [0.107-0.161]) | $0.27/L | Medium-high |
| Best novel direction | None survived scrutiny. The open question worth an experiment is a cheap opacifier with a known 0.3-3 µm size | DE + 30 % zircon opacifier: 0.099 [0.079-0.119] | $0.81/L | Low: zircon optics are assumed |
| Does anything qualify against 0.08 and $0.25/L? | **No** | | | |

## What the independent audit overturned
1. **Attapulgite clay.** The first draft's "new cheap direction" (milled cat-litter attapulgite, 0.06-0.075 at
   $0.5-1/L) assumed the clay keeps 60 m²/g of surface at 816 °C. A 2024 paper measures 77 m²/g at 500 °C and
   10 m²/g at 800 °C. The fine pores do not survive. Attapulgite is now excluded above 750 °C, which voids that
   whole lineage and the $2.5-2.9/L strict-k leads that used it.
2. **Chromite.** It was priced at $0.4-2/kg from a bulk foundry listing. US pottery retail is $9.5-28/kg with no
   stated grain size. With clays or lime it can also form hexavalent chromium when hot.
3. **Red iron oxide.** Pigment grade is 0.17-0.22 µm, far below the 1-3 µm an opacifier needs. In the model it
   barely helps (0.129 against 0.134 for plain DE). The first draft's recommendation to blend it into DE is withdrawn.
4. **The "conservative" case was not conservative enough** for opacifiers; it now uses the one measured value in
   the record (efficiency 0.25). Under it even the commercial microporous recipe made with 5 µm silicon carbide
   misses on the conservative case (0.047 [0.033-0.094]).

## What survives
- **The floor argument** (a bound, not a model).
- **Plain natural DE instead of perlite.** In a 50 mm gap at 816 °C the model gives about 1190 W/m² [960-1415]
  against about 1980 [1790-2160] for perlite: roughly 40 % less wall loss, for about $4/m² more, with nothing to mill
  or blend. Natural (uncalcined, food- or feed-grade) DE only; its limit is about 870 °C. Never pool-filter DE.
- **Opacifier does not pay at wall level.** 30 % zircon opacifier in DE saves 15 mm of wall and costs $54/m² more.
  Extra thickness of plain DE is cheaper wherever there is room.
- **The strict-k tile** is where Phase I left it: about 0.05 central, $3.5-4/L, unconfirmed.
- **Vacuum** remains the only modelled route that puts a cheap powder under 0.08 (about 0.047 at 10 hPa), and
  remains an engineering project with seal hazards, not a home build.

## Three things worth knowing
1. **The cheap leads failed on purchasing facts, not physics**: the retail price, the particle size as sold and the
   thermal stability of the retail mineral. The engine's forecasts were accurate about the model and silent about
   its premises.
2. **Language-model search was better on the surrogate and more fragile to its errors.** In a 24-evaluation
   comparison, language-model agents beat random search, differential evolution and a Gaussian-process optimiser.
   When the premises were corrected, three of the four language-model runs had no valid recipe left: they had all
   concentrated on the two flawed ingredients. The numerical arms were more scattered and kept a few.
3. **The opacifier as bought now dominates the uncertainty** of every fumed-silica body. More modelling does not
   narrow it.

## The discovery engine
An executable, resumable propose-evaluate-reflect ledger was built and used for all 77 candidates: forecasts stored
before evaluation, hash-chained records, explicit "not evaluable" results, versioned re-evaluation, 60 lessons
(17 superseded). It caught four faults in its own evaluator and one wrong belief of the investigator. It did not
catch the three wrong premises above; an independent reviewer did.

## Where the work stood at the end of Phase II
Not for lack of resources. Further modelling would refine numbers that rest on unmeasured inputs. The cheapest
decisive measurement is the power the kiln needs to hold temperature with perlite and then with plain DE
(EXPERIMENTS.md, test 1).

Files: `REPORT.md` (full account), `INDEPENDENT_AUDIT.md`, `LEAD_FORMULATIONS.md`, `EXPERIMENTS.md`,
`LOCAL_SOURCING.md`, `PRIOR_ART.md`, `discovery/README.md`, `DECISIONS.md`, `STATE.md`.

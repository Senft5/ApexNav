# Branch F notes: foams and low-temperature pore-forming routes

Caveat: the fetch tool was blocked on the one primary page tried (405) and search returned only summaries. Every number below is "snippet" (seen in a search-result summary), not read in an opened source. Treat as leads to verify.

## Q1. Conductivity at 600-900 C vs density and cell size
- Insulating firebrick K23: 513 kg/m3, k = 0.13 (260 C), 0.17 (540 C), 0.20 W/mK (815 C) [F01]; older sheet 0.16 at 538 C, 0.20 at 815 C [F02]. A Chinese CT-23 lists 0.22 at 800 C, ~500 kg/m3 [F03]. So the commercial benchmark at 816 C is 0.20, 2.5x the target.
- Alumina ceramic foam, 100 kg/m3: 0.12 W/mK at room temperature, and k RISES with temperature above ~510 C because radiation dominates, unlike the solid [F05]. A 2020 study of 75-92% porous foams to 1473 K found alumina with ~80 um pores conduction-dominated and little affected by radiation, whereas 190-400 um pores were radiation-sensitive [F04]. This supports: macro cells (>50 um) leak radiation at 800 C, and wall conduction plus gas conduction (0.071 in air at 816 C) set the floor.
- I found NO measured k at 800 C for any macro-cellular inorganic foam below about 0.2 W/mK. The lowest hot values I saw are the firebrick ones. Room-temperature values for geopolymer, silicate and alumina foams (0.04-0.12) say nothing about 816 C.
- AAC at 800 C: a hot-disk study exists [F17]; numbers not seen. Foamed gypsum, cellular glass, gel-cast foam and sawdust/perlite-clay brick 800 C data: not found. Foams with cells below 10 um at high temperature: not found (only a patent describing sub-micron pores inside a silica insulation, no k).

## Q2. Geopolymer / alkali-activated foams
- H2O2-foamed fly-ash geopolymers: 700-1400 kg/m3, k 0.1-0.2 at room temperature; strength dips at 400 C and recovers by 800 C through crystallisation [F10].
- Metakaolin foams: 259-350 kg/m3 with k 0.087-0.094 [F11]; 310 kg/m3 with k 0.073 (biomass-ash) [F12]. All room temperature. Lowest hobby-style density seen about 260 kg/m3.
- Potassium-activated metakaolin foam: shrinkage and density rise from 400 to 1200 C [F13]. No Na vs K or Si/Al foam shrinkage numbers found. Sodium systems are reported to shrink and crack, and to melt or crystallise earlier (general knowledge, not sourced here).
- Prices (snippet): sodium silicate 1 gal about $15-20 retail, $0.86/lb in IBC [F18]; metakaolin only wholesale Asian quotes of $160-180 per tonne [F19], no US retail price or particle size found. Potassium silicate, lye, 35% peroxide: price not found.

## Q3. Sodium silicate intumescence
- Microwave foaming of 100% sodium silicate: volume +500%, ~91% porosity, ~180 kg/m3, k = 0.065 W/mK, test temperature not stated [F06]; porosity up to 94% in pure water-glass foams [F07]; boric-acid-modified silicate foam k < 0.044 at < 100 kg/m3, presumably room temperature [F08].
- Collapse: sodium silicate foam is hydrated; water leaves around 600 C and untreated foam melts to a bead at red heat in a hobbyist torch test, while a MgCl2-exchanged foam survived minutes at higher heat [F09, informal]. Lime-modified Na silicate glass melts at or below ~700 C per a patent [snippet]. No data for acid leaching, ZnO or alumina additions, and no high-temperature k.

## Q4. Other decomposition routes
- Aluminium sulfate decomposes with SO3 loss from ~360 to 950 C, peak 880-950 C for the basic salt [F15]; calcination optimum ~877 C [F16]. So alum puffing leaves sulfate in the body until above the 816 C service temperature, and SO3 release during service is a hazard and a shrinkage source.
- Borax, solution-combustion, acetate, starch consolidation, egg-white and soap foaming: no quantitative data collected within budget.

## Q5. Gas in closed cells
- Glass foams sintered under Ar or N2 retain binary Ar-CO2 or N2-CO2 cell gas; the Ar-rich cells lower k at low density [F14]. Gas diffusion through walls near 800 C and getter-pulled vacuum (lime absorbing CO2): no source found.

## What would kill this idea
- Hot k data show radiation raising foam conductivity above ~500 C unless cells are small or opaque; the best measured hot reference is 0.20 at 513 kg/m3.
- Sodium silicate foam melts or dehydrates and collapses below 800 C unless converted; no evidence of a conversion that preserves cells.
- Geopolymer foams densify and shrink on heating; lowest density found ~260 kg/m3, which with 0.07 W/mK gas alone plus radiation will not reach 0.08 at 816 C.

## Still unknown
Any measured k at 800 C for geopolymer, silicate, gypsum, gel-cast or AAC foams; Na vs K and Si/Al foam shrinkage; sodium-silicate foam stability after leaching/lime/ZnO; cost of K silicate, lye, peroxide, metakaolin at US retail; alum/borax/combustion/starch foam densities; wall gas permeability near 800 C; getter-evacuated cells.

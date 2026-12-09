# Branch M notes: laminates, platelets, radiation-barrier stacks (air, 1 atm)

Basis tags: opened / snippet / estimate. Roughly 17 searches and fetches. Many primary PDFs were image-only or truncated, so several numbers are missing.

## Q1 Through-plane k of mica, vermiculite, clay and similar sheets
- Silicone-bonded phlogopite mica paper, Gund "Mica P" (opened, M03): density 1900 kg/m3, silicone binder up to 10 %. k perpendicular = 0.23 W/(m.K) at 50 C, and k horizontal = 0.21 at 250 C (ASTM E1461). Max 700 C continuous, 900 C intermittent. Both values are low-temperature and for a dense (1900 kg/m3, near-zero porosity) paper. No value near 800 C was found.
- Pamitherm 41130 phlogopite paper (snippet, M04): 0.18 W/(m.K), ISO 8301. Test temperature and density are not stated.
- Mica film/sheet, vendor snippets (M05, M06): 0.3 W/(m.K) at 20 C. A generic phlogopite board listing gives 0.4-0.8 (snippet, low quality).
- Hofmeister & Carpenter 2015 (snippet, M07) did laser-flash diffusivity on muscovite, phlogopite and biotite parallel and perpendicular to the layers (about a 10x anisotropy) and derived k up to 1000 K. I could not get the numbers.
- Clay/platelet "nacre" films: the best through-plane value found is 0.11-0.15 W/(m.K) at room temperature (snippet, M08), for synthetic fluorohectorite plus PVP polymer, anisotropy 28-33. It is polymer-bonded and tested at room temperature only. A pure cellulose film gave 0.43. I found no through-plane data above 300 C for any clay, talc, pyrophyllite or glass-flake paper, and none for ceramic-fibre paper.
- Answer: no evidence of any platelet paper below 0.1 W/(m.K) at high temperature. The lowest measured values are 0.11-0.23 near room temperature, and they are dense solids. Interfaces lower k by only about 2x to 4x relative to the crystal.

## Q2 Exfoliated vermiculite
- Vermiculite boards (K-silicate bonded; Petersen et al., Ceram. Int. 2023, opened, M09): expanded grains 84-125 kg/m3, boards about 560 kg/m3 (562 in Fig. 6). Boards expand and shrink on heating, anisotropically, more along the pressing direction. The paper states a working range of 25-1200 C. Its k-versus-temperature figures were not readable, and the gap between lamellae was not given.
- Vendor snippet (M10): a VITCAS vermiculite board lists 0.22 / 0.25 / 0.29 / 0.30 W/(m.K) for 400 / 600 / 800 / 1000 C, but the snippet's column mapping is uncertain and the datasheet itself could not be opened (the product page had no values). Treat the 800 C value (about 0.29) as unverified. This is far above 0.08.
- Loose fill is 0.063 at room temperature (snippet, M11). No data were found on aligned versus random beds, or on lamella gaps in micrometres.

## Q3 Multilayer insulation in air
- NASA Langley (Daryabeigi, M01 opened, M02 opened): gold-coated foils (10.4 um) between Saffil alumina fibre spacers, 48 kg/m3, tested 300-1300 K and 1.3e-5 to 101 kPa. Foils reduce k_eff versus fibre alone at the SAME density, and with 2 to 4 foils they beat fibre at 1.5x the density. The papers are about vacuum and low-pressure re-entry. The 101 kPa values are only in graphs I could not read. At 1.3e-2 kPa k_eff is under 0.07 (Fig. 6a axis range).
- Estimate (physics, not measured): in air the gas path alone gives 0.071 at 816 C for any gap above about 10 um. Foils only cut radiation and cannot reduce gas conduction, so a foil stack in air cannot go below the still-air value (0.071) unless the gaps are under about 1 um. I did not find a measured number to contradict this.
- Emissivity (snippet, M12): oxidised 304 stainless about 0.65 (flame-exposed plate, 800 C oxidation); stably oxidised 347 stainless 0.87-0.91, temperature range unconfirmed (M13). Oxidised metals are therefore poor reflectors. Nothing found for nickel foil, aluminium foil or mica.

## Q4 Cheap platy minerals
- Dehydroxylation (snippet, M14): talc about 800-1000 C (reported values 800 to 905 C onset, complete at 1000 C). Vermiculite dehydroxylates in steps and forms mixed-layer phases at 550-700 C, so its platy structure does not survive unchanged. Muscovite and phlogopite temperatures were not found. Phlogopite showed only partial dehydroxylation after heating to 1450 K (snippet).
- Price (snippets, M15-M17): Spectrum Chemical 325-mesh water-ground mica, 45 kg drum $1497 (about $33/kg; list shows "as low as $107", size unstated); 2.5 kg on VWR $344.6 (about $138/kg); eBay cosmetic mica 1 lb about $42 (about $93/kg). Home Depot horticultural vermiculite: $17-20 per cu ft (4 cu ft packs), about $6/kg by my estimate. I found no price for slate or shale flour, or for talc.

## Q5 Interface resistance
- Nothing quantitative found at high temperature for pressed mineral platelets or oxide particles. Kapitza data are cryogenic or atomistic. No stack calculation is possible from the literature found.

## What would kill this idea
1. Gas conduction: any layer spacing over about 1 um leaves 0.071 or more.
2. The densest, best-measured platelet products (0.18-0.3 at 50-250 C) already exceed 0.08 as solids.
3. The only 800 C board number found is about 0.29.
4. Oxidised foil emissivity is high (0.65 or more), so radiation barriers lose most of their value.
5. NASA's gain comes mainly in vacuum.

## Still unknown
Mica/vermiculite paper k at 600-900 C; through-plane k from Hofmeister; aligned versus random vermiculite beds; lamella gap sizes; 1 atm MLI numbers; nickel or aluminium foil emissivity at 800 C; mica dehydroxylation temperatures; prices of slate flour and talc; any interface resistance.

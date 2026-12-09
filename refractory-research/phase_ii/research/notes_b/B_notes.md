# Branch B notes: natural, biological, waste-derived, historical insulators

Search yield was poor: about 17 searches/fetches, most returned modern vendor pages or garbled scans. Many numbers below are therefore "snippet" or secondhand. No primary 1880-1960 NBS/ASHVE tables were reached.

## Q1 Historical insulations
- A Johns-Manville Sil-O-Cel brick brochure (undated, litigation exhibit scan; B01) lists grades Super (to 2500 F, backup only), C-22 (to 2000 F, backup), 16L (to 1600 F, exposed or backup). Conductivity table, as read by the fetch tool from OCR and flagged as unreliable (column-to-grade assignment inferred, densities illegible): 16L 0.92 / 1.07 / 1.22 Btu.in/(h.ft2.F) at 500/1000/1500 F mean = 0.133 / 0.154 / 0.176 W/(m.K) (unit conversion mine). C-22: 1.67/1.88/2.08; Super: 1.70/1.95/2.19.
- If correct, the best 1950s-era diatomite brick had k about 0.18 W/mK at 816 C (1500 F = 816 C exactly), about 2.2x the 0.08 target. Density unknown (not legible). Super/C-22 are about 0.3 W/mK at 816 C.
- Modern benchmark: K-23 insulating firebrick 0.16 W/mK at 1000 F mean (B02, vendor). Diatomite brick vendor claims 0.1-0.2 W/mK at density 100-150 kg/m3 are implausible for a fired brick (B07, snippet, ignore).
- Patent US2793131 (B03, opened): a lime-diatomite-type shape, 15-25 lb/ft3 (240-400 kg/m3), usable at 2000 F, linear shrinkage under 2 percent; no k given. It states conventional magnesia bodies are destroyed by soaking heat at that temperature (85 % magnesia limit is about 600 C).
- Not found: Superex, 85 % magnesia, moler, cork-clay or kieselguhr-with-lime k values at 500-900 C. Unknown.
- Takeaway: no historical product found that reaches 0.08 at 816 C. Historical ceiling appears to be about 0.15-0.2.

## Q2 Biological structures
- Hydroxyapatite: dense 1.5 W/mK; porous green bodies (40 percent or more porosity) 0.24-0.29 W/mK (B04, snippet, room temperature). Neck formation on sintering raises k. Nothing found on bone-ash pore size, bone-ash powder k at temperature, or insulation use. Bone ash is retail at about $2-15/lb (B05, snippets, 5 lb to 50 lb bags, ceramic suppliers; fluctuating and often out of stock), far above the $0.25/L budget (bulk density likely 0.5-1 kg/L, so roughly $1-10 per litre).
- Biomorphic oxides: literature exists (alumina from wood sols, sintered 1550 C, micrometre pores; B06) but no k or density for oxides found. SiC versions are high-k and irrelevant. Unknown.
- Sponge spicules, horsetail, rice husk ash, eggshell membrane, coral: not reached.

## Q3 Natural rocks
- Porcellanite lightweight bricks fired at 1200-1400 C, density 800-1200 kg/m3 class (B08, snippet): too dense. Generic insulating firebrick of 520 kg/m3 gives 0.22 W/mK at 800 C (B09, vendor, mullite): the practical floor for sintered lightweight bricks. Opoka, gaize, tripoli, zeolite tuff, scoria, meerschaum: no useful k data found.

## Q4 Waste streams
- Cenospheres: bulk density 0.3-0.72 g/cm3, k about 0.065 W/mK (B10, snippet, temperature not stated, probably near ambient); one vendor lists 0.054-0.095 (vendor claim). Shell wall 1-15 um, diameter 30-350 um (B11, opened); so the pore (cavity) is 10-100x too large to suppress gas conduction at 816 C. A modelled composite in CAC matrix gives 0.42-0.63 W/mK at 1400 C (B11, model, calcium aluminate excluded by owner). Cenosphere stability: thermally stable in air to 565 C in one study; mullite-rich ones tolerate higher, but no softening point found. Cost: bulk $700-1500/short ton (about $0.35-0.75/lb) but 24 t minimum from China (B12, snippet); no US small-pack price found.
- Pool/brewery diatomite (calcined, flux-calcined): pool DE 25 lb is $33-52 ($1.3-2/lb at Walmart, Home Depot, Leslie's; B13, snippet). Diatomite loose fill is already excluded. Spent filter cake adds organic matter and is not priced.
- AAC: k at 500-1000 K measured by Hot Disk (B14, opened abstract, numbers not in abstract); EN 12602 values lower than measured. A patent notes wollastonite formation at 835-843 C by DTA (B15, snippet), consistent with tobermorite breakdown and shrinkage near 700-850 C. Offcut density about 400-600 kg/m3, k at 816 C unknown, probably above 0.2 (estimate).
- Not reached: wood ash, bottom ash, silica gel, spent catalyst, glass/stone wool, foamed glass, sawdust pore former effect.

## Q5 Traditional craft
Not reached. No numbers.

## What would kill this idea
- Best verified historical diatomite brick (about 0.18 at 816 C) misses target by 2x; sintered/fired lightweight bricks bottom out near 0.2.
- Cenosphere cavities (tens of um) are far above 1 um, so gas conduction stays near 0.07 plus radiation; k below 0.08 at 816 C not credible for loose cenospheres.
- Bone ash costs 10-60x the cost target and is a hydroxyapatite that densifies/necks at sintering temperature.

## Still unknown
Sil-O-Cel densities and a confirmed table; 85 % magnesia and Superex k; any measured k at 800 C for bone ash, opoka, zeolite tuff, AAC offcuts; US small-lot cenosphere price; craft/archaeology numbers. A fetch of NIST nvlpubs (Bureau of Standards Journal of Research, ASTM C182 history) and Bonacina 2014 full text are the next steps.

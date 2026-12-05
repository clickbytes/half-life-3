# Literature packet D1 + D4 (thresholds; measured flows)

Method: DOIs checked against api.crossref.org (authors as Crossref lists them, in order). Content read at abstract level or from search snippets; items I could not read in the original are marked UNVERIFIED. Nature and ScienceDirect/MDPI pages returned redirect/403, so full texts were not read.

## Queries run
Crossref DOI lookups: 10.1038/nature11549, nature19776, s41557-025-01734-x, 10.2458/azu_js_rc.v55i2.16177, 10.1017/rdc.2021.95, plus all DOIs below. Crossref bibliographic queries for: Hua 2022; Hordijk/Steel RAF papers; Mossel & Steel; Kauffman 1986; Williams/Druffel/Bauer DOC; Beaupre & Druffel; wet-dry papers (Caimi, Ross & Deamer, Higgs, Song); freeze-thaw (Mutschler, Attwater); POC (Druffel, Hwang); soil aggregates; mats; lichens. Europe PMC abstract lookups by DOI. Web searches: Vaidya thresholds; Matange "combinatorial compression"/"population synchronicity"; wet-dry threshold; aggregate bomb 14C; sinking POC 14C; Beaupre & Druffel; BSC/mat/lichen bomb 14C; Hua 2022 data download; marine DOC fractions; mat/stromatolite/lichen profiles; marine snow POC. Fetches: Cambridge Hua 2022 page, SoilR Hua2021 doc, PCCP d5cp03057a on PMC, GitHub HUJI-MFP, EGU24-19412, Torn 2013, Rabbi 2013.

## Part D1. Thresholds

### Verified bibliographic records (Crossref)
- Vaidya, Manapat, Chen, Xulvi-Brunet, Hayden, Lehman (2012) "Spontaneous network formation among cooperative RNA replicators", Nature 491. doi:10.1038/nature11549. Abstract: fragments of Azoarcus ribozyme self-assemble into cooperative cycles and networks; a three-membered network grows cooperatively; networks outcompete selfish cycles. No concentration/size threshold in the abstract. A quantitative threshold is UNVERIFIED (needs full text). It supports "organization appears when fragments allow cooperative assembly", not a measured critical value.
- Semenov, Kraft, Ainla, Zhao, Baghbanzadeh, Campbell, Kang, Fox, Whitesides (2016) "Autocatalytic, bistable, oscillatory networks of biologically relevant organic reactions", Nature 537. doi:10.1038/nature19776. Abstract (read): thiol/amide network from thioesters + disulfides; autocatalytic cycle + trigger + inhibition; bistability and oscillations in a flow reactor (CSTR). Threshold values (trigger concentration, flow rate window) not in abstract: UNVERIFIED.
- Hordijk, Kauffman, Steel (2011) "Required levels of catalysis for emergence of autocatalytic sets in models of chemical reaction systems", Int J Mol Sci. doi:10.3390/ijms12053085. Abstract read (no numbers in it).
- Hordijk, Hein, Steel (2010) "Autocatalytic sets and the origin of life", Entropy. doi:10.3390/e12071733.
- Mossel, Steel (2005) "Random biochemical networks: the probability of self-sustaining autocatalysis", J Theor Biol. doi:10.1016/j.jtbi.2004.10.011. Abstract: "finding precisely the order of catalysation required for emergence" of self-sustaining autocatalytic networks.
- Hordijk, Steel (2004) J Theor Biol. doi:10.1016/j.jtbi.2003.11.020 (RAF detection algorithm). Hordijk, Steel (2016) J Math Chem, doi:10.1007/s10910-016-0666-z (variable catalysis distributions). Hordijk, Steel, Kauffman (2022) Life, doi:10.3390/life12111703. Hordijk, Steel, Dittrich (2018) New J Phys, doi:10.1088/1367-2630/aa9fcd. Kauffman (1986) J Theor Biol, doi:10.1016/s0022-5193(86)80047-9.
- Ross, Deamer (2016) "Dry/wet cycling and the thermodynamics and kinetics of prebiotic polymer synthesis", Life. doi:10.3390/life6030028. Higgs (2016) Life, doi:10.3390/life6020024 (theory: cycling raises mean polymer length vs a single dry phase; gradual, no sharp threshold in snippet).
- Song, Simonis, Deamer, Zare (2024) "Wet-dry cycles cause nucleic acid monomers to polymerize into long chains", PNAS. doi:10.1073/pnas.2412784121 (long chains after few cycles; per snippet).
- Caimi, Langlais, Fontana, Wunnava, Bellini, Braun, Fraccia (2025) ACS Cent Sci, doi:10.1021/acscentsci.5c00488 (2',3'-cyclic nucleotides, wet-dry; snippet: ~70% guanosine, >=20% others, 24 h cycles).
- Mutschler, Wochner, Holliger (2015) "Freeze-thaw cycles as drivers of complex ribozyme assembly", Nat Chem. doi:10.1038/nchem.2251. Attwater, Augustin, Curran, Kwok, Ohlendorf, Gianni, Holliger (2025) Nat Chem, doi:10.1038/s41557-025-01830-y (trinucleotide substrates, pH-freeze-thaw, exponential RNA replication). Contents not read: UNVERIFIED as threshold evidence.

### RAF catalysis threshold
The "~1-2 catalysed reactions per molecule" figure is from the task brief and general memory of Kauffman / Hordijk-Steel. I could not confirm it in a read text. What is confirmed: Mossel & Steel and Hordijk-Kauffman-Steel treat the emergence as a threshold in catalysis level that depends on network size; the polymer model has a sharp transition. Use as a prior; check the full text of ijms12053085 (MDPI, open access; blocked for my fetcher) before quoting a number.

### Matange et al. 2025 (Nat Chem 17(4):590-597, PMID 39939341)
Crossref authors: Kavita Matange, Vahab Rajaei, Pau Capera-Aragones, John T. Costner, Adelaide Robertson, Jennifer Seoyoung Kim, Anton S. Petrov, Jessica C. Bowman, Loren Dean Williams, Moran Frenkel-Pinter. doi:10.1038/s41557-025-01734-x. Preprint: doi:10.26434/chemrxiv-2022-s3cr2-v3.
- Abstract (Europe PMC, read): water as reactant, product and medium; oscillating water activity at near-ambient temperature ratchets near-equilibrium reactions in mixtures of organic molecules with carboxylic acids, amines, thiols, hydroxyls. Reported: (1) continuous change, no convergence; (2) combinatorial compression with stringent selection; (3) synchronicity of molecular populations.
- Design details, from a search-engine summary only (UNVERIFIED, not read in the paper): nine-component mixture, 15 wet-dry cycles, 2 days per cycle, 45 C anoxic, five replicates, no fresh reactants; HPLC, LC-MS, NMR after each cycle; compression seen at 45 C, combinatorial explosion at 85 C.
- Definition of compression (from the follow-up theory paper PCCP 2026, doi:10.1039/d5cp03057a; read on PMC12922792): few products instead of the full combinatorial set. Simulated numbers (theory, not experimental data): 12 monomers -> 144 dimers without compressor vs 23 with (84% fewer); 25 monomers -> 625 vs 49; compressor concentration above 0.3 M needed under Table 1 settings; activation-free-energy advantage ~3-5 kcal/mol; baseline 40 C; detection threshold 1e-4 M. Authors of that paper per the PMC page: Capera-Aragones, Matange, Rajaei, Pinter, Petrov, Williams, Frenkel-Pinter (author order from the page, not Crossref-checked).
- Population synchronicity: no quantitative definition obtained. UNVERIFIED.
- Data openness: could NOT determine. The Nature page was paywalled/redirected; Crossref shows no dataset relation; Unpaywall found no OA copy. No dataset DOI found. The companion PCCP paper has code at https://github.com/HUJI-MFP/Compression (simulation code only, per its Data availability statement). The group's GitHub (https://github.com/HUJI-MFP) has HPLC/LC-MS/FTIR analysis code repos (Code-for-LCMS-analysis-, MS_analysis_code) but no dataset was seen. Action: read the Data availability section on the Nature page via a browser.
- Calibration quantities that probably exist (UNVERIFIED): number of distinct species/features per cycle, fraction of possible combinations observed (compression ratio), temperature 45 vs 85 C contrast, cycle at which change/transition occurs. Theory paper gives a ready compression-ratio benchmark (above).

### Threshold table
| Quantity | Value | Source | Status |
|---|---|---|---|
| Catalysis level for RAF emergence | order set by network size; ~1-2 catalysed reactions/molecule (brief) | Mossel & Steel 2005; Hordijk et al. 2011 | number UNVERIFIED |
| Network formation in RNA fragments | cooperative 3-member network; no threshold number | Vaidya 2012 | no value in abstract |
| Bistability / oscillation in organic network | exists in flow reactor; thresholds not read | Semenov 2016 | values UNVERIFIED |
| Wet-dry polymer length | gradual increase with cycles; plateau ~40% yield in an NH4Cl system; min 30 min drying for 300-nt (patent text) | Higgs 2016 (theory); patent snippet | weak; no sharp threshold found |
| Cyclic-nucleotide polymerization | ~70% (G), >=20% (others), 24 h cycles | Caimi 2025 | snippet only |
| Compression vs temperature | compressed at ~45 C, explosion at 85 C | Matange 2025 via PCCP 2026 | second-hand |
| Compressor concentration for compression (simulation) | >0.3 M; 5 M under thermodynamic control (100x others) | PCCP 2026 | simulation, read |
| Compression ratio (simulation) | 144 -> 23 dimers (12 monomers); 625 -> 49 (25) | PCCP 2026 | simulation, read |

Overall: I found no experiment in the abstracts that shows a measured sharp transition with a quoted critical value in cycles. The evidence for "abrupt onset" is theoretical (RAF) or qualitative (bistability, network assembly).

## Part D4. Turnover / bomb-14C

### Records (Crossref-verified)
- Williams, Druffel (1987) Nature 330:246, doi:10.1038/330246a0. Bauer, Williams, Druffel (1992) Nature 357:667, doi:10.1038/357667a0 (14C of DOC fractions, Pacific and Sargasso). Druffel, Williams, Robertson, Griffin, Jull, Donahue, Toolin, Linick (1989) Radiocarbon, doi:10.1017/s003382220001211x. Numbers not read.
- Beaupre, Druffel (2009) "Constraining the propagation of bomb-radiocarbon through the DOC pool in the northeast Pacific Ocean", Deep-Sea Res I, doi:10.1016/j.dsr.2009.05.008. Finding (search summary): bomb 14C penetrated the DOC pool to >=450 m at Station M; no turnover time obtained. UNVERIFIED numbers.
- Druffel, Griffin, Coppola, Walker (2016) "Radiocarbon in dissolved organic carbon of the Atlantic Ocean", GRL, doi:10.1002/2016gl068746 (summary: >10% of deep North Atlantic DOC carries bomb 14C, implying a labile pool).
- Druffel, Williams (1990) Nature 347:172, doi:10.1038/347172a0 (bomb 14C in POC). Druffel, Bauer, Griffin, Hwang (2003) GRL, doi:10.1029/2003gl017423. Hwang, Druffel, Bauer (2006) Marine Chemistry, doi:10.1016/j.marchem.2005.10.008 (aged DOC incorporated into POC). Hwang, Druffel, Eglinton (2010) Global Biogeochem Cycles, doi:10.1029/2010gb003802.
- Torn, Kleber, Zavaleta, Zhu, Field, Trumbore (2013) Biogeosciences 10:8067, doi:10.5194/bg-10-8067-2013 (abstract read).
- Rabbi, Hua, Daniel, Lockwood, Wilson, Young (2013) Radiocarbon 55(1):127-139, doi:10.2458/azu_js_rc.v55i1.16179 (author list from a page fetch, not Crossref-checked).
- Trichet, Hatte, Fontugne (2013) "Radiocarbon dating of recent intertidal microbial mats on atoll rims", Radiocarbon. doi:10.1017/s0033822200048529 (full authors); duplicate record 10.2458/azu_js_rc.55.16230 lists only "Trichet".
- Beazley, Rickman, Ingram, Boutton, Russ (2002) Radiocarbon, doi:10.1017/s0033822200032124 (lichens, limestone carbon contaminates oxalate).
- Blattmann, Bontognali, Haghipour, Rouwendaal, Eglinton, EGU24-19412 (conference abstract, no DOI checked; middle authors as shown on page, list may be truncated).

### Turnover table
| Structure | Number | Model | Source / status |
|---|---|---|---|
| Deep ocean DOC (bulk) | 14C age ~4000 (Sargasso) to ~6000 (Pacific) yr | age, not turnover | search snippet; Bauer 1992 family |
| Surface DOC apparent age | ~1200-2000 14C yr; explained by mixing of deep refractory DOC with bomb-bearing DOC | mixing, not 1-pool | snippet citing Bauer et al. 1998; UNVERIFIED |
| Deep North Atlantic DOC | >10% bomb-bearing | labile + refractory (2 components) | Druffel 2016 summary |
| NE Pacific DOC | bomb 14C to >=450 m | pre-bomb profile reconstruction | Beaupre & Druffel 2009 summary |
| Suspended POC | Delta14C +140 permil surface to -90 permil deep Sargasso (1989) | none | snippet; transit "several years" |
| Sinking POC | transit months; Station M 3450 m traps still carry old C | mixing with old DOC/resuspension | snippet |
| Marine aggregates/marine snow | no residence-time number found | | gap |
| Microbial mat (Qatar sabkha) | Delta14C -25 permil (surface) to max ~180 permil, drop ~150 permil at base; 45-55 mm mat <=60-70 yr | bomb-spike age depth | EGU24-19412, preliminary; this is a profile through layers |
| Kopara mat (Tetiaroa) | chronology from bomb peak, reservoir effect; no turnover number read | | Trichet 2013 summary |
| Biological soil crust | no bomb-14C turnover number found; Duemig et al. say crust OC lowers mean residence time (no value) | | gap |
| Soil density fractions, CA grassland | light: fast pool 21-54% with 2-9 yr, slow pool 36-79% with >100 yr; dense: ~7% fast, ~93% very slow | two-pool, bomb 14C + elevated-CO2 label | Torn 2013, abstract read |
| Soil aggregates (macro 250-2000 um, micro 53-250 um) | active pool 1-50 d; slow 13-38 yr; stable 100s-1000s yr; micro vs macro differences +/-10 to 897 yr | three pools | Rabbi 2013 page; no inner/outer values |
| Forest light fractions (LBNL study, search snippet) | free light 75-260 yr; occluded light 70-625 yr | | UNVERIFIED reference |
| Aggregate inner vs outer | not found | | gap |
| Lichens | no bomb-14C depth profile found; limestone carbon issue for oxalate | | gap |
| Stromatolites | no bomb-pulse organic data found; mats imply fast growth | | gap |

### Atmospheric 14C curve
- Hua, Barbetti, Rakowski (2013) "Atmospheric radiocarbon for the period 1950-2010", Radiocarbon 55(4)?? vol 55 per Crossref; doi:10.2458/azu_js_rc.v55i2.16177 (issue number was not checked beyond "v55i2" in the DOI).
- Update exists: Hua, Turnbull, Santos, Rakowski, Ancapichun, De Pol-Holz, Hammer, Lehman, Levin, Miller, Palmer, Turney (2022) "Atmospheric radiocarbon for the period 1950-2019", Radiocarbon 64(4):723-745, doi:10.1017/rdc.2021.95 (online 2021).
- Data: supplementary tables at https://doi.org/10.1017/RDC.2021.95 (Cambridge): S1a NH zones 1-3 boreal summers 1950-2019; S1b SH zones 3 and 1-2 austral summers; S1c global; S2a-e monthly zonal data 1941-2019 as Delta14C and F14C. Direct file URL and file format (xlsx vs csv) NOT found; no licence statement on the page. 
- Open mirror: R package SoilR object Hua2021 (CRAN, https://search.r-project.org/CRAN/refmans/SoilR/html/Hua2021.html): list of 5 data frames (NHZone1, NHZone2, NHZone3, SHZone1-2, SHZone3) with columns Year, mean.Delta14C, sd.Delta14C, mean.F14C, sd.F14C (annual, per documentation). Also in R package ISRaD (Hua_2021).
- The 2013 supplement download location was not found: UNVERIFIED.

## (3) Downloadable datasets
- Hua et al. 2022 supplement: https://doi.org/10.1017/RDC.2021.95 (file link to be confirmed in a browser).
- SoilR Hua2021 (CRAN): https://cran.r-project.org/package=SoilR (data object Hua2021; docs URL above).
- PCCP 2026 simulation code: https://github.com/HUJI-MFP/Compression
- HUJI-MFP analysis code (HPLC/LC-MS): https://github.com/HUJI-MFP
- Matange 2025 raw data: none found.
- Qatar mat bomb profile: no data repository found.

## (4) Unverified items
1. RAF threshold "~1-2 catalysed reactions per molecule" and any Hordijk/Steel numeric formula.
2. Vaidya 2012 and Semenov 2016 numeric thresholds.
3. Matange 2025: nine components, 15 cycles, 5 replicates, 45/85 C (from a search summary); definition of synchronicity; data availability; any dataset DOI.
4. All marine DOC/POC numbers (snippets from search summaries; Bauer 1998 reference not DOI-verified; no one-pool/two-pool fits obtained for DOC or POC).
5. Forest light-fraction turnover (75-260 / 70-625 yr): reference not identified.
6. Biological soil crusts, lichens, stromatolites, aggregate inner vs outer: no bomb-14C turnover data found.
7. Qatar mat figures are from a conference abstract (preliminary); Blattmann et al. author list possibly incomplete.
8. Authors of Rabbi 2013 and PCCP 2026 taken from page text, not Crossref.
9. Hua 2013 issue number and data download; Hua 2022 file URLs and licence.

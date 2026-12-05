# Verification notes (Part 1), 5 Dec 2026

Method: every DOI fetched from Crossref (api.crossref.org/works/<DOI>), abstract from Crossref, Europe PMC (search DOI:"..."), OpenAlex (abstract inverted index) or Semantic Scholar; where all four withheld the abstract (Elsevier, Springer), a WebSearch/WebFetch was tried and the result is labelled "secondary (search summary)". Nothing below is from memory. Full query log at the end.

Reading levels: abstract = abstract read in Crossref/EPMC/OpenAlex; secondary = search-tool paraphrase of the abstract, not the abstract itself; title = Crossref title only.

| item | DOI verified | authors/year (Crossref) | what was measured | value (quoted) | reading level | census row changed and how |
|---|---|---|---|---|---|---|
| Peter 1991 Geology | 10.1130/0091-7613(1991)019<0253:CAOHPA>2.3.CO;2 YES | Peter, Peltonen, Scott et al. 1991, "14C ages of hydrothermal petroleum and carbonate in Guaymas Basin" | BULK: hydrothermal petroleum itself (AMS and conventional), plus calcite and vent-fluid CO2 | "ages for petroleum range from 4240 to 5705 B.P., ... calcite 7340 to 33,168 B.P.; CO2 in vent fluid ... 14,820 B.P." "These are not true ages, but ... the age of carbon within these materials" | abstract | DS08: replace Pearson 2005 (CO2, CH4, fatty acids) by Peter 1991 as the source for petroleum; c14_status bulk-only (petroleum is a bulk material, not a structure); carbon_code old; carbon is sedimentary OM of the upper 30 m, so offset vs source pool = older than atmosphere, source pool = sedimentary OM (value not read). Pearson 2005 stays as a separate compound/gas row. |
| Schrumpf 2013 | 10.5194/bg-10-1675-2013 YES | Schrumpf, Kaiser, Guggenberger et al. 2013 | BULK FRACTIONS: density fractions fLF, oLF, HF (heavy = mineral-associated OC) of 12 European soils, d14C/D14C | no numbers in abstract; "decrease in D14C (increase in age) of HF-OC with soil depth ... related to soil pH and DOC fluxes"; "LF at three sites ... depleted in 14C ... fossil material such as coal and lignite" | abstract | FW08: cite Schrumpf 2013 (replaces Torn 1997 for the 14C of a MAOM fraction); status bulk-only (HF is operational, not isolated MAOM structure); carbon_code not-read (no value read); values need tables. Also adds source-pool caveat: fossil C in parent material. |
| Hammes 2008 final | 10.5194/bg-5-1339-2008 YES | Hammes, Torn, Lapenas et al. 2008, "Centennial black carbon turnover observed in a Russian steppe soil" | NOT radiocarbon in the abstract: BC stocks (BPCA markers) in soils sampled 100 y apart; turnover from stock loss | "centennial soil BC turnover (293 years best estimate; range 182-541 years)"; BC stock 2.5 kg m-2 in 1900; 25% loss in a century | abstract | FW17: (1) cite final paper not bgd-5-661-2008; (2) the quoted turnover (note range 182-541, census says 212-541) is from stock change, NOT 14C: c14_status for FW17 should be unmeasured/not-read at this source, or bulk-only only if another source gives D14C of BC; fix the range. (3) BPCA = compound class. |
| Blyth 2017 | 10.1016/j.quageo.2017.02.002 YES | Blyth, Hua, Smith, Frisia, Borsato, Hellstrom 2017, "Exploring the dating of 'dirty' speleothems and cave sinters using radiocarbon dating of preserved organic matter" | BULK: non-acid-soluble organic matter of 8 flowstone-sinter samples (Roman aqueduct, Trento) + 2 dripstone samples (Lilly-Pilly Cave) | median cal ages 2232-2889 cal BP; dripstone 336 cal BP; "consistently too old when compared to known maximum ages" (aqueduct max ~1850 cal BP) | secondary (search summary; Crossref/OpenAlex withhold the abstract) | FW15: the review's "unmeasured" is wrong; status bulk-only (operational NAS-OM fraction); offset older than known age, attributed to reworking by in-situ microbes of old+modern OC. Verify against Curtin eSpace PDF (open). |
| Brown 1989 | 10.1016/0033-5894(89)90076-8 YES | Brown, Nelson, Mathewes 1989 | STRUCTURE-LEVEL concentrate: pollen concentrate samples from lake sediments, AMS | no numbers: "demonstrate for the first time the radiocarbon dating of pollen concentrate samples by AMS" | abstract | AT08/AT09: pollen concentrates exist but from sediments, not aerosol. AT08 stays unmeasured as an aerosol class; add note. AT09 (subpollen fragments) unaffected. New row GP03 uses it (sporopollenin-walled pollen). Related (Crossref): Brown 1992 10.1017/s0033822200063815 (peat), Zhou 1997 10.1017/s0033822200040868 (eolian sediments pollen), Richardson & Hall 1994 10.1017/s0033822200014582; titles only. |
| Roark 2009 | 10.1073/pnas.0810875106 YES | Roark, Guilderson, Dunbar et al. 2009, "Extreme longevity in proteinaceous deep-sea corals" | STRUCTURE (skeleton itself): 14C of proteinaceous skeleton of Gerardia sp. and Leiopathes sp. | "longest-lived Gerardia ... 2,742 years and Leiopathes 4,265 years"; radial growth 4-35 um/yr (derived longevities, not F14C) | abstract | OC18 NOT changed: OC18 is the intra-crystalline organic matrix of aragonitic coral skeleton, a different object. Roark 2009 measures the proteinaceous (horn/black coral) skeleton: new row GP04, status measured. The reviewer's pointer attaches to the wrong row. |
| Hendy & Hall 2006 | 10.1016/j.epsl.2005.11.045 YES | Hendy, Hall 2006, "The radiocarbon reservoir effect in proglacial lakes: Examples from Antarctica" | ABSTRACT NOT READ (Crossref, OpenAlex, EPMC, Semantic Scholar all withhold; Elsevier page 403) | title only: reservoir effect in proglacial Antarctic lakes. Not confirmed that microbial mats were dated. Secondary context from search (a different paper, Hall & Henderson 2001): "radiocarbon reservoir age of 3600 yr" at Lake Vida | title | FW11/FW12: do NOT change on this source; flag UNVERIFIED. Better verified: Brook 2013 (below). |
| Brook 2013 (found in search, bears on FW12) | 10.2458/azu_js_rc.55.16401 YES | Brook et al. 2013, "14C Dating of Organic Residue and Carbonate from Stromatolites in Etosha Pan, Namibia: The 14C Reservoir Effect" | BULK: organic residue and carbonate of 12 zones of a lacustrine stromatolite | "carbonate ages ranged from 34,700 to 24,700 14C yr BP and the organic ages from 15,700 to 2500 14C yr BP" | abstract | FW12: status bulk-only (organic residue, not EPS matrix isolated); carbon_code old (carbonate) vs organic nearer true age; reservoir effect = offset older for carbonate. |
| Trichet 2013 (found, bears on FW11) | 10.2458/azu_js_rc.55.16230 YES | Trichet 2013, "Radiocarbon Dating of Recent Intertidal Microbial Mats on Atoll Rims" | BULK: organic and carbonate constituents of kopara mat layers | no values in abstract; bomb-peak comparison and reservoir effect estimated | abstract | FW11: bulk-only for marine/hypersaline mats; freshwater mats still unmeasured at this depth. |
| Simkus 2016 | 10.1016/j.gca.2015.10.003 YES | Simkus, Slater, Sherwood Lollar et al. 2016, "Variations in microbial carbon sources and cycling in the deep continental subsurface" | COMPOUND (PLFA) from fracture-water biomass (compound-specific d13C and D14C), 1.1-3.3 km, South African mines; DOC/DIC D14C NOT confirmed | abstract withheld by all APIs; search summary only: PLFA and compound-specific d13C, D14C; "one reported comparison gives DOC and DIC offsets ... ambiguous" | secondary (search summary), values NOT read | DS10: status should be compound (PLFA), not bulk-only; values still unread. DS09: cannot confirm fracture-water DOC D14C; keep unmeasured (Kidd Creek) but note Simkus may hold DOC/DIC D14C for Witwatersrand sites: open full text (ScienceDirect AM link 403; PMC4817676 is not served). |
| Raymond 2005 | 10.1029/2005GL022879 YES | Raymond 2005, "The composition and transport of organic carbon in rainfall: Insights from the natural (13C and 14C) isotopes of organic carbon" | BULK: DOC/OC of rainfall incl. two hurricanes, d13C and D14C | no numbers: "OC in rain originates from multiple sources including a significant fraction from fossil fuels and marine OC"; "relic carbon" | abstract | AT13: status bulk-only for rainwater OC (cloud/fog water proper still unmeasured); relation mixed-sources; carbon_code mixed; source pools: fossil fuel + marine + modern (n >= 3). Not a structure (dissolved). |
| Humic/fulvic radiocarbon | 10.2458/azu_js_rc.55.16372 YES | Nagao 2013, "Variation of D14C and d13C values of dissolved humic and fulvic acids in the Tokachi River system" | BULK operational fractions: dissolved HA and FA isolated from river water, 4 sites 2003-2005 | "Fulvic acids had ... 123 permil higher in D14C than those of humic acids on average"; D14C falls from upper to lower and tributary sites; differences "reflect differences in transport pathways and residence times" | abstract | FW05: add Nagao 2013 as a measured-fraction source; status bulk-only (HA/FA are operational fractions); carbon_code mixed; offset HA older than FA. Not a review: no single good review found in 8 queries; Trumbore-type soil studies are in Crossref but not read. |
| Ingalls 2006 PNAS (Part 2) | CAUTION: the DOI in the task (10.1073/pnas.0600540103) is Van Mooy et al. 2006, sulfolipids, NOT Ingalls. The correct Ingalls DOI is 10.1073/pnas.0510157103 YES | Ingalls, Shah, Hansman et al. 2006, "Quantifying archaeal community autotrophy in the mesopelagic ocean using natural radiocarbon" | COMPOUND: archaeal membrane (tetraether) lipids, compound-specific D14C, N Pacific gyre, surface and 670 m | "archaea in surface waters incorporate modern carbon into their membrane lipids, and archaea at 670 m incorporate carbon that is slightly more isotopically enriched than inorganic carbon at the same depth"; autotrophy 83% | abstract | GP02. |
| Pitch Lake droplets Science 2014 | 10.1126/science.1252215 YES | Meckenstock, von Netzer, Stumpp et al. 2014, "Water droplets in oil are microhabitats for microbial life" | no 14C; microbiome, NMR, FT-ICR-MS, water isotopes | "water droplets (1 to 3 microliters) entrapped in oil ... methanogenic microbial communities actively degrading the oil"; "13.5% water content" | abstract | GP05. |
| Rillig 2001 | 10.1023/A:1010364221169 YES | Rillig, Wright, Nichols et al. 2001, "Large contribution of arbuscular mycorrhizal fungi to soil carbon pools in tropical forest soils" | BULK/operational: glomalin (glomalin-related protein extract) | OSTI report version of the abstract (title differs): "Carbon dating of glomalin indicated turnover at time scales of several years to decades" (WebFetch summary, partial quote) | secondary (OSTI report abstract via search tool; Crossref/OpenAlex lack the abstract) | GP11. |
| Santos 2012 | 10.5194/bg-9-1873-2012 YES | Santos, Alexandre, Southon et al. 2012 | BULK concentrates of phytoliths (review + SEM/EDS), prior 14C data quoted | "14C data from phytoliths extracted from living grasses ... ages of several thousand years (2-8 kyr BP)"; extraction protocols "inefficient ... may contain at least some fraction of soil-derived C" | abstract | GP01. |
| Ingalls 2004 (diatoms) | 10.1016/j.marchem.2004.06.019 YES | Ingalls, Anderson, Pearson 2004, "Radiocarbon dating of diatom-bound organic compounds" | COMPOUND from diatom frustules (per search summary: HF dissolution, prep LC-MS, AMS) | abstract withheld; values not read | title + secondary | GP01 note (diatom sub-class: compound-level 14C exists, so not unmeasured). |

## Findings that change the review

1. FW17 (Hammes 2008): the 293 y turnover is not radiocarbon; recode, and the range printed in the census (212-541) differs from Crossref abstract (182-541).
2. FW15 is not unmeasured: Blyth 2017 measured the organic matter (bulk, non-acid-soluble), results too old.
3. OC18 is untouched by Roark 2009 (different object; new row GP04).
4. DS10 is compound-level (PLFA); DS09 not confirmed from Simkus (abstract not retrievable).
5. DS08: Peter 1991 is the correct petroleum 14C source (4240-5705 B.P.).
6. Not verified (abstract unreadable): Hendy & Hall 2006, Simkus 2016 (values), Ingalls 2004 (values), Blyth 2017 (secondary only).

## Query log (Crossref / EPMC / OpenAlex / Semantic Scholar URLs run by script, in order)
- https://api.crossref.org/works/10.5194/bg-10-1675-2013
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:%2210.5194%2Fbg-10-1675-2013%22&resultType=core&format=json
- https://api.crossref.org/works/10.5194/bg-5-1339-2008
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:%2210.5194%2Fbg-5-1339-2008%22&resultType=core&format=json
- https://api.crossref.org/works/10.1073/pnas.0810875106
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:%2210.1073%2Fpnas.0810875106%22&resultType=core&format=json
- https://api.crossref.org/works/10.1016/j.epsl.2005.11.045
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:%2210.1016%2Fj.epsl.2005.11.045%22&resultType=core&format=json
- https://api.crossref.org/works/10.1016/j.gca.2015.10.003
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:%2210.1016%2Fj.gca.2015.10.003%22&resultType=core&format=json
- https://api.crossref.org/works/10.1029/2005GL022879
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:%2210.1029%2F2005GL022879%22&resultType=core&format=json
- https://api.crossref.org/works/10.1073/pnas.0600540103
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:%2210.1073%2Fpnas.0600540103%22&resultType=core&format=json
- https://api.crossref.org/works/10.5194/bg-9-1873-2012
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:%2210.5194%2Fbg-9-1873-2012%22&resultType=core&format=json
- https://api.crossref.org/works/10.1126/science.1252215
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:%2210.1126%2Fscience.1252215%22&resultType=core&format=json
- https://api.openalex.org/works/doi:10.1016/j.epsl.2005.11.045
- https://api.openalex.org/works/doi:10.1016/j.gca.2015.10.003
- https://api.openalex.org/works/doi:10.5194/bg-10-1675-2013
- https://api.openalex.org/works/doi:10.5194/bg-9-1873-2012
- https://api.semanticscholar.org/graph/v1/paper/DOI:10.1016/j.epsl.2005.11.045?fields=title,abstract,year
- https://api.semanticscholar.org/graph/v1/paper/DOI:10.1016/j.gca.2015.10.003?fields=title,abstract,year
- https://www.sciencedirect.com/science/article/am/pii/S0016703715005852
- https://pubmed search hendy
- https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4817676/fullTextXML
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A10.1016/j.gca.2015.10.003&resultType=core&format=json
- https://api.crossref.org/works?rows=5&query.bibliographic=Peter%20Rosenbauer%20Simoneit%201991%20Geology%20Guaymas%20Basin%20hydrothermal%20petroleum%20radiocarbon
- https://api.crossref.org/works?rows=5&query.bibliographic=Brown%201989%20Quaternary%20Research%20AMS%20radiocarbon%20dating%20pollen%20concentrate
- https://api.crossref.org/works?rows=5&query.bibliographic=Blyth%202017%20speleothem%20organic%20matter%20radiocarbon%20dating
- https://api.crossref.org/works?rows=5&query.bibliographic=radiocarbon%20humic%20fulvic%20acid%20fractions%20soil%20Delta14C%20review
- https://api.openalex.org/works/doi:10.1130/0091-7613(1991)019<0253:caohpa>2.3.co;2
- https://api.openalex.org/works/doi:10.1016/0033-5894(89)90076-8
- https://api.openalex.org/works/doi:10.1016/j.quageo.2017.02.002
- https://api.crossref.org/works/10.1130/0091-7613%281991%29019%3C0253%3Acaohpa%3E2.3.co%3B2
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:%2210.1130%2F0091-7613%281991%29019%3C0253%3Acaohpa%3E2.3.co%3B2%22&resultType=core&format=json
- https://api.crossref.org/works/10.1016/0033-5894%2889%2990076-8
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:%2210.1016%2F0033-5894%2889%2990076-8%22&resultType=core&format=json
- https://api.crossref.org/works/10.1016/j.quageo.2017.02.002
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:%2210.1016%2Fj.quageo.2017.02.002%22&resultType=core&format=json
- https://api.crossref.org/works?rows=5&query.bibliographic=radiocarbon%20age%20of%20humic%20acid%20and%20fulvic%20acid%20fractions%20of%20soil%20organic%20matter%20AMS
- https://api.crossref.org/works?rows=5&query.bibliographic=Delta14C%20humic%20substances%20fulvic%20acid%20humin%20radiocarbon%20dissolved%20organic%20matter%20river
- https://api.crossref.org/works?rows=5&query.bibliographic=Ingalls%202006%20archaeal%20lipids%20GDGT%20radiocarbon%20marine%20sediments
- https://api.crossref.org/works?rows=5&query.bibliographic=Pearson%20Ingalls%20compound-specific%20radiocarbon%20phospholipid%20fatty%20acids%20marine
- https://api.crossref.org/works?rows=5&query.bibliographic=Rillig%202001%20glomalin%20arbuscular%20mycorrhizal%20fungi%20soil%20carbon
- https://api.crossref.org/works?rows=5&query.bibliographic=glomalin%20radiocarbon%20age
- https://api.crossref.org/works/10.2458/azu_js_rc.55.16372
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:%2210.2458%2Fazu_js_rc.55.16372%22&resultType=core&format=json
- https://api.crossref.org/works/10.1016/j.marchem.2004.06.019
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:%2210.1016%2Fj.marchem.2004.06.019%22&resultType=core&format=json
- https://api.crossref.org/works/10.1073/pnas.0600756103
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:%2210.1073%2Fpnas.0600756103%22&resultType=core&format=json
- https://api.crossref.org/works?rows=3&query.bibliographic=Rillig%20Wright%20Nichols%20Schmidt%20Torn%20Large%20contribution%20of%20arbuscular%20mycorrhizal%20fungi%20to%20soil%20carbon%20pools%20in%20tropical%20forest%20soils
- https://api.crossref.org/works?rows=3&query.bibliographic=Ingalls%20Quantifying%20archaeal%20community%20autotrophy%20in%20the%20mesopelagic%20ocean%20using%20natural%20radiocarbon
- https://api.crossref.org/works/10.1073/pnas.0510157103
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:%2210.1073%2Fpnas.0510157103%22&resultType=core&format=json
- https://api.openalex.org/works/doi:10.1016/j.marchem.2004.06.019
- https://api.openalex.org/works/doi:10.2458/azu_js_rc.55.16372
- https://api.openalex.org/works/doi:10.1023/a:1010364221169
- https://api.crossref.org/works?rows=4&query.bibliographic=anaerobic%20methanotrophic%20archaea%20sulfate-reducing%20bacteria%20aggregates%20methane%20seep%20%CE%9414C%20lipid%20biomarkers%20radiocarbon
- https://api.crossref.org/works?rows=4&query.bibliographic=Hydrogen%20sulfide-oxidizing%20snottites%20cave%20biofilm%20acidic%20Frasassi%20Sulfur
- https://api.crossref.org/works?rows=4&query.bibliographic=Movile%20Cave%20chemoautotrophic%20microbial%20mat
- https://api.crossref.org/works?rows=4&query.bibliographic=moonmilk%20carbonate%20microbial%20cave%20formation%20radiocarbon
- https://api.crossref.org/works?rows=4&query.bibliographic=calcium%20oxalate%20rock%20crust%20lichen%20patina%20radiocarbon%20dating%20oxalate
- https://api.crossref.org/works?rows=4&query.bibliographic=sea%20ice%20extracellular%20polymeric%20substances%20brine%20channels%20gel%20exopolymer
- https://api.crossref.org/works?rows=4&query.bibliographic=extracellular%20DNA%20adsorbed%20clay%20minerals%20sediments%20persistence%20radiocarbon
- https://api.crossref.org/works?rows=4&query.bibliographic=curli%20amyloid%20biofilm%20matrix%20extracellular%20fibres%20environmental
- https://api.crossref.org/works?rows=4&query.bibliographic=ooids%20organic%20matter%20coatings%20microbial%20carbonate%20organic%20film
- https://api.crossref.org/works?rows=4&query.bibliographic=clay%20interlayer%20organic%20matter%20complexes%20smectite%20radiocarbon
- https://api.crossref.org/works?rows=4&query.bibliographic=sporopollenin%20radiocarbon%20dating
- https://api.crossref.org/works?rows=4&query.bibliographic=chitin%20radiocarbon%20dating%20cellulose%20collagen%20purified
- https://api.crossref.org/works?rows=3&query.bibliographic=Kellermann%20Autotrophy%20as%20a%20predominant%20mode%20of%20carbon%20fixation%20in%20anaerobic%20methane-oxidizing%20microbial%20communities
- https://api.crossref.org/works?rows=3&query.bibliographic=Sarbu%20chemoautotrophically%20based%20cave%20ecosystem%20Movile
- https://api.crossref.org/works?rows=3&query.bibliographic=Macalady%20snottites%20sulfur-oxidizing%20Frasassi%20cave%20biofilm
- https://api.crossref.org/works?rows=3&query.bibliographic=Krembs%20Exopolymer%20alteration%20of%20physical%20properties%20of%20sea%20ice
- https://api.crossref.org/works?rows=3&query.bibliographic=Dell%27Anno%20Danovaro%20Extracellular%20DNA%20plays%20a%20key%20role%20in%20deep-sea%20ecosystem%20functioning
- https://api.crossref.org/works?rows=3&query.bibliographic=Larsen%20Amyloid%20adhesins%20are%20abundant%20in%20natural%20biofilms
- https://api.crossref.org/works?rows=3&query.bibliographic=Mikutta%20Stabilization%20of%20organic%20matter%20association%20with%20minerals%20or%20chemical%20recalcitrance
- https://api.crossref.org/works?rows=3&query.bibliographic=Dumoulin%20calcium%20oxalate%20radiocarbon%20rock%20art
- https://api.crossref.org/works?rows=3&query.bibliographic=Summons%20ooids%20organic%20matter%20preservation%20lipid%20biomarkers
- https://api.crossref.org/works?rows=3&query.bibliographic=radiocarbon%20ages%20of%20extracellular%20DNA%20or%20ancient%20DNA%20in%20marine%20sediment%20dated%20organic
- https://api.crossref.org/works?rows=3&query.bibliographic=sea%20ice%20exopolymer%20radiocarbon%20Delta14C%20dissolved%20organic%20carbon%20sea%20ice%20brine
- https://api.openalex.org/works/doi:10.1073/pnas.1208795109
- https://api.openalex.org/works/doi:10.1126/science.272.5270.1953
- https://api.openalex.org/works/doi:10.1111/j.1462-2920.2007.01256.x
- https://api.openalex.org/works/doi:10.1073/pnas.1100701108
- https://api.openalex.org/works/doi:10.1126/science.1117475
- https://api.openalex.org/works/doi:10.1111/j.1462-2920.2007.01418.x
- https://api.openalex.org/works/doi:10.1007/s10533-005-0712-6
- https://api.openalex.org/works/doi:10.1017/rdc.2020.81
- https://api.openalex.org/works/doi:10.1111/gbi.12047
- https://api.openalex.org/works/doi:10.1007/978-90-481-9684-5_3
- https://api.openalex.org/works/doi:10.1016/j.marchem.2004.06.019
- https://api.crossref.org/works?rows=4&query.bibliographic=Pitch%20Lake%20Trinidad%20asphalt%20radiocarbon%20microbial%20carbon%20source%20Delta14C
- https://api.crossref.org/works?rows=4&query.bibliographic=radiocarbon%20Delta14C%20archaeol%20methane%20seep%20carbonate%20ANME%20lipids%20carbon%20source
- https://api.crossref.org/works?rows=4&query.bibliographic=radiocarbon%20age%20of%20extracellular%20DNA%20in%20sediment%20DNA%20adsorbed%20minerals%20turnover
- https://api.crossref.org/works?rows=4&query.bibliographic=radiocarbon%20dating%20cave%20biofilm%20snottite%20microbial%20mat%20Delta14C%20chemoautotrophic%20carbon%20source
- https://api.crossref.org/works?rows=4&query.bibliographic=radiocarbon%20sea%20ice%20exopolymer%20or%20algal%20polysaccharide%20Delta14C
- https://api.crossref.org/works?rows=4&query.bibliographic=radiocarbon%20ooid%20organic%20matter%20lipids%2014C%20carbonate%20bound
- https://api.crossref.org/works?rows=4&query.bibliographic=radiocarbon%20fungal%20hyphae%20mycorrhizal%20necromass%20age%20soil%20Delta14C
- https://api.crossref.org/works?rows=4&query.bibliographic=radiocarbon%20moonmilk%20age%20Delta14C
- https://api.openalex.org/works/doi:10.1007/s00248-010-9731-5
- https://api.openalex.org/works/doi:10.1007/s00248-010-9693-7
- https://api.openalex.org/works/doi:10.1111/gbi.12047
- https://api.openalex.org/works/doi:10.2458/azu_js_rc.55.16401
- https://api.openalex.org/works/doi:10.2458/azu_js_rc.55.16230
- https://api.openalex.org/works/doi:10.1101/2025.08.02.667857
- https://api.crossref.org/works/10.2458/azu_js_rc.55.16401
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:%2210.2458%2Fazu_js_rc.55.16401%22&resultType=core&format=json

Web tool queries (not URL-logged by script):
- WebSearch: Hendy Hall 2006 "radiocarbon reservoir effect in proglacial lakes" Antarctica abstract microbial mat reservoir age
- WebSearch: Simkus 2016 "Variations in microbial carbon sources and cycling in the deep continental subsurface" abstract D14C DOC
- WebSearch: Blyth Hua Smith 2017 "dirty" speleothems cave sinters radiocarbon dating of preserved organic matter abstract
- WebSearch: Ingalls Anderson Pearson 2004 "Radiocarbon dating of diatom-bound organic compounds" Marine Chemistry abstract
- WebSearch: Rillig Wright Nichols Schmidt Torn 2001 glomalin radiocarbon age tropical forest soils abstract Plant and Soil 233
- WebFetch (failed: 401/403/Anubis/404/redirect): oar.princeton.edu/handle/88435/pr1tq5rd6s; openpolar.no (Hendy&Hall); pmc.ncbi.nlm.nih.gov/articles/PMC4817676; earth.ox.ac.uk/node/2576001; link.springer.com (Rillig)
- WebFetch (worked): osti.gov/biblio/861340 (Rillig report abstract)
- Crossref bibliographic searches (strings): "Peter Rosenbauer Simoneit 1991 Geology Guaymas Basin hydrothermal petroleum radiocarbon"; "Brown 1989 Quaternary Research AMS radiocarbon dating pollen concentrate"; "Blyth 2017 speleothem organic matter radiocarbon dating"; "radiocarbon age of humic acid and fulvic acid fractions of soil organic matter AMS"; "Delta14C humic substances fulvic acid humin radiocarbon dissolved organic matter river"; "Ingalls 2006 archaeal lipids GDGT radiocarbon marine sediments"; "Pearson Ingalls compound-specific radiocarbon phospholipid fatty acids marine"; "Rillig 2001 glomalin ..."; "glomalin radiocarbon age"; plus the Part 2 queries (all logged as URLs above, they are query.bibliographic strings URL-encoded).

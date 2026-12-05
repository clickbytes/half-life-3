# Deep subsurface, hydrothermal and geological archives (DS): notes

Date 2026-12-05. 25 rows in deep.csv (24 classes plus DS25 "none known").

## Query log
Crossref (query.bibliographic, rows=3 each; ~75 queries, ~225 hits screened, DOIs taken from Crossref records):
- Lost City: Lang 2018; Kelley 2005; Proskurowski 2008; Bradley 2009/2010; Mehay 2013 (NOT found in Crossref, left out); Lang 2010; Lang 2006; Delacour 2008; Menez 2018; Ternieten 2021.
- Hydrothermal: Hawkes 2015; Pearson 2005; "Druffel Griffin vent DOC 14C" (0 relevant); "Cowen plume POC radiocarbon" (0 relevant); "Aeppli McNichol vent DOC" (0 relevant); McCollom 2007.
- Deep biosphere and fluids: Chivian 2008; Lin 2006; Magnabosco 2018; Simkus 2016 (found by journal/year filter); Onstott (not found as intended); Warr/Sherwood Lollar (Kidd Creek); Lollar 2002, 2008, 2014; Etiope 2013.
- Archives: Oklo (Gauthier-Lafaye, Nagy, Mossman); nanobes (Uwins, Folk, Raoult, Martel); Petsch 2001; Vandenbroucke 2007; halite (Vreeland, Schreder-Gomes; Griffith query returned nothing relevant); graphite (Ohtomo, Tashiro, Bell, Lepland, Mojzsis); stromatolites/biomarkers (Allwood, Brocks, Rasmussen, French); amber/copal ("radiocarbon dating amber copal" no relevant paper); coal balls (Phillips, Winston); groundwater DOC/colloids (Long 1992, Vilks, Hershey, Thomas, Murphy/Gorleben not found).
- Abstract retrieval: Crossref abstract field for 9 DOIs (Petsch, Proskurowski, Wiemann, Schreder-Gomes, Bell had text).
- WebSearch (3, standard): Pearson 2005 abstract; Simkus 2016 abstract; Lang 2006 abstract. Gave snippets only; Pearson Delta14C values are from a snippet.
- Reused without re-searching: facts-settings.md (Nankai, Kidd Creek, Atlantis Massif, Heuer, Beulig, Motamedi, Mueller, Holland, Sherwood Lollar 2021) and repo claims C-0004, C-0005, C-0008, C-0013, C-0014, C-0016, sources S-0004.
- Not done (budget): PubMed/bioRxiv for BA3A vesicles; Mponeng/Witwatersrand 14C beyond Simkus; hydrothermal plume POC 14C beyond three Crossref queries; Dallol/Kidd Creek (done in facts-settings).

## Honest caveats
- Δ14C values for Pearson 2005 and the McCarthy 2011 "low" values are from search snippets (UNVERIFIED). Simkus 2016 values were not read.
- DS18: the BA3A paper (Kashyap 2026) is cited from the sister repo bib; "vesicles" naming in S06 not confirmed. Abstract not read.
- DS04: Proskurowski 2008 abstract says radiocarbon "rules out seawater bicarbonate as the carbon source" but does not name the compounds; repo (Lang 2018 Table 1) says C2-C4 n.d.
- Mehay 2013 (Lost City lipid concentrations) is known only through Lang's compilation (repo).
- McCarthy 2011: Crossref year shows 2010 (online).
- "Dead by age" classes (DS15-17, 21-23) are expected-dead and not a measurement; recorded not-applicable.
- Modern contamination tests: Lang 2018 gives extraneous carbon <=3% per sample; Petsch 2001 and standard AMS blanks; none read for Kidd Creek, Nankai (no 14C at all), halite or Oklo.

## Counts
By c14_status: unmeasured 11, measured 5, not-applicable 5, bulk-only 4.
By carbon_code: unmeasured 12, dead 8, mixed 3, old 2.

## Five cheapest next measurements
1. Lost City chimney lipid-free residue F14C (DS01): one chimney fraction after exhaustive extraction; ~GBP250-500 each; would test D-0005's "dead, lipid-free" condition.
2. Kidd Creek acetate/formate 14C (DS09) from existing archived fluid; compound-specific AMS; tests whether acetate is old or young.
3. Nankai TOC and acetate F14C in an undetectable interval (DS11), from existing core; bulk AMS.
4. Holocene halite inclusion organics (DS13) vs Permian halite: contamination calibration of fluid-inclusion method.
5. Amber versus copal 14C blank (DS22): demonstrates dead/modern separation of fossil matrices; cheap control.

## Person of interest
None. Closest: DS09 (Kidd Creek fluid DOC: strongest carbon dataset, but cells are present and no structure), DS11 (Nankai undetectable zones, TOC, no structure), DS05 (serpentinite organics: cells near MQL ~10 cells cm-3). None combines old/dead own carbon, a structure, and a failed life search with a stated limit and a 14C value. DS25 records that gap.

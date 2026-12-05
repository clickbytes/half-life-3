# SP group notes: space material and laboratory references

File: space.csv (25 rows: SP01-SP13 space classes, SP14-SP16 "none known" cells, SP17-SP25 laboratory references).

## Reading level (honest)
Only Jull 1998 (abstract via PubMed, PMID 9430584) and the Jull 2000 review page (paraphrased abstract) were read for content. Everything else was verified in Crossref for the bibliographic record only (title, first author, year); content statements for those rows come from background knowledge and search snippets and are marked "secondary". No Ryugu/Bennu/chondrite-IOM 14C value was found; "unmeasured" means "searched, none found" in a budget-limited search, not proof of absence.

## Query log
Crossref (api.crossref.org, query.bibliographic, top 2-3 hits screened each, ~55 queries; DOI lookups ~25):
- DOI checks: 10.1126/science.abn9033, abn9057, 10.1038/s41550-024-02472-9, 10.1111/maps.14227, 10.1126/science.279.5349.366, 10.1038/277102a0 (found); several guessed DOIs were WRONG (10.1111/j.1945-5100.2010.01106.x is Welten 2010; 10.1016/j.gca.2004.07.034 is Boyle 2005; 10.1038/nchem.1203 and 10.1038/nchem.2403 unrelated; 10.1126/science.1089209 is Ravizza 2003) and were discarded; correct ones were found by title search.
- Title searches: Tagish Lake organic globules; organic nanoglobules De Gregorio (0 hits); Pizzarello and Shock 2010; Schmitt-Kopplin Murchison; Cody and Alexander NMR IOM (0 hits); Sandford Stardust; Elsila glycine; Duprat UCAMM; Koga microdroplets; Hanczyc 2003 (0 hits); Jull terrestrial ages of meteorites; Jull 14C Antarctic; Jull 14C organic fraction chondrite (0 hits); Ryugu/Bennu cosmogenic 14C or exposure age (0 relevant hits); Alexander IOM; Glavin 2018; Ryugu nanoglobules; Bennu nanoglobules (0); Cody 2011; Oba uracil; Parker amino acids Ryugu (irrelevant hits); Dartois UCAMM; Sokolskyi and Baum; Baum growth/division; Zhu and Szostak; Fox proteinoid; Jeewanu; Cable tholins; Kopetzki formose; Ruiz-Bermejo HCN; Hansma mica; Deamer Murchison vesicles; Dworkin ices; coacervate reviews (only Fraccia 2020 chemRxiv, not used).
- PubMed: search_articles for Jull ALH84001 (1 hit); get_article_metadata PMID 9430584 (abstract read).
Web search (3): chondrite organic 14C contamination Jull (no IOM 14C paper found); Ryugu/Bennu 14C (none; cosmogenic Ne exposure ages 5-8 Myr reported; Bennu upper metre exposure 2-7 Myr from noble gases and radionuclides, 14C not confirmed); Sokolskyi and Baum (Life 2024 DOI via PMC ID converter: 10.3390/life14030284, Crossref record itself not fetched).
WebFetch: Cambridge page for Jull 2000 (paraphrase only).
Not done (budget): IDP-specific review; Hanczyc 2003 and De Gregorio 2010 and Cody and Alexander 2005 DOIs; Hayabusa2 14C in Ryugu by any lab; meteorite organic 14C beyond Jull 1998; "organized elements" history check.

## Key point on the meaning of 14C for space rows
In meteorites and returned samples 14C is cosmogenic (spallation) plus terrestrial contamination. It is a clock for the stone, not an alibi of biological origin. Its use for the organic fraction is as a CONTAMINATION TEST (Jull 1998: low-T organic fractions at 40-60 percent of modern carbon = terrestrial). Falls recovered on ice (Tagish Lake) and sealed returned samples (Ryugu) are the low-contamination end. For laboratory rows the 14C is set by the feedstock: biogenic (modern/bomb) vs petrochemical (dead); suppliers rarely state it.

## Counts (from space.csv, 25 rows)
- c14_status: unmeasured 14 (SP01-SP04, SP07-SP13, and the three none-known rows SP14-SP16), not-applicable 9 (laboratory SP17-SP25), bulk-only 1 (SP05), measured 1 (SP06).
- carbon_code: unmeasured 12, not-applicable 12 (9 lab + 3 none-known), mixed 1 (SP06). No row is modern, bomb, old or dead by measurement.

## Five cheapest next measurements that could change a verdict
1. Bulk 14C of the IOM of a fall recovered on ice (Tagish Lake) vs an Antarctic find of the same group (SP01): AMS ~£250-500 per sample, indicative; a modern value reveals contamination, near-zero plus cosmogenic supports indigenous.
2. 14C of the carbon feedstock lots (fatty acids, polymers, methane) behind lab reference rows SP17-SP25: ~£250-500 per lot, indicative; fixes the reference carbon code (modern vs dead) before any lab structure is compared.
3. 14C of Ryugu IOM (SP10): ~£250-500 per sample, indicative, but sample allocation is the limit, not cost.
4. Compound-specific 14C of one amino acid or carboxylic acid from a CM fall (SP03): bulk AMS price ~£250-500 plus preparation, indicative.
5. 14C of the Murchison vesicle-forming extract (SP04) vs a lab fatty-acid control: ~£250-500 per sample, indicative.

## Person of interest
None in this group. Space-material organics are non-biological by consensus and have no Earth-surface carbon cycle, so old or dead carbon would not be a puzzle (it is expected, apart from cosmogenic 14C and contamination). They matter as controls: SP06 (contaminated organic fraction) and SP10/SP12 (sealed samples) bracket what contamination looks like. Laboratory rows carry whatever carbon their feedstock carries. UNVERIFIED items are flagged in the notes column.

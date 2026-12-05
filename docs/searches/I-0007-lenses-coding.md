# I-0007 lens table: coding decisions

Input: the lenses packet of 5 December 2026 (half-life-3-demo, docs/research/2026-12-05/lenses.md). Output: `data/lenses.csv`, 56 rows. Every DOI was resolved in Crossref (api.crossref.org/works/DOI) on 5 December 2026; first author and year are as Crossref lists them (one family name was upper-case in Crossref, GLAVIN 2012, and is normalised). The second pass for abstracts is logged below; the current tallies are in the section 'Current state' at the end.

## Rules applied

1. **Reading level.** A = a Crossref abstract exists and supports the row's words; B = the DOI resolves and title, author, year match, but there is no abstract in Crossref or the row is from the packet's unread part. Rows from B sources carry only what the title says.
2. **One result, one lens.** A published measurement is `counted=yes` in one lens only. Its mirror rows in other lenses are `counted=no` with a note. Applied to Poinar 1996 (single D/L result) for GP03 and DS22 (chirality rows not counted), Yuen 1984 (isotope result; its distribution row not counted), Sherwood Lollar 2002 for DS20 (isotope result; distribution row not counted).
3. **The same paper on two classes** (Proskurowski, Konn, Kaiser, McCarthy 2007, Bray, Sherwood Lollar) is counted once per class, because each class's own material is read; the note says so.
4. **DS03 distribution.** SUPERSEDED (review, issue 13): the Konn 2009 distribution rows for DS03 and DS04 are `counted=no` (C9+ fraction, not methane or C2-C4; inventory; delta13C did not allow conclusive support or rejection). DS03 and DS04 rest on one isotope trend (Proskurowski 2008).
5. **SP11 and SP12 chirality.** SUPERSEDED by the second pass: SP12 chirality is A and counted (Glavin 2025 abstract: all chiral non-protein amino acids racemic or nearly so); SP11 chirality stays B, counted=no, because its abstract states no chirality result. Caveat: racemic is what abiotic synthesis gives, but racemization also erases a biological excess.
6. **Molecular complexity** (assembly index; Marshall 2021, Jirasek 2024, Hazen 2024, Lukaszyk 2024) is not a column: it is a debated proposal and is described elsewhere.
7. **Not the class's own material, not counted:** DS24 Szabo 1996 (shallow aquifer, method exemplar); DS21 Philippot 2007, Farquhar 2000, Ueno 2008 (sulfide grains and atmospheric context, not mat organic matter; Philippot is also contested); FW23 Appleby 1978, FW07 Remusat 2012, FW08 Kleber 2021 (method or review, not a lens result); DS20 McCollom 1999 (laboratory reference); SP03 Avnir 2024 (re-interpretation of earlier ee values).
8. **Compound inventories are not distributions.** SP11 Naraoka 2023 and SP12 Glavin 2025 list compound classes detected; no abundance pattern is in the abstract. Rows kept, `counted=no`. The packet matrix called these "measured"; if counted, SP12 would gain a second A-level lens (pathway, distribution).
9. **Host-phase rows counted** (FW14, FW15, FW16, FW23, SP05): the measurement is on the host mineral or layer that is the class's unit; notes say it ages or characterises the host, not the organic carbon.
10. `says` for Poinar (preservation filter, not an age) is coded `age`, the nearest allowed value; Kele 2015 (carbonate temperature) and Woebken 2014 (which cells fix N2) are coded `pathway` for the same reason; notes say so.

## Left out: objects with no census class

Methane clumped isotopes (Stolper 2014, Wang 2015, Labidi 2020); meteorite carbonate Delta47 (Halevy 2011, Guo 2007); mineral assembly indices (Hazen 2024, complexity lens); ostrich eggshell racemization (Demarchi 2016); Nodularia aggregates (Klawonn 2015); Fe isotopes (Croal 2004, Conway 2014; no study found on Fe-organic colloids, so OC14 and FW04 get no row); Antarctic ice 10Be (Raisbeck 1981); NanoSIMS method reference (Pett-Ridge 2012); leaf waxes and CPI (Eglinton 1967, Kuhn 2010; no census class for terrestrial lipids found); Kidd Creek H2 (Lollar 2014); Dresser microfossils (Wacey 2011); Roark 2009 (14C of GP04, not a lens). Absence of a row means not found in the packet's Crossref pass, not that nobody measured.

## B-level rows (30) - SUPERSEDED by the second pass; list kept as the record of the first pass. The 10 rows still at B are named in the second-pass table.

- FW23 / other-clocks / Bihari 2018 (10.1016/j.jenvrad.2017.10.009), counted=yes
- FW23 / other-clocks / Appleby 1978 (10.1016/S0341-8162(78)80002-2), counted=no
- DS09 / other-clocks / Holland 2013 (10.1038/nature12127), counted=yes
- FW15 / other-clocks / Cheng 2016 (10.1038/nature18591), counted=yes
- SP05 / other-clocks / Welten 2015 (10.1007/978-94-007-6304-3_164), counted=yes
- FW16 / other-clocks / Liu 2008 (10.1016/j.geomorph.2007.03.015), counted=yes
- OC19 / other-clocks / Penkman 2008 (10.1016/j.quageo.2007.07.001), counted=yes
- DS22 / other-clocks / Bada 1994 (10.1016/0016-7037(94)90185-6), counted=yes
- DS09 / pathway-isotopes / Sherwood Lollar 2002 (10.1038/416522a), counted=yes
- DS20 / pathway-isotopes / Sherwood Lollar 2002 (10.1038/416522a), counted=yes
- FW14 / pathway-isotopes / Kele 2015 (10.1016/j.gca.2015.06.032), counted=yes
- OC05 / pathway-isotopes / McCarthy 2007 (10.1016/j.gca.2007.06.061), counted=yes
- OC06 / pathway-isotopes / McCarthy 2007 (10.1016/j.gca.2007.06.061), counted=yes
- DS21 / pathway-isotopes / Ueno 2008 (10.1016/j.gca.2008.08.026), counted=no
- SP03 / pathway-isotopes / Yuen 1984 (10.1038/307252a0), counted=yes
- SP03 / distribution / Yuen 1984 (10.1038/307252a0), counted=no
- FW07 / labels / Vogel 2014 (10.1038/ncomms3947), counted=yes
- FW07 / labels / Remusat 2012 (10.1021/es203745k), counted=no
- FW18 / labels / Clode 2009 (10.1104/pp.109.141499), counted=yes
- FW08 / labels / Kleber 2021 (10.1038/s43017-021-00162-y), counted=no
- SP11 / chirality / Naraoka 2023 (10.1126/science.abn9033), counted=no
- SP12 / chirality / Glavin 2025 (10.1038/s41550-024-02472-9), counted=no
- DS03 / distribution / Konn 2009 (10.1016/j.chemgeo.2008.10.034), counted=yes
- DS04 / distribution / Konn 2009 (10.1016/j.chemgeo.2008.10.034), counted=yes
- DS20 / distribution / McCollom 1999 (10.1023/A:1006592502746), counted=no
- DS20 / distribution / Sherwood Lollar 2002 (10.1038/416522a), counted=no
- DS20 / distribution / Bray 1961 (10.1016/0016-7037(61)90069-2), counted=yes
- DS15 / distribution / Bray 1961 (10.1016/0016-7037(61)90069-2), counted=yes
- DS05 / distribution / Ménez 2018 (10.1038/s41586-018-0684-z), counted=yes
- SP03 / distribution / Sephton 2002 (10.1039/B103775G), counted=yes

## Second pass (B → A)

Date: 5 December 2026. Sources tried for each DOI, in order: Crossref `abstract` field (already empty for all 30 rows except the two Science/Nature Astronomy items below), Europe PMC REST (`query=DOI:<doi>&resultType=core`), OpenAlex abstract index, Semantic Scholar, the DOI landing page (doi.org), and, where an open-access copy is listed, that copy's abstract page. A row is upgraded only where the abstract text was read; the quote is in the row's notes. 30 B rows (24 distinct DOIs): 20 upgraded to A (one of them with a corrected result), 0 contradicted outright, 10 stay B.

| DOI | Source tried | Outcome |
|---|---|---|
| 10.1016/j.jenvrad.2017.10.009 (Bihari 2018, FW23) | Crossref none; Europe PMC abstract | A. Row corrected: markers are 210Pbex, 137Cs and 241Am (not 239+240Pu) |
| 10.1016/S0341-8162(78)80002-2 (Appleby 1978, FW23) | Crossref, Europe PMC (0 hits), OpenAlex, Semantic Scholar (abstract elided by publisher), doi.org | none obtainable; stays B |
| 10.1038/nature12127 (Holland 2013, DS09) | Europe PMC | A ("minimum mean residence time ... about 1.5 billion years") |
| 10.1038/nature18591 (Cheng 2016, FW15) | Europe PMC | A (640,000 yr U/Th-dated record) |
| 10.1007/978-94-007-6304-3_164 (Welten 2015, SP05) | Crossref, Europe PMC (0), OpenAlex, Semantic Scholar (404), doi.org | none obtainable; stays B |
| 10.1016/j.geomorph.2007.03.015 (Liu 2008, FW16) | Crossref, Europe PMC (0), OpenAlex, Semantic Scholar (elided), doi.org | none obtainable; stays B |
| 10.1016/j.quageo.2007.07.001 (Penkman 2008, OC19) | Europe PMC | A (intra-crystalline fraction "approximates a closed system"); class mapping (opercula vs shell matrix) still the packet's |
| 10.1016/0016-7037(94)90185-6 (Bada 1994, DS22) | Crossref, Europe PMC (0), OpenAlex, Semantic Scholar (elided), doi.org | none obtainable; stays B |
| 10.1038/416522a (Sherwood Lollar 2002; DS09, DS20 x2) | Europe PMC | A for all three rows (DS20 distribution mirror stays counted=no) |
| 10.1016/j.gca.2015.06.032 (Kele 2015, FW14) | Crossref, Europe PMC (0), Semantic Scholar (elided); abstract read in the open accepted manuscript (real.mtak.hu) | A (Delta47 temperature regression, 6-95 C) |
| 10.1016/j.gca.2007.06.061 (McCarthy 2007; OC05, OC06) | Crossref, Europe PMC (0), OpenAlex, Semantic Scholar (elided), doi.org | none obtainable; both stay B |
| 10.1016/j.gca.2008.08.026 (Ueno 2008, DS21) | same four | none obtainable; stays B (counted=no anyway) |
| 10.1038/307252a0 (Yuen 1984; SP03 x2) | Europe PMC | A for both rows (distribution row stays counted=no) |
| 10.1038/ncomms3947 (Vogel 2014, FW07) | Europe PMC | A |
| 10.1021/es203745k (Remusat 2012, FW07) | Europe PMC | A, counted=no (method paper) |
| 10.1104/pp.109.141499 (Clode 2009, FW18) | Europe PMC | A |
| 10.1038/s43017-021-00162-y (Kleber 2021, FW08) | Europe PMC (0), OpenAlex none; abstract on doi.org landing page | A, counted=no (review) |
| 10.1126/science.abn9033 (Naraoka 2023, SP11 chirality) | Crossref and Europe PMC abstract read | stays B: abstract gives no chirality or ee result, only "properties consistent with an abiotic origin" |
| 10.1038/s41550-024-02472-9 (Glavin 2025, SP12 chirality) | Crossref and Europe PMC abstract | A, counted=yes: "All chiral non-protein amino acids were racemic or nearly so". No other counted SP12 row uses this result (pathway row is 15N enrichment; distribution row is an uncounted inventory), so counting it does not double-use a result. This applies the correction flagged in rule 5. |
| 10.1016/j.chemgeo.2008.10.034 (Konn 2009; DS03, DS04) | Crossref, Europe PMC (0), OpenAlex, Semantic Scholar (elided); abstract read in the open publisher PDF (lirias.kuleuven.be) | A (compounds detected; delta13C "did not allow conclusive support or rejection of an abiogenic origin") |
| 10.1023/A:1006592502746 (McCollom 1999, DS20) | Europe PMC | A, counted=no (laboratory reference) |
| 10.1016/0016-7037(61)90069-2 (Bray 1961; DS20, DS15) | Crossref, Europe PMC (0), OpenAlex, Semantic Scholar (elided), doi.org | none obtainable; both stay B |
| 10.1038/s41586-018-0684-z (Menez 2018, DS05) | Europe PMC | A |
| 10.1039/B103775G (Sephton 2002, SP03) | Europe PMC | A (review of compound classes) |

Effect on counts: classes with at least two counted lenses at level A rose from 2 (1 structure, 1 non-structure) to 6 (2 structure, 4 non-structure). The new ones are DS03, DS04, DS09 (non-structure) and SP12 (structure). A lens counts once per class even when two rows share a paper.

## Review changes (issue 13)

- `material` column added after `counted`: `host` where the measurement is on the host phase, not the class's unit (Kele 2015, Cheng 2016, Holland 2013, Welten 2015, and the three DS21 sulfur-isotope rows); every other row `own` (FW23 bulk layer and FW16 stay own). `method` column added last, filled on other-clocks rows (14C, 210Pb, 137Cs, 3H, U-Th, 36Cl, noble-gas, AAR); empty elsewhere, and empty for Liu 2008 (varnish microlamination is not on the list).
- counted=no added: DS03 and DS04 Konn 2009 (C9+ inventory, delta13C inconclusive); FW18 Clode 2009 (not mucilage); DS09 Sherwood Lollar 2002 (same shield-gas samples that DS20 counts; C1-C4 alkanes are not DOC); reviews Etiope 2013, Sephton 2001 (compiles Yuen 1984), Sephton 2002, Welten 2015; DS05 Menez 2018 (detection and mineral association, an inventory; cells, hydrocarbons and contamination nearby).
- Rule 8 (inventory vs distribution) applied consistently: Naraoka 2023 stays counted=no, Glavin 2025 distribution stays counted=no (its abstract does mention relative abundances, but it uses the same amino-acid runs as the chirality row), and Schmitt-Kopplin 2010 (a list of molecular formulas, diversity, no abundance pattern) is now counted=no.
- `says` recoded to `pathway` for OC05 and OC06 chirality rows (McCarthy 1998, Kaiser and Benner 2008); caveat added that D/L also rises by abiotic racemization.
- OC19 Penkman 2008: the shell is the unit (four taxa, no opercula); closed system holds for gastropods, not for the bivalve C. fluminalis. Holland 2013 result says Timmins (Kidd Creek is identified outside the abstract). Abstract quotes in notes now name the source tried.

## Current state

56 rows. Reading level: A 46, B 10. Counted: 30 yes (24 at A, 6 at B), 26 no. Material: own 49, host 7 (3 counted at A: Kele, Cheng, Holland).

Classes (is_structure=yes, not duplicate) with a counted own lens at level A: 11 with host rows counted, 9 with host rows excluded. Structures with at least 2 independent counted lenses at A: 2 either way (GP06, SP12). Non-structures with at least 2: 1 either way (SP03).

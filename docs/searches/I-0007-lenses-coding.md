# I-0007 lens table: coding decisions

Input: the lenses packet of 5 December 2026 (half-life-3-demo, docs/research/2026-12-05/lenses.md). Output: `data/lenses.csv`, 56 rows. Every DOI was resolved in Crossref (api.crossref.org/works/DOI) on 5 December 2026; first author and year are as Crossref lists them (one family name was upper-case in Crossref, GLAVIN 2012, and is normalised). A second pass for abstracts at bibliographic level is still owed by the method of I-0007.

## Rules applied

1. **Reading level.** A = a Crossref abstract exists and supports the row's words; B = the DOI resolves and title, author, year match, but there is no abstract in Crossref or the row is from the packet's unread part. Rows from B sources carry only what the title says.
2. **One result, one lens.** A published measurement is `counted=yes` in one lens only. Its mirror rows in other lenses are `counted=no` with a note. Applied to Poinar 1996 (single D/L result) for GP03 and DS22 (chirality rows not counted), Yuen 1984 (isotope result; its distribution row not counted), Sherwood Lollar 2002 for DS20 (isotope result; distribution row not counted).
3. **The same paper on two classes** (Proskurowski, Konn, Kaiser, McCarthy 2007, Bray, Sherwood Lollar) is counted once per class, because each class's own material is read; the note says so.
4. **DS03 distribution** does not reuse the Proskurowski isotope trend (pathway). No Proskurowski row exists under distribution; the distribution row is Konn 2009 (B).
5. **SP11 and SP12 chirality** are `reading_level=B`, `counted=no` ("measured, not read"). Caveat for the reviewer: the Crossref abstract of Glavin 2025 does say all chiral non-protein amino acids were racemic or nearly so. The packet marked it unread; this pass does not code it, because the pass that finds a gap does not fill it. It is a correction pass for later (would move SP12 chirality to A).
6. **Molecular complexity** (assembly index; Marshall 2021, Jirasek 2024, Hazen 2024, Lukaszyk 2024) is not a column: it is a debated proposal and is described elsewhere.
7. **Not the class's own material, not counted:** DS24 Szabo 1996 (shallow aquifer, method exemplar); DS21 Philippot 2007, Farquhar 2000, Ueno 2008 (sulfide grains and atmospheric context, not mat organic matter; Philippot is also contested); FW23 Appleby 1978, FW07 Remusat 2012, FW08 Kleber 2021 (method or review, not a lens result); DS20 McCollom 1999 (laboratory reference); SP03 Avnir 2024 (re-interpretation of earlier ee values).
8. **Compound inventories are not distributions.** SP11 Naraoka 2023 and SP12 Glavin 2025 list compound classes detected; no abundance pattern is in the abstract. Rows kept, `counted=no`. The packet matrix called these "measured"; if counted, SP12 would gain a second A-level lens (pathway, distribution).
9. **Host-phase rows counted** (FW14, FW15, FW16, FW23, SP05): the measurement is on the host mineral or layer that is the class's unit; notes say it ages or characterises the host, not the organic carbon.
10. `says` for Poinar (preservation filter, not an age) is coded `age`, the nearest allowed value; Kele 2015 (carbonate temperature) and Woebken 2014 (which cells fix N2) are coded `pathway` for the same reason; notes say so.

## Left out: objects with no census class

Methane clumped isotopes (Stolper 2014, Wang 2015, Labidi 2020); meteorite carbonate Delta47 (Halevy 2011, Guo 2007); mineral assembly indices (Hazen 2024, complexity lens); ostrich eggshell racemization (Demarchi 2016); Nodularia aggregates (Klawonn 2015); Fe isotopes (Croal 2004, Conway 2014; no study found on Fe-organic colloids, so OC14 and FW04 get no row); Antarctic ice 10Be (Raisbeck 1981); NanoSIMS method reference (Pett-Ridge 2012); leaf waxes and CPI (Eglinton 1967, Kuhn 2010; no census class for terrestrial lipids found); Kidd Creek H2 (Lollar 2014); Dresser microfossils (Wacey 2011); Roark 2009 (14C of GP04, not a lens). Absence of a row means not found in the packet's Crossref pass, not that nobody measured.

## B-level rows (30)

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

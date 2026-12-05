# Atmosphere and ice (AT) census notes

24 rows in atmosphere.csv (AT24 is the "none known" row). All DOIs resolved in Crossref (https://api.crossref.org/works/<DOI>) unless noted below. Reading level is abstract (Crossref abstract field) except where a row says secondary/title-level: for those no 14C numbers were read and none are asserted.

## Honest summary
Aerosol 14C is almost entirely bulk-only by fraction (OC, EC, WSOC, WIOC, DOC): it apportions fossil vs non-fossil sources of a fraction, and never measures a single structure (tar ball, film, gel, pollen fragment, INP macromolecule). The only "measured" rows (AT19-AT21) are fractions that are the unit by definition (BC, ice-core OC/EC, WIOC/DOC); they give source or age, not a structure verdict. Most structural classes are unmeasured.

## Verification log (Crossref)
Verified by DOI lookup: Szidat 2006 10.1029/2005jd006590; Szidat 2004 10.1017/s0033822200039783 (Radiocarbon, not otherwise used); Szidat 2009 10.5194/acp-9-1521-2009; Gustafsson 2009 10.1126/science.1164857; Zhang 2015 10.5194/acp-15-1299-2015; Zhang 2016 10.1021/acs.est.6b00351; Kirillova 2014 10.1002/2013jd020041 and 10.5194/acp-14-1413-2014; Weber 2007; Schichtel 2008 10.1029/2007jd008605; Jenk 2006 10.5194/acp-6-5381-2006; Uglietti 2016 10.5194/tc-10-3091-2016; Hoffmann 2017 10.1017/rdc.2017.99; Fang 2021 10.5194/tc-15-1537-2021; Hua 2013 10.2458/azu_js_rc.v55i2.16177; Hallquist 2009; Jimenez 2009 10.1126/science.1180353; Andreae 2006; Laskin 2015; Posfai 2004; Adachi 2011; Bond 2013; Winiger 2019; Wang 2025 10.1029/2024gl113764; Ceburnis 2011; Quinn 2014, 2015; O'Dowd 2004; Orellana 2011; Bigg 2008; Despres 2012; Jaenicke 2005 10.1126/science.1106335; Pummer 2012; Wilson 2015 10.1038/nature14986; Matthews 2023; Conen 2011; Hill 2016; Kunert 2019; Kanji 2017; Murray 2012; Herckes 2006; Ervens 2011; Gill 1983; Stibal 2010; Williamson 2019; Hood 2009 10.1038/nature08580; Stubbins 2012 10.1038/ngeo1403; Singer 2012; Lawson 2014; Hood 2015; Wadham 2019; Legrand 2013; Antony 2014 10.1021/es405246a; Karl 1999; Priscu 1999; Christner 2006; Bulat 2004.
Not found / dropped: Leck and Bigg 2005 GRL (DOI guessed, 404); Keene 2007 (my DOI resolved to a different paper, dropped); Donaldson and Vaida 2006 10.1021/cr040365k (not confirmed); Hoffmann 2018 "Highly precise 14C of WIOC" (not found; the 2017 REFILOX paper is the verified one). Zhang Y.-L. radiocarbon WSOC papers not located beyond Zhang 2015/2016. Szidat/Gustafsson/Zhang/Uglietti/Jenk/Hoffmann/Fang all located. A DOI I guessed for Jaenicke (10.1126/science.1101305) was wrong; the correct one is 10.1126/science.1106335.
Reading level: none read at full text. Rows with "secondary" (Hood 2009, Stubbins 2012, Kirillova 2014, Laskin 2015, Gill 1983) report titles only; 14C numbers were NOT read. Mark them UNVERIFIED for any value.

## Query log (database, string, hits screened)
Crossref bibliographic/title queries (rows 2-3 each, ~70 queries, ~150 hits screened): Szidat fossil biomass-burning Zurich; Szidat carbonaceous fractions; Zhang WIOC China haze; Gustafsson brown clouds; Uglietti glacier ice; Jenk Alpine ice core; Hoffmann WIOC ice; Fang DOC ice; Hua 1950-2010; Szidat Goteborg; Zhang/Kirillova WSOC; BC Himalaya radiocarbon; Vostok accretion ice (Priscu, Karl, Bulat); SOA reviews (Jimenez, Hallquist); BrC (Andreae, Laskin); tar balls (Posfai, Adachi); BC (Bond); sea spray (Facchini, Quinn, Russell, Ceburnis); bioaerosol (Jaenicke, Despres, Steiner pollen); fog (Herckes); gels in clouds (no relevant hits); dust organics 14C (no hits); cryoconite radiocarbon (no hits); tar ball nanoSIMS (no hits); ice nucleating macromolecules (Pummer, Kunert, Hill, Conen). PubMed (2 queries: Hood 2009, Stubbins 2012): 0 hits, PubMed not useful for these. No web search used.

## Counts
By c14_status: unmeasured 13, bulk-only 8, measured 3.
By carbon_code: unmeasured 13, mixed 9, modern 1, old 1. (AT21 set to mixed; AT11 modern; AT18 old.)

## Five cheapest next measurements that could change a verdict
1. Cryoconite (AT17): bulk and BC-separated 14C, a few mg, ~one AMS per fraction; separates algal modern carbon from fossil BC and old dust organics.
2. Dust organic fraction (AT23): bulk 14C of Saharan/Asian dust or loess organics, mg dust; tests pre-aged mineral-bound carbon.
3. Fog/cloud water DOC (AT13): L-scale sample, one AMS each; unmeasured gap.
4. Soil-derived ice-nucleating macromolecules (AT10): purified INP fraction, ug C, one AMS; tests whether biological INPs carry old soil carbon.
5. Tar ball picked particles (AT06): LA-AMS or filter-picking, a few ug C; first tar-ball 14C ever.
All indicative at AMS ~£250-500 or €330-385 per sample; nanoSIMS ~€800-1100 per day for imaging pre-screens.

## Person-of-interest candidates (old/dead own carbon, structure, no life detected)
None established. Fossil soot (AT07, AT19) is dead and structured but of known combustion origin. Weak hypotheses only: dust-borne organics (AT23), glacier DOC (AT18, which Stubbins 2012 attributes to anthropogenic aerosol), and Vostok accretion ice organics (AT22, if contamination is excluded). All three need measurement before any claim.

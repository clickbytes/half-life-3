# Freshwater, soil and sediment census (prefix FW) - notes

Output: freshwater.csv, 25 rows (23 classes plus 2 "none known" cells). Crossref was queried by bibliographic search; DOIs below were returned by Crossref with the listed first author and year. Abstract-level reading only; no full texts opened. Numbers stated in the CSV come from Crossref abstracts (Marwick 2015, Mann 2015, Chanton 2008, Hammes 2008, Leifeld 2015, Beck 1998, Zale 1994); other 14C values are marked "not read".

## Query log (database: Crossref REST, query.bibliographic, top 2 hits screened each; ~90 queries in 3 batches)
Batch 1 (30 title-style queries; many hit HTTP 429 and were rerun in batch 2): soil 14C (Trumbore, Torn), river 14C (Raymond, Marwick, Mayorga), MAOM/POM (Lavallee, Schmidt), microaggregates, Fe-OM (Lalonde, Chen, Eusterhues), humic (Sutton), TEP (Passow), biofilm, cryoconite, photogranules, speleothem 14C (Genty), varnish (Liu, Beck, Dorn), black carbon, permafrost, varves, crusts, microbial mats, root mucilage.
Batch 2 (29 queries): same plus Spencer 2015, Vonk 2013, Droppo 2001, Six 2002, Kleber 2015, Blyth 2008; topic queries "radiocarbon biological soil crust organic carbon age bomb" (0 relevant) and "radiocarbon extracellular polymeric substances biofilm microbial mat 14C" (0 relevant).
Batch 3 (32 queries): topic queries for humic/fulvic 14C (0 relevant), peat 14C (Chanton 2008 found), cryoconite 14C (0), black carbon 14C (Hammes, Leifeld), microbialite 14C (0), sinter 14C (Slagter 2019 found), travertine OM 14C (Nishikawa 2012 found), speleothem organics (0 beyond Genty), varnish 14C (0 beyond Beck/Dorn), lake sinking particles 14C (0), varves (Brauer 2000, Wu 2011), aggregate bomb 14C (Harkness 2003 chapter), fungal EPS 14C (0), permafrost particles (Mann 2015).
Abstract fetch (16 DOIs): 8 returned abstract text, 8 had none.

## UNVERIFIED items
- Tisdall and Oades 1982 (10.1111/j.1365-2389.1982.tb01755.x) and Totsche 2018 (10.1002/jpln.201600451): DOIs recalled, not checked in Crossref.
- Lalonde 2012 "21.5% of OC bound to Fe" recalled; the abstract was not read here.
- Torn 1997, Raymond and Bauer 2001, Mayorga 2005, Genty 2001, Eusterhues 2007, Slagter 2019, Nishikawa 2012 have DOIs verified but no abstract text; no 14C numbers were taken from them.
- Raymond 2004 (Eastern US DOC 14C) query returned no match; not cited.
- Which lake Wu 2011 and Brauer 2000 deal with: not read.

## Findings
- Soil and river carbon is mostly measured as bulk or by operational fractions (POM, MAOM, HF-resistant, Fe-extractable). No row has the structure's own carbon measured at the structure level except black carbon and peat/DOC fractions.
- Biocrusts, EPS/biofilms, TEP, cryoconite, microbial mat EPS, stromatolite matrix, lake particles, root mucilage: searched, no 14C of the unit found.
- Old or dead carbon appears where non-living sources enter: permafrost DOC (11,300 to >50,000 14C yr), pyrogenic carbon in varnish (Beck 1998), fossil BC in soils, bedrock carbonate in speleothems and sinter. These are alibi cases (old carbon processed by life or contaminants), not structures with old own carbon and no life.

## Counts (25 rows)
By c14_status: bulk-only 8, unmeasured 9, measured 7, not-applicable 1.
By carbon_code: mixed 10, unmeasured 10, old 3, bomb 1, not-applicable 1.
(Two "none known" rows are counted as unmeasured.)

## Five cheapest measurements that could change a verdict
1. FW21 photogranules: 3 samples, ~£750-1500 (indicative); confirms modern control (S05).
2. FW18 root mucilage: 3 samples; calibration of the structure/modern end.
3. FW10 biocrust EPS vs bulk: 12 samples, ~£3,000-6,000, but could separate EPS from crust (S04).
4. FW02 lake TEP vs DOC vs POC: 3-6 per lake; connects S01/S11.
5. FW16 varnish single-layer LA-AMS or micro-picked layers: 4-8 samples; tests whether own carbon can be isolated at all.
Costs are indicative (AMS ~£250-500 or €330-385 per sample).

## Person of interest
No class qualifies yet (none has old/dead own carbon, a structure and no life detected). The nearest: FW14 (sinter/travertine residual OM, where volcanic dead carbon is plausible) and FW04 (Fe-OM coprecipitates, abiotic chemistry, mixed ages). Both need a life-detection step first.

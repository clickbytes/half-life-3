# Recode log: census.csv (version/0.6) to census-v2.csv

Changed cells in original columns. New columns are listed in the CSV header. Row count 125.

## Counts before and after

c14_status: before {'unmeasured': 63, 'bulk-only': 28, 'measured': 17, 'not-applicable': 17}; after {'unmeasured': 67, 'bulk-only': 33, 'compound': 3, 'not-applicable': 19, 'measured': 3}

carbon_code: before {'unmeasured': 64, 'mixed': 27, 'old': 8, 'dead': 9, 'not-applicable': 15, 'bomb': 1, 'modern': 1}; after {'not-read': 88, 'not-applicable': 22, 'mixed': 12, 'old': 2, 'dead': 1}

relation_to_life: before {'made-by-life': 36, 'hosts-life': 29, 'not-known': 38, 'made-without-life': 22}; after {'made-by-life': 36, 'hosts-life': 29, 'not-known': 23, 'made-without-life': 31, 'mixed-sources': 4, 'no-life-detected': 2}

poi_gate yes: ['DS05', 'DS11']

duplicates: {'OC10': 'AT11', 'FW20': 'AT17', 'OC15': 'DS07'}

| class_id | column | old | new | reason |
|---|---|---|---|---|
| OC01 | carbon_code | unmeasured | not-read | C2: no result read |
| OC02 | carbon_code | unmeasured | not-read | C2: no result read |
| OC03 | carbon_code | unmeasured | not-read | C2: no result read |
| OC04 | carbon_code | mixed | not-read | C2: no value actually read (empty result, secondary/title-level source, or notes/result say not read or UNVERIFIED) |
| OC05 | carbon_code | mixed | not-read | C2: no value actually read (empty result, secondary/title-level source, or notes/result say not read or UNVERIFIED) |
| OC06 | carbon_code | mixed | not-read | C2: no value actually read (empty result, secondary/title-level source, or notes/result say not read or UNVERIFIED) |
| OC07 | carbon_code | old | not-read | C2: no value actually read (empty result, secondary/title-level source, or notes/result say not read or UNVERIFIED) |
| OC08 | carbon_code | unmeasured | not-read | C2: no result read |
| OC09 | carbon_code | unmeasured | not-read | C2: no result read |
| OC10 | c14_status | bulk-only | unmeasured | S1: row text says none for primary sea spray specifically |
| OC10 | carbon_code | unmeasured | not-read | C2: no result read |
| OC11 | carbon_code | unmeasured | not-read | C2: no result read |
| OC12 | carbon_code | unmeasured | not-read | C2: no result read |
| OC13 | carbon_code | unmeasured | not-read | C2: no result read |
| OC14 | carbon_code | unmeasured | not-read | C2: no result read |
| OC15 | carbon_code | unmeasured | not-read | C2: no value actually read (empty result, secondary/title-level source, or notes/result say not read or UNVERIFIED) |
| OC16 | c14_status | measured | compound | C1: BPCA condensed aromatics are compound-specific |
| OC16 | carbon_code | old | not-read | C2: no value actually read (empty result, secondary/title-level source, or notes/result say not read or UNVERIFIED) |
| OC17 | carbon_code | dead | not-read | C2: no result read |
| OC18 | carbon_code | unmeasured | not-read | C2: no result read |
| OC19 | carbon_code | unmeasured | not-read | C2: no result read |
| OC20 | carbon_code | mixed | not-read | C2: no value actually read (empty result, secondary/title-level source, or notes/result say not read or UNVERIFIED) |
| OC21 | carbon_code | unmeasured | not-read | C2: no result read |
| OC22 | carbon_code | unmeasured | not-read | C2: no result read |
| OC23 | carbon_code | unmeasured | not-read | C2: no result read |
| OC24 | carbon_code | unmeasured | not-read | C2: no result read |
| FW01 | carbon_code | mixed | not-read | C2: no value actually read (empty result, secondary/title-level source, or notes/result say not read or UNVERIFIED) |
| FW02 | carbon_code | unmeasured | not-read | C2: no result read |
| FW03 | carbon_code | unmeasured | not-read | C2: no result read |
| FW04 | carbon_code | mixed | not-read | C2: no value actually read (empty result, secondary/title-level source, or notes/result say not read or UNVERIFIED) |
| FW05 | carbon_code | mixed | not-read | C2: no value actually read (empty result, secondary/title-level source, or notes/result say not read or UNVERIFIED) |
| FW06 | carbon_code | bomb | not-read | C2: no value actually read (empty result, secondary/title-level source, or notes/result say not read or UNVERIFIED) |
| FW07 | carbon_code | unmeasured | not-read | C2: no value actually read (empty result, secondary/title-level source, or notes/result say not read or UNVERIFIED) |
| FW08 | c14_status | measured | bulk-only | C1: operational fraction; Torn 1997 measured soil horizons, not MAOM |
| FW08 | carbon_code | old | not-read | C2: no value actually read (empty result, secondary/title-level source, or notes/result say not read or UNVERIFIED) |
| FW09 | c14_status | measured | bulk-only | C1: operational fraction (POM) |
| FW09 | carbon_code | mixed | not-read | C2: no value actually read (empty result, secondary/title-level source, or notes/result say not read or UNVERIFIED) |
| FW10 | carbon_code | unmeasured | not-read | C2: no result read |
| FW12 | carbon_code | unmeasured | not-read | C2: no result read |
| FW13 | c14_status | measured | bulk-only | C1: operational fractions of peat |
| FW14 | carbon_code | mixed | not-read | C2: no value actually read (empty result, secondary/title-level source, or notes/result say not read or UNVERIFIED) |
| FW15 | c14_status | measured | unmeasured | C1: row says organic fraction not dated |
| FW15 | carbon_code | mixed | not-read | C2: no result read |
| FW17 | c14_status | measured | bulk-only | C1: operational fraction (BC by chemical/thermal definition) |
| FW17 | key_source_doi | 10.5194/bgd-5-661-2008 | 10.5194/bg-5-1339-2008 | C1: cite final paper, not the bgd discussion paper |
| FW18 | carbon_code | unmeasured | not-read | C2: no result read |
| FW19 | carbon_code | unmeasured | not-read | C2: no result read |
| FW20 | carbon_code | unmeasured | not-read | C2: no result read |
| FW23 | c14_status | measured | bulk-only | C1: dated material was macrofossils, not varve OM |
| FW24 | carbon_code | unmeasured | not-read | C2: no result read |
| FW25 | carbon_code | unmeasured | not-read | C2: no result read |
| AT03 | relation_to_life | not-known | mixed-sources | C3 |
| AT03 | carbon_code | mixed | not-read | C2: no value actually read (empty result, secondary/title-level source, or notes/result say not read or UNVERIFIED) |
| AT04 | relation_to_life | not-known | mixed-sources | C3 |
| AT05 | carbon_code | mixed | not-read | C2: no value actually read (empty result, secondary/title-level source, or notes/result say not read or UNVERIFIED) |
| AT06 | carbon_code | unmeasured | not-read | C2: no result read |
| AT07 | c14_status | bulk-only | measured | C1: same thermal-isolation EC method as AT19 (Gustafsson 2009); both kept as measured per review |
| AT08 | carbon_code | unmeasured | not-read | C2: no result read |
| AT09 | carbon_code | unmeasured | not-read | C2: no result read |
| AT10 | carbon_code | unmeasured | not-read | C2: no result read |
| AT11 | carbon_code | modern | not-read | C2: no value actually read (empty result, secondary/title-level source, or notes/result say not read or UNVERIFIED) |
| AT12 | carbon_code | unmeasured | not-read | C2: no result read |
| AT13 | relation_to_life | not-known | mixed-sources | C3 |
| AT13 | carbon_code | unmeasured | not-read | C2: no result read |
| AT14 | carbon_code | unmeasured | not-read | C2: no result read |
| AT15 | carbon_code | unmeasured | not-read | C2: no result read |
| AT16 | carbon_code | unmeasured | not-read | C2: no result read |
| AT17 | carbon_code | unmeasured | not-read | C2: no result read |
| AT18 | carbon_code | old | not-read | C2: no value actually read (empty result, secondary/title-level source, or notes/result say not read or UNVERIFIED) |
| AT20 | c14_status | measured | bulk-only | C1: operational OC/EC fractions |
| AT21 | c14_status | measured | bulk-only | C1: operational WIOC/DOC fractions |
| AT21 | relation_to_life | made-without-life | not-known | C3: ice-core WIOC mostly biogenic |
| AT22 | carbon_code | unmeasured | not-read | C2: no result read |
| AT23 | relation_to_life | not-known | mixed-sources | C3 |
| AT23 | carbon_code | unmeasured | not-read | C2: no result read |
| AT24 | carbon_code | unmeasured | not-read | C2: no result read |
| DS01 | c14_status | measured | bulk-only | C1: bulk TOC and individual lipids measured; lipid-free residue (the unit) never measured |
| DS01 | carbon_code | mixed | not-read | C2: no value actually read (empty result, secondary/title-level source, or notes/result say not read or UNVERIFIED) |
| DS02 | c14_status | measured | compound | C1: single compound (formate) |
| DS02 | carbon_code | mixed | not-read | C2: no value actually read (empty result, secondary/title-level source, or notes/result say not read or UNVERIFIED) |
| DS03 | c14_status | measured | compound | C1: single compound (methane) |
| DS04 | carbon_code | unmeasured | not-read | C2: no result read |
| DS05 | relation_to_life | not-known | no-life-detected | C3: quantification limit ~10 cells cm-3 and DNA detection limit quoted in life_limit (caveat: 16S sequences found, see log) |
| DS05 | carbon_code | unmeasured | not-read | C2: no result read |
| DS06 | carbon_code | old | not-read | C2: no value actually read (empty result, secondary/title-level source, or notes/result say not read or UNVERIFIED) |
| DS07 | carbon_code | unmeasured | not-read | C2: no result read |
| DS08 | c14_status | measured | unmeasured | C1: Pearson 2005 measured CO2, CH4 and fatty acids, not the petroleum itself |
| DS08 | carbon_code | old | not-read | C2: no result read |
| DS09 | carbon_code | unmeasured | not-read | C2: no result read |
| DS10 | carbon_code | unmeasured | not-read | C2: no value actually read (empty result, secondary/title-level source, or notes/result say not read or UNVERIFIED) |
| DS11 | relation_to_life | not-known | no-life-detected | C3: MQL 16 cells cm-3 quoted in life_limit |
| DS11 | carbon_code | unmeasured | not-read | C2: no result read |
| DS12 | carbon_code | unmeasured | not-read | C2: no result read |
| DS13 | carbon_code | unmeasured | not-read | C2: no result read |
| DS14 | carbon_code | unmeasured | not-read | C2: no result read |
| DS15 | c14_status | measured | not-applicable | C1: measured lipids of microbes grown on shale, not kerogen (as DS16/17/23) |
| DS15 | carbon_code | dead | not-applicable | status not-applicable; expectation (if any) moved to notes |
| DS16 | carbon_code | dead | not-applicable | status not-applicable; expectation (if any) moved to notes |
| DS17 | carbon_code | dead | not-applicable | status not-applicable; expectation (if any) moved to notes |
| DS18 | carbon_code | unmeasured | not-read | C2: no result read |
| DS19 | carbon_code | unmeasured | not-read | C2: no result read |
| DS20 | c14_status | bulk-only | unmeasured | S1: row was bulk-only but text says no 14C |
| DS20 | carbon_code | dead | not-read | C2: no result read |
| DS21 | carbon_code | dead | not-applicable | status not-applicable; expectation (if any) moved to notes |
| DS22 | carbon_code | dead | not-applicable | status not-applicable; expectation (if any) moved to notes |
| DS23 | carbon_code | dead | not-applicable | status not-applicable; expectation (if any) moved to notes |
| DS24 | carbon_code | mixed | not-read | C2: no value actually read (empty result, secondary/title-level source, or notes/result say not read or UNVERIFIED) |
| DS25 | carbon_code | unmeasured | not-read | C2: no result read |
| SP01 | carbon_code | unmeasured | not-read | C2: no result read |
| SP02 | carbon_code | unmeasured | not-read | C2: no result read |
| SP03 | carbon_code | unmeasured | not-read | C2: no result read |
| SP04 | relation_to_life | not-known | made-without-life | C3: laboratory product |
| SP04 | carbon_code | unmeasured | not-read | C2: no result read |
| SP05 | c14_status | bulk-only | not-applicable | S1: in-situ cosmogenic 14C, not organic carbon |
| SP05 | carbon_code | unmeasured | not-applicable | status not-applicable; expectation (if any) moved to notes |
| SP06 | c14_status | measured | bulk-only | C1: operational stepped-combustion fraction |
| SP07 | carbon_code | unmeasured | not-read | C2: no result read |
| SP08 | carbon_code | unmeasured | not-read | C2: no result read |
| SP09 | carbon_code | unmeasured | not-read | C2: no result read |
| SP10 | carbon_code | unmeasured | not-read | C2: no result read |
| SP11 | carbon_code | unmeasured | not-read | C2: no result read |
| SP12 | carbon_code | unmeasured | not-read | C2: no result read |
| SP13 | carbon_code | unmeasured | not-read | C2: no result read |
| SP17 | relation_to_life | not-known | made-without-life | C3: laboratory product |
| SP18 | relation_to_life | not-known | made-without-life | C3: laboratory product |
| SP19 | relation_to_life | not-known | made-without-life | C3: laboratory product |
| SP20 | relation_to_life | not-known | made-without-life | C3: laboratory product |
| SP21 | relation_to_life | not-known | made-without-life | C3: laboratory product |
| SP22 | relation_to_life | not-known | made-without-life | C3: laboratory product |
| SP23 | relation_to_life | not-known | made-without-life | C3: laboratory product |
| SP24 | relation_to_life | not-known | made-without-life | C3: laboratory product |
| SP25 | relation_to_life | not-known | made-without-life | C3: laboratory product |
| OC01 | notes | (see CSV) | appended: [recode v2: review: plausibly unmeasured (reviewer view; not verified here)] | notes appended (see text) |
| OC02 | notes | (see CSV) | appended: [recode v2: review: plausibly unmeasured (reviewer view; not verified here)] | notes appended (see text) |
| OC03 | notes | (see CSV) | appended: [recode v2: review: plausibly unmeasured (reviewer view; not verified here)] | notes appended (see text) |
| OC04 | notes | (see CSV) | appended: [recode v2: recode v2: former carbon_code 'mixed' was an expectation or an unread value (no value read); not a reading] | notes appended (see text) |
| OC05 | notes | (see CSV) | appended: [recode v2: recode v2: former carbon_code 'mixed' was an expectation or an unread value (no value read); not a reading] | notes appended (see text) |
| OC06 | notes | (see CSV) | appended: [recode v2: recode v2: former carbon_code 'mixed' was an expectation or an unread value (no value read); not a reading] | notes appended (see text) |
| OC07 | notes | (see CSV) | appended: [recode v2: recode v2: former carbon_code 'old' was an expectation or an unread value (no value read); not a reading] | notes appended (see text) |
| OC10 | notes | (see CSV) | appended: [recode v2: duplicate of AT11 (one row per class; AT11 kept)] | notes appended (see text) |
| OC11 | notes | (see CSV) | appended: [recode v2: review: plausibly unmeasured (reviewer view; not verified here)] | notes appended (see text) |
| OC15 | notes | (see CSV) | appended: [recode v2: duplicate of DS07 (one row per class; DS07 kept)] | notes appended (see text) |
| OC16 | notes | (see CSV) | appended: [recode v2: recode v2: former carbon_code 'old' was an expectation or an unread value (no value read); not a reading] | notes appended (see text) |
| OC17 | notes | (see CSV) | appended: [recode v2: recode v2: former carbon_code 'dead' was an expectation or an unread value (no value read); not a reading] | notes appended (see text) |
| OC18 | notes | (see CSV) | appended: [recode v2: review: measurement may exist (verify) - proteinaceous deep-sea coral skeletons] | notes appended (see text) |
| OC20 | notes | (see CSV) | appended: [recode v2: recode v2: former carbon_code 'mixed' was an expectation or an unread value (no value read); not a reading] | notes appended (see text) |
| OC24 | notes | (see CSV) | appended: [recode v2: review: plausibly unmeasured (reviewer view; not verified here); poi_gate judged no: no quoted life-detection limit, relation not no-life-detected (also laboratory assembly, is_structure no)] | notes appended (see text) |
| FW01 | notes | (see CSV) | appended: [recode v2: recode v2: former carbon_code 'mixed' was an expectation or an unread value (no value read); not a reading] | notes appended (see text) |
| FW04 | notes | (see CSV) | appended: [recode v2: recode v2: former carbon_code 'mixed' was an expectation or an unread value (no value read); not a reading] | notes appended (see text) |
| FW05 | notes | (see CSV) | appended: [recode v2: recode v2: former carbon_code 'mixed' was an expectation or an unread value (no value read); not a reading; review: row cites no radiocarbon source though humic/fulvic fractions are widely measured (verify)] | notes appended (see text) |
| FW06 | notes | (see CSV) | appended: [recode v2: recode v2: former carbon_code 'bomb' was an expectation or an unread value (no value read); not a reading] | notes appended (see text) |
| FW08 | notes | (see CSV) | appended: [recode v2: recode v2: former carbon_code 'old' was an expectation or an unread value (no value read); not a reading; review: measurement may exist (verify) - soil-fraction/MAOM measurement (Schrumpf 2013)] | notes appended (see text) |
| FW09 | notes | (see CSV) | appended: [recode v2: recode v2: former carbon_code 'mixed' was an expectation or an unread value (no value read); not a reading] | notes appended (see text) |
| FW11 | notes | (see CSV) | appended: [recode v2: review: measurement may exist (verify) - Antarctic lake microbial mats with reservoir ages] | notes appended (see text) |
| FW12 | notes | (see CSV) | appended: [recode v2: review: measurement may exist (verify) - Antarctic lake microbial mats with reservoir ages] | notes appended (see text) |
| FW14 | notes | (see CSV) | appended: [recode v2: recode v2: former carbon_code 'mixed' was an expectation or an unread value (no value read); not a reading] | notes appended (see text) |
| FW15 | notes | (see CSV) | appended: [recode v2: recode v2: former carbon_code 'mixed' was an expectation or an unread value (no value read); not a reading; review: measurement may exist (verify) - organic fraction possibly dated (Blyth 2017)] | notes appended (see text) |
| FW20 | notes | (see CSV) | appended: [recode v2: duplicate of AT17 (one row per class; AT17 kept)] | notes appended (see text) |
| AT01 | notes | (see CSV) | appended: [recode v2: n_min=n_max=6 from n_kinds '>5' (lower bound)] | notes appended (see text) |
| AT02 | notes | (see CSV) | appended: [recode v2: n_min=n_max=6 from n_kinds '>5' (lower bound)] | notes appended (see text) |
| AT03 | notes | (see CSV) | appended: [recode v2: recode v2: former carbon_code 'mixed' was an expectation or an unread value (no value read); not a reading; n_min=n_max=6 from n_kinds '>5' (lower bound)] | notes appended (see text) |
| AT04 | notes | (see CSV) | appended: [recode v2: n_min=n_max=5 from n_kinds '>4' (lower bound)] | notes appended (see text) |
| AT05 | notes | (see CSV) | appended: [recode v2: recode v2: former carbon_code 'mixed' was an expectation or an unread value (no value read); not a reading; n_min=n_max=5 from n_kinds '>4' (lower bound)] | notes appended (see text) |
| AT06 | notes | (see CSV) | appended: [recode v2: review: plausibly unmeasured (reviewer view; not verified here)] | notes appended (see text) |
| AT07 | notes | (see CSV) | appended: [recode v2: n_min=n_max=4 from n_kinds '>3' (lower bound)] | notes appended (see text) |
| AT08 | notes | (see CSV) | appended: [recode v2: review: measurement may exist (verify) - Brown 1989 pollen AMS dating; n_min=n_max=6 from n_kinds '>5' (lower bound)] | notes appended (see text) |
| AT09 | notes | (see CSV) | appended: [recode v2: review: measurement may exist (verify) - Brown 1989 pollen AMS dating; n_min=n_max=5 from n_kinds '>4' (lower bound)] | notes appended (see text) |
| AT10 | notes | (see CSV) | appended: [recode v2: n_min=n_max=2 from n_kinds '>=2' (lower bound)] | notes appended (see text) |
| AT11 | notes | (see CSV) | appended: [recode v2: recode v2: former carbon_code 'modern' was an expectation or an unread value (no value read); not a reading; n_min=n_max=5 from n_kinds '>4' (lower bound)] | notes appended (see text) |
| AT12 | notes | (see CSV) | appended: [recode v2: n_min=n_max=3 from n_kinds '>=3' (lower bound)] | notes appended (see text) |
| AT13 | notes | (see CSV) | appended: [recode v2: review: measurement may exist (verify) - rainwater DOC measured; n_min=n_max=6 from n_kinds '>5' (lower bound)] | notes appended (see text) |
| AT14 | notes | (see CSV) | appended: [recode v2: n_min/n_max blank: n_kinds 'unknown' has no integer reading] | notes appended (see text) |
| AT15 | notes | (see CSV) | appended: [recode v2: n_min=n_max=4 from n_kinds '>3' (lower bound)] | notes appended (see text) |
| AT16 | notes | (see CSV) | appended: [recode v2: n_min=n_max=6 from n_kinds '>5' (lower bound)] | notes appended (see text) |
| AT17 | notes | (see CSV) | appended: [recode v2: n_min=n_max=5 from n_kinds '>4' (lower bound)] | notes appended (see text) |
| AT18 | notes | (see CSV) | appended: [recode v2: recode v2: former carbon_code 'old' was an expectation or an unread value (no value read); not a reading; n_min=n_max=5 from n_kinds '>4' (lower bound)] | notes appended (see text) |
| AT19 | notes | (see CSV) | appended: [recode v2: n_min=n_max=3 from n_kinds '>2' (lower bound)] | notes appended (see text) |
| AT20 | notes | (see CSV) | appended: [recode v2: n_min=n_max=3 from n_kinds '>2' (lower bound)] | notes appended (see text) |
| AT21 | notes | (see CSV) | appended: [recode v2: n_min=n_max=4 from n_kinds '>3' (lower bound)] | notes appended (see text) |
| AT22 | notes | (see CSV) | appended: [recode v2: review: plausibly unmeasured (reviewer view; not verified here); poi_gate judged no: life limit not read (exact limits not read), so relation stays hosts-life] | notes appended (see text) |
| AT23 | notes | (see CSV) | appended: [recode v2: n_min=n_max=5 from n_kinds '>4' (lower bound)] | notes appended (see text) |
| AT24 | notes | (see CSV) | appended: [recode v2: n_min/n_max blank: n_kinds 'n/a' has no integer reading] | notes appended (see text) |
| DS01 | notes | (see CSV) | appended: [recode v2: recode v2: former carbon_code 'mixed' was an expectation or an unread value (no value read); not a reading] | notes appended (see text) |
| DS02 | notes | (see CSV) | appended: [recode v2: recode v2: former carbon_code 'mixed' was an expectation or an unread value (no value read); not a reading] | notes appended (see text) |
| DS05 | notes | (see CSV) | appended: [recode v2: review caveat: C3 coded no-life-detected from the quoted limits, but the source also reports 16S sequences and cell counts slightly above the limit; poi_gate=yes follows the code, treat as provisional] | notes appended (see text) |
| DS06 | notes | (see CSV) | appended: [recode v2: recode v2: former carbon_code 'old' was an expectation or an unread value (no value read); not a reading] | notes appended (see text) |
| DS08 | notes | (see CSV) | appended: [recode v2: recode v2: former carbon_code 'old' was an expectation or an unread value (no value read); not a reading; review: measurement may exist (verify) - petroleum itself measured (Peter 1991); n_min=n_max=5 from n_kinds '5+' (lower bound)] | notes appended (see text) |
| DS09 | notes | (see CSV) | appended: [recode v2: review: measurement may exist (verify) - fracture-water DOC 14C in the Simkus 2016 source] | notes appended (see text) |
| DS11 | notes | (see CSV) | appended: [recode v2: review caveat: poi_gate=yes is borderline; organization is mineral-bound but this note says no discrete structure; dead by age is predictable] | notes appended (see text) |
| DS13 | notes | (see CSV) | appended: [recode v2: review: plausibly unmeasured (reviewer view; not verified here); poi_gate judged no: no quoted life-detection limit, relation not no-life-detected] | notes appended (see text) |
| DS15 | notes | (see CSV) | appended: [recode v2: recode v2: former carbon_code 'dead' was an expectation or an unread value (not-applicable status); not a reading] | notes appended (see text) |
| DS16 | notes | (see CSV) | appended: [recode v2: recode v2: former carbon_code 'dead' was an expectation or an unread value (not-applicable status); not a reading] | notes appended (see text) |
| DS17 | notes | (see CSV) | appended: [recode v2: recode v2: former carbon_code 'dead' was an expectation or an unread value (not-applicable status); not a reading] | notes appended (see text) |
| DS20 | notes | (see CSV) | appended: [recode v2: recode v2: former carbon_code 'dead' was an expectation or an unread value (no value read); not a reading] | notes appended (see text) |
| DS21 | notes | (see CSV) | appended: [recode v2: recode v2: former carbon_code 'dead' was an expectation or an unread value (not-applicable status); not a reading] | notes appended (see text) |
| DS22 | notes | (see CSV) | appended: [recode v2: recode v2: former carbon_code 'dead' was an expectation or an unread value (not-applicable status); not a reading] | notes appended (see text) |
| DS23 | notes | (see CSV) | appended: [recode v2: recode v2: former carbon_code 'dead' was an expectation or an unread value (not-applicable status); not a reading] | notes appended (see text) |
| DS24 | notes | (see CSV) | appended: [recode v2: recode v2: former carbon_code 'mixed' was an expectation or an unread value (no value read); not a reading] | notes appended (see text) |
| SP02 | notes | (see CSV) | appended: [recode v2: poi_gate judged no: no quoted life-detection limit, relation not no-life-detected] | notes appended (see text) |
| SP03 | notes | (see CSV) | appended: [recode v2: n_min=n_max=10 from n_kinds '10+' (lower bound)] | notes appended (see text) |
| SP06 | notes | (see CSV) | appended: [recode v2: review: the measured organic fraction was judged terrestrial contamination] | notes appended (see text) |
| SP11 | notes | (see CSV) | appended: [recode v2: n_min=n_max=10 from n_kinds '10+' (lower bound)] | notes appended (see text) |
| SP12 | notes | (see CSV) | appended: [recode v2: n_min=n_max=10 from n_kinds '10+' (lower bound)] | notes appended (see text) |
| SP22 | notes | (see CSV) | appended: [recode v2: n_min/n_max blank: n_kinds 'many' has no integer reading] | notes appended (see text) |
| SP23 | notes | (see CSV) | appended: [recode v2: n_min/n_max blank: n_kinds 'many' has no integer reading] | notes appended (see text) |

## Coding decisions on new columns

- n_min/n_max: ">N" read as N+1, ">=N" as N, "N+" as N; blank where n_kinds is many/unknown/n/a/empty.
- source_pool_d14c: not-read for every row (no pool value was read in a cited source in this file); hence offset_code is not-read except not-applicable for none-known, laboratory and engineered rows. Offset coverage is zero (D-0010 reversal condition).
- is_structure: no for all organization=dispersed-molecules rows, laboratory references (SP04, SP17-SP25, FW21, OC24), none-known rows, and AT14 (gap, no known structure).
- poi_gate: yes only DS05, DS11 (structure + no-life-detected). Judged no: AT22 (limit not read), DS13 (no limit, relation not-known), OC24 (lab assembly, no limit), SP02 (no limit stated; abiotic inferred from isotopes). Caveats: DS05 source also reports 16S and cells just above its limit; DS11 is borderline as a structure.
- Duplicates: OC10 of AT11, FW20 of AT17, OC15 of DS07 (the atmosphere/deep row kept; earlier-listed row marked).
- ug_c_per_unit only where stated in samples_needed or notes (OC01 30, OC11 30, AT06 1-10, SP02 ~1, SP03/SP11 10-50, SP07 ~1, SP10/SP12 ~100).
- source_pool, access, prior_change are judgements by the recoder, not read values.

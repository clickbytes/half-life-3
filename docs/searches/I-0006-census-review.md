# Review 1 of the census (strong model), as actionable items. Citations marked [?] are the reviewer's memory: VERIFY before use.

## C1 Recode c14_status (rule: measured = isolated population of the structure; operational fraction = bulk-only; single molecule = compound)
- Keep measured only if it holds: AT19 (thermally isolated elemental carbon in ice core ≈ soot carbon; if kept, AT07 must also be measured — Gustafsson 2009 same method), FW14 (sinter-occluded OM; values not read).
- compound: DS02 (formate), DS03 (methane), OC16 (BPCA condensed aromatics; result blank but coded old).
- DS08: source (Pearson 2005) measured CO2, CH4 and fatty acids, not petroleum; petroleum itself measured by Peter 1991 Geology [?].
- bulk-only (operational fractions): FW08, FW09, FW13, FW17, FW23, AT20, AT21, SP06, DS01. FW08: Torn 1997 measured soil horizons, not MAOM; use Schrumpf 2013 10.5194/bg-10-1675-2013 [?]. FW17: cite final paper 10.5194/bg-5-1339-2008 not the bgd discussion paper. FW23: dated material was macrofossils, not varve OM. DS01: lipid-free residue (the unit) never measured.
- FW15: row says organic fraction "not dated" → unmeasured (or bulk-only if Blyth 2017 holds [?]).
- DS15: measured lipids of microbes grown on shale, not kerogen → not-applicable like DS16/17/23.

## C2 carbon_code not-read where result not read (22 rows), incl. OC04–07, OC16, OC20 (codes left from removed recalled values).

## S1 self-contradictions
- status vs code disagree: OC10, OC15, OC17 (unmeasured but dead), FW07, DS10, SP05.
- DS20 bulk-only but text says "no 14C".
- SP05 is in-situ cosmogenic 14C (not organic carbon) → not-applicable.
- FW05 (humic/fulvic) cites no radiocarbon source though widely measured.

## Unmeasured rows where a measurement exists (verify)
- AT08/AT09 pollen concentrates AMS-dated (Brown 1989 Quat Res [?]).
- OC18 proteinaceous deep-sea coral skeletons (Roark 2009, 10.1073/pnas.0810875106).
- FW11/FW12 Antarctic lake microbial mats with reservoir ages (Hendy & Hall 2006, 10.1016/j.epsl.2005.11.045 [?]).
- DS09: Simkus 2016 (cited for DS10) may report fracture-water DOC Δ14C [?].
- AT13: rainwater DOC measured (Raymond 2005, 10.1029/2005GL022879 [?]).
- Plausibly unmeasured: OC01–03, OC11, OC24, AT06, AT22, DS13.

## C3 relation codes
- DS11 (MQL 16 cells cm-3) and DS05 (~10 cells cm-3; DNA <0.16–1.24 ng) quote limits → no-life-detected.
- AT21 ice-core WIOC mostly biogenic → not-known (or mixed-sources).
- SP06 measured fraction is terrestrial contamination (note it).
- SP04 and SP17–25 laboratory products → made-without-life.
- AT03, AT04, AT13, AT23 → mixed-sources.

## Duplicates
- FW20/AT17 (cryoconite), OC15/DS07 (plume particles), OC10/AT11 (sea-spray/aerosol side): keep one per class, mark the other "duplicate of X" in notes and is_structure stays but add duplicate_of.

## Red team
- Carbon codes must be offsets from the structure's own source pool (deep-ocean DIC ~ −250‰; hard-water lakes, vents, caves make living biomass read old; see half-life-3 D-0004).

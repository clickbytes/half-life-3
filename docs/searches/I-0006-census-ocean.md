# Census notes: OCEAN AND ITS SURFACE (OC01-OC26)

## Method and honesty statement
- DOIs were checked against Crossref (api.crossref.org, query.bibliographic) for existence, first author and year only. I did not read abstracts or full texts. Every 14C value in the CSV is recalled from memory and marked UNVERIFIED; none should be quoted before a source is read. Where no value is given the result column says "none found" (nothing in the Crossref titles screened indicated a 14C measurement of that unit).
- The Crossref search matches titles and metadata only, so "unmeasured (searched, none found)" means no title hit, which is weaker than a full-text search. PubMed/bioRxiv were not used.
- Not found in Crossref (UNVERIFIED as sources): Guo-Santschi colloid 14C paper (only the ultrafiltration-technique paper 10.1016/s0304-4203(96)00051-5 found); Mortazavi and Chanton sediment-trap 14C; Zhou and Mopper microlayer 14C; Reinthaler 2008; Precali 2005 mucilage; Monti 2007; Coppola 2019 hydrothermal BC; Azam and Malfatti 2007; Kharbush 2020; Passow 1994 (found by an earlier query as 10.3354/meps113185 but not used in CSV).
- Verified in Crossref and used: Williams 1987 10.1038/330246a0; Druffel 1992 10.1029/92jc01511; Druffel 2000 10.1029/1999gl002398; Druffel 2015 10.1002/2015gl063764; Druffel 2016 10.1002/2016gl068746; Bauer 1992 10.1038/357667a0; Loh 2004 10.1038/nature02780; Beaupre 2009 10.1016/j.dsr.2009.05.008; Verdugo 2004 10.1016/j.marchem.2004.06.017; Verdugo 2012 10.1146/annurev-marine-120709-142759; Chin 1998 10.1038/35345; Passow 2002; Alldredge 1993; Long 1996; Thornton 2018; Hwang 2003/2006/2010; Druffel 1990 10.1038/347172a0; Masiello 1998; Ziolkowski 2010; Coppola 2014 and 2016; Hertkorn 2006; Dittmar 2006; and others cited in the CSV notes.

## Queries run (database: Crossref works API, bibliographic query, top 3 hits screened each)
Batch 1 (35 strings): Williams-Druffel 1987 DOC; Druffel 1992 cycling DOM/POM; Verdugo gel phase; Chin 1998 gels; Passow 2002 TEP; Alldredge 1993; Long-Azam 1996 CSP; Loh 2004 HMW-DOM; Loh 2004 variable ageing; Benner 1992 HMW; Guo-Santschi colloid 14C; Hansell 2009; Hertkorn CRAM; Druffel-Bauer Atlantic DOC; South Pacific DOC; Bauer 1995 isotopic constraints; Southern Ocean DOC/POC; Sargasso POC 14C; Mortazavi-Chanton; Hwang 2003 lipid-like; Hwang 2010; Hwang 2006; black carbon ocean 14C; Coppola 2016; Ziolkowski; Masiello 1998; hydrothermal BC; Wagner DBC; Cooper-Zika microlayer; Wurl-Holmes 2008; Wurl 2011; Cunliffe 2013; Engel 2016; Zhou-Mopper; Reinthaler.
Batch 2 (25 strings): Verdugo again; Guo; Hertkorn; Druffel South Pacific; Walker HMW-DOC; Repeta-Aluwihare sugars; Aluwihare 1997; Dittmar-Koch; Druffel hydrothermal; Beaupre 2009; Bauer HMW; Kharbush; Passow-Alldredge; Mari TEP C:N; Engel 2004; Alldredge-Silver 1988; Simon 2002; Turner 2015; Azam-Malfatti; Monti mucilage; Precali mucilage; Herndl marine snow Adriatic; Schuster-Herndl TEP; Wurl TEP.
Batch 3 (29 strings): gel phase; colloidal 14C; Gulf of Mexico POC; sugars HMW-DOC; polysaccharide aggregation; fecal pellets; aggregates ecology; TEP production; plastisphere; bacterial vesicles; marine viruses; Fe-organic colloids; hydrothermal Fe nanoparticles; hydrothermal metal organic complexation; hydrothermal plume ligands; organo-mineral sorption (Keil); Mayer 1994; Blair-Aller; Lalonde; EPS marine biofilm; biofilm matrix; dark oxygen nodules; ferromanganese crust organic carbon; nodule microbial community; sea-spray aerosol 14C; aerosol WSOC; sea-spray OM enrichment; O'Dowd 2004; sea foam; foam in aquatic environment.
Batch 4 (19 strings): hydrothermal plume DOC/POC; recalcitrant DOC; aged DOC in POC; fossil carbon in POC (Cherrier); coral matrix; mollusc shell proteins; sediment-trap Gulf of Mexico; colloid cycling; CSP vs TEP; Cisternas-Novoa CSP; EPS ocean systems; marine microgels review; microlayer 14C; hydrothermal DOC radiocarbon; Lang 2006; sinking particle biomarkers; Eglinton 1997; microgel DOC radiocarbon; DOM sources and sinks.
Batch 5 (6 strings, gap checks): 14C of marine gels/TEP (no hit); 14C of TEP/CSP (no hit); natural coacervates in seawater (only lab SI items); 14C of marine extracellular vesicles (no relevant hit); 14C of fecal pellets (reviews only); 14C of sea-surface microlayer DOC (no hit).
Total about 115 Crossref queries over 5 batches (the 60-call limit was kept by batching; ~14 tool calls).

## Reading of the table
- The measured 14C record of the ocean is almost all bulk: DOC (Williams, Druffel, Bauer, Loh, Beaupre), HMW-DOC and size classes (Loh 2004, Walker 2016), POC and sediment-trap material (Druffel 1992, Hwang 2006/2010), black carbon (Masiello, Ziolkowski, Coppola). None of the structures with gel-network organization (microgels, TEP, CSP, mucilage, foam, microlayer gels) has a 14C measurement of its own carbon that I could find.
- Candidate bridge: Chin 1998 shows gels form spontaneously from DOM, so gels assembled from deep DOM can be tested directly (OC24).
- Strong control: plastic is fossil carbon, so the plastisphere (OC17) is a natural dead-carbon test of "dead carbon in living hands".

## Counts
By c14_status: unmeasured 16; bulk-only 7; not-applicable 2; measured 1 (OC16 black carbon, values UNVERIFIED).
By carbon_code: unmeasured 17; mixed 4; old 2 (OC07, OC16); dead 1 (OC17, polymer only); not-applicable 2.
(Gaps OC25, OC26 are "none known" rows.)

## Five cheapest next measurements that could change a verdict
1. OC24: bulk AMS of gels assembled from collected deep DOM vs the DOM itself (about 4 samples, about £1000-2000 indicative).
2. OC02/OC03: bulk AMS of TEP and CSP filters from surface and deep water (about 6-10 samples).
3. OC17: biofilm vs polymer carbon from microplastic (about 6 samples; also a dead-carbon check).
4. OC11/OC12: fecal pellets and mucilage aggregates, bulk AMS (3-5 samples each), both accessible.
5. OC15: hydrothermal plume particles vs ambient deep POC (about 6 samples; needs in-situ pumps, so costlier in field effort than in AMS).

## Possible persons of interest
None strongly. Weak candidates: OC24 (old carbon in a cell-free gel, but from a life-derived pool); OC15 and OC23 (dead/old carbon in mineral-bound organic material with no life detected), both unmeasured.

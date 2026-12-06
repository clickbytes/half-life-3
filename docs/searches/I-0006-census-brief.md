# Census brief (shared by all five passes)

Repository context: /home/ppotepa/git/lab/projects/earth-science/half-life-3 (branch version/0.6). Read first: decisions/D-0009.md (the census rule and axes), decisions/D-0002.md to D-0005.md (verdicts, carbon codes, four lines), docs/SUSPECTS.md (the 17 suspects so far), data/suspects.csv. The axis of this repository is the RADIOCARBON OF A STRUCTURE'S OWN CARBON, whatever made the structure.

Your output: ONE CSV file and ONE notes file in /tmp/claude-1000/s/626556963098/census/, named by your group (e.g. ocean.csv and ocean-notes.md). Edit nothing else; no git.

CSV columns (exact header, comma-separated, quote fields containing commas):
class_id,group,structure,components,n_kinds,organization,scale,setting,relation_to_life,life_limit,unit_whose_carbon_counts,c14_status,c14_unit_measured,c14_result,carbon_code,key_source_doi,source_authors_year,reading_level,next_measurement,method,samples_needed,cost_indicative,notes

Coding rules:
- class_id: your group prefix + number (OC01, FW01, AT01, DS01, SP01).
- structure: a class of naturally occurring carbon-based structure (not one paper's object), e.g. "transparent exopolymer particles (TEP)".
- components: the kinds of carbon-bearing components, as "A + B + ... ", e.g. "acidic polysaccharides + proteins + lipids + bound metals". n_kinds: rough number of component kinds (integer or range).
- organization: compartment | gel-network | aggregate-particle | film-layer | mineral-bound | dispersed-molecules (reference only).
- scale: nm | um | mm | cm-m (choose one or a range).
- relation_to_life: made-by-life | hosts-life | no-life-detected (give life_limit: the stated detection limit, quoted) | not-known.
- unit_whose_carbon_counts: the fraction whose 14C would give the verdict.
- c14_status: measured (the unit itself) | bulk-only (only a fraction that contains it: POC, DOC, TOC, HMW-DOC...) | unmeasured (searched, none found) | not-applicable.
- c14_unit_measured: what was actually measured. c14_result: values with units (F14C, Δ14C, 14C age) as stated. carbon_code: modern | bomb | old | dead | mixed | unmeasured | not-applicable.
- key_source_doi: verified in Crossref (https://api.crossref.org/works/<DOI>); source_authors_year as Crossref lists the first author + year; reading_level: abstract | full-text | secondary (snippet). Mark unverified items "UNVERIFIED" in notes.
- next_measurement / method (bulk AMS | compound-specific AMS | LA-AMS | 13C/15N nanoSIMS label | other) / samples_needed / cost_indicative (use: AMS ~£250-500 or €330-385 per sample; nanoSIMS ~€800-1100 per day; say "indicative").
- notes: confounds (e.g. reservoir effect, bomb carbon, contamination, life-derived inputs), and whether this class is a candidate for a "person of interest" (old/dead own carbon + structure + no life detected).

Aim for 15-30 classes in your group, covering every cell of D-0009's axes that holds a known structure in your settings; for an axis cell with no known structure, write a row with structure "none known" and the queries in notes. Prefer review papers and radiocarbon studies; abstract level is enough unless a 14C value needs full text. Log every query (database, string, hits screened) in your notes file. Work economically; no more than ~60 tool calls.

End your notes with: count of rows by c14_status and by carbon_code; the five cheapest next measurements in your group that could change a verdict; any class that might be a person of interest.

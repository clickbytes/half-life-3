# Changelog

What changed in what a reader is given, by version. Every entry says which way it cut for the hypothesis: `[for]`, `[against]` or `[neutral]`. A reader is told to weigh the authors' judgement by that ratio, and `python research.py stat` counts it. An entry says what was overturned, not only what was added.

Version numbers: `0.Y.Z`, where `Y` is the iteration and `Z` an erratum to it. Whether the formulation in HYPOTHESIS.md changed is not in the number: a decision record says so, and [VERSIONS.md](VERSIONS.md) shows it. `1.0.0` is reserved for the first formulation with explicit assumptions, its core claims derived, and at least one falsifiable prediction that was not put in by hand. Tooling and rules take no number. A version is in progress until this file has a section for it.

## Unreleased

## 0.1.0 (2026-12-05)

- [against] I-0001: of fourteen suspects, ten have no radiocarbon record of their own carbon, two are not applicable, and two Lost City compounds are measured but cannot be attributed. Overturned: the reading of dead radiocarbon as evidence of a non-living source at Lost City, because the dominant archaea there also carry ¹⁴C-free lipids (Lang et al. 2018); and the brief's premise that fate-of-carbon's C2–C4 claim rests on radiocarbon. The prediction failed for S08–S10 and held for the count of no records only through the eligibility rule fixed beforehand.


- [neutral] The repository starts from the research boilerplate: records, one validator, generated views (D-0001). `main` is an index and each iteration is one branch `version/0.Y`; the README is compiled from the records and `VERSIONS.md` lists the released versions.

# Changelog

What changed in what a reader is given, by version. Every entry says which way it cut for the hypothesis: `[for]`, `[against]` or `[neutral]`. A reader is told to weigh the authors' judgement by that ratio, and `python research.py stat` counts it. An entry says what was overturned, not only what was added.

Version numbers: `0.Y.Z`, where `Y` is the iteration and `Z` an erratum to it. Whether the formulation in HYPOTHESIS.md changed is not in the number: a decision record says so, and [VERSIONS.md](VERSIONS.md) shows it. `1.0.0` is reserved for the first formulation with explicit assumptions, its core claims derived, and at least one falsifiable prediction that was not put in by hand. Tooling and rules take no number. A version is in progress until this file has a section for it.

## Unreleased

## 0.7.0 (2026-12-05)

- [against] I-0007: lenses other than radiocarbon reach few census classes. Nine of 97 natural structures have one applied to their own material at abstract level; two (methane-seep consortia; Bennu organics) have two independent lenses; one class outside the spine (chondrite soluble organics) has two. Overturned: the prediction that two-lens classes would be more common outside the spine than inside, and the first coding's count (4 outside), after a review found one source measured a different fraction and host minerals, reviews and inventories had been counted. Added: `data/lenses.csv` and its counting rules (C-0033).

## 0.6.0 (2026-12-05)

- [against] I-0006: a census of carbon-based structures replaces the list of suspects named by sibling repositories. Of 97 classes in nature, the radiocarbon of the structure itself is measured in six. An offset from the structure's own source pool is read in three. Two classes pass the gate for persons of interest (deep hot subseafloor sediments; serpentinite-hosted organics), and neither is measured. Overturned: the first census's 17 "measured" classes (6 hold), 60 carbon codes without a read result, "no life detected" used for combustion products, and the prediction that old carbon appears only in archives, deep fluids and space. Added: the census (`data/census.csv`), its rules (D-0009, D-0010) and its ranking in two tracks.

## 0.5.0 (2026-12-05)

- [against] I-0005: seven draft protocols for the hidden arrangement and for flows of organization are written. Only two studies inform models of nature at an acceptable cost: a laser-ablation radiocarbon map through a structure without life, and drive against organization across life-free settings. The other studies test methods, because their material is made in the laboratory or by life. No setting yet meets the frame's own domain rule. Overturned: the first frame's ladder (open to use as an escape hatch), its three overlapping models (replaced by four), its count of the middle (uninformative by construction), its first ranking (method studies ranked as nature studies), the first profile computation (biased, blind to a reservoir offset) and the first fresh-precipitate null. The frame (docs/FRAME.md) stays a proposal for the author.

## 0.4.0 (2026-12-05)

- [against] I-0004: in settings without detectable life or with a drive of their own (Dallol, radiolysis zones), no organic structure is reported, no organic carbon or radiocarbon is measured where no life was detected, and no setting combines old carbon, a measured drive and no detected life. Overturned: the prediction that at least one setting gives three of the four lines, and our own first verdict for Kidd Creek (dead carbon, incomplete), since its age is that of noble gases and no ¹⁴C was measured. Added: S17 radiolysis zones, five cases, and the four-line search in one life-free setting as the study the settings call for.

## 0.3.0 (2026-12-05)

- [against] I-0003: across elements, form kept beyond the remaining old material is found in 4 of 18 pairs of one iron experiment, carried by a polymer that slows crystallization rather than by a lattice template. Against the null now adopted for rung 1, a fresh structure under the same conditions (D-0008), no case has been read. No non-living organic structure has been measured. Overturned: the prediction of ten or more eligible cases and of template persistence, and the first version of our own table, which omitted nine pairs. Added: the synthesis of element histories (docs/SYNTHESIS.md) and its frame (D-0007).

## 0.2.0 (2026-12-05)

- [against] I-0002: at Lost City the pathway line (clumped isotopologues) points away from methanogens but does not decide the methane. C2–C4 have no radiocarbon. Formate stays unattributed. The chimney organic matter is mixed carbon whose lipids carry a large ¹⁴C-free component. Overturned: the prediction that the methane would reach a verdict through its pathway, and our own first verdict for the chimney organic matter (D-0006). Added: four lines of evidence for a case file (D-0005), Dallol as a suspect setting, and experiment C moved to ¹³C with nanoSIMS.

## 0.1.0 (2026-12-05)

- [against] I-0001: of fourteen suspects, ten have no radiocarbon record of their own carbon, two are not applicable, and two Lost City compounds are measured but cannot be attributed. Overturned: the reading of dead radiocarbon as evidence of a non-living source at Lost City, because the dominant archaea there also carry ¹⁴C-free lipids (Lang et al. 2018); and the brief's premise that fate-of-carbon's C2–C4 claim rests on radiocarbon. The prediction failed for S08–S10 and held for the count of no records only through the eligibility rule fixed beforehand.


- [neutral] The repository starts from the research boilerplate: records, one validator, generated views (D-0001). `main` is an index and each iteration is one branch `version/0.Y`; the README is compiled from the records and `VERSIONS.md` lists the released versions.

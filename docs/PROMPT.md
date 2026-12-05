# Half-Life 3: the founding prompt

**Name:** a pun on the long-announced, never-released sequel. The origin of life has been announced since the 1920s and has never been shown. The half-life of ¹⁴C, about 5,730 years, is this repository's clock. *Half-Life* is a trademark of Valve; this research programme is unrelated to it.

**Status:** the brief this repository was started from, 5 December 2026, written from the author's request and reformulated for precision. It is a brief, not a formulation: the formulation is decided under Q-0001 and adopted by a decision.

## The request, in one paragraph

The sibling repositories hold many *suspects*: natural structures that look a little like life, or are claimed to, or might be the start of it. Examples are marine microgels, vesicles that grow and divide, aggregates that split, carbon compounds that formed without life, and small replicators that are already catalogued. Each is a suspect in one question: **where did its carbon come from, and when?** Radiocarbon (¹⁴C) is the forensic test that answers that question for every suspect at once. It is the only single method that reaches from a human lifetime (the bomb-carbon pulse of the 1950s and 1960s) to the end of the last glaciation (about 50,000 years). This repository builds the case file for each suspect from what has been measured, says what has not, and proposes the measurements that would decide.

## What radiocarbon can and cannot say

**It can say:**
- whether a suspect's carbon passed through the present atmosphere and biosphere (modern, or carrying bomb excess),
- whether it comes from a long-cycled pool (old but not dead, such as deep-ocean dissolved organic carbon),
- whether it comes from a source with no ¹⁴C left ("dead": mantle carbon, rock, kerogen, old methane, old groundwater).

It can also date how long a suspect's material has persisted, beyond any continuous observation.

**It cannot say whether a suspect is alive or arose independently.** Living things that fix dead CO₂ have dead biomass (Petsch et al. 2001, "¹⁴C-dead living biomass"). So do organisms fed on fossil methane. Radiocarbon is therefore an alibi test for the source and age of carbon. It must be read with three other lines:
1. stable carbon isotopes (δ¹³C) for the fractionation patterns of known carbon-fixing pathways,
2. compound-specific radiocarbon (Eglinton et al. 1996), to ask whether the biomarker lipids in a suspect are present and of what age,
3. the twin vector of the shared vocabulary of likeness (recurrent-abiogenesis `docs/VOCABULARY.md`).

## The verdicts a case file can reach

A suspect's carbon falls into one of these classes. They are categories of evidence, not of life.

| Verdict | Carbon | Biomarkers | Reading |
| --- | --- | --- | --- |
| **Alibi: made by present life** | modern or bomb-marked | present, modern | the suspect's material passed through today's biosphere |
| **Recycled** | old, not dead | any | material from a long-cycled pool; persistence by carry-over is the null |
| **Dead carbon, living hands** | dead | present | living things fixed old carbon (the Petsch control) |
| **Person of interest** | dead | absent, at a stated limit of detection | carbon that did not pass through life and organic structure without its markers; the sense-A candidate of origins-of-organization D-0007 |
| **No record** | not measured | – | the default; the most common case, and a finding in itself |

Every verdict other than *no record* names the measurement, the sample, the limit of detection and the rivals that remain. Non-observation counts neither way.

## The suspects

Take them from the sibling repositories. Do not invent them.

- **Project LIFE (`lifeform-wannabies`):** marine microgels and marine snow, vesicle populations, the soil-crust structure (OC-0001), the dividing aggregate (OC-0002), photogranule fragments, the BA3A borehole vesicles.
- **Origins of Organization:** the compartments of H1 and H2.
- **Fate of Carbon:** the Lost City hydrocarbons and formate (C-0044, C-0045, the only steps it records as shown on Earth without life, and both rest on radiocarbon), lake particles (Q-0005: has their own carbon been measured?).
- **Recurrent Abiogenesis:** register entities (D-0030 axis) whose carbon has been, or could be, measured.

## The three experiments the programme proposes

**A. Age and source of microgels.**
- Compare the radiocarbon of microgels, dissolved organic carbon and fresh cell exudates in the same water.
- Old microgels mean they assemble from long-cycled material. Their persistence is then carry-over, which calibrates the passive null for H2.
- Modern or bomb-marked microgels mean they are assembled from today's production.
- Some of the literature exists: deep-ocean dissolved organic carbon is thousands of years old (Williams and Druffel 1987; Druffel et al. 1992), and microgels assemble from it (Chin et al. 1998; Verdugo 2004).

**B. Persons of interest where carbon is dead.**
- In serpentinizing settings (Lost City; Proskurowski et al. 2008; Lang et al. 2010), look for organic structures with dead carbon, no biomarker lipids at a stated limit, and a δ¹³C that fits no known fixation pathway.
- Living things on dead carbon in the same setting are the control: same ¹⁴C, biomarkers present.

**C. A label that separates the carrier from the property.**
- Prepare microgels or vesicles from carbon-labelled material (¹³C in the laboratory, or ¹⁴C where licensed), then transfer them serially into unlabelled feed.
- Passive carry-over predicts that the label fraction falls with the dilution at each transfer and the property falls with it.
- Rebuilding predicts that the label falls while the property stays.
- This is the cleanest available test of H2 and of recurrent-abiogenesis Q-032 ("has any particle kept an activity while its material was replaced?"). It uses the same logic as the deuterium-labelled polymer exchange in origins-of-organization.

## Constraints

- **No placement by judgement.** A verdict rests on a measurement in a source, quoted, with its reading level. Anything else is *no record*.
- **Keep the sources' limits.** Reservoir effects, fossil-fuel dilution of atmospheric ¹⁴C and bomb carbon change the baseline. Contamination by modern carbon dominates small samples, and the microgram scale of the measurement means populations are measured, not single particles. Every verdict states these limits.
- **The human window.** Radiocarbon is a substitute for time in the sense of recurrent-abiogenesis Q-051. Each conjecture of this repository names how it could be refuted beyond a lifetime (origins-of-organization D-0005).
- **Senses and words** follow the shared vocabulary (recurrent-abiogenesis `docs/VOCABULARY.md`).

## Work, split by model capability (AGENTS.md, *Dividing work among models*)

1. **Facts first.** A mid-tier model reads the radiocarbon sources into a facts file: the references above, and the measured F¹⁴C or Δ¹⁴C of marine microgels, transparent exopolymer particles, dissolved organic carbon, soil crusts and Lost City organics where they exist. A strong model reviews it.
2. **Case files.** Small models fill one case file per suspect from the facts file: source, sample, F¹⁴C or Δ¹⁴C with uncertainty, δ¹³C, biomarkers, verdict, rivals, limits. Every unfilled field is *no record*.
3. **Review.** A strong model reviews every verdict against its source. A red team asks whether any *person of interest* is only a measurement that was not done.
4. **Proposal.** The cheapest decisive measurement for experiments A and C is written as a measurement plan, with the laboratory method (accelerator mass spectrometry, sample size, blanks), the predicted outcomes under each verdict, and what each would change in the sibling repositories.

## Out of scope

- No claim that a suspect is alive.
- No new placement on the D-0030 axis.
- No edits to the sibling repositories. A gap found here becomes a task there, raised under their rules.

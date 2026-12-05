# The frame: flows of organization

**Status:** a proposal of 5 December 2026 that answers Q-0001. It is adopted only by the author, by a decision with `formulation: changed`; until then it changes nothing.

Related files: [SYNTHESIS.md](SYNTHESIS.md), [D-0005](../decisions/D-0005.md), [D-0007](../decisions/D-0007.md), [D-0008](../decisions/D-0008.md), [Q-0001](../questions/Q-0001.md), [Q-0006](../questions/Q-0006.md), [Q-0008](../questions/Q-0008.md).

## Summary

This frame treats carbon-bearing matter on present-day Earth as moving between rungs of organization:
- 0: chemistry;
- 1: form kept while material is replaced;
- 2: hidden arrangement that decides form or function;
- 3: a difference passed to separated descendants;
- 4: a lineage with variation and selection.

It asks at what rate, and under which conditions, matter moves up and down these rungs outside known life.

Four models compete, each excluding the others and together covering the domain:
- **N0:** no flow.
- **N1:** flows without a threshold.
- **N2:** flows with a threshold.
- **N3:** flows that reach rung 4 by independent arrivals, with or without a threshold.

Each claim about nature has a refutation fixed in advance, with its observable, its null, its sensitivity and its decision rule. Two further claims are about method, not nature, and are kept off the ladder. Studies are ranked by the information they give about the models per person-month, with the robustness of the ranking stated.

The proposal also bears on the formulation of the origins-of-organization project (its D-0007), which stays the author's to decide. A review of the first version of this file (5 December 2026) found its ladder open to use as an escape hatch, its models overlapping, and its count uninformative. This version answers that review.

## The author's starting point (a paraphrase, not a quotation)

This section is a paraphrase of the author's position, not the author's words.

To confirm, refute or direct research, the hypothesis should be held loosely. What we see on Earth may be a continuum that produces life, by routes we do not know. It should be read in many dimensions at once.

## The statement and its domain

**Domain.** Carbon-bearing structures on present-day Earth, outside known life. "Outside known life" means in a setting where a search for life with a stated detection limit failed, or in material whose living contribution is excluded by a stated test.

**Statement.** Matter moves upward between rungs 0 to 4 by flows that can be measured. If these flows exist, their rates depend on drive (energy supply, cycling), density, diversity and time, and may switch on at a threshold, as phase transitions do.

**Models**, mutually exclusive and together covering the domain:

| Model | Upward flow above rung 0 outside known life | Threshold | Rung 4 reached outside known life |
|---|---|---|---|
| N0 | none | not applicable | no |
| N1 | yes, to rungs 1–3 | no: rate rises smoothly with drive | no |
| N2 | yes, to rungs 1–3 | yes: rate switches on past a drive | no |
| N3 | yes | with or without | yes, by independent arrivals |

A single origin of known life, with no flows today, is N0. The frame's claim about nature is that N0 is false. Its sharper claim is N2 or N3.

## Why flows, and when an empty middle counts

A continuous process can leave few intermediate states when they are short-lived, as in freezing water. So an empty middle refutes nothing *by itself*. It does count against N1–N3 once two flows are measured:
- the **upward flux** into a rung, measured as a label chase above the fresh-structure null of [D-0008](../decisions/D-0008.md);
- the **lifetime** of structures at that rung, measured with bomb-pulse ¹⁴C or another clock of [D-0007](../decisions/D-0007.md).

The expected stock is flux × lifetime. A search at stated sensitivity that finds far fewer intermediates than this expected stock (Poisson, p < 0.01) contradicts the models with flows. So does an upward flux no larger than the fresh-structure null across at least two decades of drive in at least three life-free settings. The freezing analogy excuses only intermediates whose measured lifetime is short.

Isotopes and clocks measure both quantities. The flux comes from labels (¹³C, ¹⁵N, ⁵⁷Fe), and the lifetime from the ladder of clocks: bomb ¹⁴C and ¹³⁷Cs, ²¹⁰Pb, ¹⁴C, U–Th, ¹⁰Be and ³⁶Cl.

## The readings the frame draws on

These are house summaries. The frame claims nothing beyond them.

**Threshold reading.** Autocatalytic sets appear abruptly past a threshold of catalysis and diversity (Kauffman; Hordijk and Steel). The flows frame looks for such thresholds in drive, density, diversity and time.

**Drive reading.** Organization may be a response to energy flow (Prigogine; England 2013, J Chem Phys, doi:10.1063/1.4818538 [V]; Perunov, Marsland and England 2016, PRX, doi:10.1103/physrevx.6.021036 [V]). This predicts that more drive gives more organization, other things equal. Radiolysis and hydration of rock make H₂ without the Sun (Sherwood Lollar et al. 2014, Nature, doi:10.1038/nature14017 [V]), and a community at 2.8 km lives on geologically produced H₂ and sulfate (Lin et al. 2006, Science, doi:10.1126/science.1127376 [V]).

**Heredity axis.** Limited heredity is set against unlimited heredity (Maynard Smith and Szathmáry, *The Major Transitions in Evolution*, 1995 [not checked here]). Recurrent-abiogenesis Line 11 already holds that most beginnings cannot evolve without limit.

**Life as a matter of degree.** Cluster concepts in the philosophy of biology treat life as a matter of degree. This is compatible with the history vector ([D-0007](../decisions/D-0007.md)) and with the vocabulary, which stays unresolved as the default.

The [V] marks are kept as in the source notes. "Not checked here" means the reference has not been checked in this project.

## Claims about nature, with their refutations

Each claim is tested in parallel by named studies (study IDs from `data/study-ranking.csv`; protocols in [protocols/](protocols/README.md)). None is held in reserve for when another falls.

| Claim | Observable | Null | Sensitivity | Decision rule | Studies |
|---|---|---|---|---|---|
| **A. Flows exist** (N0 false): upward flow to rungs 1–3 in nature outside known life | label retained in structure above null, per unit time | fresh structure formed under the same conditions (D-0008); passive transfer | stated per study before it runs | flux above null at p < 0.01/k for k settings tested, or replicated in a second setting | P6, P7, P8; P2 for lifetime |
| **B. They have a threshold** (N2 over N1) | flux or stock against drive | the best smooth monotone model in drive (log-linear, power, saturating) | ≥ 2 decades of drive, ≥ 3 settings without detected life, each with a stated detection limit | breakpoint model beats the best smooth model by ΔAIC ≥ 10 | P6 (the only study that separates N1 and N2) |
| **C. Independent arrivals at rung 4** (N3) | a lineage outside known life with the four lines of evidence (D-0005) | known life, descent or contamination | four lines at once in one setting | person of interest by D-0005, then the twin vector | P7, P8 |

**Claim C cannot be refuted within this project.** Non-detections are recorded as an exposure (the number of searched settings × the sensitivity of each search) and an upper bound on the rate: after no detection, 4.6 / exposure at 99%. This follows origins-of-organization's principle that refutation may take beyond a lifetime (its D-0005).

**Lab results do not meet claims A to C.** Laboratory template copying is molecular copying without life (fate-of-carbon's copying step, e.g. its C-0059); it does not pass a difference to separated descendants, and the claims are about nature in any case. A study meets claim A only on material taken from nature outside known life. Run on laboratory material (P3, P5) or on material made by life (P1, microgels), it tests the rung, the null and the method; it informs claim A only when repeated on such material.

**The rule for loosening.** A claim is given up only when its own decision rule is met, and the giving up is recorded in a decision as a change that cuts against. It is never replaced by a weaker claim to keep the frame standing. If claim A falls, the frame's claim about nature is refuted. What then remains are the method claims below, which never stood in for it.

## Claims about method (not on the ladder)

They hold under every model, so they say nothing about nature. They decide only whether the studies above can be read.

- **M-a. History is readable.** Same composition, different history, different outcome is shown for many materials ([SYNTHESIS.md](SYNTHESIS.md), section 5: preparation pathways, memory in matter). The test is P3 on the structures studied here.
- **M-b. Flows are measurable.** Bomb-pulse turnover works in soils (Torn et al. 2013, Biogeosciences, doi:10.5194/bg-10-8067-2013, two pools, abstract read; [searches/I-0005-flows-literature.md](searches/I-0005-flows-literature.md)). The test is whether the clocks and labels recover known flows in control cases at the spatial scale needed. The laser-ablation map, for example, has about 10 spots per millimetre (`data/bomb-profiles.csv`).

## Value of information

`analysis/voi.py` computes the ranking, and `data/study-ranking.csv` holds it. All likelihoods, sensitivities, false-positive rates, rates of inconclusive outcome, costs and the prior are **house numbers** of 5 December 2026, for the author to change.

- Each study has three outcomes (positive, negative, inconclusive). Its likelihood under each model combines the chance of the effect, the study's sensitivity and its false-positive rate.
- **Bits** are the mutual information between model and outcome at the house prior (0.55, 0.25, 0.15, 0.05 for N0 to N3). Two further columns give the bits for N1 against N2 (the threshold question) and for N2 against N3 (independent arrivals).
- Cost is in person-months. The robustness sweep varies:
  - the prior (84 points);
  - the cost exponent (0, 0.5, 1);
  - each study's likelihoods (×2 or ÷2).

  It reports how often each study ranks in the top three of 2,268 cases, and which studies are on the Pareto front of bits against cost.
- **Simulations are ranked apart.** A simulation's result follows from its assumptions, not from which world is true. It informs method and feeds named nature studies: the threshold simulation feeds P6, and twin-vector recovery feeds P2 and P3.

**What the ranking says at present** (after a second review, 5 December 2026). A study on laboratory material or on material made by life cannot meet claim A, so its outcome is not more likely under one model than another. Such studies are listed as method studies, with the nature studies they feed:
- P1, ¹³C nanoSIMS on microgels;
- P3, same composition, different history;
- P4, bomb-pulse turnover from archives;
- P5, the fresh-precipitate null.

Four studies remain about nature. The Pareto front is P2 (the laser-ablation radiocarbon map through a structure without life, 9 person-months) and P6 (drive against organization across life-free settings, 30 person-months). In the sweep, P6 is among the top three of the four nature studies in every case, and P2 in 90% of cases. Only P6 informs the threshold question (claim B). Only the four-line searches P7 and P8 inform independent arrivals (claim C), weakly. The first version of this file ranked the method studies first; that was a category error, found by the review.

## What changes in practice

1. **Isotopes become flow meters**, not only alibis: of turnover, exchange and age.
2. **The registry is ordered by the ranking above**, with its robustness shown, not by the first list's expectation.
3. **The empty-middle test is kept only with its two flows.** Until flux and lifetime are measured, a count of the middle informs nothing, as the count below shows.
4. **The heredity axis enters the history vector.** Limited against unlimited heredity becomes an outcome dimension.

## The honest limit

No frame replaces measurement. This one uses what can already be measured, which is isotopes and clocks. It guards against the commonest error, "we see no intermediates, so there are none", and against its mirror image, "intermediates must be there, only unseen". That second error is guarded by the stock = flux × lifetime rule.

## Prediction for the count of the middle (fixed before the count)

Fixed 5 December 2026, before `analysis/middle.py` is run. It places every case the lab records on the ladder of criteria, by setting (without life, with life, not known) and by status (met, not met, unmeasured). Inputs are pinned by commit: recurrent-abiogenesis entities (stage, role), fate-of-carbon claims (step, shown), this repository's suspects and exchange table.

**Prediction.**
- Rungs 1 to 3 without life *in nature* hold no case that is met against the fresh-structure null, and no case recorded as measured and not met. In other words, the middle is unmeasured, not shown empty.
- Rung 0 (compounds) without life is populated, mostly from laboratory and space.
- Rung 4 is populated only by known organisms.

**What would refute it.** A case at rungs 1 to 3 without life in nature that is recorded as measured and not met would make the middle measured-empty there. A case met against the null would make it populated.

## Result of the count (5 December 2026, revised after review)

`analysis/middle.py` writes the table to `data/middle.csv`. It reads a snapshot of the sibling records at the commits it names (`data/inputs/lab-cases.csv`), this repository's suspects, the settings assigned to them with reasons (`data/suspect-settings.csv`), and the exchange table.

**Rungs 1 to 3 in nature without life hold no case.** A review showed this cell to be empty by construction. With these mappings, no case could enter it as measured and not met. Sibling roles map only to "with life" or "not known". The exchange experiments are laboratory work. The natural iron–organic floc (F05, F11, F17; measured, not met) carries natural organic matter and is counted as "not known". **So the count did not put the prediction at risk, and it is uninformative.** The first version's "held in a stronger form" is withdrawn.

What the count does show:
- **Rung 1 without life is laboratory only:**
  - 24 cases;
  - 4 met only as accounting, none against the fresh-structure null;
  - 11 measured and not met;
  - 8 unmeasured;
  - 1 met by its record's own criterion.

  fate-of-carbon C-0010 is the same experiment as exchange cases F16 and F18, so it is counted once.
- **Rung 3 without life is laboratory template copying**: 8 cases from fate-of-carbon, counted at rung 3 as its nearest rung. Template copying does not pass a difference to separated descendants.
- **The "+" column has no setting without life.** S15, the Dallol sterile ponds, has no stated detection limit (I-0004), so by this frame's domain rule it is "not known". Eleven suspect cases sit in settings with life. Five are "not known": S06, S07, S15, and the two S17 cases.
- 12 records are not placed, each counted by reason in the file. 25 sibling cases have no stage yet.

# The frame: flows of organization

**Status:** a proposal of 5 December 2026 that answers Q-0001. It is adopted only by the author, by a decision with `formulation: changed`; until then it changes nothing.

Related files: [SYNTHESIS.md](SYNTHESIS.md), [D-0005](../decisions/D-0005.md), [D-0007](../decisions/D-0007.md), [D-0008](../decisions/D-0008.md), [Q-0001](../questions/Q-0001.md), [Q-0006](../questions/Q-0006.md), [Q-0008](../questions/Q-0008.md).

## Summary

This frame treats matter on Earth as moving between levels of organization. The levels run from chemistry, through structures that persist and structures that pass on composition, to unlimited heredity. The research question is not how many intermediate forms exist. It is at what rate, and under which conditions, matter moves up and down this ladder. We measure flows, not stocks, because an empty middle does not refute a continuous process. Isotopes and clocks already measure flows. A ladder of hypotheses, fixed in advance, says what would refute each claim. Studies are then ranked by how strongly they separate three competing models per unit of cost. The proposal also bears on the formulation of the origins-of-organization project (its D-0007), which stays the author's to decide.

## The author's starting point (a paraphrase, not a quotation)

This section is a paraphrase of the author's position, not the author's words.

To confirm, refute or direct research, the hypothesis should be held loosely. What we see on Earth may be a continuum that produces life, by routes we do not know. It should be read in many dimensions at once.

## The statement

Matter on Earth moves between levels of organization:

1. chemistry;
2. structures that persist;
3. structures that pass on composition;
4. unlimited heredity.

The question is not how many intermediate forms exist. They can be few even when the process is continuous. The question is at what rate and under which conditions matter moves up and down this ladder.

If the transition has a threshold, as phase transitions do, then its parameters are what we look for. They are drive, density, diversity and time.

Studies are ranked by how strongly their outcomes separate competing models per unit of cost.

## Why flows and not stocks

A continuous process can leave few intermediate states when those states are unstable. Water freezing passes through states that are rarely seen. So an empty middle, with few or no intermediates, does not refute a continuous process.

Stocks cannot decide this. A stock is a count of intermediate objects. Flows can decide it. A flow is a rate of transition.

Isotopes and clocks measure flows:

- bomb-pulse 14C measures turnover;
- stable labels (13C, 15N, 57Fe) measure exchange;
- the ladder of clocks ([D-0007](../decisions/D-0007.md)) measures ages.

In the lab so far, the middle is mostly unmeasured. It is not shown to be empty. The records behind this are half-life-3 I-0001 to I-0003, the recurrent-abiogenesis distribution decision D-0030, and the Project LIFE heredity tests against.

## The readings the frame draws on

These are house summaries. The frame claims nothing beyond them.

**Threshold reading.** Autocatalytic sets appear abruptly past a threshold of catalysis and diversity (Kauffman; Hordijk and Steel). The flows frame looks for such thresholds in drive, density, diversity and time.

**Drive reading.** Organization may be a response to energy flow (Prigogine; England 2013, J Chem Phys, doi:10.1063/1.4818538 [V]; Perunov, Marsland and England 2016, PRX, doi:10.1103/physrevx.6.021036 [V]). This predicts that more drive gives more organization, other things equal. Radiolysis is a drive that is independent of the Sun and of life (Lin et al. 2006, Science, doi:10.1126/science.1127376 [V]).

**Heredity axis.** Limited heredity is set against unlimited heredity (Maynard Smith and Szathmáry, *The Major Transitions in Evolution*, 1995 [not checked here]). Recurrent-abiogenesis Line 11 already holds that most beginnings cannot evolve without limit.

**Life as a matter of degree.** Cluster concepts in the philosophy of biology treat life as a matter of degree. This is compatible with the history vector ([D-0007](../decisions/D-0007.md)) and with the vocabulary, which stays unresolved as the default.

The [V] marks are kept as in the source notes. "Not checked here" means the reference has not been checked in this project.

## The ladder of hypotheses

The ladder is fixed in advance. It is loosened only by the rule below the table.

| Level | Hypothesis | Refuted by |
|---|---|---|
| strong | An upward flow to unlimited heredity happens today outside known life. | No such flow in life-free niches at a measured sensitivity, with a refutation route beyond a lifetime (origins-of-organization [D-0005](../decisions/D-0005.md)). |
| medium | Upward flows to rungs 1–3 happen today without life, and they have thresholds. | Flows indistinguishable from passive transfer, or no threshold across a wide change of drive. |
| weak | The history of matter predicts its form and function. | Same composition, different history, same outcome (half-life-3 [Q-0006](../questions/Q-0006.md); origins-of-organization Q-0004). |
| minimal | Such flows are measurable with isotopes and clocks. | Clocks and labels fail to recover known flows in control cases. |

**The rule.** A weaker level is taken up only by this rule. The rule is fixed before results. It is never used to rescue a stronger level. Each fall is recorded as a change that cuts against the frame.

## Value of information

Three models compete.

- **M1:** a single origin and dispersal. There are no flows upward today beyond known life.
- **M2:** continuous flows with a threshold.
- **M3:** recurrent independent origins.

Each study in the registry carries two things. The first is a set of outcome likelihoods, one per model. These are house numbers and are labelled as such. The author may change them. The second is a cost class.

The ranking works in three steps:

1. For each study, take the likelihood of each outcome under M1, M2 and M3.
2. Compute the expected information gain: how much the outcome is expected to separate the models.
3. Divide by the cost class, and rank studies by the result.

A sensitivity sweep over priors shows whether the ranking holds when the starting beliefs about M1–M3 change.

The calculation lives in half-life-3 `analysis/voi.py`. That file is to be written. It does not exist yet, so no ranking has been computed.

## What changes in practice

1. **Isotopes become flow meters.** Half-life-3's isotopes measure turnover, exchange and age. They are no longer used only as alibis.
2. **The registry is ordered by value of information.** First come the studies that best separate M1–M3. The expected leaders are:
   - a 14C map through a structure, to tell replacement from layering;
   - 13C nanoSIMS on microgels, with a fresh-gel null;
   - drive against organization in life-free niches.
3. **The empty-middle test stays as a secondary test.** It carries the stated caveat that emptiness does not refute a continuous process.
4. **The heredity axis enters the history vector.** Limited versus unlimited heredity becomes an outcome dimension.

## The honest limit

No frame replaces measurement. This one uses what can already be measured, which is isotopes and clocks. It guards against the commonest error: "we see no intermediates, so there are none".

## Prediction for the count of the middle (fixed before the count)

Fixed 5 December 2026, before `analysis/middle.py` is run. It places every case the lab records on the ladder of criteria, by setting (without life, with life, not known) and by status (met, not met, unmeasured). Inputs are pinned by commit: recurrent-abiogenesis entities (stage, role), fate-of-carbon claims (step, shown), this repository's suspects and exchange table.

**Prediction.**
- Rungs 1 to 3 without life *in nature* hold no case that is met against the fresh-structure null, and no case recorded as measured and not met. In other words, the middle is unmeasured, not shown empty.
- Rung 0 (compounds) without life is populated, mostly from laboratory and space.
- Rung 4 is populated only by known organisms.

**What would refute it.** A case at rungs 1 to 3 without life in nature that is recorded as measured and not met would make the middle measured-empty there. A case met against the null would make it populated.

## Result of the count (5 December 2026)

`analysis/middle.py` writes the table to `data/middle.csv`. It reads a snapshot of the sibling records at the commits it names (`data/inputs/lab-cases.csv`). One hundred cases from the siblings, plus this repository's 18 suspects and 28 exchange cases, are placed on the ladder.

- **Rungs 1 to 3 in nature without life: no case at all.** None is met and none is measured and not met. The middle in nature is not shown empty; it is not even entered as a case. The prediction held, in a stronger form than written: the middle is unrecorded, not only unmeasured.
- **Rung 1 without life is laboratory only:**
  - 24 cases;
  - 4 met only as accounting, with none against the fresh-structure null;
  - 11 measured and not met;
  - 8 unmeasured;
  - 1 met by the record's own criterion.
- **Rung 3 without life is laboratory only.** It holds 8 copying steps of fate-of-carbon, which is template copying, not a difference passing to separated descendants. The mapping is this script's.
- **Rung 0 without life is populated:**
  - 4 in nature;
  - 17 in the laboratory;
  - 5 in space.

  The prediction held.
- **Rung 4 holds living things only:**
  - 15 established organisms;
  - 2 fossils of uncertain affinity (Prototaxites; rangeomorphs).

  The prediction held.
- **The "+" column** (an origin without life, from this repository's suspects) has 16 cases in nature: 4 measured and undecided, 12 unmeasured.
- **25 sibling cases** are not placed (`?`): their records have no stage yet.

**What this means for the frame.** Stocks cannot decide here, because the place where a continuous process would show is not searched. The first studies are therefore searches with stated sensitivity, not counts.

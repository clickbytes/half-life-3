# Draft protocols from the flows frame (revised)

All are draft protocols, not run. Numbers not in the inputs are marked "to be set". Likelihoods, sensitivities, false-positive rates, rates of inconclusive outcome and costs are house numbers of 5 December 2026 from data/study-ranking.csv, with the house prior (0.55, 0.25, 0.15, 0.05) for N0 to N3; the author may change them. Each protocol states a decision rule in the form of docs/FRAME.md.

## File to ranking ID

File names now equal ranking IDs: P1 to P7. P8 has no file of its own; it has the same design as P7 (radiolysis zones in place of Dallol).

## Nature studies

Bits are mutual information at the house prior; cost is in person-months; top-3 share is the share of sweep cases in which the study ranks in the top three of the nature studies. Order: Pareto front first, then the rest by bits per person-month.

| Order | File | Study | Claim | Cost | Bits | Pareto | Top-3 share |
|---|---|---|---|---|---|---|---|
| 1 | [P2](P2.md) | LA-AMS 14C map through a structure without life | A (lifetime), M-b | 9 | 0.0188 | yes | 0.90 |
| 2 | [P6](P6.md) | drive against organization across life-free settings | B (the only study that separates N1 from N2) | 30 | 0.0580 | yes | 1.00 |
| 3 | [P7](P7.md) | Dallol four-line search | C | 24 | 0.0046 | no | 0.79 |
| 4 | P8 (no file; same design as P7) | radiolysis-zone four-line search | C | 24 | 0.0033 | no | 0.31 |

## Method studies

These run on laboratory material or material made by life. Their outcome is not more likely under one model than another, so they have no bits. Each would be ranked as a nature study if repeated on natural material from a setting without detected life.

| File | Study | Cost | Feeds |
|---|---|---|---|
| [P5](P5.md) | fresh-precipitate null for carbon-rich iron coprecipitates, with a natural-floc arm | 2 | P6, P7, P8 (rung 1 against the null) |
| [P3](P3.md) | same composition, different history (M-a) | 4 | P2, P6 |
| [P1](P1.md) | 13C nanoSIMS pulse-chase on microgels, fresh-gel null, killed or filtered arm | 6 | P6, P7, P8 (label chase above a null) |
| [P4](P4.md) | bomb-pulse turnover of a fraction from archives (M-b) | 4 | P2 |

Method studies are listed by cost, cheapest first. Simulations P9 and P10 have no protocol file.

## Caution

Only P6 informs the threshold question, and only P7 and P8 inform independent arrivals, both weakly. P6 has no setting yet: I-0004 found none that combines old carbon, a measured drive and no detected life, so the searches P7 and P8 come first. P2 shares its readout across N1, N2 and N3 and needs an independent source-pool offset and an independent date of the form. FRAME.md says laboratory results do not meet claims A to C; the passes of the method studies settle method only.

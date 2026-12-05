# Draft protocols from the flows frame (revised)

All six are draft protocols, not run. Numbers not in the inputs are marked "to be set". Likelihoods, sensitivities, false-positive rates, rates of inconclusive outcome and costs are house numbers of 5 December 2026 from data/study-ranking.csv, with the house prior (0.55, 0.25, 0.15, 0.05) for N0 to N3; the author may change them. Each protocol states its claim (A, B, C or method M-a, M-b) and a decision rule in the form of docs/FRAME.md.

## File to ranking ID

The file names P1 to P6 are kept. They map to ranking IDs as follows.

| File | Ranking ID | Study |
|---|---|---|
| P1 | P1 | 13C nanoSIMS on microgels with fresh-gel null |
| P2 | P2 | LA-AMS 14C map through a life-free structure |
| P3 | P3 | same composition, different history |
| P4 | P4 | bomb-pulse turnover of a non-living fraction |
| P5 | P5 | fresh-precipitate null, iron coprecipitates |
| P6 | P7 | Dallol four-line search (one life-free setting) |

Ranking P6 (drive against organization across life-free settings) has no file of its own. File P6 is its first stage, as I-0004 restates it.

## Order: Pareto front, then robustness

Bits are mutual information at the house prior; cost in person-months; top-3 share is the share of 4,284 sweep cases in which the study ranks in the top three.

| Order | File | Claim | Cost | Bits | Pareto | Top-3 share |
|---|---|---|---|---|---|---|
| 1 | [P5](P5.md) | A (rung 1, laboratory solids) | 2 | 0.0215 | yes | 0.69 |
| 2 | [P3](P3.md) | M-a, and A | 4 | 0.0279 | yes | 0.81 |
| 3 | [P1](P1.md) | A | 6 | 0.0281 | yes | 0.65 |
| 4 | [P6](P6.md) | C, and first stage of B | 24 (ranking P7); 30 for ranking P6 | 0.0046 (P7); 0.0580 (P6) | P6 yes, P7 no | 0.06 (P7); 0.62 (P6) |
| 5 | [P4](P4.md) | A (lifetime), M-b | 4 | 0.0110 | no | 0.09 |
| 6 | [P2](P2.md) | A (lifetime), M-b | 9 | 0.0188 | no | 0.06 |

P5 is first as the cheapest on the front; P3 is the most robust (0.81). File P6 sits fourth because ranking P6, which it opens, is on the front and the only study that separates N1 from N2 (claim B). File P6 itself is not on the front. P2 is not expected to lead, as its readout is shared by N1, N2 and N3, and its profile results (flat modes indistinguishable under a free offset) require thick, old structures and an independent offset.

## Caution

Only ranking P6 informs the threshold question, and only ranking P7 and P8 inform independent arrivals, both weakly. P5 and P3 are laboratory studies, and FRAME.md says laboratory results do not meet claims A to C; their passes move the likelihoods and settle method questions only.

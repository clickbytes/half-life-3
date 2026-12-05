# Analysis guide

How a reader reproduces each number. Every calculation the records or the manuscript quote has a row here: the claim, the script, its inputs, the command and what a run verifies. For a new or revised calculation, update its row in the same change.

## Rules for a calculation

- **Every random computation takes an explicit seed**, written in the script and in the iteration's method.
- **A table is written by its script and never typed.** A test regenerates it and compares it with the saved file; where a second implementation can check the result, it checks the newly generated table, not the saved one.
- **A figure that displays data is generated from the data**, not drawn.
- **An input records where it came from**: its source, its version or access date, and a checksum. Inputs that are not committed are listed in [`data/inputs.tsv`](../data/inputs.tsv).
- **A number is quoted with its denominator, its unit and its date.** A number with a time in it names what the time was.
- **Examples and self-tests are labelled as such**, and a missing input is named, not worked around.

## Guide

One table row per calculation, with these columns: the claim, the script, its inputs, the command, and what a run verifies.

| Claim | Script | Inputs | Command | Verifies |
| --- | --- | --- | --- | --- |
| C-0033 lenses (Q-0010) | `analysis/lenses_count.py` | `data/lenses.csv`, `data/census.csv` | `python analysis/lenses_count.py --check` | `data/lenses-summary.csv` matches |
| Q-0009 census (D-0009) | `analysis/census.py` | `data/census.csv` (five literature passes, merged and recoded by the orchestrator; DOIs checked in `data/census-doi-check.csv`) | `python analysis/census.py --check` | `data/census-summary.csv` and `data/census-ranking.csv` match; ranking rule labelled as house numbers |
| docs/FRAME.md ranking (proposal) | `analysis/voi.py` | house likelihoods in the script | `python analysis/voi.py --check` | `data/study-ranking.csv` matches; house numbers labelled |
| docs/FRAME.md count of the middle | `analysis/middle.py` | snapshot `data/inputs/lab-cases.csv` (`--snapshot` refreshes it), `data/suspect-settings.csv` | `python analysis/middle.py --check` | `data/middle.csv` matches |
| B3 profiles (Q-0006, protocols) | `analysis/bomb_profiles.py` | schematic curve or `--curve FILE` | `python analysis/bomb_profiles.py --check` | `data/bomb-profiles.csv` matches; schematic labelled illustrative |
| C-0017 to C-0022 (Q-0007) | `analysis/exchange_table.py` | `data/exchange-cases.csv` | `python analysis/exchange_table.py --check` | the saved `data/exchange.csv` matches the curated cases and the excess rule |
| every claim with a `suspect` field (D-0002) | `analysis/suspects.py` | `claims/` | `python analysis/suspects.py --check` | the saved `data/suspects.csv` matches the claims |


## Simulations

A simulation lives in `simulations/<model>/` with a README that states the question it answers, its parameters, the command and the check. Report what the model shows and how sensitive that is to its parameters separately from empirical support: a simulation changes the status of no observation.

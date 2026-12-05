"""Rank proposed studies by expected information about competing models, per unit of cost (A2).

Models (docs/FRAME.md):
  M1  single origin and dispersal: no upward flow today beyond known life
  M2  continuous flows of organization with a threshold
  M3  recurrent independent origins

Each study has outcomes; for each outcome a likelihood under each model. THESE ARE
HOUSE NUMBERS, set by the orchestrator on 5 December 2026 as rough judgements, labelled
as such, for the author to change. The expected information gain (mutual information,
in bits) between the model and the study's outcome is divided by the study's cost class
(1 cheap computation or literature, 4 field campaign). A sweep over priors reports how
often each study ranks in the top three, so the robustness of the ranking is visible.

    python analysis/voi.py           write data/study-ranking.csv
    python analysis/voi.py --check   fail if the saved table differs
No randomness: the prior sweep is a fixed grid.
"""
import csv
import io
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "study-ranking.csv"
PRIOR = (0.6, 0.3, 0.1)  # house prior over M1, M2, M3

# (id, study, cost class, probability of the positive outcome under M1, M2, M3, note)
STUDIES = [
    ("P1", "13C nanoSIMS pulse-chase on microgels with a fresh-gel null", 3, (0.05, 0.35, 0.45), ""),
    ("P2", "laser-ablation AMS 14C map through a structure without life (crust, abiotic stromatolite, chimney wall)", 3, (0.10, 0.40, 0.40), ""),
    ("P3", "same composition, different history, spatial readout (origins-of-organization Q-0004)", 2, (0.30, 0.60, 0.60), ""),
    ("P4", "bomb-pulse turnover of a non-living fraction from archives", 2, (0.20, 0.40, 0.45), ""),
    ("P5", "fresh-precipitate null for the carbon-rich iron coprecipitates", 1, (0.30, 0.50, 0.50), ""),
    ("P6", "drive against organization across life-free settings", 4, (0.05, 0.50, 0.55), ""),
    ("P7", "Dallol: search for an organic structure with the four lines", 4, (0.01, 0.10, 0.30), ""),
    ("P8", "radiolysis zones: search for an organic structure with the four lines", 4, (0.01, 0.08, 0.25), ""),
    ("P9", "simulation: threshold of persistence above the null (origins-of-organization Q-0008)", 1, (0.40, 0.70, 0.70), ""),
    ("P10", "simulation: twin-vector recovery of known histories", 1, (0.50, 0.50, 0.50),
     "a test of method: no information about the models, value for the minimal hypothesis"),
]


def entropy(ps):
    return -sum(p * math.log2(p) for p in ps if p > 0)


def gain(prior, like):
    """Mutual information between model and a binary outcome, in bits."""
    total = 0.0
    for outcome in (True, False):
        joint = [pr * (l if outcome else 1 - l) for pr, l in zip(prior, like)]
        po = sum(joint)
        if po > 0:
            total += po * entropy([j / po for j in joint])
    return entropy(prior) - total


def priors_grid(step=0.1):
    n = round(1 / step)
    for i in range(1, n):
        for j in range(1, n - i):
            k = n - i - j
            if k >= 1:
                yield (i * step, j * step, k * step)


def render():
    base = {s[0]: gain(PRIOR, s[3]) / s[2] for s in STUDIES}
    grid = list(priors_grid())
    top3 = {s[0]: 0 for s in STUDIES}
    for pr in grid:
        ranked = sorted(STUDIES, key=lambda s: -gain(pr, s[3]) / s[2])
        for s in ranked[:3]:
            top3[s[0]] += 1
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["# house likelihoods and prior (0.6, 0.3, 0.1); change them in analysis/voi.py; %d priors in the sweep" % len(grid)])
    w.writerow(["rank", "id", "study", "cost_class", "p_pos_M1", "p_pos_M2", "p_pos_M3",
                "bits", "bits_per_cost", "share_of_priors_in_top3", "note"])
    for rank, s in enumerate(sorted(STUDIES, key=lambda s: -base[s[0]]), 1):
        w.writerow([rank, s[0], s[1], s[2], *s[3], "%.4f" % gain(PRIOR, s[3]), "%.4f" % base[s[0]],
                    "%.2f" % (top3[s[0]] / len(grid)), s[4]])
    return buf.getvalue()


def main(argv):
    text = render()
    if "--check" in argv:
        if not OUT.exists() or OUT.read_text(encoding="utf-8") != text:
            print("data/study-ranking.csv is stale: run python analysis/voi.py")
            return 1
        print("data/study-ranking.csv is current")
        return 0
    OUT.write_text(text, encoding="utf-8")
    print("wrote data/study-ranking.csv")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

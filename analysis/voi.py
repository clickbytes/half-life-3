"""Rank proposed studies by expected information about competing models, per person-month.

Domain: carbon-bearing structures on present-day Earth. Four mutually exclusive models that
together cover the domain:
  N0  no upward flow of organization above rung 0 outside known life
  N1  flows to rungs 1-3 without life, no threshold, never reaching rung 4
  N2  flows with a threshold, never reaching rung 4
  N3  flows that reach rung 4 by independent arrivals, with or without a threshold

ALL NUMBERS BELOW (prior, p_effect, sensitivity, false-positive rate, inconclusive
probability q, costs) ARE HOUSE NUMBERS, set on 5 December 2026 as rough judgements,
for the author to change.

Each nature study has three outcomes: positive, negative, inconclusive.
  P(inconclusive | N) = q                       (study-specific, the same under every model)
  P(positive | N)     = (1-q) * [p_eff*sens + (1-p_eff)*fpr]
  P(negative | N)     = (1-q) - P(positive | N)
Method studies get no nature likelihoods and no bits. A simulation's result follows from its
assumptions, not from which world is true. A study on laboratory material or on material made
by life (P1, P3, P4, P5) cannot meet claim A of docs/FRAME.md, so its outcome is not more
likely under one model than another: it tests a method, a rung or a null. Each is listed with
the nature studies it feeds. Repeated on natural material from a setting without detected life,
it would become a nature study and be ranked here.

    python analysis/voi.py           write data/study-ranking.csv
    python analysis/voi.py --check   fail if the saved table differs
No randomness: the sweep is a fixed grid.
"""
import csv
import io
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "study-ranking.csv"
PRIOR = (0.55, 0.25, 0.15, 0.05)  # house prior over N0..N3
EXPONENTS = (0, 0.5, 1)
STEP = 0.1

# (id, name, p_effect under N0..N3, sens, fpr, q, cost in person-months, note)
STUDIES = [
    ("P2", "LA-AMS 14C map through a structure without life", (0.05, 0.35, 0.35, 0.4), 0.6, 0.1, 0.3, 9, ""),
    ("P6", "drive against organization across life-free settings", (0.02, 0.3, 0.6, 0.65), 0.6, 0.05, 0.3, 30,
     "the only study whose threshold readout separates N1 from N2"),
    ("P7", "Dallol four-line search", (0.01, 0.05, 0.1, 0.3), 0.5, 0.05, 0.4, 24, ""),
    ("P8", "radiolysis-zone four-line search", (0.01, 0.05, 0.08, 0.25), 0.5, 0.05, 0.4, 24, ""),
]
# (id, name, cost in person-months, feeds)
METHODS = [
    ("P1", "13C nanoSIMS pulse-chase on microgels with a fresh-gel null (material made by life)", 6, "P6, P7, P8 (label chase above a null)"),
    ("P3", "same composition, different history (laboratory material; method claim M-a)", 4, "P2, P6"),
    ("P4", "bomb-pulse turnover of a fraction from archives (rarely life-free; method claim M-b)", 4, "P2"),
    ("P5", "fresh-precipitate null for carbon-rich iron coprecipitates (laboratory solids)", 2, "P6, P7, P8 (rung 1 against the null)"),
    ("P9", "simulation of a threshold of persistence above the null", 2, "P6"),
    ("P10", "simulation of twin-vector recovery", 1, "P2, P3"),
]


def likelihood(peff, sens, fpr, q):
    """Rows per model: (P(pos), P(neg), P(inconclusive))."""
    rows = []
    for p in peff:
        pos = (1 - q) * (p * sens + (1 - p) * fpr)
        rows.append((pos, (1 - q) - pos, q))
    return rows


def mutual_info(prior, rows):
    """Bits between model and outcome; prior and rows cover the same models."""
    total = sum(prior)
    pr = [p / total for p in prior]
    mi = 0.0
    for o in range(3):
        po = sum(p * r[o] for p, r in zip(pr, rows))
        for p, r in zip(pr, rows):
            j = p * r[o]
            if j > 0:
                mi += j * math.log2(j / (p * po))
    return mi


def study_rows(s, peff=None):
    return likelihood(peff or s[2], s[3], s[4], s[5])


def bits_pair(s, i, j, prior=PRIOR):
    rows = study_rows(s)
    return mutual_info([prior[i], prior[j]], [rows[i], rows[j]])


def clip(x):
    return min(0.99, max(0.01, x))


def grid():
    n = round(1 / STEP)
    for a in range(1, n):
        for b in range(1, n - a):
            for c in range(1, n - a - b):
                d = n - a - b - c
                yield (a / n, b / n, c / n, d / n)


def pareto(items):
    """items: (id, bits, cost); undominated = no other has bits>= and cost<= with one strict."""
    out = {}
    for i, b, c in items:
        out[i] = not any(b2 >= b and c2 <= c and (b2 > b or c2 < c) for j, b2, c2 in items if j != i)
    return out


def sweep():
    priors = list(grid())
    variants = [None]
    for s in STUDIES:
        for f in (2.0, 0.5):
            variants.append((s[0], f))
    top3 = {s[0]: 0 for s in STUDIES}
    cases = 0
    for v in variants:
        rowsets = {}
        for s in STUDIES:
            peff = s[2]
            if v and v[0] == s[0]:
                peff = tuple(clip(p * v[1]) for p in peff)
            rowsets[s[0]] = (study_rows(s, peff), s[6])
        for pr in priors:
            bits = {k: mutual_info(pr, r) for k, (r, _) in rowsets.items()}
            for a in EXPONENTS:
                score = {k: bits[k] / rowsets[k][1] ** a for k in bits}
                for k in sorted(score, key=lambda k: (-score[k], k))[:3]:
                    top3[k] += 1
                cases += 1
    return top3, cases, len(priors), len(variants)


def render():
    top3, cases, npri, nvar = sweep()
    info = {}
    for s in STUDIES:
        info[s[0]] = (mutual_info(PRIOR, study_rows(s)), bits_pair(s, 1, 2), bits_pair(s, 2, 3), s[6])
    par = pareto([(k, v[0], v[3]) for k, v in info.items()])
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    for line in [
        "HOUSE NUMBERS set 5 December 2026 for the author to change; edit analysis/voi.py. Domain: carbon-bearing structures on present-day Earth.",
        "Models: N0 no upward flow above rung 0 outside known life; N1 flows to rungs 1-3 without life, no threshold; N2 flows with a threshold, never reaching rung 4; N3 flows that reach rung 4 by independent arrivals, with or without a threshold. House prior (0.55, 0.25, 0.15, 0.05).",
        "Outcomes: positive, negative, inconclusive. P(inc|N)=q; P(pos|N)=(1-q)*(p_eff*sens+(1-p_eff)*fpr); P(neg|N)=(1-q)-P(pos|N).",
        "bits = mutual information between model (4 states) and outcome (3 states) at the house prior. bits_N1_N2 and bits_N2_N3 use only those two models with the prior renormalised (threshold question; independent-arrival question).",
        "pareto = yes if no other nature study has bits >= and cost <= with at least one strict (bits at house prior, cost in person-months).",
        "Robustness: %d priors on the 4-simplex grid, step %.1f, interior points only with every component >= 0.1; cost exponent a in {0, 0.5, 1} (score = bits/cost^a); %d likelihood variants (baseline plus each study's four p_effect multiplied or divided by 2, clipped to [0.01, 0.99], one study at a time); %d cases in all. top3_share = share of cases in which the study ranks in the top 3 of the nature studies (ties by id)." % (npri, STEP, nvar, cases),
        "Rows sorted by bits per person-month (a=1). Method studies (P1, P3, P4, P5 on laboratory material or material made by life; P9, P10 simulations) are listed apart, with no nature likelihoods and no bits: their outcome is not more likely under one model than another. Repeated on natural material from a setting without detected life, P1, P3, P4 or P5 would be ranked as a nature study.",
    ]:
        w.writerow(["# " + line])
    w.writerow(["id", "kind", "study", "p_effect_N0", "p_effect_N1", "p_effect_N2", "p_effect_N3", "sens", "fpr", "q",
                "cost_person_months", "bits", "bits_N1_N2", "bits_N2_N3", "bits_per_person_month", "pareto",
                "top3_share", "note"])
    for s in sorted(STUDIES, key=lambda s: (-info[s[0]][0] / s[6], s[0])):
        b, b12, b23, c = info[s[0]]
        w.writerow([s[0], "nature", s[1], *s[2], s[3], s[4], s[5], c, "%.4f" % b, "%.4f" % b12, "%.4f" % b23,
                    "%.4f" % (b / c), "yes" if par[s[0]] else "no", "%.2f" % (top3[s[0]] / cases), s[7]])
    for m in METHODS:
        w.writerow([m[0], "method", m[1], "", "", "", "", "", "", "", m[2], "", "", "", "", "", "",
                    "informs method: feeds " + m[3]])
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

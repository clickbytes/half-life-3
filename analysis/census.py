"""Census of carbon-based structures (Q-0009; D-0009 as amended by D-0010).

Reads data/census.csv (the recoded census) and, if present, data/census-v1.csv (the first
version, kept so that the effect of the review is visible). Writes:
  data/census-summary.csv   counts before and after the review, by status of the structure's own
                            radiocarbon, carbon code, offset from the source pool, relation to life,
                            component kind and organization
  data/census-ranking.csv   structures in nature, unmeasured or measured only in bulk or as compounds,
                            ordered by priority
  data/census-poi.csv       the separate track for persons of interest (poi_gate = yes)

HOUSE RULE of 5 December 2026, for the author to change (D-0010):
  priority = verdict_gain * prior_change * axis_weight / (cost * access)  (x 1000)
  verdict_gain  1.0 unmeasured; 0.6 bulk-only or compound; 0 measured or not applicable
  prior_change  from the row: 0.1 predictable, 0.5 uncertain, 1 open (default 0.5)
  axis_weight   2 only for no-life-detected (a quoted detection limit), else 1
  cost          per sample: bulk radiocarbon 400, compound-specific 2000, laser ablation 800 (no
                published price), nanoSIMS 950 per day, other 1000; samples read from the row when
                the field starts with a count, else a default by method (bulk 5, compound 8, laser
                ablation 10, nanoSIMS 3 days, other 10); two process blanks added when a unit holds
                under 100 ug of carbon
  access        1 routine, 3 cruise, core or collection, 10 curated or rare
  persons of interest: prior_change / (cost * access), for rows with poi_gate = yes

    python analysis/census.py           write the three tables
    python analysis/census.py --check   fail if a table is stale or a code is not allowed
No randomness.
"""
import csv
import io
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
IN = ROOT / "data" / "census.csv"
IN_V1 = ROOT / "data" / "census-v1.csv"
OUTS = {k: ROOT / "data" / ("census-%s.csv" % k) for k in ("summary", "ranking", "poi")}
ALLOWED = {
    "c14_status": {"measured", "bulk-only", "compound", "unmeasured", "not-applicable"},
    "carbon_code": {"modern", "bomb", "old", "dead", "mixed", "not-read", "not-applicable"},
    "relation_to_life": {"made-by-life", "hosts-life", "made-without-life", "no-life-detected",
                         "not-known", "mixed-sources"},
    "offset_code": {"younger", "equal", "older", "not-read", "not-applicable"},
    "component_kind": {"lipid", "polysaccharide-polymer", "peptide-protein", "nucleic-acid",
                       "aromatic-humic", "mineral-organic", "mixed"},
    "is_structure": {"yes", "no"},
    "poi_gate": {"yes", "no"},
}
GAIN = {"unmeasured": 1.0, "bulk-only": 0.6, "compound": 0.6}
DEFAULT_SAMPLES = (("nanosims", 3), ("la-ams", 10), ("laser", 10), ("compound", 8), ("ams", 5))
COUNT_RE = re.compile(r"^\s*(?:~|ca\.?|about)?\s*(\d+)(?:\s*[-–]\s*(\d+))?(?![\d.\-–])"
                      r"(?!\s*(?:mg|ug|µg|g\b|l\b|ml|kg|%))", re.I)


def none_known(r):
    return (r.get("structure") or "").strip().lower().startswith("none known")


def load(path):
    with open(path, encoding="utf-8") as fh:
        return [r for r in csv.DictReader(fh) if not none_known(r)]


def problems(rows):
    out = []
    for r in rows:
        for field, allowed in ALLOWED.items():
            if field in r and (r[field] or "").strip() not in allowed:
                out.append("%s: %s = %r" % (r["class_id"], field, r[field]))
        if r.get("relation_to_life") == "no-life-detected" and not (r.get("life_limit") or "").strip():
            out.append("%s: no-life-detected without a quoted limit" % r["class_id"])
    return out


def number(text, default):
    try:
        return float(text)
    except (TypeError, ValueError):
        return default


def samples(r):
    m = COUNT_RE.match(r.get("samples_needed") or "")
    if m:
        return float(m.group(2) or m.group(1))
    method = (r.get("method") or "").lower()
    for key, n in DEFAULT_SAMPLES:
        if key in method:
            return float(n)
    return 10.0


def cost(r):
    method = (r.get("method") or "").lower()
    if "nanosims" in method:
        per = 950.0
    elif "la-ams" in method or "laser" in method:
        per = 800.0
    elif "compound" in method:
        per = 2000.0
    elif "ams" in method:
        per = 400.0
    else:
        per = 1000.0
    n = samples(r)
    ug = number(r.get("ug_c_per_unit"), None)
    if ug is not None and ug < 100:
        n += 2
    return per * n


def counts(rows, field):
    return Counter((r.get(field) or "").strip() or "(blank)" for r in rows)


def render():
    rows = load(IN)
    before = load(IN_V1) if IN_V1.exists() else []
    s, rk, poi = io.StringIO(), io.StringIO(), io.StringIO()
    w = csv.writer(s, lineterminator="\n")
    w.writerow(["# census: %d classes after review, %d before (rows 'none known' excluded); D-0009, D-0010"
                % (len(rows), len(before))])
    w.writerow(["field", "value", "after", "before"])
    for field in ("c14_status", "carbon_code", "offset_code", "relation_to_life", "component_kind",
                  "organization", "is_structure", "poi_gate"):
        a, b = counts(rows, field), counts(before, field) if before else Counter()
        for value in sorted(set(a) | set(b), key=lambda v: (-a.get(v, 0), v)):
            w.writerow([field, value, a.get(value, 0), b.get(value, "") if before else ""])
    nature = [r for r in rows if r.get("is_structure") == "yes" and not (r.get("duplicate_of") or "").strip()]
    w.writerow(["structures_in_nature", "is_structure yes, not a duplicate", len(nature), ""])
    w.writerow(["structure_level_measured", "c14_status measured among structures in nature",
                sum(r["c14_status"] == "measured" for r in nature), ""])
    ranked = []
    for r in nature:
        g = GAIN.get(r["c14_status"], 0.0)
        if g == 0:
            continue
        p = number(r.get("prior_change"), 0.5)
        weight = 2.0 if r["relation_to_life"] == "no-life-detected" else 1.0
        acc = number(r.get("access"), 1.0)
        c = cost(r)
        ranked.append((g * p * weight / (c * acc) * 1000.0, c, acc, r))
    ranked.sort(key=lambda t: (-t[0], t[3]["class_id"]))
    w2 = csv.writer(rk, lineterminator="\n")
    w2.writerow(["# HOUSE RULE (D-0010): priority = verdict_gain * prior_change * axis_weight / (cost * access) x1000"])
    w2.writerow(["rank", "class_id", "structure", "relation_to_life", "c14_status", "prior_change", "access",
                 "next_measurement", "method", "cost_indicative_gbp", "priority"])
    for i, (p, c, acc, r) in enumerate(ranked, 1):
        w2.writerow([i, r["class_id"], r["structure"], r["relation_to_life"], r["c14_status"],
                     r.get("prior_change", ""), r.get("access", ""), r["next_measurement"], r["method"],
                     "%.0f" % c, "%.3f" % p])
    gated = [r for r in nature if r.get("poi_gate") == "yes"]
    gated = sorted(gated, key=lambda r: (-number(r.get("prior_change"), 0.5) / (cost(r) * number(r.get("access"), 1.0)),
                                         r["class_id"]))
    w3 = csv.writer(poi, lineterminator="\n")
    w3.writerow(["# persons of interest track (D-0010): structure + quoted life limit + own carbon that could be older than its source pool"])
    w3.writerow(["rank", "class_id", "structure", "life_limit", "source_pool", "c14_status", "next_measurement",
                 "cost_indicative_gbp", "access", "score"])
    for i, r in enumerate(gated, 1):
        c, acc = cost(r), number(r.get("access"), 1.0)
        w3.writerow([i, r["class_id"], r["structure"], r["life_limit"], r.get("source_pool", ""), r["c14_status"],
                     r["next_measurement"], "%.0f" % c, r.get("access", ""),
                     "%.4f" % (number(r.get("prior_change"), 0.5) / (c * acc) * 1000.0)])
    return {"summary": s.getvalue(), "ranking": rk.getvalue(), "poi": poi.getvalue()}, problems(rows)


def main(argv):
    texts, probs = render()
    if probs:
        print("codes not allowed by D-0010:\n  " + "\n  ".join(probs[:40]))
        if "--check" in argv:
            return 1
    if "--check" in argv:
        stale = [k for k, t in texts.items() if not OUTS[k].exists() or OUTS[k].read_text(encoding="utf-8") != t]
        print("census tables are current" if not stale else "stale: %s; run python analysis/census.py" % ", ".join(stale))
        return 1 if stale else 0
    for k, t in texts.items():
        OUTS[k].write_text(t, encoding="utf-8")
    print("wrote data/census-summary.csv, data/census-ranking.csv, data/census-poi.csv")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

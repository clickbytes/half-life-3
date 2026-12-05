"""Census of carbon-based structures (Q-0009, D-0009): counts and the order of next measurements.

Reads data/census.csv (one row per class of structure, columns fixed by D-0009 and the census
brief) and writes:
  data/census-summary.csv   counts by status of the structure's own radiocarbon, carbon code,
                            group, organization and relation to life
  data/census-ranking.csv   unmeasured and bulk-only classes ordered by priority

Priority is a HOUSE RULE of 5 December 2026, for the author to change:
  priority = verdict_gain * axis_weight / cost
  verdict_gain  1.0 if the class is unmeasured, 0.6 if measured only in bulk, 0 otherwise
  axis_weight   2 if no life is detected (with a stated limit) or the relation to life is not
                known, 1 if the class is made by or hosts life, or is made without life by a
                named process (its verdict is about the source of its carbon, not about life)
  cost          indicative pounds: samples * 400 for radiocarbon by accelerator mass spectrometry
                (bulk or compound-specific), days * 950 for nanoSIMS, samples * 800 for
                laser-ablation radiocarbon (no published price; doubled as a penalty), samples * 1000
                for other methods. The number of samples is read from the row only when the field
                starts with a count; otherwise a default by method (bulk 5, compound-specific 8,
                laser ablation 10, nanoSIMS 3 days, other 10)

    python analysis/census.py           write the two tables
    python analysis/census.py --check   fail if either is stale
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
OUT_SUMMARY = ROOT / "data" / "census-summary.csv"
OUT_RANKING = ROOT / "data" / "census-ranking.csv"
GAIN = {"unmeasured": 1.0, "bulk-only": 0.6}
STATUSES = ["measured", "bulk-only", "unmeasured", "not-applicable"]


DEFAULT_SAMPLES = (("nanosims", 3), ("la-ams", 10), ("laser", 10), ("compound", 8), ("ams", 5))
COUNT_RE = re.compile(r"^\s*~?\s*(\d+)(?:\s*[-\u2013]\s*(\d+))?(?![\d.\-\u2013])(?!\s*(?:mg|ug|\u00b5g|g\b|l\b|ml|kg|%))", re.I)


def samples(row):
    """A count of samples only when the field starts with one (the upper end of a range);
    otherwise a default by method (house numbers). Masses and volumes are not counts."""
    m = COUNT_RE.match(row["samples_needed"] or "")
    if m:
        return float(m.group(2) or m.group(1))
    method = (row["method"] or "").lower()
    for key, n in DEFAULT_SAMPLES:
        if key in method:
            return float(n)
    return 10.0


def first_number(text, default):
    m = COUNT_RE.match(text or "")
    return float(m.group(2) or m.group(1)) if m else default


def cost(row):
    method = (row["method"] or "").lower()
    n = samples(row)
    if "nanosims" in method:
        return 950.0 * n
    if "la-ams" in method or "laser" in method:
        return 800.0 * n
    if "ams" in method:
        return 400.0 * n
    return 1000.0 * n


def rows():
    with open(IN, encoding="utf-8") as fh:
        return [r for r in csv.DictReader(fh)
                if not (r.get("structure") or "").strip().lower().startswith("none known")]


def render():
    rs = rows()
    out_s, out_r = io.StringIO(), io.StringIO()
    w = csv.writer(out_s, lineterminator="\n")
    w.writerow(["# census of carbon-based structures; %d classes (rows 'none known' excluded)" % len(rs)])
    w.writerow(["field", "value", "count", "share"])
    for field in ("c14_status", "carbon_code", "group", "organization", "relation_to_life"):
        c = Counter((r.get(field) or "").strip() or "(blank)" for r in rs)
        for value, n in sorted(c.items(), key=lambda kv: (-kv[1], kv[0])):
            w.writerow([field, value, n, "%.2f" % (n / len(rs) if rs else 0)])
    poi = [r for r in rs if r["c14_status"] == "measured" and r["carbon_code"] in ("old", "dead")
           and r["relation_to_life"] == "no-life-detected"]
    w.writerow(["persons_of_interest", "measured old or dead own carbon, no life detected", len(poi), ""])
    cheap = [r for r in rs if r["c14_status"] == "unmeasured" and "ams" in (r["method"] or "").lower()
             and "la-ams" not in (r["method"] or "").lower() and first_number(r["samples_needed"], 99) < 10]
    w.writerow(["cheap_next", "unmeasured, bulk or compound-specific AMS, fewer than 10 samples", len(cheap), ""])
    ranked = []
    for r in rs:
        g = GAIN.get(r["c14_status"], 0.0)
        if g == 0:
            continue
        weight = 2.0 if r["relation_to_life"] in ("no-life-detected", "not-known") else 1.0
        c = cost(r)
        ranked.append((g * weight / c * 1000.0, c, r))
    ranked.sort(key=lambda t: (-t[0], t[2]["class_id"]))
    w2 = csv.writer(out_r, lineterminator="\n")
    w2.writerow(["# HOUSE RULE: priority = verdict_gain * axis_weight / indicative cost (x1000); see analysis/census.py"])
    w2.writerow(["rank", "class_id", "structure", "relation_to_life", "c14_status", "next_measurement",
                 "method", "samples_needed", "cost_indicative_gbp", "priority"])
    for i, (p, c, r) in enumerate(ranked, 1):
        w2.writerow([i, r["class_id"], r["structure"], r["relation_to_life"], r["c14_status"],
                     r["next_measurement"], r["method"], r["samples_needed"], "%.0f" % c, "%.3f" % p])
    return out_s.getvalue(), out_r.getvalue()


def main(argv):
    s, r = render()
    if "--check" in argv:
        ok = (OUT_SUMMARY.exists() and OUT_SUMMARY.read_text(encoding="utf-8") == s
              and OUT_RANKING.exists() and OUT_RANKING.read_text(encoding="utf-8") == r)
        print("census tables are current" if ok else "census tables are stale: run python analysis/census.py")
        return 0 if ok else 1
    OUT_SUMMARY.write_text(s, encoding="utf-8")
    OUT_RANKING.write_text(r, encoding="utf-8")
    print("wrote data/census-summary.csv and data/census-ranking.csv")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

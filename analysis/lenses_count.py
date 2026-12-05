"""Count the census classes read through lenses other than radiocarbon (Q-0010, I-0007).

Reads data/lenses.csv and data/census.csv and writes data/lenses-summary.csv with:
  - classes with any counted lens at reading level A (own material; and with host rows included)
  - classes with at least two independent counted lenses at level A
each split into structures in nature (is_structure = yes, not a duplicate) and the rest.
A lens counts once per class even when two rows of it are counted.

    python analysis/lenses_count.py           write data/lenses-summary.csv
    python analysis/lenses_count.py --check   fail if the saved table differs
No randomness.
"""
import csv
import io
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "lenses-summary.csv"


def load(name):
    with open(ROOT / "data" / name, encoding="utf-8") as fh:
        return [r for r in csv.DictReader(l for l in fh if not l.startswith("#"))]


def render():
    census = {r["class_id"]: r for r in load("census.csv")}
    lenses = load("lenses.csv")

    def in_spine(cid):
        r = census.get(cid, {})
        return r.get("is_structure") == "yes" and not (r.get("duplicate_of") or "").strip()

    out = io.StringIO()
    w = csv.writer(out, lineterminator="\n")
    w.writerow(["# lens counts at reading level A; one lens counts once per class; Q-0010, I-0007"])
    w.writerow(["host_rows", "group", "classes_with_any_lens", "classes_with_two_or_more_lenses", "class_ids_two_or_more"])
    for host in ("excluded", "included"):
        per = defaultdict(set)
        for r in lenses:
            if r["counted"] != "yes" or r["reading_level"] != "A":
                continue
            if host == "excluded" and r.get("material", "own") == "host":
                continue
            per[r["class_id"]].add(r["lens"])
        for group, test in (("structures in nature", in_spine), ("other census rows", lambda c: not in_spine(c))):
            ids = sorted(c for c in per if test(c))
            two = sorted(c for c in ids if len(per[c]) >= 2)
            w.writerow([host, group, len(ids), len(two), " ".join(two)])
    return out.getvalue()


def main(argv):
    text = render()
    if "--check" in argv:
        ok = OUT.exists() and OUT.read_text(encoding="utf-8") == text
        print("data/lenses-summary.csv is current" if ok else "data/lenses-summary.csv is stale: run python analysis/lenses_count.py")
        return 0 if ok else 1
    OUT.write_text(text, encoding="utf-8")
    print("wrote data/lenses-summary.csv")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

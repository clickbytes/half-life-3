"""Write data/exchange.csv (Q-0007, I-0003).

Rows come from two inputs:

- data/inputs/fate-of-carbon-iron-exchange-end.csv: all eighteen solid-dose pairs
  of fate-of-carbon's iron-exchange experiment (ThomasArrigo et al. 2018 tables),
  copied from fate-of-carbon at commit ddb7cc9 (see data/inputs.tsv). F is the
  ferrihydrite found by diffraction, B_old the most of the solid's iron that can
  still be old, and the excess is fate-of-carbon's own column, computed there from
  unrounded figures. Reading diffraction percentages as shares of the iron is
  fate-of-carbon's condition and is kept.
- data/exchange-cases.csv: curated cases from other sources, mostly not computable.

Verdict: beyond the old material if the excess exceeds one point (fate-of-carbon's
rule), within it otherwise, not computable where no excess or F and B_old exist.
B_old is not the right null for rung 1 of the ladder of criteria (D-0008): a fresh
precipitate under the same conditions is. The verdict here is only the accounting.

    python analysis/exchange_table.py           write the table
    python analysis/exchange_table.py --check   fail if the saved table differs
"""
import csv
import io
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FOC = ROOT / "data" / "inputs" / "fate-of-carbon-iron-exchange-end.csv"
SRC = ROOT / "data" / "exchange-cases.csv"
OUT = ROOT / "data" / "exchange.csv"
THRESHOLD = 1.0
COLUMNS = ["case", "element", "class", "system", "new_pct", "F_pct", "B_old_pct", "excess_points",
           "verdict", "same_object", "mechanism", "source", "reading_level"]


def num(text):
    try:
        return float(text)
    except (TypeError, ValueError):
        return None


def verdict(excess, reason):
    if excess is None:
        return "", "not computable: " + (reason or "no F or B_old in the source")
    return "%.1f" % excess, "beyond the old material" if excess > THRESHOLD else "within the old material"


def foc_rows():
    with FOC.open(encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    out = []
    for i, r in enumerate(rows, 1):
        c = num(r["carbon_per_iron_mol_per_mol"])
        cls = "Fe oxyhydroxide without carbon" if (c or 0) < 0.02 else \
              "Fe oxyhydroxide with organic carbon (C/Fe %s)" % r["carbon_per_iron_mol_per_mol"]
        if r["sample"].lower().startswith("floc"):
            cls = "natural Fe-organic floc (C/Fe %s)" % r["carbon_per_iron_mol_per_mol"]
        excess, v = verdict(num(r["ferrihydrite_beyond_the_old_iron_points"]), "")
        out.append(["F%02d" % i, "Fe", cls, "%s, %s mmol/L Fe(II), 840 h" % (r["sample"], r["dose_mmol_per_l"]),
                    r["new_iron_in_the_solid_pct"], r["ferrihydrite_by_diffraction_pct"], r["old_iron_at_most_pct"],
                    excess, v, "unclear", "unresolved (fate-of-carbon C-0010 readings)",
                    "fate-of-carbon analysis/results/iron-exchange-end.csv (ThomasArrigo et al. 2018 tables)",
                    "fate-of-carbon computation from source tables"])
    return out


def other_rows():
    with SRC.open(encoding="utf-8") as fh:
        rows = list(csv.DictReader(line for line in fh if not line.startswith("#")))
    out = []
    for r in rows:
        f, b, given = num(r["F_pct"]), num(r["B_old_pct"]), num(r["excess_given"])
        ex = given if given is not None else (round(f - b, 1) if f is not None and b is not None else None)
        excess, v = verdict(ex, r["reason"])
        out.append([r["case"], r["element"], r["class"], r["system"], r["new_pct"], r["F_pct"], r["B_old_pct"],
                    excess, v, r["same_object"], r["mechanism"], r["source"], r["reading_level"]])
    return out


def render():
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(COLUMNS)
    w.writerows(foc_rows() + sorted(other_rows()))
    return buf.getvalue()


def main(argv):
    text = render()
    if "--check" in argv:
        if not OUT.exists() or OUT.read_text(encoding="utf-8") != text:
            print("data/exchange.csv is stale: run python analysis/exchange_table.py")
            return 1
        print("data/exchange.csv is current")
        return 0
    OUT.write_text(text, encoding="utf-8")
    print("wrote data/exchange.csv, %d rows" % (text.count("\n") - 1))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

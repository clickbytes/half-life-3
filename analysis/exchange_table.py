"""Write data/exchange.csv from data/exchange-cases.csv (Q-0007, I-0003).

Each input row is one case where a structure's material is replaced under an
isotope label. Where the source gives the form or function kept after exchange (F,
in percent) and the most the remaining old material could account for (B_old, in
percent), the excess is F - B_old. Where the source record states the excess, its value
is used (it is computed there from unrounded figures). The verdict follows fate-of-carbon's accounting (its claim on iron
exchange): beyond the old material if the excess exceeds the threshold, within it
otherwise, and not computable where neither is given.

    python analysis/exchange_table.py           write the table
    python analysis/exchange_table.py --check   fail if the saved table differs
"""
import csv
import io
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "data" / "exchange-cases.csv"
OUT = ROOT / "data" / "exchange.csv"
THRESHOLD = 1.0  # points; fate-of-carbon counts an excess of more than a point
COLUMNS = ["case", "element", "class", "system", "new_pct", "F_pct", "B_old_pct",
           "excess_points", "verdict", "source", "reading_level"]


def num(text):
    try:
        return float(text)
    except (TypeError, ValueError):
        return None


def judge(row):
    f, b, given = num(row["F_pct"]), num(row["B_old_pct"]), num(row["excess_given"])
    excess = given if given is not None else (round(f - b, 1) if f is not None and b is not None else None)
    if excess is None:
        return "", "not computable: " + (row["reason"] or "no F or B_old in the source")
    if excess > THRESHOLD:
        return "%.1f" % excess, "beyond the old material"
    return "%.1f" % excess, "within the old material"


def render():
    with SRC.open(encoding="utf-8") as fh:
        rows = [r for r in csv.DictReader(line for line in fh if not line.startswith("#"))]
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(COLUMNS)
    for r in sorted(rows, key=lambda r: r["case"]):
        excess, verdict = judge(r)
        w.writerow([r["case"], r["element"], r["class"], r["system"], r["new_pct"], r["F_pct"],
                    r["B_old_pct"], excess, verdict, r["source"], r["reading_level"]])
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

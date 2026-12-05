"""Write data/suspects.csv from the suspect claims (D-0002).

Each claim with a `suspect` field is one row: the suspect ID, the claim, its verdict,
status and title. Run from the repository root:

    python analysis/suspects.py           write the table
    python analysis/suspects.py --check   fail if the saved table differs from the claims
"""
import csv
import io
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
import records as R  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "suspects.csv"
COLUMNS = ["suspect", "claim", "verdict", "carbon", "status", "title"]


def rows():
    out = []
    for path in sorted((ROOT / "claims").glob("C-*.md")):
        fields, _ = R.parse(path.read_text(encoding="utf-8"))
        if fields and fields.get("suspect") and fields.get("status") != "withdrawn":
            out.append([fields["suspect"], fields.get("id", path.stem), fields.get("verdict", ""), fields.get("carbon", ""),
                        fields.get("status", ""), fields.get("title", "")])
    return sorted(out)


def render():
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(COLUMNS)
    w.writerows(rows())
    return buf.getvalue()


def main(argv):
    text = render()
    if "--check" in argv:
        if not OUT.exists() or OUT.read_text(encoding="utf-8") != text:
            print("data/suspects.csv is stale: run python analysis/suspects.py")
            return 1
        print("data/suspects.csv is current")
        return 0
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(text, encoding="utf-8")
    print("wrote data/suspects.csv, %d rows" % (text.count("\n") - 1))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

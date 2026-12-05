"""Count the middle of the ladder: where the lab's cases stand, by rung, setting and status (B4).

The prediction was fixed before this script was run (docs/FRAME.md, "Prediction for the
count of the middle"). Cases come from four places:

  recurrent-abiogenesis entities   stage (D-0030 there) and role
  fate-of-carbon claims            step of the road and where it is shown
  this repository's suspects       verdict (data/suspects.csv)
  this repository's exchange table rung 1 read as accounting (data/exchange.csv)

The sibling records are read from a snapshot, data/inputs/lab-cases.csv, which
`--snapshot` writes from the sibling checkouts at the commits it names; the count
itself needs only the committed files, so it runs anywhere.

Rungs: 0 chemistry and formation; 1 form kept while material is replaced; 2 hidden
arrangement decides form or function; 3 a difference passes to separated descendants;
4 a lineage with variation and selection; + an origin without life (carbon and setting).
Mappings are this script's, stated in MAP below and in data/suspect-settings.csv; the records do not use the
ladder. A review found that, with these mappings, no case could enter rungs 1 to 3 in nature without life
as measured and not met: the cell is empty by construction, so the count does not put the prediction at risk.

    python analysis/middle.py --snapshot   refresh the snapshot from ../recurrent-abiogenesis and ../fate-of-carbon (origin/main)
    python analysis/middle.py              write data/middle.csv
    python analysis/middle.py --check      fail if the saved table differs
No randomness.
"""
import csv
import io
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SNAP = ROOT / "data" / "inputs" / "lab-cases.csv"
OUT = ROOT / "data" / "middle.csv"
RUNGS = ["0", "1", "2", "3", "4", "+"]
SETTINGS = ["nature without life", "laboratory without life", "space", "with life", "not known"]
STATUSES = ["met by the record's own criterion", "met as accounting only", "measured, not met", "measured, undecided", "unmeasured"]

MAP = {
    "ra_stage": {"formation": "0", "maintenance": "1", "heredity": "3", "lineage": "4"},
    "ra_role": {"control": "with life", "candidate": "not known"},
    "foc_step": {"atom": "0", "one-carbon": "0", "small-compounds": "0", "chains": "0", "bodies": "0",
                 "keeping": "1", "copied": "3", "variation": "4", "lineage": "4"},
    "foc_shown": {"earth": "nature without life", "laboratory": "laboratory without life",
                  "space": "space", "with-life": "with life"},
    "verdict": {"no-record": "unmeasured", "incomplete": "measured, undecided",
                "alibi": "measured, not met", "recycled": "measured, not met",
                "dead-carbon-living-hands": "measured, not met", "person-of-interest": "measured, undecided"},
}


def fields(text):
    head = text.split("---", 2)[1] if text.startswith("---") else ""
    return dict(re.findall(r"(?m)^(\w+):[ \t]*(.*?)[ \t]*$", head))


def git_show(repo, commit, path):
    return subprocess.run(["git", "-C", str(repo), "show", "%s:%s" % (commit, path)],
                          capture_output=True, text=True, encoding="utf-8", errors="replace").stdout


def snapshot():
    rows = []
    for name, folder, keys in (("recurrent-abiogenesis", "entities", ("stage", "role")),
                               ("fate-of-carbon", "claims", ("step", "shown", "status"))):
        repo = ROOT.parent / name
        commit = subprocess.run(["git", "-C", str(repo), "rev-parse", "--short", "origin/main"],
                                capture_output=True, text=True).stdout.strip()
        files = subprocess.run(["git", "-C", str(repo), "ls-tree", "--name-only", commit, folder + "/"],
                               capture_output=True, text=True).stdout.split()
        for f in sorted(files):
            if not re.search(r"/(ENT|C)-\d+\.md$", f):
                continue
            fm = fields(git_show(repo, commit, f))
            if name == "fate-of-carbon" and not fm.get("step"):
                continue
            rows.append([name, commit, fm.get("id", f), *[fm.get(k, "") for k in keys], ""][:6])
    with open(SNAP, "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(["repo", "commit", "record", "a", "b", "c"])
        w.writerows(rows)
    print("wrote %s, %d rows" % (SNAP.relative_to(ROOT), len(rows)))


DUPLICATES = {"C-0010"}  # fate-of-carbon C-0010 is exchange cases F16 and F18
DROPPED = Counter()


def cases():
    DROPPED.clear()
    out = []
    for r in csv.DictReader(open(SNAP, encoding="utf-8")):
        if r["repo"] == "recurrent-abiogenesis":
            stage, role = r["a"], r["b"]
            if stage == "not-applicable" or role not in MAP["ra_role"]:
                DROPPED["recurrent-abiogenesis model, context or not applicable"] += 1
                continue
            setting = MAP["ra_role"][role]
            if stage == "unassessed":
                out.append(("recurrent-abiogenesis", r["record"], "?", setting, "unmeasured"))
            else:
                out.append(("recurrent-abiogenesis", r["record"], MAP["ra_stage"][stage], setting,
                            "measured, undecided" if setting == "not known" else "met by the record's own criterion"))
        else:
            step, shown, status = r["a"], r["b"], r["c"]
            if r["record"] in DUPLICATES:
                DROPPED["already in the exchange table"] += 1
                continue
            if shown not in MAP["foc_shown"] or step not in MAP["foc_step"] or status == "withdrawn":
                DROPPED["fate-of-carbon claim shown only by calculation, or withdrawn"] += 1
                continue
            out.append(("fate-of-carbon", r["record"], MAP["foc_step"][step], MAP["foc_shown"][shown], "met by the record's own criterion"))
    settings = {r["suspect"]: r["setting"] for r in csv.DictReader(open(ROOT / "data" / "suspect-settings.csv", encoding="utf-8"))}
    for r in csv.DictReader(open(ROOT / "data" / "suspects.csv", encoding="utf-8")):
        if r["verdict"] in MAP["verdict"]:
            out.append(("half-life-3", r["suspect"] + " " + r["claim"], "+", settings[r["suspect"]], MAP["verdict"][r["verdict"]]))
        else:
            DROPPED["suspect not applicable"] += 1
    for r in csv.DictReader(open(ROOT / "data" / "exchange.csv", encoding="utf-8")):
        setting = ("with life" if r["class"] == "living tissue" else
                   "not known" if r["class"].startswith("natural") else "laboratory without life")
        v = r["verdict"]
        status = ("met as accounting only" if v.startswith("beyond") else
                  "measured, not met" if v.startswith("within") else "unmeasured")
        out.append(("half-life-3", "exchange " + r["case"], "1", setting, status))
    return out


def render():
    cs = cases()
    count = Counter((c[2], c[3], c[4]) for c in cs)
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["rung", "setting"] + STATUSES + ["total"])
    for rung in RUNGS + ["?"]:
        for s in SETTINGS:
            row = [count.get((rung, s, st), 0) for st in STATUSES]
            if sum(row):
                w.writerow([rung, s] + row + [sum(row)])
    middle = [c for c in cs if c[2] in ("1", "2", "3") and c[3] == "nature without life"]
    w.writerow([])
    w.writerow(["# rungs 1 to 3 in nature without life: %d cases; met by the record's own criterion: %d; measured, not met: %d"
                % (len(middle), sum(c[4] == "met by the record's own criterion" for c in middle),
                   sum(c[4] == "measured, not met" for c in middle))])
    w.writerow(["# not placed: " + "; ".join("%s %d" % (k, v) for k, v in sorted(DROPPED.items()))])
    w.writerow(["# settings of suspects: data/suspect-settings.csv (the orchestrator's, with reasons); fate-of-carbon 'copied' (template copying) is counted at rung 3 as its nearest rung"])
    return buf.getvalue()


def main(argv):
    if "--snapshot" in argv:
        snapshot()
        return 0
    text = render()
    if "--check" in argv:
        if not OUT.exists() or OUT.read_text(encoding="utf-8") != text:
            print("data/middle.csv is stale: run python analysis/middle.py")
            return 1
        print("data/middle.csv is current")
        return 0
    OUT.write_text(text, encoding="utf-8")
    print("wrote data/middle.csv")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

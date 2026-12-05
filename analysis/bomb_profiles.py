"""Predicted radiocarbon profiles across a structure for four modes of growth (B3).

A structure sampled in a given year is read from its core (r = 0) to its rim
(r = 1). Its carbon comes from a source pool whose F14C follows the atmosphere
(optionally offset for a reservoir). Four modes are compared:

  layered        each layer keeps the F14C of the year it formed (accretion, no exchange)
  replacement    every part exchanges with the source at rate k (one-pool turnover)
  inherited      an old core (F = f_core) inside a layered rim of thickness 1 - r_core
  passive        the structure carries the F14C of a mixed environmental pool (constant)

The atmospheric curve is SCHEMATIC by default: about 1.0 before 1955, a rise to
about 1.9 in 1964 and an exponential decline towards about 1.0 (Northern
Hemisphere shape). It is labelled illustrative in every output. Pass
--curve FILE (CSV with columns year,f14c, e.g. Hua et al. 2013 values) to use a
measured curve instead; its checksum is then written into the output.

For each pair of modes the script reports the radius where their profiles differ
most and that difference, against an accelerator mass spectrometry precision of
0.005 F14C, i.e. whether a profile can tell the two modes apart.

    python analysis/bomb_profiles.py                 write data/bomb-profiles.csv
    python analysis/bomb_profiles.py --check         fail if the saved table differs
    python analysis/bomb_profiles.py --curve hua.csv use a measured curve
No randomness is involved.
"""
import csv
import hashlib
import io
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "bomb-profiles.csv"
SAMPLED = 2026.0
AMS_PRECISION = 0.005
RADII = [i / 10 for i in range(11)]
SCENARIOS = [  # (name, mode, parameters)
    ("layered, 1990 to 2026", "layered", {"start": 1990.0}),
    ("layered, 1950 to 2026", "layered", {"start": 1950.0}),
    ("replacement, turnover 5 years", "replacement", {"k": 1 / 5}),
    ("replacement, turnover 30 years", "replacement", {"k": 1 / 30}),
    ("inherited dead core, rim since 1990", "inherited", {"r_core": 0.5, "f_core": 0.0, "start": 1990.0}),
    ("passive, pool F 0.60", "passive", {"f_pool": 0.60}),
]


def schematic(year):
    if year < 1955.0:
        return 1.0 - 0.0005 * (1955.0 - year)  # slight pre-bomb decline, illustrative
    if year < 1964.0:
        return 1.0 + 0.9 * (year - 1955.0) / 9.0
    return 1.0 + 0.9 * math.exp(-(year - 1964.0) / 16.0)


def load_curve(path):
    pts = []
    with open(path, encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            pts.append((float(row["year"]), float(row["f14c"])))
    pts.sort()

    def f(year):
        if year <= pts[0][0]:
            return pts[0][1]
        for (y0, v0), (y1, v1) in zip(pts, pts[1:]):
            if y0 <= year <= y1:
                return v0 + (v1 - v0) * (year - y0) / (y1 - y0)
        return pts[-1][1]
    return f


def profile(mode, p, atm):
    out = []
    for r in RADII:
        if mode == "layered":
            year = p["start"] + r * (SAMPLED - p["start"])
            out.append(atm(year))
        elif mode == "replacement":
            # F(T) = integral over s of atm(s) k exp(-k (T - s)) ds, from far past, step 0.25 y
            k, total, s = p["k"], 0.0, SAMPLED - 300.0
            while s < SAMPLED:
                total += atm(s) * k * math.exp(-k * (SAMPLED - s)) * 0.25
                s += 0.25
            out.append(total)
        elif mode == "inherited":
            if r < p["r_core"]:
                out.append(p["f_core"])
            else:
                year = p["start"] + (r - p["r_core"]) / (1 - p["r_core"]) * (SAMPLED - p["start"])
                out.append(atm(year))
        elif mode == "passive":
            out.append(p["f_pool"])
    return out


def render(curve_path=None):
    atm, label = schematic, "schematic atmospheric curve (illustrative)"
    if curve_path:
        atm = load_curve(curve_path)
        label = "curve %s sha256 %s" % (Path(curve_path).name, hashlib.sha256(Path(curve_path).read_bytes()).hexdigest()[:16])
    profiles = [(name, profile(mode, p, atm)) for name, mode, p in SCENARIOS]
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["# " + label + "; sampled %d; AMS precision %.3f F14C" % (SAMPLED, AMS_PRECISION)])
    w.writerow(["kind", "scenario_a", "scenario_b", "r"] + ["r=%.1f" % r for r in RADII])
    for name, prof in profiles:
        w.writerow(["profile", name, "", ""] + ["%.4f" % v for v in prof])
    for i, (na, pa) in enumerate(profiles):
        for nb, pb in profiles[i + 1:]:
            diffs = [abs(a - b) for a, b in zip(pa, pb)]
            j = max(range(len(diffs)), key=diffs.__getitem__)
            verdict = "distinguishable" if diffs[j] > 3 * AMS_PRECISION else "not distinguishable"
            w.writerow(["pair", na, nb, "%.1f" % RADII[j], "%.4f" % diffs[j], verdict])
    return buf.getvalue()


def main(argv):
    curve = argv[argv.index("--curve") + 1] if "--curve" in argv else None
    text = render(curve)
    if "--check" in argv:
        if not OUT.exists() or OUT.read_text(encoding="utf-8") != text:
            print("data/bomb-profiles.csv is stale: run python analysis/bomb_profiles.py")
            return 1
        print("data/bomb-profiles.csv is current")
        return 0
    OUT.write_text(text, encoding="utf-8")
    print("wrote data/bomb-profiles.csv")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

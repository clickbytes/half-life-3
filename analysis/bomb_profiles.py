"""Predicted radiocarbon profiles across a structure for modes of growth/turnover (B3).

A structure sampled in SAMPLED (2026) is read from its core (r = 0) to its rim
(r = 1). Its carbon comes from a source pool whose F14C follows the atmosphere.
Modes (each a profile over r):

  layered        each layer keeps the atmospheric F14C of the year it formed
  replacement    one pool exchanging with the source at rate k; flat profile
  two-pool       fraction f_fast turns over at k_fast, the rest at k_slow; flat mixture
  outside-in     turnover rate k(r) = k_rim * exp(-lambda * (1 - r)), slower toward the core
  inherited      dead/old core (r < r_core, F = f_core) inside a layered rim
  passive        the structure carries the constant F14C of a mixed pool; flat

Replacement integral: F(T) = integral of atm(s) * k * exp(-k (T - s)) ds, summed
over cells of width DELTA = 0.05 y with atm taken at the cell midpoint
s = T - (j + 1/2) DELTA, over a window W = max(300, 10/k) years, plus the tail
term atm(T - W) * exp(-k W). The kernel weight of each cell is its exact
integral exp(-k j DELTA) - exp(-k (j+1) DELTA) (rather than the midpoint value
of the kernel), so a constant atmosphere is reproduced exactly; plain midpoint
weights would leave an error ~ (k DELTA)^2 / 24, about 3e-5 at k = 1/2. --check
runs this self-test (constant atmosphere F = 1, k in {1/2, 1/5, 1/30, 1/100},
tolerance 1e-6).

Schematic atmospheric curve (default, labelled "schematic" in every row):
flat 1.000 before 1955 (pre-industrial, no decline going back); linear rise
1955 -> 1964 to 1.90; after 1964 an exponential decline to an asymptote of
1.00 with e-folding 16 y until 2000; to make 2019 come out at about 1.005
(the 16 y decline alone would give 1.029) the excess over 1.00 then decays
faster after 2000 (e-folding 6.5 y, continuous at 2000). Verdicts are labelled
"(schematic curve)". Pass --curve FILE (CSV with columns year,f14c, e.g. Hua et
al. 2013 values) to use a measured curve; the rows then name the file and its
sha256 prefix.

Distinguishability: for a structure of thickness L mm sampled by laser-ablation
AMS spots of 100 um, the number of spots is n = floor(L / 0.1). Per-spot
precision SIGMA = 0.015 F14C (assumed; to be checked against Welte et al. 2016).
For each ordered pair (A true, B fitted): A is sampled at n equally spaced
radii r_i = (i + 1/2)/n; B is fitted with a free additive reservoir offset c =
mean(A - B); chi2 = sum(((A - B - c)/SIGMA)^2). The pair is distinguishable if
chi2 exceeds the 99th percentile of chi-square with n - 1 degrees of freedom,
computed by the Wilson-Hilferty approximation
q = d (1 - 2/(9d) + z sqrt(2/(9d)))^3, z = 2.3263. The pair row reports the
smaller chi2 of the two directions (the offset fit makes them equal up to
rounding). L is taken in {0.3, 1, 3, 10} mm.

Flat profiles (replacement, two-pool, passive) differ only by level, so with a
free offset they are indistinguishable from each other by shape; the pair rows
show chi2 = 0 for them.

    python analysis/bomb_profiles.py                 write data/bomb-profiles.csv
    python analysis/bomb_profiles.py --check         fail if stale or self-test fails
    python analysis/bomb_profiles.py --curve hua.csv use a measured curve
No randomness is involved; standard library only.

Omitted: radiocarbon decay inside the structure. Over a century it changes F14C by about 1%,
which leaves a core-to-rim gradient of about that size in the outside-in mode. A multiplicative
dead-carbon term (a*model + b) is not yet implemented (task T-0006).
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
SIGMA = 0.015  # F14C per spot; assumed, to be checked against Welte et al. 2016
SPOT_MM = 0.1
THICKNESSES = [0.3, 1.0, 3.0, 10.0]
Z99 = 2.3263478740
DELTA = 0.05
RADII = [i / 10 for i in range(11)]
SCENARIOS = [  # (name, mode, parameters)
    ("layered, 1990 to 2026", "layered", {"start": 1990.0}),
    ("layered, 1950 to 2026", "layered", {"start": 1950.0}),
    ("layered, 2005 to 2026", "layered", {"start": 2005.0}),
    ("replacement, turnover 5 years", "replacement", {"k": 1 / 5}),
    ("replacement, turnover 30 years", "replacement", {"k": 1 / 30}),
    ("two-pool, 0.3 at 2 y and 0.7 at 100 y", "twopool", {"f": 0.3, "kf": 1 / 2, "ks": 1 / 100}),
    ("outside-in exchange, k_rim 1/5, lambda 3", "outsidein", {"k_rim": 1 / 5, "lam": 3.0}),
    ("inherited dead core 0.5, rim since 1990", "inherited", {"r_core": 0.5, "f_core": 0.0, "start": 1990.0}),
    ("passive, pool F 0.60", "passive", {"f_pool": 0.60}),
    ("passive, pool F 1.12", "passive", {"f_pool": 1.12}),
]


def schematic(year):
    if year < 1955.0:
        return 1.0
    if year < 1964.0:
        return 1.0 + 0.9 * (year - 1955.0) / 9.0
    if year <= 2000.0:
        return 1.0 + 0.9 * math.exp(-(year - 1964.0) / 16.0)
    excess2000 = 0.9 * math.exp(-36.0 / 16.0)
    return 1.0 + excess2000 * math.exp(-(year - 2000.0) / 6.5)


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


def replacement(atm, k, T=SAMPLED):
    W = max(300.0, 10.0 / k)
    n = int(round(W / DELTA))
    total = 0.0
    for j in range(n):
        s = T - (j + 0.5) * DELTA
        w = math.exp(-k * j * DELTA) - math.exp(-k * (j + 1) * DELTA)
        total += atm(s) * w
    return total + atm(T - n * DELTA) * math.exp(-k * n * DELTA)


def profile(mode, p, atm, cache):
    def rep(k):
        key = (id(atm), round(k, 12))
        if key not in cache:
            cache[key] = replacement(atm, k)
        return cache[key]

    out = []
    for r in RADII:
        out.append(point(mode, p, atm, r, rep))
    return out


def point(mode, p, atm, r, rep):
    if mode == "layered":
        return atm(p["start"] + r * (SAMPLED - p["start"]))
    if mode == "replacement":
        return rep(p["k"])
    if mode == "twopool":
        return p["f"] * rep(p["kf"]) + (1 - p["f"]) * rep(p["ks"])
    if mode == "outsidein":
        return rep(p["k_rim"] * math.exp(-p["lam"] * (1 - r)))
    if mode == "inherited":
        if r < p["r_core"]:
            return p["f_core"]
        return atm(p["start"] + (r - p["r_core"]) / (1 - p["r_core"]) * (SAMPLED - p["start"]))
    if mode == "passive":
        return p["f_pool"]
    raise ValueError(mode)


def chi2_quantile99(d):
    a = 2.0 / (9.0 * d)
    return d * (1 - a + Z99 * math.sqrt(a)) ** 3


def spots(L):
    return int(math.floor(L / SPOT_MM + 1e-9))


def chi2_pair(pa, pb):
    d = [a - b for a, b in zip(pa, pb)]
    c = sum(d) / len(d)
    return sum(((x - c) / SIGMA) ** 2 for x in d)


def self_test():
    worst = 0.0
    for k in (1 / 2, 1 / 5, 1 / 30, 1 / 100):
        worst = max(worst, abs(replacement(lambda s: 1.0, k) - 1.0))
    return worst


def render(curve_path=None):
    atm, cname, schem = schematic, "schematic", True
    if curve_path:
        atm = load_curve(curve_path)
        cname = "%s sha256 %s" % (Path(curve_path).name, hashlib.sha256(Path(curve_path).read_bytes()).hexdigest()[:16])
        schem = False
    suffix = " (schematic curve)" if schem else ""
    cache = {}
    prof = [(name, mode, p, profile(mode, p, atm, cache)) for name, mode, p in SCENARIOS]
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["# curve %s; sampled %d; per-spot sigma %.3f F14C (assumed; to be checked against Welte et al. 2016); "
                "spots n = floor(L/0.1 mm); free additive offset; 99th percentile chi2 (Wilson-Hilferty)"
                % (cname, SAMPLED, SIGMA)])
    w.writerow(["kind", "curve", "scenario_a", "scenario_b", "L_mm", "n_spots", "chi2", "threshold", "verdict"]
               + ["r=%.1f" % r for r in RADII])
    for name, _, _, pr in prof:
        w.writerow(["profile", cname, name, "", "", "", "", "", ""] + ["%.4f" % v for v in pr])
    for L in THICKNESSES:
        n = spots(L)
        thr = chi2_quantile99(n - 1)
        radii = [(i + 0.5) / n for i in range(n)]
        for i, (na, ma, pa, _) in enumerate(prof):
            for nb, mb, pb, _ in prof[i + 1:]:
                def sample(mode, p):
                    return [point(mode, p, atm, r, lambda k: cache_rep(atm, k, cache)) for r in radii]
                sa, sb = sample(ma, pa), sample(mb, pb)
                chi = min(chi2_pair(sa, sb), chi2_pair(sb, sa))
                verdict = ("distinguishable" if chi > thr else "not distinguishable") + suffix
                w.writerow(["pair", cname, na, nb, "%g" % L, n, "%.2f" % chi, "%.2f" % thr, verdict])
    return buf.getvalue()


def cache_rep(atm, k, cache):
    key = (id(atm), round(k, 12))
    if key not in cache:
        cache[key] = replacement(atm, k)
    return cache[key]


def main(argv):
    curve = argv[argv.index("--curve") + 1] if "--curve" in argv else None
    if "--check" in argv:
        err = self_test()
        print("self-test: constant atmosphere, max |replacement - 1| = %.2e" % err)
        if err > 1e-6:
            print("self-test FAILED")
            return 1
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

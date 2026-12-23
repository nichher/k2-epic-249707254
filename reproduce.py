#!/usr/bin/env python3
"""Recompute the main numbers of the paper from the small tables in data/.

usage: python3 reproduce.py [DATA_DIR]      (default: data next to this file)

Needs only numpy and scipy, and takes a few seconds. Each line shows the number
found here and the number printed in the paper; the script ends with an error if
any of them differs. The tables come from the longer calculation in code/full.
"""
import csv, json, sys
from pathlib import Path
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.stats import beta, binomtest

D = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent / "data"
rows = lambda n: list(csv.DictReader(open(D / n)))
bad = 0


def check(name, found, paper, fmt="%.3f"):
    global bad
    ok = fmt % found == paper
    bad += not ok
    print("%-66s %9s  paper %9s  %s" % (name, fmt % found, paper, "ok" if ok else "DIFFERENT"))


# --- 1. could another star cause the signal? -------------------------------
C = json.load(open(D / "constants.json"))
g = {k: np.array([float(r[k]) for r in rows("companion_grid.csv")]) for k in rows("companion_grid.csv")[0]}
q, r_target = g["q"], C["target_residual_mag"]
single = np.array([float(r["residual_mag"]) for r in rows("single_stars.csv")])
pairs = [r for r in rows("control_pairs.csv") if r["matched"] == "True"]
gauss = lambda x, s: np.exp(-0.5 * (x / s) ** 2) / (s * np.sqrt(2 * np.pi))
p_window = np.mean(abs(single - r_target) < 0.1)


def arrays(p):
    return np.array([float(r["q"]) for r in p]), np.array([float(r["delta_mag"]) for r in p])


def counts(p):
    """number of pairs near each q, and how many of them look like the target"""
    pq, pd = arrays(p)
    w = abs(pq[None] - np.maximum(q, 0.55)[:, None]) < 0.15
    look = (abs(pd[None] - (r_target + g["dK_code2"])[:, None]) < 0.1) & w
    return look.sum(1), w.sum(1)


def ratio1(p):
    """luminosity ratio of code 1: Gaussian kernels in delta and q, one added count"""
    pq, pd = arrays(p)
    grid = np.linspace(0.1, 1, 181)
    dk = np.interp(grid, q, g["dK_code1"])
    k = np.exp(-0.5 * ((pq[None] - np.maximum(grid, 0.45)[:, None]) / 0.15) ** 2)
    top = (k * gauss(pd[None] - (r_target + dk)[:, None], 0.05)).sum(1) + 1 / 1.5
    return np.interp(q, grid, top / (k.sum(1) + 1) / np.mean(gauss(single - r_target, 0.05)))


def ratio2(p):
    """luminosity ratio of code 2: counts in a window, one added to each"""
    n, m = counts(p)
    return np.minimum((n + 1) / (m + 1) / p_window, 1.5)


def ratio_limit(p):
    """one-sided 95% Clopper-Pearson limit of the counts, separately at each q"""
    n, m = counts(p)
    return beta.ppf(0.95, n + 1, m - n) / p_window


def fpp(code, lam, survive="survive"):
    s = g[f"code{code}_{survive}"] * lam
    planet, false = (g[f"code{code}_PTP"] * s).sum(), (g[f"code{code}_STP"] * s).sum()
    other = C["code1_other"] if code == 1 else 0.0
    return 100 * (false + other) / (1 + C[f"code{code}_DTP"] + other + planet + false)


def limit(p):
    u = ratio_limit(p)
    return max(fpp(1, u), fpp(2, u))


big = [r for r in pairs if float(r["q"]) > 0.6]
small = [r for r in pairs if float(r["q"]) <= 0.6]
close = [r for r in pairs if float(r["sep_arcsec"]) < 1]
epoch = small + [r for r in big if r["epoch_test"] == "pass"]
print("1. Astrophysical false positive probability (percent)")
check("matched pairs with q > 0.4", len(pairs), "756", "%d")
check("matched pairs with q > 0.6", len(big), "283", "%d")
n, m = counts(pairs)
for x, a, b in ((0.9, "1", "91"), (0.97, "0", "54")):
    i = np.argmin(abs(q - x))
    check(f"look-alikes near q = {x}", n[i], a, "%d")
    check(f"pairs near q = {x}", m[i], b, "%d")
check("imaging only, code 1", fpp(1, 1, "survive_imaging"), "0.92", "%.2f")
check("imaging only, code 2", fpp(2, 1, "survive_imaging"), "0.87", "%.2f")
check("no luminosity test, code 1", fpp(1, 1), "0.56", "%.2f")
check("no luminosity test, code 2", fpp(2, 1), "0.57", "%.2f")
check("adopted, code 1", fpp(1, ratio1(pairs)), "0.004")
check("adopted, code 2", fpp(2, ratio2(pairs)), "0.022")
check("adopted, count-only limit", limit(pairs), "0.060")
check("pairs that pass the epoch test, code 2", fpp(2, ratio2(epoch)), "0.079")
check("pairs that pass the epoch test, limit", limit(epoch), "0.22", "%.2f")
check("pairs closer than 1 arcsec, code 2", fpp(2, ratio2(close)), "0.087")
check("pairs closer than 1 arcsec, limit", limit(close), "0.24", "%.2f")
check("companion rate doubled, no luminosity test, code 1", fpp(1, 2), "1.05", "%.2f")
twins = np.where(q > 0.95, 3, 1)
check("three times more near-twins, no luminosity test, code 2", fpp(2, twins), "1.34", "%.2f")

# --- 2. could the telescope or the processing cause it? --------------------
TARGET = 249707254
hits = rows("search_hits.csv")
stars = {}
for r in rows("search_counts.csv"):
    stars[int(r["campaign"]), r["mode"]] = int(r["light_curves"])
tested = lambda r: r["test1"] != ""


def survives(r, skip=(2,)):
    return tested(r) and all(r[f"test{i}"] == "1" for i in range(1, 11) if i not in skip)


def number(camp, mode, deepest=1e9, target=False):
    return sum(int(r["campaign"]) in camp and r["mode"].startswith(mode) and survives(r)
               and float(r["depth_ppm"]) < deepest and (target or int(r["epic"]) != TARGET) for r in hits)


def share(false, upright, searches=1):
    """median and 95% range of the share of false hits among upright ones.
    Poisson counts, flat priors on the rates of real and false hits, `searches`
    null searches per star. The density of the share s is then
    s^false (1 + searches s)^-(upright + false + 2)."""
    f = lambda s: s ** false * (1 + searches * s) ** -(upright + false + 2.0)
    t = quad(f, 0, 1, epsabs=0)[0]
    return [100 * brentq(lambda x: quad(f, 0, x, epsabs=0)[0] / t - p, 0, 1) for p in (0.5, 0.025, 0.975)]


def show(name, v, paper):
    for part, x, p in zip(("median", "low end", "high end"), v, paper):
        check(f"{name}, {part}", x, p, "%%.%df" % len(p.partition(".")[2]))


print("\n2. Chance of an instrumental false alarm (percent)")
C15, ALL, OTHER = (15,), (15, 14, 6), (14, 6)
total = lambda cs, mode="upright": sum(stars[c, mode] for c in cs)
check("Campaign 15 light curves", total(C15), "23266", "%d")
check("all light curves", total(ALL), "79059", "%d")
t = next(r for r in hits if int(r["epic"]) == TARGET and r["mode"] == "upright")
failed = [i for i in range(1, 11) if t[f"test{i}"] == "0"]
check("tests the target fails", len(failed), "1", "%d")
check("the failed test", failed[0], "2", "%d")
check("smooth dip better than trapezoid by", -float(t["shape_dchi2"]), "8.9", "%.1f")
u, inv, scr = (number(C15, k) for k in ("upright", "inverted", "scramble"))
check("Campaign 15 upright survivors", u, "22", "%d")
check("Campaign 15 inverted survivors", inv, "0", "%d")
check("Campaign 15 scrambled survivors", scr, "0", "%d")
show("all depths", share(inv, u), ("3.1", "0.11", "17"))
shallow = number(C15, "upright", 2500)
check("upright survivors shallower than 2500 ppm", shallow, "3", "%d")
show("shallow hits only", share(0, shallow), ("17", "0.59", "85"))
show("scrambled curves", share(scr, u, 2), ("1.5", "0.06", "8.7"))
show("three campaigns", share(0, number(ALL, "upright")), ("1.9", "0.07", "10"))
show("if one untested inverted hit had passed", share(1, u), ("7.4", "1.0", "27"))
other = number(OTHER, "upright")
check("Campaigns 14 and 6, upright survivors", other, "14", "%d")
check("survivors per 10,000 stars, Campaign 15", 1e4 * u / total(C15), "9.5", "%.1f")
check("survivors per 10,000 stars, Campaigns 14 and 6", 1e4 * other / total(OTHER), "2.5", "%.1f")
check("chance that the two rates are equal (1e-4)", 1e4 * binomtest(u, u + other, total(C15) / total(ALL)).pvalue, "1.4", "%.1f")
vet = [r for r in hits if r["mode"] == "injected" and tested(r) and 20 < float(r["sn"]) < 35
       and abs(float(r["search_period_d"]) / float(r["injected_period_d"]) - 1) < 0.01]
k = sum(r["test2"] == "0" for r in vet)
check("injected planets of similar S/N", len(vet), "156", "%d")
check("  of these, fail test 2", k, "8", "%d")
false = [r for r in hits if int(r["campaign"]) == 15 and r["mode"] == "inverted" and tested(r)]
kf = sum(r["test2"] == "0" for r in false)
check("inverted hits that could be tested", len(false), "37", "%d")
check("  of these, fail test 2", kf, "19", "%d")
deep = -float(t["shape_dchi2"])
kfd = sum(float(r["shape_dchi2"]) <= -deep for r in false)
kd = sum(float(r["shape_dchi2"]) <= -deep for r in vet)
check("  of these, fail it by at least as much as the target", kfd, "12", "%d")
check("injected planets that fail it by at least as much", kd, "6", "%d")
for name, base, papers in (("all depths", share(inv, u)[0], ("13", "21", "24")), ("shallow only", share(0, shallow)[0], ("50", "64", "67"))):
    for (f, real), p in zip(((0.25, k / len(vet)), (kfd / len(false), kd / len(vet)), (kf / len(false), k / len(vet))), papers):
        o = base / (100 - base) * f / real
        check(f"with the failed test, {name}, {f:.2f} against {real:.3f}", 100 * o / (1 + o), p, "%.0f")
need = next(i for i in range(1, 2000) if 40 ** (1 / (i + 1)) - 1 < 0.01)
check("surviving hits needed to show less than 1%", need, "370", "%d")

print("\n%s" % ("All numbers agree with the paper." if not bad else f"{bad} NUMBERS DIFFER"))
sys.exit(bool(bad))

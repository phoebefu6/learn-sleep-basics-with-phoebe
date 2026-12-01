"""sb_reference.py - independent Python re-implementation of the Caffeine and Light Bench and the
diary maths. Reads the same data (via build_sb_data.build) and must agree with assets/sb-live.js."""
import json, math, os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_sb_data import build

D = build(); RU = D["rules"]

def r1(x): return math.floor(x * 10 + 0.5) / 10

def analyse(rid, hl, extra):
    rung = D["rungs"][rid - 1]
    ds = []
    for i, d in enumerate(rung["days"]):
        dr = list(d["drinks"]) + ([[D["antiLever"]["time"], D["antiLever"]["kind"]]] if extra else [])
        for t, k in dr: ds.append((i * 1440 + t, D["drinks"][k]["mg"], i))
    ds.sort()
    def mg_at(t): return sum(m * 2 ** (-(t - x) / (60 * hl)) for x, m, _ in ds if x <= t)
    def lm(segs, a, b, test):
        return sum(max(0, min(s[1], b) - max(s[0], a)) for s in segs if test(D["light"][s[2]]["edi"]))
    days = []
    for i, d in enumerate(rung["days"]):
        L = i * 1440 + d["lightsOut"]
        mine = [x for x in ds if x[2] == i]
        caf = [x for x in mine if x[1] > 0 and x[0] <= L]
        last = caf[-1][0] - i * 1440 if caf else None
        eve = d["lightsOut"] - RU["eveHours"] * 60
        days.append(dict(bedMg=r1(mg_at(L)), totalMg=sum(x[1] for x in mine),
                         gapH=None if last is None else r1((d["lightsOut"] - last) / 60),
                         brightMin=lm(d["light"], RU["wake"], eve, lambda e: e >= RU["dayMin"]),
                         eveOverMin=lm(d["light"], eve, d["lightsOut"], lambda e: e > RU["eveMax"]),
                         nightOverMin=lm(d["light"], d["lightsOut"], 1440 + RU["wake"], lambda e: e > RU["nightMax"])))
    n = len(days)
    return dict(avgBedMg=r1(sum(d["bedMg"] for d in days) / n), maxBedMg=max(d["bedMg"] for d in days),
                insideGap=sum(1 for d in days if d["gapH"] is not None and d["gapH"] < RU["coffeeGapHours"]),
                maxDayMg=max(d["totalMg"] for d in days), avgBrightMin=r1(sum(d["brightMin"] for d in days) / n),
                eveOverMin=sum(d["eveOverMin"] for d in days), nightOverMin=sum(d["nightOverMin"] for d in days), days=days)

def nm(s):
    h, m = map(int, s.split(":")); v = h * 60 + m
    return v + 1440 if v < 720 else v

def diary(nights):
    rows = []
    for x in nights:
        lo, wk, up = nm(x["lightsOut"]), nm(x["wake"]), nm(x["up"])
        tib, tst = up - lo, wk - lo - x["sol"] - x["waso"]
        rows.append(dict(tib=tib, tst=tst, se=r1(100 * tst / tib), mid=(lo + x["sol"] + wk) / 2))
    n = len(rows); mm = sum(r["mid"] for r in rows) / n
    return dict(avgTst=r1(sum(r["tst"] for r in rows) / n), se=r1(100 * sum(r["tst"] for r in rows) / sum(r["tib"] for r in rows)),
                midSd=r1(math.sqrt(sum((r["mid"] - mm) ** 2 for r in rows) / n)), nightsUnder7h=sum(1 for r in rows if r["tst"] < 420),
                rows=[dict(tib=r["tib"], tst=r["tst"], se=r["se"]) for r in rows])

if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    js = json.loads(subprocess.check_output(["node", os.path.join(here, "sb-node.js")]))
    bad = 0; k = 0
    for r in D["rungs"]:
        for hl in RU["halfLifeOptions"]:
            for ex in (False, True):
                p = analyse(r["id"], hl, ex); j = js["bench"][k]; k += 1
                for key in ("avgBedMg", "maxBedMg", "insideGap", "maxDayMg", "avgBrightMin", "eveOverMin", "nightOverMin"):
                    if abs(p[key] - j[key]) > 0.05: bad += 1; print("MISMATCH", r["id"], hl, ex, key, p[key], j[key])
                for a, b in zip(p["days"], j["days"]):
                    for key in a:
                        if (a[key] is None) != (b[key] is None) or (a[key] is not None and abs(a[key] - b[key]) > 0.05):
                            bad += 1; print("MISMATCH day", r["id"], hl, ex, key, a[key], b[key])
    pd, jd = diary(D["diary"]), js["diary"]
    for key in ("avgTst", "se", "midSd", "nightsUnder7h"):
        if abs(pd[key] - jd[key]) > 0.05: bad += 1; print("MISMATCH diary", key, pd[key], jd[key])
    print("compared", k, "bench runs + diary;", "ALL AGREE" if not bad else str(bad) + " mismatches")
    sys.exit(1 if bad else 0)

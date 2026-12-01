"""
narrative_stats.py — reproduce the headline figures quoted in the story.

Reads the augmented data.json and prints the numbers that anchor each chapter
(3-point growth, bigs who shoot threes, scoring-source mix, archetype spans).
Useful for the write-up / report.

    python narrative_stats.py
"""
import json
from collections import defaultdict

D = json.load(open("data.json", encoding="utf-8"))
P = D["players"]

def league_sum(metric):
    tot, n = defaultdict(float), defaultdict(int)
    for rec in P.values():
        for s in rec["s"]:
            v = s["st"].get(metric)
            if v is not None:
                tot[s["yr"]] += v; n[s["yr"]] += 1
    return tot, n

for lab, key in [("3-pointers made/g", "tpm"),
                 ("2-pointers made/g", "twm"),
                 ("free throws made/g", "ftm")]:
    t, _ = league_sum(key)
    print(f"{lab:22} league sum 2014 -> 2026: {round(t[2014])} -> {round(t[2026])}")

def share_bigs_shooting(yr):
    made = tot = 0
    for rec in P.values():
        for s in rec["s"]:
            if s["yr"] == yr and s["ar"] in (2, 7):  # scoring bigs + rim-running bigs
                tot += 1
                if (s["st"].get("tpa") or 0) >= 1:
                    made += 1
    return made, tot

for yr in (2014, 2026):
    m, t = share_bigs_shooting(yr)
    print(f"bigs taking >=1 3PA/g in {yr}: {m}/{t} = {round(100*m/t)}%")

def scoring_mix(yr):
    p2 = p3 = pf = 0
    for rec in P.values():
        for s in rec["s"]:
            if s["yr"] != yr:
                continue
            st = s["st"]
            p2 += 2 * (st.get("twm") or 0)
            p3 += 3 * (st.get("tpm") or 0)
            pf += (st.get("ftm") or 0)
    tot = p2 + p3 + pf
    return round(100*p2/tot), round(100*p3/tot), round(100*pf/tot)

for yr in (2014, 2026):
    print(f"scoring mix {yr} (interior / three / FT): {scoring_mix(yr)}")

spans = [len({s["ar"] for s in rec["s"]}) for rec in P.values() if len(rec["s"]) >= 6]
print(f"veterans (>=6 seasons): avg distinct archetypes = {round(sum(spans)/len(spans), 1)}")

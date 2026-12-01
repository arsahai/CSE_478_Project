"""
augment.py — add made-shot counts to the archetype dataset.

The sibling `archetype-similarity-map` project produces `data.json`, which
positions every player-season by style and labels it with a k-means archetype,
but its per-season `st` object has no made-shot volumes. This script joins the
Basketball-Reference Per-Game table back onto that data and adds, per season:

    tpm  3-pointers made / game        tpa  3-pt attempts / game   tpp  3P%
    ftm  free throws made / game       fta  FT attempts / game     ftp  FT%
    twm  2-pointers made / game        fgm  field goals made / game

"2-pointers made" (twm) is the interior-scoring stand-in used in the story's
Sankey view — the source data has no dunk counts.

Inputs  (edit the paths below if your layout differs):
  BASE  the archetype project's processed data.json
  PG    Basketball-Reference "Player Per Game.csv" (sumitrodatta dataset)
Output:
  data.json  (same records as BASE, with the keys above added to each season)
"""
import pandas as pd, numpy as np, json

BASE = "../archetype-similarity-map/data.json"
PG   = "../archetype-similarity-map/nbarepo/2026/Data/Player Per Game.csv"
OUT  = "data.json"

SEASONS = list(range(2014, 2027))          # 2014 .. 2026
AGG = {"2TM", "3TM", "4TM", "5TM"}         # multi-team aggregate rows

# ---- choose ONE row per (season, player): the aggregate row if the player was
#      traded, else the single team row — identical to the base project's logic,
#      so the made-shot numbers line up with the archetype it was clustered on.
def collapse(df):
    out = []
    for (s, pid), grp in df.groupby(["season", "player_id"]):
        agg = grp[grp.team.isin(AGG)]
        out.append((agg.iloc[0] if len(agg) else grp.iloc[0]).copy())
    return pd.DataFrame(out)

pg = pd.read_csv(PG)
pg = pg[(pg.lg == "NBA") & (pg.season.isin(SEASONS))].copy()
pg = collapse(pg)
for c in ["x3p_per_game", "x3pa_per_game", "x3p_percent", "ft_per_game",
          "fta_per_game", "ft_percent", "x2p_per_game", "fg_per_game"]:
    pg[c] = pd.to_numeric(pg[c], errors="coerce")

idx = {(int(r.season), str(r.player_id)): r for r in pg.itertuples()}

def rr(x, n=1):
    try:
        return None if pd.isna(x) else round(float(x), n)
    except Exception:
        return None

data = json.load(open(BASE, encoding="utf-8"))
matched = missing = 0
for pid, rec in data["players"].items():
    for s in rec["s"]:
        r = idx.get((s["yr"], pid))
        if r is None:
            missing += 1
            continue
        matched += 1
        st = s["st"]
        st["tpm"] = rr(r.x3p_per_game)
        st["tpa"] = rr(r.x3pa_per_game)
        st["tpp"] = rr(r.x3p_percent * 100 if r.x3p_percent == r.x3p_percent else None)
        st["ftm"] = rr(r.ft_per_game)
        st["fta"] = rr(r.fta_per_game)
        st["ftp"] = rr(r.ft_percent * 100 if r.ft_percent == r.ft_percent else None)
        st["twm"] = rr(r.x2p_per_game)
        st["fgm"] = rr(r.fg_per_game)

json.dump(data, open(OUT, "w", encoding="utf-8"),
          separators=(",", ":"), ensure_ascii=False)
print(f"matched {matched} player-seasons, missing {missing} -> wrote {OUT}")

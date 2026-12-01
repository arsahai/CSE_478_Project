# The Perimeter Revolution — NBA 2014 → 2026

A single-page data **story** (not a dashboard) about how the three-point line
reorganized the NBA across thirteen seasons. It weaves five coordinated views
of the same 4,324 player-seasons into one narrative with a thesis: *the three
dissolved the boundaries between player types — versatility won.*

Built for CSE 478 — Amrit Sahai, Aryan Desai, Payton Leather. This is the
companion to the `archetype-similarity-map` project and reuses its archetype
model and data.

## The five views

1. **Archetype Similarity Map** (scatterplot) — player-seasons placed by style,
   colored by archetype, sized by VORP; season slider, archetype isolation,
   search-to-trace-a-career. *(from the sibling project, retold here as Act I)*
2. **Career Trajectory View** (small-multiple line charts + archetype ribbon) —
   how one player's stats and archetype move over time; searchable, hover a
   season to read it across every chart, reset.
3. **The Rise of the Three** (streamgraph) — made 3-pointers/game, stacked by
   archetype; the rise across *every* archetype, bigs included.
4. **Where Points Come From** (Sankey) — each archetype's scoring split into
   interior 2-pt, perimeter 3-pt, and free throws, with a 2014 / 2019 / 2026
   toggle. Interior 2-point scoring stands in for rim pressure — the source
   data has **no dunk counts**.
5. **Free Throws Made** (beeswarm) — the distribution of who gets to the line,
   by season; a thin tail of high-usage scorers stretches right.

Each is a distinct idiom (scatter · line · streamgraph · Sankey · beeswarm).

## Files

Three files make the page run — keep them in the same folder:

- `index.html` — the page: story + visualization code only (no data, no library
  pasted in). It loads D3 from `d3.v7.min.js` and fetches the data from
  `data.json` at runtime.
- `d3.v7.min.js` — the D3 v7 library, loaded with `<script src="d3.v7.min.js">`.
- `data.json` — the dataset (4,324 player-seasons), fetched by the page.

Plus the data pipeline (not needed to view the page):

- `augment.py` — builds `data.json` by adding made-shot volumes (3PM, FTM, 2PM,
  …) onto the sibling archetype project's `data.json`.
- `narrative_stats.py` — prints the headline figures quoted in the story.

> **Opening it:** the page **must be served** (it fetches `data.json`), so use
> VS Code **Live Server**, `python -m http.server`, or any static host. Opening
> `index.html` directly from the file system (file://) will show an error
> banner, because browsers block `fetch` from `file://`. No internet needed —
> only the web fonts come from a CDN and fall back to system fonts without it.

## Running locally

    # from this folder
    python -m http.server 8000
    # then open http://localhost:8000/   (or just "Go Live" in VS Code)

## Regenerating the data

Requires the sibling `archetype-similarity-map` project (its `data.json` holds
the archetypes + map positions) and the sumitrodatta `Player Per Game.csv`.

    pip install pandas numpy
    python augment.py           # archetype data.json + CSV  ->  data.json
    python narrative_stats.py   # (optional) print the story's numbers

Paths are set at the top of `augment.py`; edit them if your folders differ.

## Data & method

Basketball-Reference via the sumitrodatta NBA-ABA-BAA stats dataset
(Per-Game + Advanced, 2014–2026). Rotation players only (≥15 MPG, ≥10 GP; ≥5 GP
for the in-progress 2026 season). Eight archetypes from k-means (k=8) over nine
rate-based style stats z-scored across all seasons; map position from PCA;
impact = VORP. `tpm`/`ftm`/`twm` are made shots per game; "interior scoring"
uses 2-point makes, as the source data records no dunks.

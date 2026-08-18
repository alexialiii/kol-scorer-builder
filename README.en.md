# KOL / Influencer Screening Scorecard · Builder

> 🌐 中文版: [README.md](README.md)

A **brand-agnostic shell** for an influencer-screening scorecard: the engine / UI / YouTube auto-fetch are shared, while **the target countries and benchmark data belong to each brand**. Fill in one config → generate a **double-click, offline single-file HTML**.

- Paste a YouTube channel link → auto-fills 5 items (median views / ER / follower sweet-spot / upload frequency / comment quality)
- IG / TikTok → manually enter followers · views · ER, and 3 items are auto-computed
- **8 weighted items, out of 10**; ≥6.5 = "worth reaching out"; plus a CPM negotiation gate

## What you need

- **Python 3** (standard library only, no `pip install`)
- **Your own YouTube Data API v3 key** (optional) — needed only for auto-fetch when you paste a YouTube link; without it the tool still works (fully manual). Get one from Google Cloud Console by enabling YouTube Data API v3, and **restrict it to that API only**.

## Quick start

```bash
# 1) (optional) provide your own key — skip to go manual-only
export YOUTUBE_API_KEY=AIza...your-own-key

# 2) build (start from an industry template closest to yours)
python3 build_scorer.py configs/industries/tech.json

# 3) double-click the generated HTML — opens in your browser, ready to use
```

For your own brand: copy a config to `configs/your-brand.json`, edit it, then `python3 build_scorer.py configs/your-brand.json`.

## Two things every brand MUST customize (otherwise scores are wrong)

1. **Different target countries** — region grouping is fully your own; do not copy someone else's:
   - `regions`: bucket → display name, e.g. `{"T1":"🌎 English core","LATAM":"🌎 LatAm"}`
   - `regionMap`: country code → bucket, e.g. `{"US":"T1","GB":"T1","BR":"LATAM","MX":"LATAM"}` (decides which bucket a channel auto-falls into by its country)
   - `bench` / `erFloor`: one set of benchmarks per bucket
2. **Different benchmark data** — median views / views-per-follower / ER thresholds come from each brand's own campaign backtest. New brands start from an `configs/industries/*.json` template (typical YouTube figures), then **replace with your own data after ~30-50 collaborations**.

## Config fields

See `configs/default.json` (generic starting point) and `configs/industries/` (six templates: beauty / gaming / tech / ecommerce / finance / fitness, typical YouTube figures).

| Field | Meaning |
|---|---|
| `brand` | Brand name (also the output filename) |
| `apiKey` | Leave as `YOUR_YOUTUBE_API_KEY`; the real key comes from the env var — never commit it here |
| `regions` / `regionMap` / `defaultRegion` | Target markets, see above |
| `tiers` | Follower tiers (default <10K / 10-50K / 50-150K / 150K+; `hi:null` = no upper bound) |
| `bench[region][tier]` | `{f: P25 pass-line views, m: median views, p75, fpr: views-per-follower %}` |
| `erFloor[region][tier]` | ER floor (%) |
| `crit` | 8 items `{k,t,w:weight,tag,th:rule}`, weights sum to 10 (top 3 vert/aud/face = 6 pts) |
| `goLine` / `strong` | reach-out line (6.5) / strong line (8) |

`build_scorer.py` validates that bench/erFloor cover every region×tier and warns if the key is missing. Key priority: env `YOUTUBE_API_KEY` > config `apiKey` > placeholder.

## Notes

- **Auto-fetch works only when opened locally**: YouTube API is called directly from the browser, so hosted/sandboxed environments (e.g. claude.ai) block it cross-origin. Download the HTML and open it locally. Manual entry works anywhere.
- **The key appears in plaintext in the generated HTML** (client-side limitation): each brand builds with its own key; never send an HTML carrying brand A's key to brand B; restrict the key to YouTube Data API v3 in Google Cloud.
- **Small / Shorts-only / new channels often have 0 comments**: this is normal; the page shows "scanned N videos, no comments → score comment quality manually", not a bug.
- **API quota**: default 10,000 units/day, ~13 units per creator fetched (~750 creators/day).
- **Editing `scorer_template.html` requires re-running** `build_scorer.py` to take effect.

## File structure

```
kol-scorer-builder/
├── README.md / README.en.md   docs (Chinese / English)
├── LICENSE                     MIT
├── SKILL.md                    metadata + workflow (for Claude Code / skill hubs)
├── build_scorer.py            injector: config JSON → single-file HTML (stdlib only)
├── scorer_template.html       the shell: engine / UI / YouTube fetch (no brand data, no key)
├── gen_industry_configs.py    industry-template generator (optional, transparent)
└── configs/
    ├── default.json           generic defaults (new-brand starting point)
    └── industries/            6 templates: beauty/gaming/tech/ecommerce/finance/fitness
```

> All benchmarks are typical YouTube figures and contain no brand's real backtest data. Replace them with your own once you have enough collaborations.

---
name: price-positioning
description: "Price positioning: price tiers by market quantiles, price index, distance to the nearest competitors, a recommended price from cost and target margin, discount variants and price gaps with no competitors. Works offline."
license: MIT
---

# Price Positioning

## When to use
- competitors need to be analysed with numbers, not adjectives;
- a summary is being prepared for a partner, an investor or an internal decision;
- figures must land in a table that opens in Excel and can be checked;
- pull the numbers first, then draw conclusions — the script never invents data.

## Usage

```bash
python3 scripts/price_positioning.py --input prices.json
```
```bash
python3 scripts/price_positioning.py --input prices.csv --cost 90 --margin 25 --out price/
```
```bash
python3 scripts/price_positioning.py --input prices.json --json
```
```bash
python3 scripts/price_positioning.py --demo
```

Full flag list: `python3 scripts/price_positioning.py --help`.
Demo (data is generated inside, no files needed): `python3 scripts/price_positioning.py --demo`.
Self-test: `python3 scripts/price_positioning.py --self-test`.

## What it does

- Market quantiles and four price tiers: budget, mid, upper-mid, premium
- Price index per competitor (median = 100) and deviation in percent
- Own price: tier, index, margin, nearest competitors above and below
- Recommended price from cost and target margin
- Discount table 0/5/10/15/20%: price, margin, profit, position vs market
- Price gaps — intervals with no competitors
- Breakdown by price level: volume and revenue contribution

## Input

JSON:

```
{
  "our_price": 128, "cost": 96, "target_margin_pct": 25,
  "competitors": [{"name": "Alpha", "price": 99, "volume": 420},
                  {"name": "Beta", "price": 115, "volume": 300}]
}
```

CSV: `name,price,volume`.

`--cost` and `--margin` override the values in the file.

## Output

report.md (metrics, competitor prices, discount variants, conclusions), prices.tsv, variants.tsv, gaps.tsv, levels.tsv

With `--out` a folder is created with TSV tables (tab separated, numbers in columns —
they open in Excel directly) and a Markdown report.

## Limitations
- The recommended price is arithmetic from cost and margin, without demand elasticity or discount cost. Competitor volumes are used only in the level breakdown. No network access.
- Offline: standard library of Python 3.12 only, no network and no API keys.

## Exit codes
`0` — success, `1` — bad input, `2` — target not reached (growth plan), `3` — nothing to assemble (report).

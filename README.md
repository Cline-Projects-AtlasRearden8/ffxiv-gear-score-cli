# FFXIV Gear Score CLI

A Python command-line tool that computes gear scores, compares item levels, and tracks BiS (best-in-slot) configurations for Final Fantasy XIV. Export results as JSON or Markdown.

## Usage

Copy-paste these commands to get started:

```bash
# Install the package
pip install -e .

### Compute a gear score

```bash
ffxiv-gear-score score 580 570 585 575 580 585 570 585
# Output: Gear Score: 4630
```

### Compare two gear sets

```bash
ffxiv-gear-score compare --compare-set-a "570,570,570,570,570,570,570,570" --compare-set-b "580,580,580,580,580,580,580,580"
# Output: delta=80, 8 upgrades, 0 downgrades, per-piece details
```

### Set a BiS configuration

```bash
ffxiv-gear-score bis set --job WHM --items 580 570 585 575 580 585 570 585 --comment "Savage raid setup"
# Output: "BiS set for WHM: score=4630"
```

### List BiS configurations

```bash
ffxiv-gear-score bis list
```

### Export BiS as JSON

```bash
ffxiv-gear-score bis export --job SCH > bis.json
```

### Generate Markdown report

```bash
ffxiv-gear-score bis report --job MCH --output report.md
```
```

## Features

- **Gear score computation**: Sum of all item levels. Lightweight, dependency-free calculation that FFXIV raiders can use to quickly assess whether a new set of gear represents an upgrade.
- **Gear set comparison**: Identify upgrades, downgrades, and total score delta between two 8-piece gear sets, with per-piece details.
- **BiS tracking**: Store, list, remove, and persist Best-in-Slot configurations per job, with JSON persistence and gear score computation.
- **Export formats**: JSON (programmatic use) and Markdown (readable reports with gear score, per-piece breakdown, and upgrade analysis section).
- **Zero runtime dependencies**: Python standard library only. No external packages needed.
- **MIT licensed**: Your data stays on your machine; your workflow is not locked into a third-party service.

## For whom

FFXIV level 90 raiders and crafters (item level 500+) who want to replace spreadsheets
and third-party sites with a local-first CLI tool. Educational only — no game data
scraping, no account connections, works fully offline.

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC.
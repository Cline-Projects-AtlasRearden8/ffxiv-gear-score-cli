# STATUS: FFXIV Gear Score CLI

## What was built

A Python command-line tool for FFXIV gear score computation and BiS (best-in-slot) configuration tracking.

**Package**: `ffxiv-gear-score-cli`  
**Version**: 0.1.0  
**License**: MIT License (Copyright (c) 2026 Asdale Dynamics, LLC)

## Files created

| File | Description |
|------|-------------|
| `idea.md` | Project brief with problem statement, target audience, alternatives, and verdict |
| `LICENSE` | MIT License with `Copyright (c) 2026 Asdale Dynamics, LLC` |
| `README.md` | Project overview with Usage section and copy-paste commands |
| `pyproject.toml` | Build configuration with `ffxiv-gear-score` console script entry point |
| `ffxiv_gear_score/__init__.py` | Package init with `__version__ = "0.1.0"` |
| `ffxiv_gear_score/calculator.py` | Gear score computation and upgrade comparison |
| `ffxiv_gear_score/bistracker.py` | BiS configuration tracking with JSON persistence |
| `ffxiv_gear_score/cli.py` | CLI entry point with subcommands |
| `tests/__init__.py` | Test package marker |
| `tests/conftest.py` | Per-test BisTracker storage isolation |
| `tests/test_calculator.py` | 8 unit tests for gear score math |
| `tests/test_bistracker.py` | 7 unit tests for BiS tracker |
| `tests/test_cli.py` | 5 integration tests for CLI subcommands |

## How to run it

### Install
```bash
pip install -e . --break-system-packages
```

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
ffxiv-gear-score bis set --job WHM --items 580 570 585 575 580 585 570 585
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

## Verification results

- All 15 unit/integration tests pass
- CLI subcommands work correctly:
  - `score`: computes correct total from item levels
  - `compare`: identifies upgrades/downgrades and score delta
  - `bis set`: stores configurations persistently
  - `bis list`: lists stored configurations
  - `bis export`: outputs valid JSON
  - `bis report`: generates Markdown file with gear score and per-piece breakdown
- No failures, no skipped tests
- Zero external dependencies beyond Python standard library

## Known gaps

- No offline FFXIV game data scraping (educational tool only, as specified)
- BiS persistence uses a local `.ffxiv-bis` directory (not cloud-syncable)
- CLI argument validation could be stricter on item count per job role
- No web-based data fetching or API integration

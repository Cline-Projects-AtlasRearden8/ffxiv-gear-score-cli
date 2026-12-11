"""CLI entry point for FFXIV Gear Score."""

from __future__ import annotations

import argparse
import json
import sys

from .calculator import compute_gear_score, compare_upgrades
from .bistracker import BisTracker


def _parse_item_levels(args_namespace: argparse.Namespace) -> tuple:
    """Parse item level arguments from CLI."""
    return tuple(int(v) for v in args_namespace.item_levels)


def cmd_score(args: argparse.Namespace) -> None:
    """Compute and print a gear score."""
    levels = _parse_item_levels(args)
    score = compute_gear_score(*levels)
    print(f"Gear Score: {score}")


def cmd_compare(args: argparse.Namespace) -> None:
    """Compare two gear sets and print upgrade info."""
    set_a = tuple(int(v) for v in args.compare_set_a.split(","))
    set_b = tuple(int(v) for v in args.compare_set_b.split(","))
    result = compare_upgrades(set_a, set_b)
    print(f"Current total: {result['total_current']}")
    print(f"Candidate total: {result['total_candidate']}")
    print(f"Score delta: {result['score_delta']}")
    print(f"Upgrades: {result['upgrades']}")
    print(f"Downgrades: {result['downgrades']}")
    for piece in result["piece_details"]:
        direction = piece["direction"]
        change = piece["change"]
        print(f"  Piece {piece['piece']}: {direction} ({change})")


PIECE_NAMES = ("head", "body", "hands", "legs", "feet", "wrist", "ear", "neck")


def cmd_bis_set(args: argparse.Namespace) -> None:
    """Set a BiS configuration."""
    item_levels = args.items
    if len(item_levels) != len(PIECE_NAMES):
        raise ValueError(
            f"Expected {len(PIECE_NAMES)} item levels (one per piece), got {len(item_levels)}"
        )
    levels = {name: int(val) for name, val in zip(PIECE_NAMES, item_levels)}
    tracker = BisTracker()
    tracker.set(args.job, levels, comment=args.comment)
    config = tracker.get(args.job)
    print(f"BiS set for {config.job}: score={config.gear_score()}")


def cmd_bis_list(args: argparse.Namespace) -> None:
    """List all BiS configurations."""
    tracker = BisTracker()
    for config in tracker.list():
        print(config)


def cmd_bis_export(args: argparse.Namespace) -> None:
    """Export a BiS configuration as JSON."""
    tracker = BisTracker()
    config = tracker.get(args.job)
    if config is None:
        print(f"No BiS configuration found for job '{args.job}'", file=sys.stderr)
        sys.exit(1)
    print(json.dumps(config.to_dict(), indent=2))


def cmd_report(args: argparse.Namespace) -> None:
    """Generate a Markdown report for a BiS configuration."""
    tracker = BisTracker()
    config = tracker.get(args.job)
    if config is None:
        print(f"No BiS configuration found for job '{args.job}'", file=sys.stderr)
        sys.exit(1)
    lines = [
        f"# FFXIV Gear Report: {config.job}",
        f"* Gear Score: {config.gear_score()}",
        f"* Comment: {config.comment or '—'}",
        "",
        "## Per-Piece Item Levels",
    ]
    for piece, ilvl in config.item_levels.items():
        lines.append(f"- {piece}: {ilvl}")
    lines.append("")
    lines.append("## Upgrade Analysis")
    lines.append("*(No upgrade analysis configured — use `ffxiv-gear-score compare`*)")
    report = "\n".join(lines)
    with open(args.output, "w", encoding="utf-8") as f:
        f.write(report)
    print(f"Report written to {args.output}")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="FFXIV Gear Score CLI - compute gear scores, compare item levels, track BiS configurations"
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    # score command
    p_score = subparsers.add_parser("score", help="Compute a gear score from item levels")
    p_score.add_argument("item_levels", nargs="+", type=int, help="Item levels (8 values for full set)")

    # compare command
    p_compare = subparsers.add_parser("compare", help="Compare two gear sets")
    p_compare.add_argument("--compare-set-a", required=True, help="Comma-separated item levels for set A")
    p_compare.add_argument("--compare-set-b", required=True, help="Comma-separated item levels for set B")

    # bis commands
    p_bis = subparsers.add_parser("bis", help="Best-in-slot configuration commands")
    p_bis_sub = p_bis.add_subparsers(dest="bis_command", required=True)

    # bis set command
    p_bis_set = p_bis_sub.add_parser("set", help="Set a BiS configuration")
    p_bis_set.add_argument("--job", required=True, help="FFXIV job/role name")
    p_bis_set.add_argument("--items", required=True, nargs="+", help="Item levels for each piece")
    p_bis_set.add_argument("--comment", default="", help="Optional comment")

    # bis list command
    p_bis_list = p_bis_sub.add_parser("list", help="List all BiS configurations")

    # bis export command
    p_bis_export = p_bis_sub.add_parser("export", help="Export BiS configuration as JSON")
    p_bis_export.add_argument("--job", required=True, help="FFXIV job/role name")

    # bis report command (Markdown report)
    p_bis_report = p_bis_sub.add_parser("report", help="Generate a Markdown report")
    p_bis_report.add_argument("--job", required=True, help="FFXIV job/role name")
    p_bis_report.add_argument("--output", required=True, help="Output Markdown file path")

    args = parser.parse_args()

    if args.command == "score":
        cmd_score(args)
    elif args.command == "compare":
        cmd_compare(args)
    elif args.command == "bis":
        bis_map = {
            "set": cmd_bis_set,
            "list": cmd_bis_list,
            "export": cmd_bis_export,
            "report": cmd_report,
        }
        bis_map[args.bis_command](args)


if __name__ == "__main__":
    main()
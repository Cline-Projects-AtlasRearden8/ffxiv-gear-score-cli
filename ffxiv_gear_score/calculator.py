"""Gear score computation for FFXIV items."""

from __future__ import annotations


def compute_gear_score(*item_levels: int) -> int:
    """Compute a total gear score from item levels.

    The gear score is the sum of all provided item levels. This is a
    lightweight, dependency-free calculation that FFXIV raiders can use
    to quickly assess whether a new set of gear represents an upgrade.

    Parameters
    ----------
    *item_levels: int
        Variable number of item level integers (typically 8 values for
        a full FFXIV gear set: head, body, hands, legs, feet, wrist,
        ear, neck).

    Returns
    -------
    int
        The total gear score (sum of all item levels).

    Examples
    --------
    >>> compute_gear_score(580, 570, 585, 575, 580, 585, 570, 585)
    4570
    >>> compute_gear_score(550, 550, 550, 550, 550, 550, 550, 550)
    4400
    """
    return sum(item_levels)


def compare_upgrades(current: tuple[int, ...], candidate: tuple[int, ...]) -> dict[str, object]:
    """Compare two gear sets and return upgrade information.

    Parameters
    ----------
    current: tuple of int
        Current gear item levels (8 values for full FFXIV set).
    candidate: tuple of int
        Candidate gear item levels (8 values for full FFXIV set).

    Returns
    -------
    dict
        {
            "total_current": int,
            "total_candidate": int,
            "score_delta": int,        # candidate - current
            "upgrades": int,           # number of individual pieces that improved
            "downgrades": int,         # number of pieces that got worse
            "piece_details": list[dict],  # per-piece changes
        }
    """
    if len(current) != len(candidate):
        raise ValueError("Both gear sets must have the same number of pieces.")

    piece_details = []
    upgrades = 0
    downgrades = 0

    for i, (c, n) in enumerate(zip(current, candidate)):
        if n > c:
            upgrades += 1
            piece_details.append({"piece": i, "change": n - c, "direction": "upgrade"})
        elif n < c:
            downgrades += 1
            piece_details.append({"piece": i, "change": n - c, "direction": "downgrade"})
        else:
            piece_details.append({"piece": i, "change": 0, "direction": "same"})

    return {
        "total_current": sum(current),
        "total_candidate": sum(candidate),
        "score_delta": sum(candidate) - sum(current),
        "upgrades": upgrades,
        "downgrades": downgrades,
        "piece_details": piece_details,
    }
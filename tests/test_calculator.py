"""Tests for the FFXIV gear score calculator."""

from ffxiv_gear_score.calculator import compute_gear_score, compare_upgrades


def test_compute_gear_score_basic():
    """Basic gear score computation."""
    result = compute_gear_score(580, 570, 585, 575, 580, 585, 570, 585)
    assert result == 4630


def test_compute_gear_score_identical():
    """Identical item levels produce expected score."""
    result = compute_gear_score(550, 550, 550, 550, 550, 550, 550, 550)
    assert result == 4400


def test_compute_gear_score_single():
    """Single item level (edge case)."""
    result = compute_gear_score(600)
    assert result == 600


def test_compare_upgrades_all_better():
    """All pieces in candidate set are upgrades."""
    current = (570, 570, 570, 570, 570, 570, 570, 570)
    candidate = (580, 580, 580, 580, 580, 580, 580, 580)
    result = compare_upgrades(current, candidate)
    assert result["total_current"] == 4560
    assert result["total_candidate"] == 4640
    assert result["score_delta"] == 80
    assert result["upgrades"] == 8
    assert result["downgrades"] == 0


def test_compare_upgrades_all_worse():
    """All pieces in candidate set are downgrades."""
    current = (580, 580, 580, 580, 580, 580, 580, 580)
    candidate = (570, 570, 570, 570, 570, 570, 570, 570)
    result = compare_upgrades(current, candidate)
    assert result["score_delta"] == -80
    assert result["upgrades"] == 0
    assert result["downgrades"] == 8


def test_compare_upgrades_same():
    """Same gear sets produce delta zero."""
    gear = (580, 575, 590, 570, 585, 575, 580, 575)
    result = compare_upgrades(gear, gear)
    assert result["score_delta"] == 0
    assert result["upgrades"] == 0
    assert result["downgrades"] == 0


def test_compare_upgrades_mixed():
    """Mixed upgrades and downgrades."""
    current = (580, 570, 585, 575, 580, 585, 570, 585)
    candidate = (585, 575, 580, 580, 575, 580, 575, 580)
    result = compare_upgrades(current, candidate)
    assert result["total_current"] == 4630
    assert result["total_candidate"] == 4630
    assert result["score_delta"] == 0
    # Pieces 0,1,2,3,4,5,6,7 changes: +5,-5,-5,+5,-5,-5,+5,-5 => 4 upgrades, 4 downgrades
    assert result["upgrades"] == 4
    assert result["downgrades"] == 4
"""Tests for the FFXIV BiS tracker."""

import shutil
from pathlib import Path

import pytest

from ffxiv_gear_score.bistracker import BisConfig, BisTracker


@pytest.fixture(autouse=True)
def bis_tracker_isolation():
    """Ensure each test starts with a clean BisTracker and clean storage dir."""
    tmp = Path("/tmp/ffxiv-bis-test")
    if tmp.exists():
        shutil.rmtree(tmp)
    tmp.mkdir(parents=True, exist_ok=True)
    import ffxiv_gear_score.bistracker as bis_mod
    original_dir = bis_mod.DEFAULT_BIS_DIR
    bis_mod.DEFAULT_BIS_DIR = tmp
    yield
    if tmp.exists():
        shutil.rmtree(tmp)
    bis_mod.DEFAULT_BIS_DIR = original_dir


def test_bis_config_creation():
    """BisConfig can be created and has expected attributes."""
    config = BisConfig(job="MCH", item_levels={"head": 580, "body": 570, "hands": 585, "legs": 575, "feet": 580, "wrist": 570, "ear": 585, "neck": 580})
    assert config.job == "MCH"
    assert config.gear_score() == 4625


def test_bis_config_to_from_dict():
    """BisConfig round-trip through dict."""
    original = BisConfig(job="WHM", item_levels={"head": 580, "body": 570, "hands": 585, "legs": 575, "feet": 580, "wrist": 570, "ear": 585, "neck": 580}, comment="Savage raid setup")
    d = original.to_dict()
    restored = BisConfig.from_dict(d)
    assert restored.job == "WHM"
    assert restored.comment == "Savage raid setup"
    assert restored.gear_score() == original.gear_score()


def test_bis_tracker_set_and_get():
    """BisTracker can set and get a configuration."""
    tracker = BisTracker()
    tracker.set("DRG", {"head": 580, "body": 570, "hands": 585, "legs": 575, "feet": 580, "wrist": 570, "ear": 585, "neck": 580}, comment="A2L setup")
    got = tracker.get("DRG")
    assert got is not None
    assert got.job == "DRG"
    assert got.gear_score() == 4625


def test_bis_tracker_list():
    """BisTracker can list configurations."""
    tracker = BisTracker()
    tracker.set("SCH", {"head": 580, "body": 570, "hands": 585, "legs": 575, "feet": 580, "wrist": 570, "ear": 585, "neck": 580})
    tracker.set("AST", {"head": 575, "body": 565, "hands": 580, "legs": 570, "feet": 575, "wrist": 565, "ear": 580, "neck": 575})
    configs = tracker.list()
    assert len(configs) == 2


def test_bis_tracker_remove():
    """BisTracker can remove a configuration."""
    tracker = BisTracker()
    tracker.set("PGL", {"head": 580, "body": 570, "hands": 585, "legs": 575, "feet": 580, "wrist": 570, "ear": 585, "neck": 580})
    assert tracker.remove("PGL") is True
    assert tracker.get("PGL") is None


def test_bis_tracker_remove_missing():
    """Removing a non-existent job returns False."""
    tracker = BisTracker()
    assert tracker.remove("NONEXISTENT") is False


def test_bis_tracker_persistence(tmp_path):
    """BisTracker persists configs across instances using a temp directory."""
    tracker1 = BisTracker(storage_dir=tmp_path / "storage")
    tracker1.set("MNK", {"head": 580, "body": 570, "hands": 585, "legs": 575, "feet": 580, "wrist": 570, "ear": 585, "neck": 580})
    
    tracker2 = BisTracker(storage_dir=tmp_path / "storage")
    got = tracker2.get("MNK")
    assert got is not None
    assert got.job == "MNK"


def test_bis_tracker_persistence_missing_dir(tmp_path):
    """BisTracker handles missing storage directory gracefully."""
    tracker = BisTracker(storage_dir=tmp_path / "subdir" / "that" / "doesnotexist")
    tracker.set("NIN", {"head": 580, "body": 570, "hands": 585, "legs": 575, "feet": 580, "wrist": 570, "ear": 585, "neck": 580})
    assert tracker.get("NIN") is not None

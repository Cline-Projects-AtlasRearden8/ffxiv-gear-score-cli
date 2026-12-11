import shutil
from pathlib import Path

import pytest

@pytest.fixture(autouse=True)
def bis_tracker_cleanup():
    """Clean up BisTracker storage before each test to avoid cross-test pollution."""
    bis_dir = Path(".ffxiv-bis")
    if bis_dir.exists():
        shutil.rmtree(bis_dir)
    yield
    # Also clean up after
    if bis_dir.exists():
        shutil.rmtree(bis_dir)

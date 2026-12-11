"""BiS (best-in-slot) configuration tracking for FFXIV."""

from __future__ import annotations

from .calculator import compute_gear_score
from datetime import datetime
from pathlib import Path
from typing import Any


DEFAULT_BIS_DIR = Path("./.ffxiv-bis")


class BisConfig:
    """Represent a best-in-slot configuration for a job/role."""

    def __init__(self, job: str, item_levels: dict[str, int], comment: str = "") -> None:
        self.job = job
        self.item_levels = item_levels  # {"head": 580, "body": 570, ...}
        self.comment = comment
        self.created_at = datetime.utcnow()
        self.updated_at = datetime.utcnow()

    def to_dict(self) -> dict[str, Any]:
        return {
            "job": self.job,
            "item_levels": self.item_levels,
            "comment": self.comment,
            "created_at": self.created_at.isoformat() + "Z",
            "updated_at": self.updated_at.isoformat() + "Z",
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> BisConfig:
        config = cls(job=data["job"], item_levels=data["item_levels"], comment=data.get("comment", ""))
        config.created_at = datetime.fromisoformat(data["created_at"].replace("Z", "+00:00"))
        config.updated_at = datetime.fromisoformat(data["updated_at"].replace("Z", "+00:00"))
        return config

    def gear_score(self) -> int:
        return compute_gear_score(*self.item_levels.values())

    def __str__(self) -> str:
        return f"BiS {self.job}: IL {' '.join(str(v) for v in self.item_levels.values())} (Score: {self.gear_score()})"


class BisTracker:
    """Track multiple BiS configurations, persist to disk."""

    def __init__(self, storage_dir: Path | None = None) -> None:
        self.storage_dir = storage_dir or DEFAULT_BIS_DIR
        self.storage_dir.mkdir(parents=True, exist_ok=True)
        self.configs: dict[str, BisConfig] = {}
        self._load_existing()

    def _load_existing(self) -> None:
        """Load any existing BiS JSON files from the storage directory."""
        for p in self.storage_dir.glob("*.json"):
            try:
                data = __import__("json").loads(p.read_text(encoding="utf-8"))
                config = BisConfig.from_dict(data)
                self.configs[config.job] = config
            except Exception:
                # Skip malformed files silently
                pass

    def set(self, job: str, item_levels: dict[str, int], comment: str = "") -> BisConfig:
        """Set or overwrite a BiS configuration for a job."""
        config = BisConfig(job=job, item_levels=item_levels, comment=comment)
        config.updated_at = datetime.utcnow()
        self.configs[job] = config
        self._persist(config)
        return config

    def get(self, job: str) -> BisConfig | None:
        return self.configs.get(job)

    def remove(self, job: str) -> bool:
        if job not in self.configs:
            return False
        path = self.storage_dir / f"{job}.json"
        if path.exists():
            path.unlink()
        del self.configs[job]
        return True

    def list(self) -> list[BisConfig]:
        return list(self.configs.values())

    def _persist(self, config: BisConfig) -> None:
        path = self.storage_dir / f"{config.job}.json"
        path.write_text(__import__("json").dumps(config.to_dict(), indent=2), encoding="utf-8")
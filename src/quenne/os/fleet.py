"""Fleet management (placeholder)."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass
class Fleet:
    robots: list[dict[str, Any]] = field(default_factory=list)

    def register(self, robot_id: str, meta: dict[str, Any]) -> None:
        self.robots.append({"id": robot_id, "meta": meta})

    def list(self) -> list[dict[str, Any]]:
        return self.robots

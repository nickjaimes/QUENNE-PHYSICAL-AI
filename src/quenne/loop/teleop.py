"""Teleoperation data collection."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass
class TeleopSession:
    task: str
    frames: list[dict[str, Any]] = field(default_factory=list)

    def record(self, observation: dict[str, Any], action: dict[str, Any]) -> None:
        self.frames.append({"obs": observation, "action": action})

    def summary(self) -> dict[str, Any]:
        return {"task": self.task, "n_frames": len(self.frames)}

"""Long-horizon planner (placeholder)."""

from __future__ import annotations

from typing import Any


class Planner:
    def __init__(self, horizon: int = 16) -> None:
        self.horizon = horizon

    def next_action(self, observation: dict[str, Any], instruction: str) -> dict[str, Any]:
        # Placeholder: always reach forward slightly.
        return {
            "type": "move",
            "target": [0.0, 0.0, 0.1],
            "force_n": 2.0,
            "speed_mps": 0.1,
            "instruction": instruction,
        }

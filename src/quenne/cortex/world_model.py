"""World model (placeholder)."""

from __future__ import annotations

from typing import Any


class WorldModel:
    def predict(self, observation: dict[str, Any], instruction: str) -> dict[str, Any]:
        return {"observation": observation, "instruction": instruction, "horizon": 1}

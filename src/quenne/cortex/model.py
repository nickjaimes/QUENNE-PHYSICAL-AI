"""QUENNE Cortex — embodied foundation model facade."""

from __future__ import annotations

from typing import Any

from quenne.config import ModelCfg
from quenne.cortex.planner import Planner
from quenne.cortex.world_model import WorldModel


class CortexModel:
    def __init__(self, cfg: ModelCfg) -> None:
        self.cfg = cfg
        self.planner = Planner(horizon=cfg.horizon)
        self.world_model = WorldModel() if cfg.world_model else None

    def plan(self, observation: dict[str, Any], instruction: str) -> dict[str, Any]:
        """Return a plan with a chosen action. Placeholder policy."""
        if self.world_model:
            _ = self.world_model.predict(observation, instruction)

        action = self.planner.next_action(observation, instruction)
        return {"instruction": instruction, "action": action}

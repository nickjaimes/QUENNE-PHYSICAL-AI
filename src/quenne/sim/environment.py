"""Headless simulation environment."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

import numpy as np


@dataclass
class SimEnvironment:
    backend: str = "stub"
    seed: int = 42
    timestep: float = 0.002
    state: dict[str, Any] = field(default_factory=dict)

    def __post_init__(self) -> None:
        self.rng = np.random.default_rng(self.seed)
        self.reset()

    def reset(self) -> dict[str, Any]:
        self.state = {
            "t": 0.0,
            "ee": np.array([0.0, 0.0, 0.5]),
            "hand": {"dof": 20, "tactile": np.zeros(16)},
        }
        return self.state

    def step(self, action: dict[str, Any]) -> tuple[dict[str, Any], float, bool]:
        self.state["t"] += self.timestep
        target = np.array(action.get("target", [0, 0, 0.5]), dtype=float)
        delta = np.clip(target - self.state["ee"], -0.01, 0.01)
        self.state["ee"] = self.state["ee"] + delta
        self.state["hand"]["tactile"] = self.rng.normal(0, 0.01, size=16)
        done = self.state["t"] >= 1.0
        return self.state, 0.0, done

"""Domain randomization utilities."""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np


@dataclass
class DomainRandomizer:
    seed: int = 42
    friction_range: tuple[float, float] = (0.4, 1.2)
    mass_range: tuple[float, float] = (0.5, 2.0)

    def __post_init__(self) -> None:
        self.rng = np.random.default_rng(self.seed)

    def sample(self) -> dict[str, float]:
        return {
            "friction": float(self.rng.uniform(*self.friction_range)),
            "mass": float(self.rng.uniform(*self.mass_range)),
        }

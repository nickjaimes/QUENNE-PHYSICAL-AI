"""Tactile skin model."""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np


@dataclass
class TactileSkin:
    taxels: int = 64
    pressure: np.ndarray | None = None

    def __post_init__(self) -> None:
        if self.pressure is None:
            self.pressure = np.zeros(self.taxels)

    def update(self, p: np.ndarray) -> None:
        if p.shape != self.pressure.shape:
            raise ValueError("tactile shape mismatch")
        self.pressure = p

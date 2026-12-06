"""Actuator model for QUENNE Hand."""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np


@dataclass
class ActuatorArray:
    dof: int = 20
    max_force_n: float = 40.0
    max_speed_mps: float = 0.5

    def clamp(self, command: np.ndarray) -> np.ndarray:
        return np.clip(command, -self.max_force_n, self.max_force_n)

"""Safety limits."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class SafetyLimits:
    max_force_n: float = 40.0
    max_speed_mps: float = 0.5
    human_proximity_m: float = 0.8
    emergency_stop: bool = True

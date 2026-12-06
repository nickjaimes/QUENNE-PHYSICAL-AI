"""QUENNE Guard — real-time safety monitor."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from quenne.config import SafetyCfg
from quenne.guard.limits import SafetyLimits


@dataclass
class Verdict:
    safe: bool
    reason: str = ""


_PROFILES: dict[str, SafetyLimits] = {
    "sim_default": SafetyLimits(40.0, 0.5, 0.8, True),
    "human_nearby": SafetyLimits(15.0, 0.2, 1.2, True),
    "lab": SafetyLimits(30.0, 0.4, 1.0, True),
}


class SafetyMonitor:
    def __init__(self, cfg: SafetyCfg) -> None:
        self.cfg = cfg
        self.limits = _PROFILES.get(cfg.profile, SafetyLimits())

    def set_profile(self, name: str) -> None:
        if name not in _PROFILES:
            raise ValueError(f"unknown safety profile: {name}")
        self.cfg.profile = name
        self.limits = _PROFILES[name]

    def check(self, action: dict[str, Any], observation: dict[str, Any]) -> Verdict:
        force = float(action.get("force_n", 0.0))
        speed = float(action.get("speed_mps", 0.0))

        if force > self.limits.max_force_n:
            return Verdict(False, f"force {force} > {self.limits.max_force_n}")
        if speed > self.limits.max_speed_mps:
            return Verdict(False, f"speed {speed} > {self.limits.max_speed_mps}")
        if self.limits.emergency_stop and observation.get("estop"):
            return Verdict(False, "emergency stop engaged")
        return Verdict(True)

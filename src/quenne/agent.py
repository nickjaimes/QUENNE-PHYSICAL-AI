"""QUENNE PhysicalAgent — top-level orchestration."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from quenne.config import Config, load_config
from quenne.cortex.model import CortexModel
from quenne.guard.monitor import SafetyMonitor


@dataclass
class AgentResult:
    action: dict[str, Any]
    safe: bool
    reason: str = ""


class PhysicalAgent:
    """Entry point for physical AI control."""

    def __init__(self, model: str = "quenne-cortex-0", config: Config | None = None) -> None:
        self.config = config or load_config()
        self.config.model.name = model
        self.cortex = CortexModel(self.config.model)
        self.guard = SafetyMonitor(self.config.safety)

    def act(
        self,
        observation: dict[str, Any],
        instruction: str,
        safety_profile: str | None = None,
    ) -> AgentResult:
        """Plan and act under safety supervision."""
        self.guard.set_profile(safety_profile or self.config.safety.profile)

        plan = self.cortex.plan(observation, instruction)
        action = plan["action"]

        verdict = self.guard.check(action, observation)
        if not verdict.safe:
            return AgentResult(action={"type": "hold"}, safe=False, reason=verdict.reason)
        return AgentResult(action=action, safe=True)

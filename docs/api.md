# API

## `PhysicalAgent`

```python
PhysicalAgent(model: str = "quenne-cortex-0", config: Config | None = None)
```

`.act(observation, instruction, safety_profile) -> AgentResult`

AgentResult fields: `action: dict`, `safe: bool`, `reason: str`.

## `SafetyMonitor`

`.check(action, observation) -> Verdict`

Verdict fields: `safe: bool`, `reason: str`.

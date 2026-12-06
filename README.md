# QUENNE Physical AI

> Physical intelligence for dexterous, safe, general-purpose robots.

[![CI](https://github.com/nickjaimes/QUENNE-PHYSICAL-AI/actions/workflows/ci.yml/badge.svg)](https://github.com/nickjaimes/QUENNE-PHYSICAL-AI/actions/workflows/ci.yml)
[![License](https://img.shields.io/badge/license-Apache%202.0-blue.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.10%2B-blue.svg)](pyproject.toml)

**Status:** Pre-alpha · **Working name:** QUENNE Physical AI

---

## What is QUENNE?

QUENNE is a **physical AI stack** that turns perception, language, touch, and action into reliable real-world behavior. It combines:

- embodied foundation models,
- generative world simulators,
- a real-world robot data engine,
- dexterous tactile manipulation,
- and verifiable physical safety.

The goal: a robot that can be dropped into a new kitchen, lab, hospital, or workshop and learn to do useful work **safely, reliably, and maintainably** — in hours, not months.

---

## Mission

Make general-purpose physical autonomy deployable at scale — with **dexterity**, **safety**, and **trust** as first-class requirements.

---

## Why now

- Foundation models generalize across tasks and embodiments.
- Generative world models reduce real-world data cost.
- High-DOF actuators and dense tactile sensing are maturing.
- Safety and verification are now the deployment gate.
- Labor shortages and dangerous-work automation create real demand.

---

## Core pillars

1. **Dexterous manipulation** — hands, touch, in-hand control, tool use.
2. **Embodied world models** — predict "what happens if the robot does X."
3. **Sim-to-real data engine** — teleop, human video, generative sim, fleet learning.
4. **Verifiable physical safety** — risk monitoring, graceful failure, human override.
5. **Human–robot collaboration** — language, gesture, context, asking for help.

---

## Architecture

```text
Human intent
   │  language / gesture / context
   ▼
QUENNE Interface
   ▼
QUENNE Cortex  ── embodied planner + world model
   ▼
Policy Runtime ── action generation
   ▼
Robot Hardware ── hands, tactile sensors, actuators
   ▼
QUENNE Guard ── safety monitor, risk limits, override
   │
   └────────► feedback / audit logs

Data flywheel:
fleet teleop + human video
   │
   ▼
curation → generative sim → training → evaluation → deployment
   ▲                                              │
   └──────────────────────────────────────────────┘
```

---

## Components

| Component | Role |
|---|---|
| **QUENNE Cortex** | Embodied foundation model: perception + language + proprioception → action |
| **QUENNE Sim** | Generative world simulator and sim-to-real training environment |
| **QUENNE Hand** | Dexterous tactile hand stack: 20+ DoF, compliant actuation, dense touch |
| **QUENNE Guard** | Safety monitor, risk estimation, human override, audit logging |
| **QUENNE Loop** | Real-world data engine: teleop, video, labeling, evaluation |
| **QUENNE OS** | Runtime, deployment, fleet management, observability |

---

## Quickstart

```bash
git clone https://github.com/nickjaimes/QUENNE-PHYSICAL-AI.git
cd QUENNE-PHYSICAL-AI
cp .env.example .env
make setup
make test
make demo-sim
```

The demo runs a headless simulation of a dexterous pick-and-place task with the safety monitor enabled.

---

## Conceptual API

```python
from quenne import PhysicalAgent

agent = PhysicalAgent(model="quenne-cortex-0")

agent.act(
    observation=obs,
    instruction="open the top drawer and bring me the blue cup",
    safety_profile="human_nearby",
)
```

Illustrative; API subject to change.

---

## Roadmap

- **Phase 0 – Foundations:** sim benchmark, teleop data pipeline, safety risk model.
- **Phase 1 – Dexterity:** tactile hand prototype, in-hand manipulation, sim-to-real baseline.
- **Phase 2 – Embodied intelligence:** world model, long-horizon planner, recovery.
- **Phase 3 – Safety & pilots:** QUENNE Guard, human-robot collaboration pilots, audit logging.
- **Phase 4 – Generalist fleet:** cross-embodiment transfer, data flywheel, maintainable hardware.

---

## Success metrics

- Task success on unseen objects/envs
- Recovery rate
- Human interventions/hour
- Hours to learn a new task
- MTBF
- Safety incidents/op-hour
- Cost per successful manipulation
- Samples per new skill

---

## Safety and ethics

- Human override and emergency stop.
- Real-time risk monitoring.
- Audit logs for every action.
- Red-team evaluation before deployment.
- Privacy-preserving sensing.
- No deployment in weapons or coercive surveillance.

See docs/safety.md.

---

## Contributing

See CONTRIBUTING.md and CODE_OF_CONDUCT.md.

---

## License

Apache License 2.0. See LICENSE.

---

QUENNE Physical AI — dexterous, safe, general-purpose physical autonomy.

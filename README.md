# QUENNE PHYSICAL AI

> Physical intelligence for dexterous, safe, general-purpose robots.

**Status:** Concept → Pre-alpha
**License:** TBD
**Contact:** TBD
**Working name:** QUENNE Physical AI

---

## What is QUENNE?

QUENNE is a physical AI stack that turns perception, language, touch, and action into reliable real-world behavior. It combines:

- embodied foundation models,
- generative world simulators,
- a real-world robot data engine,
- dexterous tactile manipulation,
- and verifiable physical safety.

The goal is not a demo robot. The goal is a robot that can be dropped into a new kitchen, lab, hospital, or workshop and learn to do useful work **safely, reliably, and maintainably**.

---

## Mission

Make general-purpose physical autonomy deployable at scale — with dexterity, safety, and trust as first-class requirements.

---

## Why now

- Foundation models can generalize across tasks and embodiments.
- Generative world models and better simulators reduce real-world data cost.
- High-DOF actuators and dense tactile sensing are maturing.
- Safety and verification are becoming the deployment gate.
- Labor shortages and dangerous-work automation create real demand.

---

## Core pillars

1. **Dexterous manipulation** — hands, touch, in-hand control, tool use.
2. **Embodied world models** — predict what happens if the robot does X.
3. **Sim-to-real data engine** — teleoperation, human video, generative simulation, fleet learning.
4. **Verifiable physical safety** — risk monitoring, graceful failure, human override.
5. **Human–robot collaboration** — language, gesture, context, asking for help.

---

## System architecture

```text
Human intent
   │  language / gesture / context
   ▼
QUENNE Interface
   │
   ▼
QUENNE Cortex  ── embodied planner + world model
   │
   ▼
Policy Runtime ── action generation
   │
   ▼
Robot Hardware ── hands, tactile sensors, actuators
   │
   ▼
QUENNE Guard ── safety monitor, risk limits, override
   │
   └──────────────► feedback / audit logs

Data flywheel:
fleet teleop + human video
        │
        ▼
curation → generative sim → training → evaluation → deployment
        ▲                                              │
        └──────────────────────────────────────────────┘
```

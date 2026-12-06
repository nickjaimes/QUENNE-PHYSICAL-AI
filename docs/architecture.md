# Architecture

QUENNE is organized as five swappable components around a runtime kernel.

- **Cortex** — embodied foundation model, planner, and world model.
- **Sim** — simulation environment and domain randomization.
- **Hand** — actuator and tactile sensing stack.
- **Guard** — safety limits and monitoring.
- **Loop** — teleop and data curation.
- **OS** — runtime, fleet, observability.

Each component exposes a narrow interface so hardware and model vendors can plug in.

See `src/quenne/*/__init__.py` for interface surfaces.

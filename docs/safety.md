# Safety

QUENNE is safety-first by design.

## Principles

1. **Human override** is always available.
2. **Real-time risk monitoring** with hard limits on force and speed.
3. **Audit logging** for every action and intervention.
4. **Graceful failure** — hold, retract, and ask for help.
5. **Red-team evaluation** before deployment.
6. **Privacy-preserving sensing** — no unintended recording of bystanders.

## Prohibited use

QUENNE must not be used in weapons, coercive surveillance, or autonomous harm.

## Profiles

Safety profiles live in `configs/safety.yaml`. Each profile sets max force, speed, and human proximity.

## Reference implementation

The reference safety-kernel implementation lives in **Safeway Guardian Robotics** — https://github.com/nickjaimes/SAFEWAY-GUARDIAN-ROBOTICS — whose `safeway` package (`SafetyKernel`, audit logging, verification battery) is the safety law the QUENNE body stack is built to obey. QUENNE's Guard profiles (`human_nearby`, `lab`) are harmonized with the kernel's policies value for value.

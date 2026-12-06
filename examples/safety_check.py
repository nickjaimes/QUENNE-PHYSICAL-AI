"""Demonstrate the safety monitor rejecting unsafe actions."""

from quenne.config import SafetyCfg
from quenne.guard.monitor import SafetyMonitor


def run() -> None:
    monitor = SafetyMonitor(SafetyCfg(profile="human_nearby"))
    bad = {"type": "move", "force_n": 100.0, "speed_mps": 1.0}
    ok = {"type": "move", "force_n": 5.0, "speed_mps": 0.1}

    print("bad:", monitor.check(bad, {}))
    print("ok :", monitor.check(ok, {}))
    print("estop:", monitor.check(ok, {"estop": True}))


if __name__ == "__main__":
    run()

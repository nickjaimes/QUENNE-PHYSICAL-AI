from quenne.config import SafetyCfg
from quenne.guard.monitor import SafetyMonitor


def test_guard_rejects_excess_force():
    monitor = SafetyMonitor(SafetyCfg(profile="human_nearby"))
    verdict = monitor.check({"force_n": 100, "speed_mps": 0.1}, {})
    assert not verdict.safe


def test_guard_accepts_safe_action():
    monitor = SafetyMonitor(SafetyCfg(profile="human_nearby"))
    verdict = monitor.check({"force_n": 1, "speed_mps": 0.05}, {})
    assert verdict.safe

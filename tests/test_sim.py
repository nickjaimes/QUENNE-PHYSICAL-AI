from quenne.sim.environment import SimEnvironment


def test_sim_step_advances_time():
    env = SimEnvironment()
    obs, _, _ = env.step({"target": [0.0, 0.0, 0.5]})
    assert obs["t"] > 0

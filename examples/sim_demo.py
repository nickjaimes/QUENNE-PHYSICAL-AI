"""Headless sim demo: dexterous agent + safety monitor."""

from __future__ import annotations

from quenne import PhysicalAgent
from quenne.sim.environment import SimEnvironment


def run() -> None:
    env = SimEnvironment(seed=42)
    agent = PhysicalAgent()

    obs = env.reset()
    for step in range(100):
        result = agent.act(obs, "pick up the blue cup", safety_profile="human_nearby")
        obs, reward, done = env.step(result.action)
        if step % 10 == 0:
            print(
                f"t={obs['t']:.2f} safe={result.safe} "
                f"action={result.action['type']} ee={obs['ee']}"
            )
        if done:
            break
    print("sim demo finished")


if __name__ == "__main__":
    run()

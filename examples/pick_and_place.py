"""Pick-and-place example."""

from quenne import PhysicalAgent
from quenne.sim.environment import SimEnvironment


def main() -> None:
    env = SimEnvironment()
    agent = PhysicalAgent()

    for _ in range(50):
        obs = env.reset()
        res = agent.act(obs, "move the block into the bowl", safety_profile="lab")
        obs, _, done = env.step(res.action)
        print("action:", res.action, "safe:", res.safe)
        if done:
            break


if __name__ == "__main__":
    main()

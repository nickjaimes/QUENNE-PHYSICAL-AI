from quenne.agent import PhysicalAgent


def test_agent_returns_action():
    agent = PhysicalAgent()
    result = agent.act({"ee": [0, 0, 0]}, "pick the cup")
    assert result.action["type"] in {"move", "hold"}

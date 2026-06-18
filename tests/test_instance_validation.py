from pathlib import Path

from scripts.validate_instance import validate_instance


ROOT = Path(__file__).resolve().parents[1]


def test_mindx_agent_workspace_validates_locally() -> None:
    messages = validate_instance(ROOT / "instances" / "mindx_agent_workspace", "local")
    assert "validated instance: mindx_agent_workspace" in messages
    assert "stages: 6" in messages
    assert "steps: 18" in messages


def test_mindx_agent_workspace_validates_for_production_contract() -> None:
    messages = validate_instance(ROOT / "instances" / "mindx_agent_workspace", "production")
    assert "mode: production" in messages

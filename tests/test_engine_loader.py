from pathlib import Path

from engine.loaders.instance_loader import load_instance
from engine.navigation.resolver import page_kind, page_options
from engine.settings import APP_ROOT
from engine.theme.token_resolver import brand_css


def test_loader_reads_program_brand_and_entities() -> None:
    instance = load_instance(APP_ROOT, "mindx_agent_workspace")

    assert instance.root == Path(APP_ROOT / "instances" / "mindx_agent_workspace")
    assert instance.program["title"] == "Agent Workspace Building Guidebook"
    assert instance.brand["colors"]["primary"] == "#E31F26"
    assert len(instance.stages) == 6
    assert len(instance.gates) == 6
    assert len(instance.steps) == 18


def test_navigation_options_include_stages_and_steps() -> None:
    instance = load_instance(APP_ROOT, "mindx_agent_workspace")
    options = page_options(instance)

    assert options["overview"] == "Bắt đầu"
    assert options["stage_1_define_operating_mission"] == "Xác định nhiệm vụ vận hành"
    assert options["s1_business_outcome"].strip() == "Chốt business outcome"
    assert page_kind(instance, "overview") == "overview"
    assert page_kind(instance, "stage_1_define_operating_mission") == "stage"
    assert page_kind(instance, "s1_business_outcome") == "step"


def test_brand_css_uses_brand_tokens() -> None:
    instance = load_instance(APP_ROOT, "mindx_agent_workspace")
    css = brand_css(instance.brand)

    assert "#E31F26" in css
    assert "DT Phudu" in css
    assert "SVN-Gilroy" in css

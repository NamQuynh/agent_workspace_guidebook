from __future__ import annotations

import streamlit as st

from engine.loaders.instance_loader import GuidebookInstance
from engine.theme.token_resolver import brand_css


def apply_brand(brand: dict) -> None:
    st.markdown(brand_css(brand), unsafe_allow_html=True)


def render_overview(instance: GuidebookInstance) -> None:
    program = instance.program
    st.title(program["title"])
    st.write(program["summary"])
    st.markdown(
        '<div class="guidebook-callout"><strong>Public guidebook:</strong> không login, '
        "không API, không upload, không lưu dữ liệu người dùng.</div>",
        unsafe_allow_html=True,
    )
    st.subheader("Hành trình xây Agent Workspace")
    for stage in instance.stages.values():
        st.markdown(
            f'<div class="stage-pill"><strong>{stage["title"]}</strong><br>{stage["summary"]}</div>',
            unsafe_allow_html=True,
        )


def render_stage(instance: GuidebookInstance, stage_id: str) -> None:
    stage = instance.stages[stage_id]
    st.title(stage["title"])
    st.write(stage["summary"])
    st.markdown(f"**Outcome:** {stage['outcome']}")
    st.subheader("Các bước")
    for step_id in stage["step_refs"]:
        step = instance.steps[step_id]
        st.markdown(f"### {step['title']}")
        st.write(step["summary"])
        st.markdown(f"**Output:** {step['output']}")


def render_step(instance: GuidebookInstance, step_id: str) -> None:
    step = instance.steps[step_id]
    body = instance.step_bodies[step_id]
    st.title(step["title"])
    st.write(step["summary"])
    cols = st.columns(4)
    cols[0].markdown(f"**Objective**\n\n{step['objective']}")
    cols[1].markdown("**Input**\n\n" + "\n".join(f"- {item}" for item in step["input"]))
    cols[2].markdown("**Process**\n\n" + "\n".join(f"- {item}" for item in step["process"]))
    cols[3].markdown(f"**Output**\n\n{step['output']}")
    st.subheader("Quality gate")
    for criterion in step["quality_gate"]:
        st.markdown(f"- {criterion}")
    if body:
        st.markdown(body)

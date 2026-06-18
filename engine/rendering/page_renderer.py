from __future__ import annotations

from html import escape

import streamlit as st

from engine.loaders.instance_loader import GuidebookInstance
from engine.theme.token_resolver import brand_css


def apply_brand(brand: dict) -> None:
    st.markdown(brand_css(brand), unsafe_allow_html=True)


def render_overview(instance: GuidebookInstance) -> None:
    program = instance.program
    labels = program.get("labels", {})
    st.title(program["title"])
    st.write(program["summary"])
    st.markdown(
        '<div class="guidebook-callout"><strong>Public guidebook:</strong> không login, '
        "không API, không upload, không lưu dữ liệu người dùng.</div>",
        unsafe_allow_html=True,
    )

    metric_cols = st.columns(4)
    metric_cols[0].metric(labels.get("stage", "Stage"), len(instance.stages))
    metric_cols[1].metric(labels.get("step", "Step"), len(instance.steps))
    metric_cols[2].metric(labels.get("gate", "Gate"), len(instance.gates))
    metric_cols[3].metric("Example", "BI weekly")

    st.subheader("Hành trình xây Agent Workspace")
    for index, stage in enumerate(instance.stages.values(), start=1):
        _render_stage_card(stage, index, len(stage["step_refs"]))


def render_stage(instance: GuidebookInstance, stage_id: str) -> None:
    stage = instance.stages[stage_id]
    stage_index = list(instance.stages).index(stage_id) + 1
    st.caption(f"Giai đoạn {stage_index} / {len(instance.stages)}")
    st.title(stage["title"])
    st.write(stage["summary"])
    _render_callout("Outcome", stage["outcome"])
    for gate_id in stage["gate_refs"]:
        _render_gate(instance.gates[gate_id])

    st.subheader("Các bước")
    for index, step_id in enumerate(stage["step_refs"], start=1):
        step = instance.steps[step_id]
        st.markdown(
            f"""
            <div class="awgb-card">
              <div><span class="awgb-step-index">{index:02d}</span><strong>{escape(step["title"])}</strong></div>
              <p class="awgb-muted">{escape(step["summary"])}</p>
              <p><strong>Output:</strong> {escape(step["output"])}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )


def render_step(instance: GuidebookInstance, step_id: str) -> None:
    step = instance.steps[step_id]
    body = instance.step_bodies[step_id]
    stage = instance.stages[step["stage_ref"]]
    st.caption(stage["title"])
    st.title(step["title"])
    st.write(step["summary"])

    cols = st.columns(4)
    with cols[0]:
        _render_oipo_card("Objective", step["objective"])
    with cols[1]:
        _render_oipo_card("Input", _list_text(step["input"]))
    with cols[2]:
        _render_oipo_card("Process", _list_text(step["process"]))
    with cols[3]:
        _render_oipo_card("Output", step["output"])

    st.subheader("Quality gate")
    st.markdown(
        f"""
        <div class="awgb-gate">
          {"".join(f"<p>{escape(item)}</p>" for item in step["quality_gate"])}
        </div>
        """,
        unsafe_allow_html=True,
    )

    if body:
        st.markdown(body)

    next_step_ref = step.get("next_step_ref")
    if next_step_ref:
        next_step = instance.steps[next_step_ref]
        _render_callout("Next step", next_step["title"])


def _render_stage_card(stage: dict, index: int, step_count: int) -> None:
    st.markdown(
        f"""
        <div class="awgb-card">
          <div class="awgb-eyebrow">Giai đoạn {index:02d} · {step_count} bước</div>
          <strong>{escape(stage["title"])}</strong>
          <p class="awgb-muted">{escape(stage["summary"])}</p>
          <p><strong>Outcome:</strong> {escape(stage["outcome"])}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def _render_gate(gate: dict) -> None:
    criteria = "".join(f"<li>{escape(item)}</li>" for item in gate["criteria"])
    decisions = ", ".join(gate["decisions"])
    st.markdown(
        f"""
        <div class="awgb-gate">
          <div class="awgb-eyebrow">Quality gate</div>
          <strong>{escape(gate["title"])}</strong>
          <p>{escape(gate["summary"])}</p>
          <ul>{criteria}</ul>
          <p><strong>Decision:</strong> {escape(decisions)}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def _render_callout(title: str, body: str) -> None:
    st.markdown(
        f"""
        <div class="guidebook-callout">
          <strong>{escape(title)}:</strong> {escape(body)}
        </div>
        """,
        unsafe_allow_html=True,
    )


def _render_oipo_card(title: str, body: str) -> None:
    st.markdown(
        f"""
        <div class="awgb-card awgb-oipo">
          <div class="awgb-eyebrow">{escape(title)}</div>
          <p>{escape(body).replace(chr(10), "<br>")}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def _list_text(items: list[str]) -> str:
    return "\n".join(f"- {item}" for item in items)

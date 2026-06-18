from __future__ import annotations

import os
from pathlib import Path

import streamlit as st
import yaml


ROOT = Path(__file__).resolve().parent
DEFAULT_INSTANCE = "mindx_agent_workspace"


def read_yaml(path: Path) -> dict:
    with path.open("r", encoding="utf-8") as handle:
        return yaml.safe_load(handle) or {}


def read_frontmatter(path: Path) -> tuple[dict, str]:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        return {}, text
    end_marker = text.find("\n---", 4)
    if end_marker == -1:
        return {}, text
    frontmatter = yaml.safe_load(text[4:end_marker]) or {}
    body = text[end_marker + 4 :].strip()
    return frontmatter, body


def load_instance(instance_id: str) -> dict:
    instance_root = ROOT / "instances" / instance_id
    program = read_yaml(instance_root / "config" / "program.yaml")
    navigation = read_yaml(instance_root / "config" / "navigation.yaml")
    brand = read_yaml(instance_root / "brand" / "brand.yaml")
    stages = {
        item["id"]: read_yaml(item)
        for item in sorted((instance_root / "content" / "stages").glob("*.yaml"))
    }
    steps = {}
    step_bodies = {}
    for path in sorted((instance_root / "content" / "steps").glob("*.md")):
        frontmatter, body = read_frontmatter(path)
        steps[frontmatter["id"]] = frontmatter
        step_bodies[frontmatter["id"]] = body
    return {
        "root": instance_root,
        "program": program,
        "navigation": navigation,
        "brand": brand,
        "stages": stages,
        "steps": steps,
        "step_bodies": step_bodies,
    }


def apply_brand(brand: dict) -> None:
    colors = brand["colors"]
    typography = brand["typography"]
    st.markdown(
        f"""
        <style>
        :root {{
          --brand-primary: {colors["primary"]};
          --brand-text: {colors["text"]};
          --brand-muted: {colors["muted_text"]};
          --brand-surface: {colors["surface"]};
          --brand-border: {colors["border"]};
        }}
        .main .block-container {{
          max-width: {brand["layout"]["content_max_width_px"]}px;
          padding-top: 2rem;
        }}
        h1, h2, h3 {{
          font-family: "{typography["heading_font"]}", "{typography["fallback_font"]}", sans-serif;
          color: var(--brand-text);
        }}
        body, p, li, div {{
          font-family: "{typography["body_font"]}", "{typography["fallback_font"]}", sans-serif;
        }}
        .guidebook-callout {{
          border-left: 6px solid var(--brand-primary);
          background: var(--brand-surface);
          padding: 1rem 1.2rem;
          margin: 1rem 0;
        }}
        .stage-pill {{
          border: 1px solid var(--brand-border);
          border-radius: 6px;
          padding: 0.5rem 0.7rem;
          margin: 0.25rem 0;
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )


def render_overview(data: dict) -> None:
    program = data["program"]
    stages = data["stages"]
    st.title(program["title"])
    st.write(program["summary"])
    st.markdown(
        '<div class="guidebook-callout"><strong>Public guidebook:</strong> không login, '
        "không API, không upload, không lưu dữ liệu người dùng.</div>",
        unsafe_allow_html=True,
    )
    st.subheader("Hành trình xây Agent Workspace")
    for stage in stages.values():
        st.markdown(
            f'<div class="stage-pill"><strong>{stage["title"]}</strong><br>{stage["summary"]}</div>',
            unsafe_allow_html=True,
        )


def render_stage(data: dict, stage_id: str) -> None:
    stage = data["stages"][stage_id]
    steps = data["steps"]
    st.title(stage["title"])
    st.write(stage["summary"])
    st.markdown(f"**Outcome:** {stage['outcome']}")
    st.subheader("Các bước")
    for step_id in stage["step_refs"]:
        step = steps[step_id]
        st.markdown(f"### {step['title']}")
        st.write(step["summary"])
        st.markdown(f"**Output:** {step['output']}")


def render_step(data: dict, step_id: str) -> None:
    step = data["steps"][step_id]
    body = data["step_bodies"][step_id]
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


def main() -> None:
    instance_id = os.getenv("GUIDEBOOK_INSTANCE", DEFAULT_INSTANCE)
    data = load_instance(instance_id)
    brand = data["brand"]
    st.set_page_config(
        page_title=brand["identity"]["product_name"],
        layout="wide",
    )
    apply_brand(brand)

    nav_items = data["navigation"]["items"]
    page_options = {"overview": "Bắt đầu"}
    for item in nav_items:
        if item["page_type"] == "stage_overview":
            page_options[item["id"]] = item["label"]
            for child in item.get("children", []):
                page_options[child] = f"  {data['steps'][child]['title']}"

    selected = st.sidebar.radio("Điều hướng", list(page_options), format_func=page_options.get)
    if selected == "overview":
        render_overview(data)
    elif selected in data["stages"]:
        render_stage(data, selected)
    else:
        render_step(data, selected)


if __name__ == "__main__":
    main()

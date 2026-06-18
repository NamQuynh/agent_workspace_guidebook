from __future__ import annotations

import streamlit as st
from engine.loaders.instance_loader import load_instance
from engine.navigation.resolver import page_kind, page_options
from engine.rendering.page_renderer import (
    apply_brand,
    render_overview,
    render_stage,
    render_step,
)
from engine.settings import APP_ROOT, selected_instance_id


def main() -> None:
    instance = load_instance(APP_ROOT, selected_instance_id())
    brand = instance.brand
    st.set_page_config(
        page_title=brand["identity"]["product_name"],
        layout="wide",
    )
    apply_brand(brand)

    options = page_options(instance)
    st.sidebar.markdown(f"**{brand['identity']['product_name']}**")
    selected = st.sidebar.radio("Điều hướng", list(options), format_func=options.get)
    match page_kind(instance, selected):
        case "overview":
            render_overview(instance)
        case "stage":
            render_stage(instance, selected)
        case "step":
            render_step(instance, selected)


if __name__ == "__main__":
    main()

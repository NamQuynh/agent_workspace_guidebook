from __future__ import annotations

from typing import Any


def brand_css(brand: dict[str, Any]) -> str:
    colors = brand["colors"]
    typography = brand["typography"]
    layout = brand["layout"]
    return f"""
    <style>
    :root {{
      --brand-primary: {colors["primary"]};
      --brand-text: {colors["text"]};
      --brand-muted: {colors["muted_text"]};
      --brand-surface: {colors["surface"]};
      --brand-border: {colors["border"]};
    }}
    .main .block-container {{
      max-width: {layout["content_max_width_px"]}px;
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
    """

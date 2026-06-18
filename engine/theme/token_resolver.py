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
      padding-bottom: 4rem;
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
    .awgb-card {{
      border: 1px solid var(--brand-border);
      border-radius: 6px;
      padding: 1rem;
      margin: 0.75rem 0;
      background: #FFFFFF;
    }}
    .awgb-card strong {{
      color: var(--brand-text);
    }}
    .awgb-eyebrow {{
      color: var(--brand-primary);
      font-size: 0.82rem;
      font-weight: 700;
      letter-spacing: 0;
      text-transform: uppercase;
      margin-bottom: 0.25rem;
    }}
    .awgb-muted {{
      color: var(--brand-muted);
    }}
    .awgb-oipo {{
      border-top: 4px solid var(--brand-primary);
      min-height: 11rem;
    }}
    .awgb-gate {{
      border: 1px solid var(--brand-primary);
      border-left: 8px solid var(--brand-primary);
      background: #FFF7F7;
      border-radius: 6px;
      padding: 1rem 1.2rem;
      margin: 1rem 0;
    }}
    .awgb-step-index {{
      display: inline-block;
      min-width: 2rem;
      color: var(--brand-primary);
      font-weight: 700;
    }}
    </style>
    """

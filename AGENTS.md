# Agent Instructions

This repository builds a reusable Streamlit guidebook engine.

Before changing code, read:

- `README.md`
- `docs/ARCHITECTURE.md`
- `docs/PRODUCT_CONTRACT.md`
- `docs/CONTENT_STRATEGY.md`
- `core_contracts/pattern_registry.yaml`
- relevant schemas under `core_contracts/schemas/`
- the selected instance under `instances/`

## Non-Negotiables

- Keep Engine Core generic.
- Keep Program Pack content in Markdown/YAML.
- Keep Brand Pack presentation-only.
- Do not commit private brand source PDFs, internal data, or real report
  artifacts.
- Do not add login, database, upload, API integration, or user-data persistence
  without a separate architecture decision.
- Unknown components, duplicate IDs, broken references, and invalid metadata
  must fail validation before rendering.
- Vietnamese is the primary UI/content language; English should be limited to
  useful product terms.

## Brand Boundary

MindX may appear in the MindX instance, brand pack, content, tests, and docs.
MindX must not be hard-coded inside reusable engine logic.

## Validation

Run this before claiming a foundation or content change is valid:

```bash
python scripts/validate_instance.py instances/mindx_agent_workspace --mode local
pytest
```

Do not claim production-ready status until Streamlit smoke, accessibility,
responsive, link, and deployment evidence exists.

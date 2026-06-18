# Deployment Notes

## Target

Streamlit Cloud public deployment from GitHub.

## Expected Settings

- Repository: `NamQuynh/agent_workspace_guidebook`
- Branch: `main`
- Main file path: `app.py`
- Python dependencies: `requirements.txt`
- Environment variable:

```text
GUIDEBOOK_INSTANCE=mindx_agent_workspace
GUIDEBOOK_ENV=production
```

`pyproject.toml` is kept for local development and CI. `requirements.txt` is
the production install contract for Streamlit Cloud.

## Public Safety

Do not deploy with:

- source PDFs
- internal BI reports
- API keys
- real report samples containing private data
- user upload or form collection features

## Promotion Gates

Before public production:

1. Schema validation passes.
2. Broken reference validation passes.
3. Streamlit app starts cleanly.
4. Overview, stage, and step pages render.
5. Accessibility smoke checks are logged.
6. Mobile viewport smoke checks are logged.
7. No private source files are committed.

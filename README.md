# Agent Workspace Building Guidebook

Reusable, content-first Streamlit guidebook engine for helping teams design
agent workspaces. The first public instance uses the MindX brand system and a
Business Intelligence weekly reporting operations example.

## Product Position

This project is a guidebook, not an automation platform.

- No login.
- No database.
- No file upload.
- No API integration.
- No user-data persistence.
- No collection of real project data.

The app teaches a method. Users bring their private context to their own tools,
including a custom GPT or Google Antigravity workspace, outside this app.

## Architecture

```text
app.py
engine/                    reusable Python runtime
core_contracts/            schemas and pattern registry
instances/                 program and brand packs
scripts/                   validation and build helpers
tests/                     validation tests
docs/                      implementation and product notes
```

One production deployment activates one instance through:

```powershell
$env:GUIDEBOOK_INSTANCE="mindx_agent_workspace"
streamlit run app.py
```

Local QA may expose multiple instances later, but production should not show
other organizations or clients.

## Current Foundation Instance

`instances/mindx_agent_workspace/` defines the first public instance:

- Product name: Agent Workspace Building Guidebook
- Primary language: Vietnamese
- Limited English labels for terms such as Agent Workspace, BI, SOP, QA
- Example scenario: an agent supporting weekly internal Business Intelligence
  reporting operations
- Brand: MindX tokens extracted into Markdown/YAML; the source PDF is not
  committed

## Development Workflow

Use small reviewable branches:

1. `codex/foundation-contracts`
2. `codex/engine-core`
3. `codex/bi-guidebook-content`
4. `codex/streamlit-rendering`
5. `codex/qa-deploy`

`main` should remain deployable. Streamlit Cloud should point to `main` after
the MVP branch series is merged.

## Validate

Install dependencies, then run:

```bash
python scripts/validate_instance.py instances/mindx_agent_workspace --mode local
pytest
```

Production validation is stricter:

```bash
python scripts/validate_instance.py instances/mindx_agent_workspace --mode production
```

Draft or pending content must not pass production validation unless the build
explicitly allows it in a future release process.

## Streamlit Cloud

Use these deployment settings:

```text
Repository: NamQuynh/agent_workspace_guidebook
Branch: main
Main file path: app.py
```

Set environment variables in Streamlit Cloud secrets or app settings:

```text
GUIDEBOOK_INSTANCE=mindx_agent_workspace
GUIDEBOOK_ENV=production
```

`requirements.txt` is included for Streamlit Cloud dependency installation.
`pyproject.toml` remains the local development and CI contract.

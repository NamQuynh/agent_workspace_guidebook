# Architecture

## Decision

Use a configurable Streamlit guidebook engine with separated concerns:

```text
Engine Core
  loads, validates, resolves, and renders

Program Pack
  owns journey, stages, steps, gates, and content

Brand Pack
  owns presentation tokens and human-readable brand guidance
```

## Repository Layers

```text
engine/
  settings.py
  loaders/
  validation/
  navigation/
  rendering/
  theme/

core_contracts/
  schemas/
  pattern_registry.yaml

instances/<instance_id>/
  config/
  brand/
  content/
```

## Runtime Selection

Production uses one instance:

```text
GUIDEBOOK_INSTANCE=mindx_agent_workspace
```

If the variable is missing in production, the app should fail with a clear
configuration message. Local QA may use a selector in a later branch.

## Dependency Rule

Reusable engine modules must not import instance-specific constants. Instance
facts flow into the engine through validated data structures only.

## Parse-First Boundary

Unknown data from YAML, Markdown frontmatter, environment variables, and asset
paths must be parsed before rendering. Rendering code should receive resolved
objects rather than raw dictionaries when the engine layer is implemented.

## Brand Boundary

Brand Packs can change:

- colors
- fonts and fallbacks
- layout density
- logo paths
- component visual variants
- public brand notes

Brand Packs cannot change:

- navigation logic
- required quality criteria
- content IDs
- validation rules
- accessibility minimums
- data collection behavior
- executable JavaScript or remote CSS loading

## Public Deployment Constraints

Because the MVP is public on Streamlit Cloud, private source PDFs and private
business data must not be committed. The MindX brand PDF is converted into a
small Markdown/YAML derivative that contains only usable public-facing design
tokens and implementation guidance.

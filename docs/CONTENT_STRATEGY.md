# Content Strategy

## First Instance

The first instance is `mindx_agent_workspace`.

It teaches a general method for building an agent workspace and uses one
example thread:

> An agent supports weekly internal Business Intelligence reporting operations.

The example is illustrative. It must not imply access to real internal BI data.

## Guidebook Journey

The MVP covers six stages:

1. Define the operating mission.
2. Map the BI reporting context.
3. Design the agent workspace.
4. Build operating assets.
5. Validate the weekly run.
6. Operate and improve.

## Step Pattern

Each step should expose:

- Why it matters.
- Objective.
- Input.
- Process.
- Output.
- Owner and reviewer.
- Quality gate.
- Good-vs-weak example.
- Prompt or template support when useful.
- Next step.

## Translation Policy

Write Vietnamese first. Use short English labels only when they help the user
recognize a standard tool concept.

Good:

- "Không gian làm việc Agent (Agent Workspace)"
- "Quy trình vận hành chuẩn (SOP)"
- "Kiểm tra chất lượng (QA)"

Avoid:

- Full English paragraphs.
- Decorative bilingual duplication.
- Technical terms without a Vietnamese explanation.

## Content Status

Use these statuses:

- `draft`: still being written.
- `review`: ready for product review.
- `active`: approved for local/demo rendering.
- `pending_content`: intentional placeholder awaiting supplied content.
- `deprecated`: retained for traceability but not active.

Production mode must reject draft and pending content.

# Product Contract

## Problem Statement

Teams need a practical guide for turning a business operating need into an
agent workspace that can be built safely in their own tools. They need a clear
method, staged decisions, templates, quality checks, and examples without
placing private context inside the public guidebook.

## Product Goal

Create a public Streamlit guidebook that teaches users how to design an agent
workspace. The first example is an agent that supports weekly internal Business
Intelligence reporting operations.

## Success Criteria

1. A new guidebook instance can be created through Program Pack and Brand Pack
   files without editing Engine Core.
2. The MindX brand can be updated by changing brand Markdown/YAML, not runtime
   behavior.
3. The BI weekly reporting example covers every guidebook stage.
4. Invalid content fails before rendering.
5. Public deployment exposes no private source PDFs, internal reports, API
   secrets, or user-submitted data.
6. The app can run on Streamlit Cloud from GitHub.

## In Scope

- Program overview.
- Stage pages.
- Step workspaces.
- Quality gates.
- OIPO blocks: Objective, Input, Process, Output.
- Prompt cards.
- Good-vs-weak examples.
- Static downloadable templates in later content branches.
- Brand token resolution.
- Schema and reference validation.

## Out of Scope

- Authentication.
- Database or user accounts.
- Uploads.
- Analytics containing user content.
- API integration with Google, BI systems, LLM providers, or internal tools.
- Real report generation.
- Automated scoring of real user submissions.
- Multi-tenant SaaS behavior.

## Primary Audience

- Business owners who need to define an agent workspace.
- Operators who will maintain a recurring agent-supported workflow.
- Builders using tools such as custom GPTs or Google Antigravity.
- Reviewers who need a simple quality and safety checklist.

## Language Model

Vietnamese is the main language. English terms should be used only when they are
widely recognized product vocabulary, for example Agent Workspace, BI, SOP, QA,
handoff, prompt, and workflow.

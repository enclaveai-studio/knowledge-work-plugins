---
name: cowork-engineering
description: Streamline engineering workflows — standups, code review, architecture decisions, incident response, and technical documentation. Works with your existing tools or standalone. Use when the user asks for engineering-style knowledge work, role workflows, operating playbooks, or plugin-derived processes from Anthropic knowledge-work plugins.
metadata:
  short-description: Streamline engineering workflows — standups, code review, architecture decisions, incident
---

# Engineering

This skill adapts a Claude Cowork knowledge-work plugin for Codex.
Use it as domain guidance, not as a separate agent runtime.

## Workflow

1. Identify which bundled workflow or command matches the user's request.
2. Read only the relevant reference file before acting.
3. Use available Codex tools and connected MCP apps where they exist in the current session.
4. If a referenced Claude connector is unavailable in Codex, ask for pasted context or use repo/local context instead.
5. Preserve the original workflow's output shape when it is useful, but adapt wording and actions to Codex conventions.

## Source Plugin

- Name: `engineering`
- Version: `1.2.0`
- Description: Streamline engineering workflows — standups, code review, architecture decisions, incident response, and technical documentation. Works with your existing tools or standalone.

## Bundled Workflows

- `architecture`: Create or evaluate an architecture decision record (ADR). Use when choosing between technologies (e.g., Kafka vs SQS), documenting a design decision with trade-offs and consequences, reviewing a system design proposal, or designing a new component from requirements and constraints. Read `references/skills/architecture/SKILL.md` when this workflow is relevant.
- `code-review`: Review code changes for security, performance, and correctness. Trigger with a PR URL or diff, "review this before I merge", "is this code safe?", or when checking a change for N+1 queries, injection risks, missing edge cases, or error handling gaps. Read `references/skills/code-review/SKILL.md` when this workflow is relevant.
- `debug`: Structured debugging session — reproduce, isolate, diagnose, and fix. Trigger with an error message or stack trace, "this works in staging but not prod", "something broke after the deploy", or when behavior diverges from expected and the cause isn't obvious. Read `references/skills/debug/SKILL.md` when this workflow is relevant.
- `deploy-checklist`: Pre-deployment verification checklist. Use when about to ship a release, deploying a change with database migrations or feature flags, verifying CI status and approvals before going to production, or documenting rollback triggers ahead of time. Read `references/skills/deploy-checklist/SKILL.md` when this workflow is relevant.
- `documentation`: Write and maintain technical documentation. Trigger with "write docs for", "document this", "create a README", "write a runbook", "onboarding guide", or when the user needs help with any form of technical writing — API docs, architecture docs, or operational runbooks. Read `references/skills/documentation/SKILL.md` when this workflow is relevant.
- `incident-response`: Run an incident response workflow — triage, communicate, and write postmortem. Trigger with "we have an incident", "production is down", an alert that needs severity assessment, a status update mid-incident, or when writing a blameless postmortem after resolution. Read `references/skills/incident-response/SKILL.md` when this workflow is relevant.
- `standup`: Generate a standup update from recent activity. Use when preparing for daily standup, summarizing yesterday's commits and PRs and ticket moves, formatting work into yesterday/today/blockers, or structuring a few rough notes into a shareable update. Read `references/skills/standup/SKILL.md` when this workflow is relevant.
- `system-design`: Design systems, services, and architectures. Trigger with "design a system for", "how should we architect", "system design for", "what's the right architecture for", or when the user needs help with API design, data modeling, or service boundaries. Read `references/skills/system-design/SKILL.md` when this workflow is relevant.
- `tech-debt`: Identify, categorize, and prioritize technical debt. Trigger with "tech debt", "technical debt audit", "what should we refactor", "code health", or when the user asks about code quality, refactoring priorities, or maintenance backlog. Read `references/skills/tech-debt/SKILL.md` when this workflow is relevant.
- `testing-strategy`: Design test strategies and test plans. Trigger with "how should we test", "test strategy for", "write tests for", "test plan", "what tests do we need", or when the user needs help with testing approaches, coverage, or test architecture. Read `references/skills/testing-strategy/SKILL.md` when this workflow is relevant.

## Connector Notes

The source plugin declares MCP connectors in `references/mcp.json`.
These are not automatically installed into Codex. Use currently available tools first; otherwise explain the missing connector and request exported or pasted context.

Declared connectors:
- `asana`: http (https://mcp.asana.com/v2/mcp)
- `atlassian`: http (https://mcp.atlassian.com/v1/mcp)
- `datadog`: http (https://mcp.datadoghq.com/api/unstable/mcp-server/mcp)
- `github`: http (https://api.githubcopilot.com/mcp/)
- `gmail`: http (no URL specified)
- `google calendar`: http (no URL specified)
- `linear`: http (https://mcp.linear.app/mcp)
- `notion`: http (https://mcp.notion.com/mcp)
- `pagerduty`: http (https://mcp.pagerduty.com/mcp)
- `slack`: http (https://mcp.slack.com/mcp)

For connector setup and semantics, read `references/CONNECTORS.md` when needed.

## Safety And Adaptation Rules

- Do not claim access to tools, SaaS data, email, calendar, CRM, warehouse, or documents unless the current Codex session actually exposes that access.
- Do not invent account, customer, financial, legal, medical, or HR facts. Ask for source material or clearly label assumptions.
- Keep user data and client data scoped to the active task.
- For external-facing deliverables, separate sourced facts from recommendations.
- For financial, legal, HR, security, healthcare, or regulated content, treat the workflow as analysis support unless the user has provided authoritative policy and approval context.

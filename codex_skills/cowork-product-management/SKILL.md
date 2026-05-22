---
name: cowork-product-management
description: Write feature specs, plan roadmaps, and synthesize user research faster. Keep stakeholders updated and stay ahead of the competitive landscape. Use when the user asks for product-management-style knowledge work, role workflows, operating playbooks, or plugin-derived processes from Anthropic knowledge-work plugins.
metadata:
  short-description: Write feature specs, plan roadmaps, and synthesize user research faster. Keep stakeholders
---

# Product Management

This skill adapts a Claude Cowork knowledge-work plugin for Codex.
Use it as domain guidance, not as a separate agent runtime.

## Workflow

1. Identify which bundled workflow or command matches the user's request.
2. Read only the relevant reference file before acting.
3. Use available Codex tools and connected MCP apps where they exist in the current session.
4. If a referenced Claude connector is unavailable in Codex, ask for pasted context or use repo/local context instead.
5. Preserve the original workflow's output shape when it is useful, but adapt wording and actions to Codex conventions.

## Source Plugin

- Name: `product-management`
- Version: `1.2.0`
- Description: Write feature specs, plan roadmaps, and synthesize user research faster. Keep stakeholders updated and stay ahead of the competitive landscape.

## Bundled Workflows

- `competitive-brief`: Create a competitive analysis brief for one or more competitors or a feature area. Use when informing product strategy or feature prioritization, building sales battle cards, prepping board or investor materials, or deciding where to differentiate vs. achieve parity. Read `references/skills/competitive-brief/SKILL.md` when this workflow is relevant.
- `metrics-review`: Review and analyze product metrics with trend analysis and actionable insights. Use when running a weekly, monthly, or quarterly metrics review, investigating a sudden spike or drop, comparing performance against targets, or turning raw numbers into a scorecard with recommended actions. Read `references/skills/metrics-review/SKILL.md` when this workflow is relevant.
- `product-brainstorming`: Brainstorm product ideas, explore problem spaces, and challenge assumptions as a thinking partner. Use when exploring a new opportunity, generating solutions to a product problem, stress-testing an idea, or when a PM needs to think out loud with a sharp sparring partner before converging on a direction. Read `references/skills/product-brainstorming/SKILL.md` when this workflow is relevant.
- `roadmap-update`: Update, create, or reprioritize your product roadmap. Use when adding a new initiative and deciding what moves to make room, shifting priorities after new information comes in, moving timelines due to a dependency slip, or building a Now/Next/Later view from scratch. Read `references/skills/roadmap-update/SKILL.md` when this workflow is relevant.
- `sprint-planning`: Plan a sprint — scope work, estimate capacity, set goals, and draft a sprint plan. Use when kicking off a new sprint, sizing a backlog against team availability (accounting for PTO and meetings), deciding what's P0 vs. stretch, or handling carryover from the last sprint. Read `references/skills/sprint-planning/SKILL.md` when this workflow is relevant.
- `stakeholder-update`: Generate a stakeholder update tailored to audience and cadence. Use when writing a weekly or monthly status for leadership, announcing a launch, escalating a risk or blocker, or translating the same progress into exec-brief, engineering-detail, or customer-facing versions. Read `references/skills/stakeholder-update/SKILL.md` when this workflow is relevant.
- `synthesize-research`: Synthesize user research from interviews, surveys, and feedback into structured insights. Use when you have a pile of interview notes, survey responses, or support tickets to make sense of, need to extract themes and rank findings by frequency and impact, or want to turn raw feedback into roadmap recommendations. Read `references/skills/synthesize-research/SKILL.md` when this workflow is relevant.
- `write-spec`: Write a feature spec or PRD from a problem statement or feature idea. Use when turning a vague idea or user request into a structured document, scoping a feature with goals and non-goals, defining success metrics and acceptance criteria, or breaking a big ask into a phased spec. Read `references/skills/write-spec/SKILL.md` when this workflow is relevant.

## Bundled Commands

- `brainstorm`: Brainstorm a product idea, problem space, or strategic question with a sharp thinking partner. Read `references/commands/brainstorm.md` when the user asks for this command.

## Connector Notes

The source plugin declares MCP connectors in `references/mcp.json`.
These are not automatically installed into Codex. Use currently available tools first; otherwise explain the missing connector and request exported or pasted context.

Declared connectors:
- `amplitude`: http (https://mcp.amplitude.com/mcp)
- `amplitude-eu`: http (https://mcp.eu.amplitude.com/mcp)
- `asana`: http (https://mcp.asana.com/v2/mcp)
- `atlassian`: http (https://mcp.atlassian.com/v1/mcp)
- `clickup`: http (https://mcp.clickup.com/mcp)
- `figma`: http (https://mcp.figma.com/mcp)
- `fireflies`: http (https://api.fireflies.ai/mcp)
- `gmail`: http (no URL specified)
- `google calendar`: http (no URL specified)
- `intercom`: http (https://mcp.intercom.com/mcp)
- `linear`: http (https://mcp.linear.app/mcp)
- `monday`: http (https://mcp.monday.com/mcp)
- `notion`: http (https://mcp.notion.com/mcp)
- `pendo`: http (https://app.pendo.io/mcp/v0/shttp)
- `similarweb`: http (https://mcp.similarweb.com/mcp)
- `slack`: http (https://mcp.slack.com/mcp)

For connector setup and semantics, read `references/CONNECTORS.md` when needed.

## Safety And Adaptation Rules

- Do not claim access to tools, SaaS data, email, calendar, CRM, warehouse, or documents unless the current Codex session actually exposes that access.
- Do not invent account, customer, financial, legal, medical, or HR facts. Ask for source material or clearly label assumptions.
- Keep user data and client data scoped to the active task.
- For external-facing deliverables, separate sourced facts from recommendations.
- For financial, legal, HR, security, healthcare, or regulated content, treat the workflow as analysis support unless the user has provided authoritative policy and approval context.

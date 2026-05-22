---
name: cowork-design
description: Accelerate design workflows — critique, design system management, UX writing, accessibility audits, research synthesis, and dev handoff. From exploration to pixel-perfect specs. Use when the user asks for design-style knowledge work, role workflows, operating playbooks, or plugin-derived processes from Anthropic knowledge-work plugins.
metadata:
  short-description: Accelerate design workflows — critique, design system management, UX writing, accessibilit
---

# Design

This skill adapts a Claude Cowork knowledge-work plugin for Codex.
Use it as domain guidance, not as a separate agent runtime.

## Workflow

1. Identify which bundled workflow or command matches the user's request.
2. Read only the relevant reference file before acting.
3. Use available Codex tools and connected MCP apps where they exist in the current session.
4. If a referenced Claude connector is unavailable in Codex, ask for pasted context or use repo/local context instead.
5. Preserve the original workflow's output shape when it is useful, but adapt wording and actions to Codex conventions.

## Source Plugin

- Name: `design`
- Version: `1.2.0`
- Description: Accelerate design workflows — critique, design system management, UX writing, accessibility audits, research synthesis, and dev handoff. From exploration to pixel-perfect specs.

## Bundled Workflows

- `accessibility-review`: Run a WCAG 2.1 AA accessibility audit on a design or page. Trigger with "audit accessibility", "check a11y", "is this accessible?", or when reviewing a design for color contrast, keyboard navigation, touch target size, or screen reader behavior before handoff. Read `references/skills/accessibility-review/SKILL.md` when this workflow is relevant.
- `design-critique`: Get structured design feedback on usability, hierarchy, and consistency. Trigger with "review this design", "critique this mockup", "what do you think of this screen?", or when sharing a Figma link or screenshot for feedback at any stage from exploration to final polish. Read `references/skills/design-critique/SKILL.md` when this workflow is relevant.
- `design-handoff`: Generate developer handoff specs from a design. Use when a design is ready for engineering and needs a spec sheet covering layout, design tokens, component props, interaction states, responsive breakpoints, edge cases, and animation details. Read `references/skills/design-handoff/SKILL.md` when this workflow is relevant.
- `design-system`: Audit, document, or extend your design system. Use when checking for naming inconsistencies or hardcoded values across components, writing documentation for a component's variants, states, and accessibility notes, or designing a new pattern that fits the existing system. Read `references/skills/design-system/SKILL.md` when this workflow is relevant.
- `research-synthesis`: Synthesize user research into themes, insights, and recommendations. Use when you have interview transcripts, survey results, usability test notes, support tickets, or NPS responses that need to be distilled into patterns, user segments, and prioritized next steps. Read `references/skills/research-synthesis/SKILL.md` when this workflow is relevant.
- `user-research`: Plan, conduct, and synthesize user research. Trigger with "user research plan", "interview guide", "usability test", "survey design", "research questions", or when the user needs help with any aspect of understanding their users through research. Read `references/skills/user-research/SKILL.md` when this workflow is relevant.
- `ux-copy`: Write or review UX copy — microcopy, error messages, empty states, CTAs. Trigger with "write copy for", "what should this button say?", "review this error message", or when naming a CTA, wording a confirmation dialog, filling an empty state, or writing onboarding text. Read `references/skills/ux-copy/SKILL.md` when this workflow is relevant.

## Connector Notes

The source plugin declares MCP connectors in `references/mcp.json`.
These are not automatically installed into Codex. Use currently available tools first; otherwise explain the missing connector and request exported or pasted context.

Declared connectors:
- `asana`: http (https://mcp.asana.com/v2/mcp)
- `atlassian`: http (https://mcp.atlassian.com/v1/mcp)
- `figma`: http (https://mcp.figma.com/mcp)
- `gmail`: http (no URL specified)
- `google calendar`: http (no URL specified)
- `intercom`: http (https://mcp.intercom.com/mcp)
- `linear`: http (https://mcp.linear.app/mcp)
- `notion`: http (https://mcp.notion.com/mcp)
- `slack`: http (https://mcp.slack.com/mcp)

For connector setup and semantics, read `references/CONNECTORS.md` when needed.

## Safety And Adaptation Rules

- Do not claim access to tools, SaaS data, email, calendar, CRM, warehouse, or documents unless the current Codex session actually exposes that access.
- Do not invent account, customer, financial, legal, medical, or HR facts. Ask for source material or clearly label assumptions.
- Keep user data and client data scoped to the active task.
- For external-facing deliverables, separate sourced facts from recommendations.
- For financial, legal, HR, security, healthcare, or regulated content, treat the workflow as analysis support unless the user has provided authoritative policy and approval context.

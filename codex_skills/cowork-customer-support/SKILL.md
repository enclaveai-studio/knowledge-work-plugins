---
name: cowork-customer-support
description: Triage tickets, draft responses, escalate issues, and build your knowledge base. Research customer context and turn resolved issues into self-service content. Use when the user asks for customer-support-style knowledge work, role workflows, operating playbooks, or plugin-derived processes from Anthropic knowledge-work plugins.
metadata:
  short-description: Triage tickets, draft responses, escalate issues, and build your knowledge base. Research 
---

# Customer Support

This skill adapts a Claude Cowork knowledge-work plugin for Codex.
Use it as domain guidance, not as a separate agent runtime.

## Workflow

1. Identify which bundled workflow or command matches the user's request.
2. Read only the relevant reference file before acting.
3. Use available Codex tools and connected MCP apps where they exist in the current session.
4. If a referenced Claude connector is unavailable in Codex, ask for pasted context or use repo/local context instead.
5. Preserve the original workflow's output shape when it is useful, but adapt wording and actions to Codex conventions.

## Source Plugin

- Name: `customer-support`
- Version: `1.2.0`
- Description: Triage tickets, draft responses, escalate issues, and build your knowledge base. Research customer context and turn resolved issues into self-service content.

## Bundled Workflows

- `customer-escalation`: Package an escalation for engineering, product, or leadership with full context. Use when a bug needs engineering attention beyond normal support, multiple customers report the same issue, a customer is threatening to churn, or an issue has sat unresolved past its SLA. Read `references/skills/customer-escalation/SKILL.md` when this workflow is relevant.
- `customer-research`: Multi-source research on a customer question or topic with source attribution. Use when a customer asks something you need to look up, investigating whether a bug has been reported before, checking what was previously told to a specific account, or gathering background before drafting a response. Read `references/skills/customer-research/SKILL.md` when this workflow is relevant.
- `draft-response`: Draft a professional customer-facing response tailored to the situation and relationship. Use when answering a product question, responding to an escalation or outage, delivering bad news like a delay or won't-fix, declining a feature request, or replying to a billing issue. Read `references/skills/draft-response/SKILL.md` when this workflow is relevant.
- `kb-article`: Draft a knowledge base article from a resolved issue or common question. Use when a ticket resolution is worth documenting for self-service, the same question keeps coming up, a workaround needs to be published, or a known issue should be communicated to customers. Read `references/skills/kb-article/SKILL.md` when this workflow is relevant.
- `ticket-triage`: Triage and prioritize a support ticket or customer issue. Use when a new ticket comes in and needs categorization, assigning P1-P4 priority, deciding which team should handle it, or checking whether it's a duplicate or known issue before routing. Read `references/skills/ticket-triage/SKILL.md` when this workflow is relevant.

## Connector Notes

The source plugin declares MCP connectors in `references/mcp.json`.
These are not automatically installed into Codex. Use currently available tools first; otherwise explain the missing connector and request exported or pasted context.

Declared connectors:
- `atlassian`: http (https://mcp.atlassian.com/v1/mcp)
- `gmail`: http (no URL specified)
- `google calendar`: http (no URL specified)
- `guru`: http (https://mcp.api.getguru.com/mcp)
- `hubspot`: http (https://mcp.hubspot.com/anthropic)
- `intercom`: http (https://mcp.intercom.com/mcp)
- `ms365`: http (https://microsoft365.mcp.claude.com/mcp)
- `notion`: http (https://mcp.notion.com/mcp)
- `slack`: http (https://mcp.slack.com/mcp)

For connector setup and semantics, read `references/CONNECTORS.md` when needed.

## Safety And Adaptation Rules

- Do not claim access to tools, SaaS data, email, calendar, CRM, warehouse, or documents unless the current Codex session actually exposes that access.
- Do not invent account, customer, financial, legal, medical, or HR facts. Ask for source material or clearly label assumptions.
- Keep user data and client data scoped to the active task.
- For external-facing deliverables, separate sourced facts from recommendations.
- For financial, legal, HR, security, healthcare, or regulated content, treat the workflow as analysis support unless the user has provided authoritative policy and approval context.

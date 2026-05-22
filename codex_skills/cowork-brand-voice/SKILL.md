---
name: cowork-brand-voice
description: Brand Voice transforms scattered brand materials into enforceable AI guardrails — automatically. It searches across Notion, Google Drive, Confluence, Gong, Slack, and meeting transcripts to distill your strongest brand signals into a single source of truth, then applies them to every piece of AI-generated content. The more your team creates with Claude, the more consistent your brand becomes. Use when the user asks for brand-voice-style knowledge work, role workflows, operating playbooks, or plugin-derived processes from Anthropic knowledge-work plugins.
metadata:
  short-description: Brand Voice transforms scattered brand materials into enforceable AI guardrails — automati
---

# Brand Voice

This skill adapts a Claude Cowork knowledge-work plugin for Codex.
Use it as domain guidance, not as a separate agent runtime.

## Workflow

1. Identify which bundled workflow or command matches the user's request.
2. Read only the relevant reference file before acting.
3. Use available Codex tools and connected MCP apps where they exist in the current session.
4. If a referenced Claude connector is unavailable in Codex, ask for pasted context or use repo/local context instead.
5. Preserve the original workflow's output shape when it is useful, but adapt wording and actions to Codex conventions.

## Source Plugin

- Name: `brand-voice`
- Version: `1.0.0`
- Description: Brand Voice transforms scattered brand materials into enforceable AI guardrails — automatically. It searches across Notion, Google Drive, Confluence, Gong, Slack, and meeting transcripts to distill your strongest brand signals into a single source of truth, then applies them to every piece of AI-generated content. The more your team creates with Claude, the more consistent your brand becomes.

## Bundled Workflows

- `brand-voice-enforcement`: >. Read `references/skills/brand-voice-enforcement/SKILL.md` when this workflow is relevant.
- `discover-brand`: >. Read `references/skills/discover-brand/SKILL.md` when this workflow is relevant.
- `guideline-generation`: >. Read `references/skills/guideline-generation/SKILL.md` when this workflow is relevant.

## Bundled Commands

- `discover-brand`: Search connected platforms for brand materials and produce a discovery report. Read `references/commands/discover-brand.md` when the user asks for this command.
- `enforce-voice`: Apply brand guidelines to content creation. Read `references/commands/enforce-voice.md` when the user asks for this command.
- `generate-guidelines`: Generate brand voice guidelines from documents, transcripts, discovery reports, or any combination. Read `references/commands/generate-guidelines.md` when the user asks for this command.

## Connector Notes

The source plugin declares MCP connectors in `references/mcp.json`.
These are not automatically installed into Codex. Use currently available tools first; otherwise explain the missing connector and request exported or pasted context.

Declared connectors:
- `atlassian`: http (https://mcp.atlassian.com/v1/mcp)
- `box`: http (https://mcp.box.com)
- `figma`: http (https://mcp.figma.com/mcp)
- `gong`: http (https://mcp.gong.io/mcp)
- `granola`: http (https://mcp.granola.ai/mcp)
- `microsoft-365`: http (https://microsoft365.mcp.claude.com/mcp)
- `notion`: http (https://mcp.notion.com/mcp)

## Safety And Adaptation Rules

- Do not claim access to tools, SaaS data, email, calendar, CRM, warehouse, or documents unless the current Codex session actually exposes that access.
- Do not invent account, customer, financial, legal, medical, or HR facts. Ask for source material or clearly label assumptions.
- Keep user data and client data scoped to the active task.
- For external-facing deliverables, separate sourced facts from recommendations.
- For financial, legal, HR, security, healthcare, or regulated content, treat the workflow as analysis support unless the user has provided authoritative policy and approval context.

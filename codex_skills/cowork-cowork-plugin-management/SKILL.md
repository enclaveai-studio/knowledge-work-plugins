---
name: cowork-cowork-plugin-management
description: Create, customize, and manage plugins tailored to your organization's tools and workflows. Configure MCP servers, adjust plugin behavior, and adapt templates to match how your team works. Use when the user asks for cowork-plugin-management-style knowledge work, role workflows, operating playbooks, or plugin-derived processes from Anthropic knowledge-work plugins.
metadata:
  short-description: Create, customize, and manage plugins tailored to your organization's tools and workflows.
---

# Cowork Plugin Management

This skill adapts a Claude Cowork knowledge-work plugin for Codex.
Use it as domain guidance, not as a separate agent runtime.

## Workflow

1. Identify which bundled workflow or command matches the user's request.
2. Read only the relevant reference file before acting.
3. Use available Codex tools and connected MCP apps where they exist in the current session.
4. If a referenced Claude connector is unavailable in Codex, ask for pasted context or use repo/local context instead.
5. Preserve the original workflow's output shape when it is useful, but adapt wording and actions to Codex conventions.

## Source Plugin

- Name: `cowork-plugin-management`
- Version: `0.2.2`
- Description: Create, customize, and manage plugins tailored to your organization's tools and workflows. Configure MCP servers, adjust plugin behavior, and adapt templates to match how your team works.

## Bundled Workflows

- `cowork-plugin-customizer`: >. Read `references/skills/cowork-plugin-customizer/SKILL.md` when this workflow is relevant.
- `create-cowork-plugin`: >. Read `references/skills/create-cowork-plugin/SKILL.md` when this workflow is relevant.

## Safety And Adaptation Rules

- Do not claim access to tools, SaaS data, email, calendar, CRM, warehouse, or documents unless the current Codex session actually exposes that access.
- Do not invent account, customer, financial, legal, medical, or HR facts. Ask for source material or clearly label assumptions.
- Keep user data and client data scoped to the active task.
- For external-facing deliverables, separate sourced facts from recommendations.
- For financial, legal, HR, security, healthcare, or regulated content, treat the workflow as analysis support unless the user has provided authoritative policy and approval context.

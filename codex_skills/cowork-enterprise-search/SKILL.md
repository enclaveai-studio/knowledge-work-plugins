---
name: cowork-enterprise-search
description: Search across all of your company's tools in one place. Find anything across email, chat, documents, and wikis without switching between apps. Use when the user asks for enterprise-search-style knowledge work, role workflows, operating playbooks, or plugin-derived processes from Anthropic knowledge-work plugins.
metadata:
  short-description: Search across all of your company's tools in one place. Find anything across email, chat, 
---

# Enterprise Search

This skill adapts a Claude Cowork knowledge-work plugin for Codex.
Use it as domain guidance, not as a separate agent runtime.

## Workflow

1. Identify which bundled workflow or command matches the user's request.
2. Read only the relevant reference file before acting.
3. Use available Codex tools and connected MCP apps where they exist in the current session.
4. If a referenced Claude connector is unavailable in Codex, ask for pasted context or use repo/local context instead.
5. Preserve the original workflow's output shape when it is useful, but adapt wording and actions to Codex conventions.

## Source Plugin

- Name: `enterprise-search`
- Version: `1.2.0`
- Description: Search across all of your company's tools in one place. Find anything across email, chat, documents, and wikis without switching between apps.

## Bundled Workflows

- `digest`: Generate a daily or weekly digest of activity across all connected sources. Use when catching up after time away, starting the day and wanting a summary of mentions and action items, or reviewing a week's decisions and document updates grouped by project. Read `references/skills/digest/SKILL.md` when this workflow is relevant.
- `knowledge-synthesis`: Combines search results from multiple sources into coherent, deduplicated answers with source attribution. Handles confidence scoring based on freshness and authority, and summarizes large result sets effectively. Read `references/skills/knowledge-synthesis/SKILL.md` when this workflow is relevant.
- `search`: Search across all connected sources in one query. Trigger with "find that doc about...", "what did we decide on...", "where was the conversation about...", or when looking for a decision, document, or discussion that could live in chat, email, cloud storage, or a project tracker. Read `references/skills/search/SKILL.md` when this workflow is relevant.
- `search-strategy`: Query decomposition and multi-source search orchestration. Breaks natural language questions into targeted searches per source, translates queries into source-specific syntax, ranks results by relevance, and handles ambiguity and fallback strategies. Read `references/skills/search-strategy/SKILL.md` when this workflow is relevant.
- `source-management`: Manages connected MCP sources for enterprise search. Detects available sources, guides users to connect new ones, handles source priority ordering, and manages rate limiting awareness. Read `references/skills/source-management/SKILL.md` when this workflow is relevant.

## Connector Notes

The source plugin declares MCP connectors in `references/mcp.json`.
These are not automatically installed into Codex. Use currently available tools first; otherwise explain the missing connector and request exported or pasted context.

Declared connectors:
- `asana`: http (https://mcp.asana.com/v2/mcp)
- `atlassian`: http (https://mcp.atlassian.com/v1/mcp)
- `gmail`: http (no URL specified)
- `google calendar`: http (no URL specified)
- `guru`: http (https://mcp.api.getguru.com/mcp)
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

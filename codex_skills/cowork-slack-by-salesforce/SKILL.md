---
name: cowork-slack-by-salesforce
description: Official Slack MCP server for interactive and collaborative workflows. Surface insights, draft messages, and engage teams directly within Slack from Claude Cowork. Use when the user asks for slack-by-salesforce-style knowledge work, role workflows, operating playbooks, or plugin-derived processes from Anthropic knowledge-work plugins.
metadata:
  short-description: Official Slack MCP server for interactive and collaborative workflows. Surface insights, d
---

# Slack By Salesforce

This skill adapts a Claude Cowork knowledge-work plugin for Codex.
Use it as domain guidance, not as a separate agent runtime.

## Workflow

1. Identify which bundled workflow or command matches the user's request.
2. Read only the relevant reference file before acting.
3. Use available Codex tools and connected MCP apps where they exist in the current session.
4. If a referenced Claude connector is unavailable in Codex, ask for pasted context or use repo/local context instead.
5. Preserve the original workflow's output shape when it is useful, but adapt wording and actions to Codex conventions.

## Source Plugin

- Name: `slack-by-salesforce`
- Version: `1.0.0`
- Description: Official Slack MCP server for interactive and collaborative workflows. Surface insights, draft messages, and engage teams directly within Slack from Claude Cowork.

## Bundled Workflows

- `slack-messaging`: Guidance for composing well-formatted, effective Slack messages using mrkdwn syntax. Read `references/skills/slack-messaging/SKILL.md` when this workflow is relevant.
- `slack-search`: Guidance for effectively searching Slack to find messages, files, channels, and people. Read `references/skills/slack-search/SKILL.md` when this workflow is relevant.

## Bundled Commands

- `channel-digest`: Get a digest of recent activity across multiple Slack channels. Read `references/commands/channel-digest.md` when the user asks for this command.
- `draft-announcement`: Draft a well-formatted Slack announcement and save it as a draft. Read `references/commands/draft-announcement.md` when the user asks for this command.
- `find-discussions`: Find discussions about a specific topic across Slack channels. Read `references/commands/find-discussions.md` when the user asks for this command.
- `standup`: Generate a standup update based on your recent Slack activity. Read `references/commands/standup.md` when the user asks for this command.
- `summarize-channel`: Summarize recent activity in a Slack channel. Read `references/commands/summarize-channel.md` when the user asks for this command.

## Connector Notes

The source plugin declares MCP connectors in `references/mcp.json`.
These are not automatically installed into Codex. Use currently available tools first; otherwise explain the missing connector and request exported or pasted context.

Declared connectors:
- `slack`: http (https://mcp.slack.com/mcp)

## Safety And Adaptation Rules

- Do not claim access to tools, SaaS data, email, calendar, CRM, warehouse, or documents unless the current Codex session actually exposes that access.
- Do not invent account, customer, financial, legal, medical, or HR facts. Ask for source material or clearly label assumptions.
- Keep user data and client data scoped to the active task.
- For external-facing deliverables, separate sourced facts from recommendations.
- For financial, legal, HR, security, healthcare, or regulated content, treat the workflow as analysis support unless the user has provided authoritative policy and approval context.

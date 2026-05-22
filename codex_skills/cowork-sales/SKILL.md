---
name: cowork-sales
description: Prospect, craft outreach, and build deal strategy faster. Prep for calls, manage your pipeline, and write personalized messaging that moves deals forward. Use when the user asks for sales-style knowledge work, role workflows, operating playbooks, or plugin-derived processes from Anthropic knowledge-work plugins.
metadata:
  short-description: Prospect, craft outreach, and build deal strategy faster. Prep for calls, manage your pipe
---

# Sales

This skill adapts a Claude Cowork knowledge-work plugin for Codex.
Use it as domain guidance, not as a separate agent runtime.

## Workflow

1. Identify which bundled workflow or command matches the user's request.
2. Read only the relevant reference file before acting.
3. Use available Codex tools and connected MCP apps where they exist in the current session.
4. If a referenced Claude connector is unavailable in Codex, ask for pasted context or use repo/local context instead.
5. Preserve the original workflow's output shape when it is useful, but adapt wording and actions to Codex conventions.

## Source Plugin

- Name: `sales`
- Version: `1.2.0`
- Description: Prospect, craft outreach, and build deal strategy faster. Prep for calls, manage your pipeline, and write personalized messaging that moves deals forward.

## Bundled Workflows

- `account-research`: Research a company or person and get actionable sales intel. Works standalone with web search, supercharged when you connect enrichment tools or your CRM. Trigger with "research [company]", "look up [person]", "intel on [prospect]", "who is [name] at [company]", or "tell me about [company]". Read `references/skills/account-research/SKILL.md` when this workflow is relevant.
- `call-prep`: Prepare for a sales call with account context, attendee research, and suggested agenda. Works standalone with user input and web research, supercharged when you connect your CRM, email, chat, or transcripts. Trigger with "prep me for my call with [company]", "I'm meeting with [company] prep me", "call prep [company]", or "get me ready for [meeting]". Read `references/skills/call-prep/SKILL.md` when this workflow is relevant.
- `call-summary`: Process call notes or a transcript — extract action items, draft follow-up email, generate internal summary. Use when pasting rough notes or a transcript after a discovery, demo, or negotiation call, drafting a customer follow-up, logging the activity for your CRM, or capturing objections and next steps for your team. Read `references/skills/call-summary/SKILL.md` when this workflow is relevant.
- `competitive-intelligence`: Research your competitors and build an interactive battlecard. Outputs an HTML artifact with clickable competitor cards and a comparison matrix. Trigger with "competitive intel", "research competitors", "how do we compare to [competitor]", "battlecard for [competitor]", or "what's new with [competitor]". Read `references/skills/competitive-intelligence/SKILL.md` when this workflow is relevant.
- `create-an-asset`: Generate tailored sales assets (landing pages, decks, one-pagers, workflow demos) from your deal context. Describe your prospect, audience, and goal — get a polished, branded asset ready to share with customers. Read `references/skills/create-an-asset/SKILL.md` when this workflow is relevant.
- `daily-briefing`: Start your day with a prioritized sales briefing. Works standalone when you tell me your meetings and priorities, supercharged when you connect your calendar, CRM, and email. Trigger with "morning briefing", "daily brief", "what's on my plate today", "prep my day", or "start my day". Read `references/skills/daily-briefing/SKILL.md` when this workflow is relevant.
- `draft-outreach`: Research a prospect then draft personalized outreach. Uses web research by default, supercharged with enrichment and CRM. Trigger with "draft outreach to [person/company]", "write cold email to [prospect]", "reach out to [name]". Read `references/skills/draft-outreach/SKILL.md` when this workflow is relevant.
- `forecast`: Generate a weighted sales forecast with best/likely/worst scenarios, commit vs. upside breakdown, and gap analysis. Use when preparing a quarterly forecast call, assessing gap-to-quota from a pipeline CSV, deciding which deals to commit vs. call upside, or checking pipeline coverage against your number. Read `references/skills/forecast/SKILL.md` when this workflow is relevant.
- `pipeline-review`: Analyze pipeline health — prioritize deals, flag risks, get a weekly action plan. Use when running a weekly pipeline review, deciding which deals to focus on this week, spotting stale or stuck opportunities, auditing for hygiene issues like bad close dates, or identifying single-threaded deals. Read `references/skills/pipeline-review/SKILL.md` when this workflow is relevant.

## Connector Notes

The source plugin declares MCP connectors in `references/mcp.json`.
These are not automatically installed into Codex. Use currently available tools first; otherwise explain the missing connector and request exported or pasted context.

Declared connectors:
- `apollo`: http (https://mcp.apollo.io/mcp)
- `atlassian`: http (https://mcp.atlassian.com/v1/mcp)
- `clay`: http (https://api.clay.com/v3/mcp)
- `close`: http (https://mcp.close.com/mcp)
- `fireflies`: http (https://api.fireflies.ai/mcp)
- `gmail`: http (no URL specified)
- `google calendar`: http (no URL specified)
- `hubspot`: http (https://mcp.hubspot.com/anthropic)
- `ms365`: http (https://microsoft365.mcp.claude.com/mcp)
- `notion`: http (https://mcp.notion.com/mcp)
- `outreach`: http (https://api.outreach.io/mcp/)
- `similarweb`: http (https://mcp.similarweb.com/mcp)
- `slack`: http (https://mcp.slack.com/mcp)
- `zoominfo`: http (https://mcp.zoominfo.com/mcp)

For connector setup and semantics, read `references/CONNECTORS.md` when needed.

## Safety And Adaptation Rules

- Do not claim access to tools, SaaS data, email, calendar, CRM, warehouse, or documents unless the current Codex session actually exposes that access.
- Do not invent account, customer, financial, legal, medical, or HR facts. Ask for source material or clearly label assumptions.
- Keep user data and client data scoped to the active task.
- For external-facing deliverables, separate sourced facts from recommendations.
- For financial, legal, HR, security, healthcare, or regulated content, treat the workflow as analysis support unless the user has provided authoritative policy and approval context.

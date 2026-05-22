---
name: cowork-marketing
description: Create content, plan campaigns, and analyze performance across marketing channels. Maintain brand voice consistency, track competitors, and report on what's working. Use when the user asks for marketing-style knowledge work, role workflows, operating playbooks, or plugin-derived processes from Anthropic knowledge-work plugins.
metadata:
  short-description: Create content, plan campaigns, and analyze performance across marketing channels. Maintai
---

# Marketing

This skill adapts a Claude Cowork knowledge-work plugin for Codex.
Use it as domain guidance, not as a separate agent runtime.

## Workflow

1. Identify which bundled workflow or command matches the user's request.
2. Read only the relevant reference file before acting.
3. Use available Codex tools and connected MCP apps where they exist in the current session.
4. If a referenced Claude connector is unavailable in Codex, ask for pasted context or use repo/local context instead.
5. Preserve the original workflow's output shape when it is useful, but adapt wording and actions to Codex conventions.

## Source Plugin

- Name: `marketing`
- Version: `1.2.0`
- Description: Create content, plan campaigns, and analyze performance across marketing channels. Maintain brand voice consistency, track competitors, and report on what's working.

## Bundled Workflows

- `brand-review`: Review content against your brand voice, style guide, and messaging pillars, flagging deviations by severity with specific before/after fixes. Use when checking a draft before it ships, when auditing copy for voice consistency and terminology, or when screening for unsubstantiated claims, missing disclaimers, and other legal flags. Read `references/skills/brand-review/SKILL.md` when this workflow is relevant.
- `campaign-plan`: Generate a full campaign brief with objectives, audience, messaging, channel strategy, content calendar, and success metrics. Use when planning a product launch, lead-gen push, or awareness campaign, when you need a week-by-week content calendar with dependencies, or when translating a marketing goal into a structured, executable plan. Read `references/skills/campaign-plan/SKILL.md` when this workflow is relevant.
- `competitive-brief`: Research competitors and generate a positioning and messaging comparison with content gaps, opportunities, and threats. Use when building sales battlecards, when finding positioning gaps and messaging angles competitors haven't claimed, or when a competitor makes a move and you need to assess the impact. Read `references/skills/competitive-brief/SKILL.md` when this workflow is relevant.
- `content-creation`: Draft marketing content across channels — blog posts, social media, email newsletters, landing pages, press releases, and case studies. Use when writing any marketing content, when you need channel-specific formatting, SEO-optimized copy, headline options, or calls to action. Read `references/skills/content-creation/SKILL.md` when this workflow is relevant.
- `draft-content`: Draft blog posts, social media, email newsletters, landing pages, press releases, and case studies with channel-specific formatting and SEO recommendations. Use when writing any marketing content, when you need headline or subject line options, or when adapting a message for a specific platform, audience, and brand voice. Read `references/skills/draft-content/SKILL.md` when this workflow is relevant.
- `email-sequence`: Design and draft multi-email sequences with full copy, timing, branching logic, exit conditions, and performance benchmarks. Use when building onboarding, lead nurture, re-engagement, win-back, or product launch flows, when you need a complete drip campaign with A/B test suggestions, or when mapping a sequence end-to-end with a flow diagram. Read `references/skills/email-sequence/SKILL.md` when this workflow is relevant.
- `performance-report`: Build a marketing performance report with key metrics, trend analysis, wins and misses, and prioritized optimization recommendations. Use when wrapping a campaign, when preparing weekly, monthly, or quarterly channel summaries for stakeholders, or when you need data translated into an executive summary with next-period priorities. Read `references/skills/performance-report/SKILL.md` when this workflow is relevant.
- `seo-audit`: Run a comprehensive SEO audit — keyword research, on-page analysis, content gaps, technical checks, and competitor comparison. Use when assessing a site's SEO health, when finding keyword opportunities and content gaps competitors own, or when you need a prioritized action plan split into quick wins and strategic investments. Read `references/skills/seo-audit/SKILL.md` when this workflow is relevant.

## Connector Notes

The source plugin declares MCP connectors in `references/mcp.json`.
These are not automatically installed into Codex. Use currently available tools first; otherwise explain the missing connector and request exported or pasted context.

Declared connectors:
- `ahrefs`: http (https://api.ahrefs.com/mcp/mcp)
- `amplitude`: http (https://mcp.amplitude.com/mcp)
- `amplitude-eu`: http (https://mcp.eu.amplitude.com/mcp)
- `canva`: http (https://mcp.canva.com/mcp)
- `figma`: http (https://mcp.figma.com/mcp)
- `gmail`: http (no URL specified)
- `google calendar`: http (no URL specified)
- `hubspot`: http (https://mcp.hubspot.com/anthropic)
- `klaviyo`: http (https://mcp.klaviyo.com/mcp)
- `notion`: http (https://mcp.notion.com/mcp)
- `similarweb`: http (https://mcp.similarweb.com)
- `slack`: http (https://mcp.slack.com/mcp)
- `supermetrics`: http (https://mcp.supermetrics.com/mcp)

For connector setup and semantics, read `references/CONNECTORS.md` when needed.

## Safety And Adaptation Rules

- Do not claim access to tools, SaaS data, email, calendar, CRM, warehouse, or documents unless the current Codex session actually exposes that access.
- Do not invent account, customer, financial, legal, medical, or HR facts. Ask for source material or clearly label assumptions.
- Keep user data and client data scoped to the active task.
- For external-facing deliverables, separate sourced facts from recommendations.
- For financial, legal, HR, security, healthcare, or regulated content, treat the workflow as analysis support unless the user has provided authoritative policy and approval context.

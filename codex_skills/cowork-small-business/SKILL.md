---
name: cowork-small-business
description: Pre-built small business workflows (including payroll planning, month-end close, weekly briefs, and growth campaigns) using your QuickBooks, PayPal, HubSpot, Docusign, Gsuite, O365, Canva, and other connected tools. You approve every step that touches money or customers. Use when the user asks for small-business-style knowledge work, role workflows, operating playbooks, or plugin-derived processes from Anthropic knowledge-work plugins.
metadata:
  short-description: Pre-built small business workflows (including payroll planning, month-end close, weekly br
---

# Small Business

This skill adapts a Claude Cowork knowledge-work plugin for Codex.
Use it as domain guidance, not as a separate agent runtime.

## Workflow

1. Identify which bundled workflow or command matches the user's request.
2. Read only the relevant reference file before acting.
3. Use available Codex tools and connected MCP apps where they exist in the current session.
4. If a referenced Claude connector is unavailable in Codex, ask for pasted context or use repo/local context instead.
5. Preserve the original workflow's output shape when it is useful, but adapt wording and actions to Codex conventions.

## Source Plugin

- Name: `small-business`
- Version: `0.2.1`
- Description: Pre-built small business workflows (including payroll planning, month-end close, weekly briefs, and growth campaigns) using your QuickBooks, PayPal, HubSpot, Docusign, Gsuite, O365, Canva, and other connected tools. You approve every step that touches money or customers.

## Bundled Workflows

- `business-pulse`: >. Read `references/skills/business-pulse/SKILL.md` when this workflow is relevant.
- `call-list`: Ranks the top-5 leads most worth calling today, supplies talking points from email history, blocks time on the calendar, and drafts follow-up messages. Accepts optional count and date arguments. Read `references/skills/call-list/SKILL.md` when this workflow is relevant.
- `canva-creator`: >. Read `references/skills/canva-creator/SKILL.md` when this workflow is relevant.
- `cash-flow-snapshot`: >. Read `references/skills/cash-flow-snapshot/SKILL.md` when this workflow is relevant.
- `close-month`: Closes the month — reconciles QB vs payment processors, flags gaps, writes P&L narrative, exports close packet. Accepts optional month and save-to arguments. Read `references/skills/close-month/SKILL.md` when this workflow is relevant.
- `content-strategy`: >. Read `references/skills/content-strategy/SKILL.md` when this workflow is relevant.
- `contract-review`: >. Read `references/skills/contract-review/SKILL.md` when this workflow is relevant.
- `crm-cleanup`: Scans HubSpot for stale deals, duplicate contacts, and missing fields, then fixes what the owner approves. Accepts optional scope argument for deals, contacts, or all. Read `references/skills/crm-cleanup/SKILL.md` when this workflow is relevant.
- `crm-maintenance`: >. Read `references/skills/crm-maintenance/SKILL.md` when this workflow is relevant.
- `customer-pulse`: >. Read `references/skills/customer-pulse/SKILL.md` when this workflow is relevant.
- `customer-pulse-check`: Synthesizes themes from PayPal disputes, HubSpot tickets, and review exports into a top-3 fixable issues list with drafted response templates. Accepts optional since-date argument. Read `references/skills/customer-pulse-check/SKILL.md` when this workflow is relevant.
- `friday-brief`: Delivers the Friday end-of-week pulse — revenue vs prior week, top sellers, wins and watches. Accepts optional lookback window of 7 or 14 days. Read `references/skills/friday-brief/SKILL.md` when this workflow is relevant.
- `handle-complaint`: Handles an incoming customer complaint end-to-end — pulls context, drafts a response, and suggests an operational fix. Accepts optional email or ticket ID argument. Read `references/skills/handle-complaint/SKILL.md` when this workflow is relevant.
- `invoice-chase`: >. Read `references/skills/invoice-chase/SKILL.md` when this workflow is relevant.
- `job-post-builder`: >. Read `references/skills/job-post-builder/SKILL.md` when this workflow is relevant.
- `lead-triage`: >. Read `references/skills/lead-triage/SKILL.md` when this workflow is relevant.
- `margin-analyzer`: >. Read `references/skills/margin-analyzer/SKILL.md` when this workflow is relevant.
- `monday-brief`: Generates a one-page Monday morning briefing — cash, sales, pipeline, week ahead, top three to-dos. Accepts optional post destination and save-to arguments. Read `references/skills/monday-brief/SKILL.md` when this workflow is relevant.
- `month-end-prep`: >. Read `references/skills/month-end-prep/SKILL.md` when this workflow is relevant.
- `month-heads-up`: Runs on the 25th — shows the next 30-day cash-flow outlook and flags anything that needs attention before month-end. Accepts optional 30 or 60 day horizon. Read `references/skills/month-heads-up/SKILL.md` when this workflow is relevant.
- `plan-payroll`: Forecasts cash, ranks overdue invoices, and stages PayPal reminders so the owner can confidently run payroll. Accepts optional horizon and payroll-date arguments. Read `references/skills/plan-payroll/SKILL.md` when this workflow is relevant.
- `price-check`: Produces a margin-by-product table and three pricing-scenario data views so the owner can see the full financial picture before making a pricing decision. Accepts optional product name argument. Read `references/skills/price-check/SKILL.md` when this workflow is relevant.
- `quarterly-review`: Generates a full QBR narrative — revenue trend, margin trend, customer health, top opportunities and risks — as a presentation-ready PDF or deck. Accepts optional quarter and save-to arguments. Read `references/skills/quarterly-review/SKILL.md` when this workflow is relevant.
- `review-contract`: Reviews a contract in plain English, surfaces red flags with severity ratings, and produces a marked-up docx/PDF with suggested redlines. Accepts optional file path or DocuSign envelope ID. Read `references/skills/review-contract/SKILL.md` when this workflow is relevant.
- `run-campaign`: Runs an end-to-end marketing campaign — sales analysis, content brief, Canva assets, HubSpot send. Accepts optional lookback and channel arguments. Read `references/skills/run-campaign/SKILL.md` when this workflow is relevant.
- `sales-brief`: Surfaces top and bottom sellers, identifies seasonality patterns, and produces a 2-week content brief to push winners and clear slow movers. Accepts optional lookback window of 30, 60, or 90 days. Read `references/skills/sales-brief/SKILL.md` when this workflow is relevant.
- `smb-onboard`: >. Read `references/skills/smb-onboard/SKILL.md` when this workflow is relevant.
- `smb-router`: >. Read `references/skills/smb-router/SKILL.md` when this workflow is relevant.
- `tax-prep`: Prepares tax-season materials — quarterly estimated tax calculation or year-end 1099 prep — and produces an accountant handoff packet. Accepts optional mode and year arguments. Read `references/skills/tax-prep/SKILL.md` when this workflow is relevant.
- `tax-season-organizer`: >. Read `references/skills/tax-season-organizer/SKILL.md` when this workflow is relevant.
- `ticket-deflector`: >. Read `references/skills/ticket-deflector/SKILL.md` when this workflow is relevant.

## Connector Notes

The source plugin declares MCP connectors in `references/mcp.json`.
These are not automatically installed into Codex. Use currently available tools first; otherwise explain the missing connector and request exported or pasted context.

Declared connectors:
- `canva`: http (https://mcp.canva.com/mcp)
- `docusign`: http (https://mcp.docusign.com/mcp)
- `gmail`: http (https://gmailmcp.googleapis.com/mcp/v1)
- `google calendar`: http (https://calendarmcp.googleapis.com/mcp/v1)
- `google drive`: http (https://drivemcp.googleapis.com/mcp/v1)
- `hubspot`: http (https://mcp.hubspot.com/anthropic)
- `ms365`: http (https://microsoft365.mcp.claude.com/mcp)
- `paypal`: sse (https://mcp.paypal.com/sse)
- `quickbooks`: http (https://ai-inc.quickbooks.intuit.com/v1/mcp)
- `slack`: http (https://mcp.slack.com/mcp)
- `square`: http (https://mcp.squareup.com/sse)
- `stripe`: http (https://mcp.stripe.com)

## Safety And Adaptation Rules

- Do not claim access to tools, SaaS data, email, calendar, CRM, warehouse, or documents unless the current Codex session actually exposes that access.
- Do not invent account, customer, financial, legal, medical, or HR facts. Ask for source material or clearly label assumptions.
- Keep user data and client data scoped to the active task.
- For external-facing deliverables, separate sourced facts from recommendations.
- For financial, legal, HR, security, healthcare, or regulated content, treat the workflow as analysis support unless the user has provided authoritative policy and approval context.

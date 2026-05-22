# Antigravity Subagent Adapter: Small-business

This file documents the adapted subagent generated for **Antigravity (agy)** from the Claude plugin.

## Subagent Definition
- **Name:** `agy-small-business`
- **Description:** Pre-built small business workflows (including payroll planning, month-end close, weekly briefs, and growth campaigns) using your QuickBooks, PayPal, HubSpot, Docusign, Gsuite, O365, Canva, and other connected tools. You approve every step that touches money or customers.
- **Tool Profile:** Write Tools: `true` | MCP Tools: `True` | Subagent Tools: `true`

## How to Instantiate in Antigravity
Invoke `define_subagent` using the contents of `agy_subagent.json` or call the agent with the compiled system prompt:

```json
{
  "name": "agy-small-business",
  "description": "Pre-built small business workflows (including payroll planning, month-end close, weekly briefs, and growth campaigns) using your QuickBooks, PayPal, HubSpot, Docusign, Gsuite, O365, Canva, and other connected tools. You approve every step that touches money or customers.",
  "enable_write_tools": true,
  "enable_mcp_tools": true,
  "enable_subagent_tools": true,
  "system_prompt": "[Compiled prompt from agy_subagent.json]"
}
```

## Included Skills
- **business-pulse:** >
- **call-list:** Ranks the top-5 leads most worth calling today, supplies talking points from email history, blocks time on the calendar, and drafts follow-up messages. Accepts optional count and date arguments.
- **canva-creator:** >
- **cash-flow-snapshot:** >
- **close-month:** Closes the month — reconciles QB vs payment processors, flags gaps, writes P&L narrative, exports close packet. Accepts optional month and save-to arguments.
- **content-strategy:** >
- **contract-review:** >
- **crm-cleanup:** Scans HubSpot for stale deals, duplicate contacts, and missing fields, then fixes what the owner approves. Accepts optional scope argument for deals, contacts, or all.
- **crm-maintenance:** >
- **customer-pulse:** >
- **customer-pulse-check:** Synthesizes themes from PayPal disputes, HubSpot tickets, and review exports into a top-3 fixable issues list with drafted response templates. Accepts optional since-date argument.
- **friday-brief:** Delivers the Friday end-of-week pulse — revenue vs prior week, top sellers, wins and watches. Accepts optional lookback window of 7 or 14 days.
- **handle-complaint:** Handles an incoming customer complaint end-to-end — pulls context, drafts a response, and suggests an operational fix. Accepts optional email or ticket ID argument.
- **invoice-chase:** >
- **job-post-builder:** >
- **lead-triage:** >
- **margin-analyzer:** >
- **monday-brief:** Generates a one-page Monday morning briefing — cash, sales, pipeline, week ahead, top three to-dos. Accepts optional post destination and save-to arguments.
- **month-end-prep:** >
- **month-heads-up:** Runs on the 25th — shows the next 30-day cash-flow outlook and flags anything that needs attention before month-end. Accepts optional 30 or 60 day horizon.
- **plan-payroll:** Forecasts cash, ranks overdue invoices, and stages PayPal reminders so the owner can confidently run payroll. Accepts optional horizon and payroll-date arguments.
- **price-check:** Produces a margin-by-product table and three pricing-scenario data views so the owner can see the full financial picture before making a pricing decision. Accepts optional product name argument.
- **quarterly-review:** Generates a full QBR narrative — revenue trend, margin trend, customer health, top opportunities and risks — as a presentation-ready PDF or deck. Accepts optional quarter and save-to arguments.
- **review-contract:** Reviews a contract in plain English, surfaces red flags with severity ratings, and produces a marked-up docx/PDF with suggested redlines. Accepts optional file path or DocuSign envelope ID.
- **run-campaign:** Runs an end-to-end marketing campaign — sales analysis, content brief, Canva assets, HubSpot send. Accepts optional lookback and channel arguments.
- **sales-brief:** Surfaces top and bottom sellers, identifies seasonality patterns, and produces a 2-week content brief to push winners and clear slow movers. Accepts optional lookback window of 30, 60, or 90 days.
- **smb-onboard:** >
- **smb-router:** >
- **tax-prep:** Prepares tax-season materials — quarterly estimated tax calculation or year-end 1099 prep — and produces an accountant handoff packet. Accepts optional mode and year arguments.
- **tax-season-organizer:** >
- **ticket-deflector:** >

## Required MCP Connections
- `quickbooks` (URL: https://ai-inc.quickbooks.intuit.com/v1/mcp)
- `paypal` (URL: https://mcp.paypal.com/sse)
- `hubspot` (URL: https://mcp.hubspot.com/anthropic)
- `canva` (URL: https://mcp.canva.com/mcp)
- `docusign` (URL: https://mcp.docusign.com/mcp)
- `slack` (URL: https://mcp.slack.com/mcp)
- `stripe` (URL: https://mcp.stripe.com)
- `square` (URL: https://mcp.squareup.com/sse)
- `ms365` (URL: https://microsoft365.mcp.claude.com/mcp)
- `gmail` (URL: https://gmailmcp.googleapis.com/mcp/v1)
- `google calendar` (URL: https://calendarmcp.googleapis.com/mcp/v1)
- `google drive` (URL: https://drivemcp.googleapis.com/mcp/v1)

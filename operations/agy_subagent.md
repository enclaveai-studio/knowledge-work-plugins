# Antigravity Subagent Adapter: Operations

This file documents the adapted subagent generated for **Antigravity (agy)** from the Claude plugin.

## Subagent Definition
- **Name:** `agy-operations`
- **Description:** Optimize business operations — vendor management, process documentation, change management, capacity planning, and compliance tracking. Keep your organization running efficiently.
- **Tool Profile:** Write Tools: `true` | MCP Tools: `True` | Subagent Tools: `true`

## How to Instantiate in Antigravity
Invoke `define_subagent` using the contents of `agy_subagent.json` or call the agent with the compiled system prompt:

```json
{
  "name": "agy-operations",
  "description": "Optimize business operations — vendor management, process documentation, change management, capacity planning, and compliance tracking. Keep your organization running efficiently.",
  "enable_write_tools": true,
  "enable_mcp_tools": true,
  "enable_subagent_tools": true,
  "system_prompt": "[Compiled prompt from agy_subagent.json]"
}
```

## Included Skills
- **capacity-plan:** Plan resource capacity — workload analysis and utilization forecasting. Use when heading into quarterly planning, the team feels overallocated and you need the numbers, deciding whether to hire or deprioritize, or stress-testing whether upcoming projects fit the people you have.
- **change-request:** Create a change management request with impact analysis and rollback plan. Use when proposing a system or process change that needs approval, preparing a change record for CAB review, documenting risk and rollback steps before a deployment, or planning stakeholder communications for a rollout.
- **compliance-tracking:** Track compliance requirements and audit readiness. Trigger with "compliance", "audit prep", "SOC 2", "ISO 27001", "GDPR", "regulatory requirement", or when the user needs help tracking, preparing for, or documenting compliance activities.
- **process-doc:** Document a business process — flowcharts, RACI, and SOPs. Use when formalizing a process that lives in someone's head, building a RACI to clarify who owns what, writing an SOP for a handoff or audit, or capturing the exceptions and edge cases of how work actually gets done.
- **process-optimization:** Analyze and improve business processes. Trigger with "this process is slow", "how can we improve", "streamline this workflow", "too many steps", "bottleneck", or when the user describes an inefficient process they want to fix.
- **risk-assessment:** Identify, assess, and mitigate operational risks. Trigger with "what are the risks", "risk assessment", "risk register", "what could go wrong", or when the user is evaluating risks associated with a project, vendor, process, or decision.
- **runbook:** Create or update an operational runbook for a recurring task or procedure. Use when documenting a task that on-call or ops needs to run repeatably, turning tribal knowledge into exact step-by-step commands, adding troubleshooting and rollback steps to an existing procedure, or writing escalation paths for when things go wrong.
- **status-report:** Generate a status report with KPIs, risks, and action items. Use when writing a weekly or monthly update for leadership, summarizing project health with green/yellow/red status, surfacing risks and decisions that need stakeholder attention, or turning a pile of project tracker activity into a readable narrative.
- **vendor-review:** Evaluate a vendor — cost analysis, risk assessment, and recommendation. Use when reviewing a new vendor proposal, deciding whether to renew or replace a contract, comparing two vendors side-by-side, or building a TCO breakdown and negotiation points before procurement sign-off.

## Required MCP Connections
- `slack` (URL: https://mcp.slack.com/mcp)
- `google calendar` (URL: )
- `gmail` (URL: )
- `notion` (URL: https://mcp.notion.com/mcp)
- `atlassian` (URL: https://mcp.atlassian.com/v1/mcp)
- `asana` (URL: https://mcp.asana.com/v2/mcp)
- `ms365` (URL: https://microsoft365.mcp.claude.com/mcp)

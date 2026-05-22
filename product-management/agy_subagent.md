# Antigravity Subagent Adapter: Product-management

This file documents the adapted subagent generated for **Antigravity (agy)** from the Claude plugin.

## Subagent Definition
- **Name:** `agy-product-management`
- **Description:** Write feature specs, plan roadmaps, and synthesize user research faster. Keep stakeholders updated and stay ahead of the competitive landscape.
- **Tool Profile:** Write Tools: `true` | MCP Tools: `True` | Subagent Tools: `true`

## How to Instantiate in Antigravity
Invoke `define_subagent` using the contents of `agy_subagent.json` or call the agent with the compiled system prompt:

```json
{
  "name": "agy-product-management",
  "description": "Write feature specs, plan roadmaps, and synthesize user research faster. Keep stakeholders updated and stay ahead of the competitive landscape.",
  "enable_write_tools": true,
  "enable_mcp_tools": true,
  "enable_subagent_tools": true,
  "system_prompt": "[Compiled prompt from agy_subagent.json]"
}
```

## Included Skills
- **competitive-brief:** Create a competitive analysis brief for one or more competitors or a feature area. Use when informing product strategy or feature prioritization, building sales battle cards, prepping board or investor materials, or deciding where to differentiate vs. achieve parity.
- **metrics-review:** Review and analyze product metrics with trend analysis and actionable insights. Use when running a weekly, monthly, or quarterly metrics review, investigating a sudden spike or drop, comparing performance against targets, or turning raw numbers into a scorecard with recommended actions.
- **product-brainstorming:** Brainstorm product ideas, explore problem spaces, and challenge assumptions as a thinking partner. Use when exploring a new opportunity, generating solutions to a product problem, stress-testing an idea, or when a PM needs to think out loud with a sharp sparring partner before converging on a direction.
- **roadmap-update:** Update, create, or reprioritize your product roadmap. Use when adding a new initiative and deciding what moves to make room, shifting priorities after new information comes in, moving timelines due to a dependency slip, or building a Now/Next/Later view from scratch.
- **sprint-planning:** Plan a sprint — scope work, estimate capacity, set goals, and draft a sprint plan. Use when kicking off a new sprint, sizing a backlog against team availability (accounting for PTO and meetings), deciding what's P0 vs. stretch, or handling carryover from the last sprint.
- **stakeholder-update:** Generate a stakeholder update tailored to audience and cadence. Use when writing a weekly or monthly status for leadership, announcing a launch, escalating a risk or blocker, or translating the same progress into exec-brief, engineering-detail, or customer-facing versions.
- **synthesize-research:** Synthesize user research from interviews, surveys, and feedback into structured insights. Use when you have a pile of interview notes, survey responses, or support tickets to make sense of, need to extract themes and rank findings by frequency and impact, or want to turn raw feedback into roadmap recommendations.
- **write-spec:** Write a feature spec or PRD from a problem statement or feature idea. Use when turning a vague idea or user request into a structured document, scoping a feature with goals and non-goals, defining success metrics and acceptance criteria, or breaking a big ask into a phased spec.

## Required MCP Connections
- `slack` (URL: https://mcp.slack.com/mcp)
- `linear` (URL: https://mcp.linear.app/mcp)
- `asana` (URL: https://mcp.asana.com/v2/mcp)
- `monday` (URL: https://mcp.monday.com/mcp)
- `clickup` (URL: https://mcp.clickup.com/mcp)
- `atlassian` (URL: https://mcp.atlassian.com/v1/mcp)
- `notion` (URL: https://mcp.notion.com/mcp)
- `figma` (URL: https://mcp.figma.com/mcp)
- `amplitude` (URL: https://mcp.amplitude.com/mcp)
- `amplitude-eu` (URL: https://mcp.eu.amplitude.com/mcp)
- `pendo` (URL: https://app.pendo.io/mcp/v0/shttp)
- `intercom` (URL: https://mcp.intercom.com/mcp)
- `fireflies` (URL: https://api.fireflies.ai/mcp)
- `google calendar` (URL: )
- `gmail` (URL: )
- `similarweb` (URL: https://mcp.similarweb.com/mcp)

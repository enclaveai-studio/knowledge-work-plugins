# Antigravity Subagent Adapter: Design

This file documents the adapted subagent generated for **Antigravity (agy)** from the Claude plugin.

## Subagent Definition
- **Name:** `agy-design`
- **Description:** Accelerate design workflows — critique, design system management, UX writing, accessibility audits, research synthesis, and dev handoff. From exploration to pixel-perfect specs.
- **Tool Profile:** Write Tools: `true` | MCP Tools: `True` | Subagent Tools: `true`

## How to Instantiate in Antigravity
Invoke `define_subagent` using the contents of `agy_subagent.json` or call the agent with the compiled system prompt:

```json
{
  "name": "agy-design",
  "description": "Accelerate design workflows — critique, design system management, UX writing, accessibility audits, research synthesis, and dev handoff. From exploration to pixel-perfect specs.",
  "enable_write_tools": true,
  "enable_mcp_tools": true,
  "enable_subagent_tools": true,
  "system_prompt": "[Compiled prompt from agy_subagent.json]"
}
```

## Included Skills
- **accessibility-review:** Run a WCAG 2.1 AA accessibility audit on a design or page. Trigger with "audit accessibility", "check a11y", "is this accessible?", or when reviewing a design for color contrast, keyboard navigation, touch target size, or screen reader behavior before handoff.
- **design-critique:** Get structured design feedback on usability, hierarchy, and consistency. Trigger with "review this design", "critique this mockup", "what do you think of this screen?", or when sharing a Figma link or screenshot for feedback at any stage from exploration to final polish.
- **design-handoff:** Generate developer handoff specs from a design. Use when a design is ready for engineering and needs a spec sheet covering layout, design tokens, component props, interaction states, responsive breakpoints, edge cases, and animation details.
- **design-system:** Audit, document, or extend your design system. Use when checking for naming inconsistencies or hardcoded values across components, writing documentation for a component's variants, states, and accessibility notes, or designing a new pattern that fits the existing system.
- **research-synthesis:** Synthesize user research into themes, insights, and recommendations. Use when you have interview transcripts, survey results, usability test notes, support tickets, or NPS responses that need to be distilled into patterns, user segments, and prioritized next steps.
- **user-research:** Plan, conduct, and synthesize user research. Trigger with "user research plan", "interview guide", "usability test", "survey design", "research questions", or when the user needs help with any aspect of understanding their users through research.
- **ux-copy:** Write or review UX copy — microcopy, error messages, empty states, CTAs. Trigger with "write copy for", "what should this button say?", "review this error message", or when naming a CTA, wording a confirmation dialog, filling an empty state, or writing onboarding text.

## Required MCP Connections
- `slack` (URL: https://mcp.slack.com/mcp)
- `figma` (URL: https://mcp.figma.com/mcp)
- `linear` (URL: https://mcp.linear.app/mcp)
- `asana` (URL: https://mcp.asana.com/v2/mcp)
- `atlassian` (URL: https://mcp.atlassian.com/v1/mcp)
- `notion` (URL: https://mcp.notion.com/mcp)
- `intercom` (URL: https://mcp.intercom.com/mcp)
- `google calendar` (URL: )
- `gmail` (URL: )

# Antigravity Subagent Adapter: Slack-by-salesforce

This file documents the adapted subagent generated for **Antigravity (agy)** from the Claude plugin.

## Subagent Definition
- **Name:** `agy-slack-by-salesforce`
- **Description:** Official Slack MCP server for interactive and collaborative workflows. Surface insights, draft messages, and engage teams directly within Slack from Claude Cowork.
- **Tool Profile:** Write Tools: `true` | MCP Tools: `True` | Subagent Tools: `true`

## How to Instantiate in Antigravity
Invoke `define_subagent` using the contents of `agy_subagent.json` or call the agent with the compiled system prompt:

```json
{
  "name": "agy-slack-by-salesforce",
  "description": "Official Slack MCP server for interactive and collaborative workflows. Surface insights, draft messages, and engage teams directly within Slack from Claude Cowork.",
  "enable_write_tools": true,
  "enable_mcp_tools": true,
  "enable_subagent_tools": true,
  "system_prompt": "[Compiled prompt from agy_subagent.json]"
}
```

## Included Skills
- **slack-messaging:** Guidance for composing well-formatted, effective Slack messages using mrkdwn syntax
- **slack-search:** Guidance for effectively searching Slack to find messages, files, channels, and people

## Required MCP Connections
- `slack` (URL: https://mcp.slack.com/mcp)

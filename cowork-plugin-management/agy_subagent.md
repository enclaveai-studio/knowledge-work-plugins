# Antigravity Subagent Adapter: Cowork-plugin-management

This file documents the adapted subagent generated for **Antigravity (agy)** from the Claude plugin.

## Subagent Definition
- **Name:** `agy-cowork-plugin-management`
- **Description:** Create, customize, and manage plugins tailored to your organization's tools and workflows. Configure MCP servers, adjust plugin behavior, and adapt templates to match how your team works.
- **Tool Profile:** Write Tools: `true` | MCP Tools: `False` | Subagent Tools: `true`

## How to Instantiate in Antigravity
Invoke `define_subagent` using the contents of `agy_subagent.json` or call the agent with the compiled system prompt:

```json
{
  "name": "agy-cowork-plugin-management",
  "description": "Create, customize, and manage plugins tailored to your organization's tools and workflows. Configure MCP servers, adjust plugin behavior, and adapt templates to match how your team works.",
  "enable_write_tools": true,
  "enable_mcp_tools": false,
  "enable_subagent_tools": true,
  "system_prompt": "[Compiled prompt from agy_subagent.json]"
}
```

## Included Skills
- **cowork-plugin-customizer:** >
- **create-cowork-plugin:** >

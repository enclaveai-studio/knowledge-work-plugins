# Antigravity Subagent Adapter: Brand-voice

This file documents the adapted subagent generated for **Antigravity (agy)** from the Claude plugin.

## Subagent Definition
- **Name:** `agy-brand-voice`
- **Description:** Brand Voice transforms scattered brand materials into enforceable AI guardrails — automatically. It searches across Notion, Google Drive, Confluence, Gong, Slack, and meeting transcripts to distill your strongest brand signals into a single source of truth, then applies them to every piece of AI-generated content. The more your team creates with Claude, the more consistent your brand becomes.
- **Tool Profile:** Write Tools: `true` | MCP Tools: `True` | Subagent Tools: `true`

## How to Instantiate in Antigravity
Invoke `define_subagent` using the contents of `agy_subagent.json` or call the agent with the compiled system prompt:

```json
{
  "name": "agy-brand-voice",
  "description": "Brand Voice transforms scattered brand materials into enforceable AI guardrails — automatically. It searches across Notion, Google Drive, Confluence, Gong, Slack, and meeting transcripts to distill your strongest brand signals into a single source of truth, then applies them to every piece of AI-generated content. The more your team creates with Claude, the more consistent your brand becomes.",
  "enable_write_tools": true,
  "enable_mcp_tools": true,
  "enable_subagent_tools": true,
  "system_prompt": "[Compiled prompt from agy_subagent.json]"
}
```

## Included Skills
- **brand-voice-enforcement:** >
- **discover-brand:** >
- **guideline-generation:** >

## Required MCP Connections
- `notion` (URL: https://mcp.notion.com/mcp)
- `atlassian` (URL: https://mcp.atlassian.com/v1/mcp)
- `box` (URL: https://mcp.box.com)
- `figma` (URL: https://mcp.figma.com/mcp)
- `gong` (URL: https://mcp.gong.io/mcp)
- `microsoft-365` (URL: https://microsoft365.mcp.claude.com/mcp)
- `granola` (URL: https://mcp.granola.ai/mcp)

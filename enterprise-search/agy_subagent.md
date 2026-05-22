# Antigravity Subagent Adapter: Enterprise-search

This file documents the adapted subagent generated for **Antigravity (agy)** from the Claude plugin.

## Subagent Definition
- **Name:** `agy-enterprise-search`
- **Description:** Search across all of your company's tools in one place. Find anything across email, chat, documents, and wikis without switching between apps.
- **Tool Profile:** Write Tools: `true` | MCP Tools: `True` | Subagent Tools: `true`

## How to Instantiate in Antigravity
Invoke `define_subagent` using the contents of `agy_subagent.json` or call the agent with the compiled system prompt:

```json
{
  "name": "agy-enterprise-search",
  "description": "Search across all of your company's tools in one place. Find anything across email, chat, documents, and wikis without switching between apps.",
  "enable_write_tools": true,
  "enable_mcp_tools": true,
  "enable_subagent_tools": true,
  "system_prompt": "[Compiled prompt from agy_subagent.json]"
}
```

## Included Skills
- **digest:** Generate a daily or weekly digest of activity across all connected sources. Use when catching up after time away, starting the day and wanting a summary of mentions and action items, or reviewing a week's decisions and document updates grouped by project.
- **knowledge-synthesis:** Combines search results from multiple sources into coherent, deduplicated answers with source attribution. Handles confidence scoring based on freshness and authority, and summarizes large result sets effectively.
- **search:** Search across all connected sources in one query. Trigger with "find that doc about...", "what did we decide on...", "where was the conversation about...", or when looking for a decision, document, or discussion that could live in chat, email, cloud storage, or a project tracker.
- **search-strategy:** Query decomposition and multi-source search orchestration. Breaks natural language questions into targeted searches per source, translates queries into source-specific syntax, ranks results by relevance, and handles ambiguity and fallback strategies.
- **source-management:** Manages connected MCP sources for enterprise search. Detects available sources, guides users to connect new ones, handles source priority ordering, and manages rate limiting awareness.

## Required MCP Connections
- `slack` (URL: https://mcp.slack.com/mcp)
- `notion` (URL: https://mcp.notion.com/mcp)
- `guru` (URL: https://mcp.api.getguru.com/mcp)
- `atlassian` (URL: https://mcp.atlassian.com/v1/mcp)
- `asana` (URL: https://mcp.asana.com/v2/mcp)
- `ms365` (URL: https://microsoft365.mcp.claude.com/mcp)
- `google calendar` (URL: )
- `gmail` (URL: )

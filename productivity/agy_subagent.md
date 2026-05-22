# Antigravity Subagent Adapter: Productivity

This file documents the adapted subagent generated for **Antigravity (agy)** from the Claude plugin.

## Subagent Definition
- **Name:** `agy-productivity`
- **Description:** Manage tasks, plan your day, and build up memory of important context about your work. Syncs with your calendar, email, and chat to keep everything organized and on track.
- **Tool Profile:** Write Tools: `true` | MCP Tools: `True` | Subagent Tools: `true`

## How to Instantiate in Antigravity
Invoke `define_subagent` using the contents of `agy_subagent.json` or call the agent with the compiled system prompt:

```json
{
  "name": "agy-productivity",
  "description": "Manage tasks, plan your day, and build up memory of important context about your work. Syncs with your calendar, email, and chat to keep everything organized and on track.",
  "enable_write_tools": true,
  "enable_mcp_tools": true,
  "enable_subagent_tools": true,
  "system_prompt": "[Compiled prompt from agy_subagent.json]"
}
```

## Included Skills
- **memory-management:** Two-tier memory system that makes Claude a true workplace collaborator. Decodes shorthand, acronyms, nicknames, and internal language so Claude understands requests like a colleague would. CLAUDE.md for working memory, memory/ directory for the full knowledge base.
- **start:** Initialize the productivity system and open the dashboard. Use when setting up the plugin for the first time, bootstrapping working memory from your existing task list, or decoding the shorthand (nicknames, acronyms, project codenames) you use in your todos.
- **task-management:** Simple task management using a shared TASKS.md file. Reference this when the user asks about their tasks, wants to add/complete tasks, or needs help tracking commitments.
- **update:** Sync tasks and refresh memory from your current activity. Use when pulling new assignments from your project tracker into TASKS.md, triaging stale or overdue tasks, filling memory gaps for unknown people or projects, or running a comprehensive scan to catch todos buried in chat and email.

## Required MCP Connections
- `slack` (URL: https://mcp.slack.com/mcp)
- `notion` (URL: https://mcp.notion.com/mcp)
- `asana` (URL: https://mcp.asana.com/v2/mcp)
- `linear` (URL: https://mcp.linear.app/mcp)
- `atlassian` (URL: https://mcp.atlassian.com/v1/mcp)
- `ms365` (URL: https://microsoft365.mcp.claude.com/mcp)
- `monday` (URL: https://mcp.monday.com/mcp)
- `clickup` (URL: https://mcp.clickup.com/mcp)
- `google calendar` (URL: )
- `gmail` (URL: )

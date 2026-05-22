---
name: cowork-data
description: Write SQL, explore datasets, and generate insights faster. Build visualizations and dashboards, and turn raw data into clear stories for stakeholders. Use when the user asks for data-style knowledge work, role workflows, operating playbooks, or plugin-derived processes from Anthropic knowledge-work plugins.
metadata:
  short-description: Write SQL, explore datasets, and generate insights faster. Build visualizations and dashbo
---

# Data

This skill adapts a Claude Cowork knowledge-work plugin for Codex.
Use it as domain guidance, not as a separate agent runtime.

## Workflow

1. Identify which bundled workflow or command matches the user's request.
2. Read only the relevant reference file before acting.
3. Use available Codex tools and connected MCP apps where they exist in the current session.
4. If a referenced Claude connector is unavailable in Codex, ask for pasted context or use repo/local context instead.
5. Preserve the original workflow's output shape when it is useful, but adapt wording and actions to Codex conventions.

## Source Plugin

- Name: `data`
- Version: `1.1.0`
- Description: Write SQL, explore datasets, and generate insights faster. Build visualizations and dashboards, and turn raw data into clear stories for stakeholders.

## Bundled Workflows

- `analyze`: Answer data questions -- from quick lookups to full analyses. Use when looking up a single metric, investigating what's driving a trend or drop, comparing segments over time, or preparing a formal data report for stakeholders. Read `references/skills/analyze/SKILL.md` when this workflow is relevant.
- `build-dashboard`: Build an interactive HTML dashboard with charts, filters, and tables. Use when creating an executive overview with KPI cards, turning query results into a shareable self-contained report, building a team monitoring snapshot, or needing multiple charts with filters in one browser-openable file. Read `references/skills/build-dashboard/SKILL.md` when this workflow is relevant.
- `create-viz`: Create publication-quality visualizations with Python. Use when turning query results or a DataFrame into a chart, selecting the right chart type for a trend or comparison, generating a plot for a report or presentation, or needing an interactive chart with hover and zoom. Read `references/skills/create-viz/SKILL.md` when this workflow is relevant.
- `data-context-extractor`: >. Read `references/skills/data-context-extractor/SKILL.md` when this workflow is relevant.
- `data-visualization`: Create effective data visualizations with Python (matplotlib, seaborn, plotly). Use when building charts, choosing the right chart type for a dataset, creating publication-quality figures, or applying design principles like accessibility and color theory. Read `references/skills/data-visualization/SKILL.md` when this workflow is relevant.
- `explore-data`: Profile and explore a dataset to understand its shape, quality, and patterns. Use when encountering a new table or file, checking null rates and column distributions, spotting data quality issues like duplicates or suspicious values, or deciding which dimensions and metrics to analyze. Read `references/skills/explore-data/SKILL.md` when this workflow is relevant.
- `sql-queries`: Write correct, performant SQL across all major data warehouse dialects (Snowflake, BigQuery, Databricks, PostgreSQL, etc.). Use when writing queries, optimizing slow SQL, translating between dialects, or building complex analytical queries with CTEs, window functions, or aggregations. Read `references/skills/sql-queries/SKILL.md` when this workflow is relevant.
- `statistical-analysis`: Apply statistical methods including descriptive stats, trend analysis, outlier detection, and hypothesis testing. Use when analyzing distributions, testing for significance, detecting anomalies, computing correlations, or interpreting statistical results. Read `references/skills/statistical-analysis/SKILL.md` when this workflow is relevant.
- `validate-data`: QA an analysis before sharing -- methodology, accuracy, and bias checks. Use when reviewing an analysis before a stakeholder presentation, spot-checking calculations and aggregation logic, verifying a SQL query's results look right, or assessing whether conclusions are actually supported by the data. Read `references/skills/validate-data/SKILL.md` when this workflow is relevant.
- `write-query`: Write optimized SQL for your dialect with best practices. Use when translating a natural-language data need into SQL, building a multi-CTE query with joins and aggregations, optimizing a query against a large partitioned table, or getting dialect-specific syntax for Snowflake, BigQuery, Postgres, etc. Read `references/skills/write-query/SKILL.md` when this workflow is relevant.

## Connector Notes

The source plugin declares MCP connectors in `references/mcp.json`.
These are not automatically installed into Codex. Use currently available tools first; otherwise explain the missing connector and request exported or pasted context.

Declared connectors:
- `amplitude`: http (https://mcp.amplitude.com/mcp)
- `amplitude-eu`: http (https://mcp.eu.amplitude.com/mcp)
- `atlassian`: http (https://mcp.atlassian.com/v1/mcp)
- `bigquery`: http (https://bigquery.googleapis.com/mcp)
- `databricks`: http (no URL specified)
- `definite`: http (https://api.definite.app/v3/mcp/http)
- `hex`: http (https://app.hex.tech/mcp)
- `snowflake`: http (no URL specified)

For connector setup and semantics, read `references/CONNECTORS.md` when needed.

## Safety And Adaptation Rules

- Do not claim access to tools, SaaS data, email, calendar, CRM, warehouse, or documents unless the current Codex session actually exposes that access.
- Do not invent account, customer, financial, legal, medical, or HR facts. Ask for source material or clearly label assumptions.
- Keep user data and client data scoped to the active task.
- For external-facing deliverables, separate sourced facts from recommendations.
- For financial, legal, HR, security, healthcare, or regulated content, treat the workflow as analysis support unless the user has provided authoritative policy and approval context.

---
name: cowork-pdf-viewer
description: View, annotate, and sign PDFs in a live interactive viewer. Mark up contracts, fill forms with visual feedback, stamp approvals, and place signatures — then download the annotated copy. Use when the user asks for pdf-viewer-style knowledge work, role workflows, operating playbooks, or plugin-derived processes from Anthropic knowledge-work plugins.
metadata:
  short-description: View, annotate, and sign PDFs in a live interactive viewer. Mark up contracts, fill forms 
---

# Pdf Viewer

This skill adapts a Claude Cowork knowledge-work plugin for Codex.
Use it as domain guidance, not as a separate agent runtime.

## Workflow

1. Identify which bundled workflow or command matches the user's request.
2. Read only the relevant reference file before acting.
3. Use available Codex tools and connected MCP apps where they exist in the current session.
4. If a referenced Claude connector is unavailable in Codex, ask for pasted context or use repo/local context instead.
5. Preserve the original workflow's output shape when it is useful, but adapt wording and actions to Codex conventions.

## Source Plugin

- Name: `pdf-viewer`
- Version: `0.2.0`
- Description: View, annotate, and sign PDFs in a live interactive viewer. Mark up contracts, fill forms with visual feedback, stamp approvals, and place signatures — then download the annotated copy.

## Bundled Workflows

- `view-pdf`: Interactive PDF viewer. Use when the user wants to open, show, or view a PDF and collaborate on it visually — annotate, highlight, stamp, fill form fields, place signature/initials, or review markup together. Not for summarization or text extraction (use native Read instead). Read `references/skills/view-pdf/SKILL.md` when this workflow is relevant.

## Bundled Commands

- `annotate`: Collaboratively annotate a PDF — propose markup, review together, iterate. Read `references/commands/annotate.md` when the user asks for this command.
- `fill-form`: Fill PDF form fields interactively with live visual feedback. Read `references/commands/fill-form.md` when the user asks for this command.
- `open`: Open a PDF in the interactive viewer. Read `references/commands/open.md` when the user asks for this command.
- `sign`: Place a signature or initials image on a PDF. Read `references/commands/sign.md` when the user asks for this command.

## Connector Notes

The source plugin declares MCP connectors in `references/mcp.json`.
These are not automatically installed into Codex. Use currently available tools first; otherwise explain the missing connector and request exported or pasted context.

Declared connectors:
- `pdf`: unknown (no URL specified)

For connector setup and semantics, read `references/CONNECTORS.md` when needed.

## Safety And Adaptation Rules

- Do not claim access to tools, SaaS data, email, calendar, CRM, warehouse, or documents unless the current Codex session actually exposes that access.
- Do not invent account, customer, financial, legal, medical, or HR facts. Ask for source material or clearly label assumptions.
- Keep user data and client data scoped to the active task.
- For external-facing deliverables, separate sourced facts from recommendations.
- For financial, legal, HR, security, healthcare, or regulated content, treat the workflow as analysis support unless the user has provided authoritative policy and approval context.

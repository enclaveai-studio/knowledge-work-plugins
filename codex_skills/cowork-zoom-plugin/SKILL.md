---
name: cowork-zoom-plugin
description: Claude plugin for planning, building, and debugging Zoom integrations across REST APIs, SDKs, webhooks, bots, and MCP workflows Use when the user asks for zoom-plugin-style knowledge work, role workflows, operating playbooks, or plugin-derived processes from Anthropic knowledge-work plugins.
metadata:
  short-description: Claude plugin for planning, building, and debugging Zoom integrations across REST APIs, SD
---

# Zoom Plugin

This skill adapts a Claude Cowork knowledge-work plugin for Codex.
Use it as domain guidance, not as a separate agent runtime.

## Workflow

1. Identify which bundled workflow or command matches the user's request.
2. Read only the relevant reference file before acting.
3. Use available Codex tools and connected MCP apps where they exist in the current session.
4. If a referenced Claude connector is unavailable in Codex, ask for pasted context or use repo/local context instead.
5. Preserve the original workflow's output shape when it is useful, but adapt wording and actions to Codex conventions.

## Source Plugin

- Name: `zoom-plugin`
- Version: `1.1.0`
- Description: Claude plugin for planning, building, and debugging Zoom integrations across REST APIs, SDKs, webhooks, bots, and MCP workflows

## Bundled Workflows

- `build-zoom-bot`: Build a Zoom meeting bot, recorder, or real-time media workflow. Use when joining meetings programmatically, processing live media or transcripts, or combining Meeting SDK, RTMS, and backend services. Read `references/skills/build-zoom-bot/SKILL.md` when this workflow is relevant.
- `build-zoom-meeting-app`: Build or embed a Zoom meeting flow. Use when implementing Meeting SDK joins, web or mobile meeting embeds, meeting lifecycle flows, or when deciding between Meeting SDK and Video SDK. Read `references/skills/build-zoom-meeting-app/SKILL.md` when this workflow is relevant.
- `choose-zoom-approach`: Choose the right Zoom architecture for a use case. Use when deciding between REST API, Webhooks, WebSockets, Meeting SDK, Video SDK, Zoom Apps SDK, Zoom MCP, Phone, Contact Center, or a hybrid approach. Read `references/skills/choose-zoom-approach/SKILL.md` when this workflow is relevant.
- `zoom-cobrowse-sdk`: Reference skill for Zoom Cobrowse SDK. Use after routing to a collaborative-support workflow when implementing browser co-browsing, annotation tools, privacy masking, remote assist, or PIN-based session sharing. Read `references/skills/cobrowse-sdk/SKILL.md` when this workflow is relevant.
- `build-zoom-contact-center-app`: Reference skill for Zoom Contact Center. Use after routing to a contact-center workflow when implementing app, web, or native integrations; engagement context and state handling; campaigns; callbacks; or version-drift troubleshooting. Read `references/skills/contact-center/SKILL.md` when this workflow is relevant.
- `debug-zoom`: Debug a broken Zoom integration by isolating the failure point and routing into the right Zoom references. Use when auth, API, webhook, SDK, or MCP behavior is failing and you need a ranked hypothesis list plus verification steps. Read `references/skills/debug-zoom/SKILL.md` when this workflow is relevant.
- `debug-zoom-integration`: Debug broken Zoom implementations quickly. Use when auth, webhooks, SDK joins, MCP transport, or real-time media workflows are failing and you need to isolate the layer before proposing a fix. Read `references/skills/debug-zoom-integration/SKILL.md` when this workflow is relevant.
- `design-mcp-workflow`: Design a Zoom MCP workflow for Claude. Use when deciding whether Zoom MCP fits a task, when planning tool-based AI workflows, or when separating MCP responsibilities from REST API responsibilities. Read `references/skills/design-mcp-workflow/SKILL.md` when this workflow is relevant.
- `zoom-general`: Cross-product Zoom reference skill. Use after the workflow is clear when you need shared platform guidance, app-model comparisons, authentication context, scopes, marketplace considerations, or API-vs-MCP routing. Read `references/skills/general/SKILL.md` when this workflow is relevant.
- `build-zoom-meeting-sdk-app`: Reference skill for Zoom Meeting SDK. Use after routing to a meeting-embed workflow when implementing real Zoom meeting joins, platform-specific SDK behavior, auth and join flows, waiting room issues, or meeting bot patterns. Read `references/skills/meeting-sdk/SKILL.md` when this workflow is relevant.
- `zoom-oauth`: Reference skill for Zoom authentication. Use after routing to an auth workflow when choosing app credentials, grant types, scopes, token refresh behavior, or debugging Zoom OAuth failures. Read `references/skills/oauth/SKILL.md` when this workflow is relevant.
- `build-zoom-phone-integration`: Reference skill for Zoom Phone. Use after routing to a phone workflow when implementing OAuth, Phone APIs, webhooks, Smart Embed events, URI schemes, CRM or CTI dialers, or call handling automation. Read `references/skills/phone/SKILL.md` when this workflow is relevant.
- `plan-zoom-integration`: Turn a Zoom integration idea into an implementation plan with architecture, auth, and delivery milestones. Use when you need a practical build plan, phased delivery sequence, risk list, and next-step recommendation. Read `references/skills/plan-zoom-integration/SKILL.md` when this workflow is relevant.
- `plan-zoom-product`: Choose the right Zoom building surface for a use case and explain the tradeoffs clearly. Use when deciding between REST API, Webhooks, WebSockets, Meeting SDK, Video SDK, Zoom Apps SDK, Phone, Contact Center, or MCP for a specific product idea or integration goal. Read `references/skills/plan-zoom-product/SKILL.md` when this workflow is relevant.
- `probe-sdk`: Reference skill for Zoom Probe SDK. Use after routing to a preflight workflow when testing browser compatibility, media permissions, audio or video diagnostics, and network readiness before users join. Read `references/skills/probe-sdk/SKILL.md` when this workflow is relevant.
- `build-zoom-rest-api-app`: Reference skill for Zoom REST API. Use after choosing an API-based workflow when you need endpoint selection, resource-management patterns, OAuth requirements, rate-limit awareness, or API error debugging. Read `references/skills/rest-api/SKILL.md` when this workflow is relevant.
- `rivet-sdk`: Reference skill for Zoom Rivet SDK. Use after routing to a Rivet-based server workflow when implementing auth handling, webhook consumers, API wrappers, multi-module composition, or Lambda receiver patterns. Read `references/skills/rivet-sdk/SKILL.md` when this workflow is relevant.
- `zoom-rtms`: Reference skill for Zoom RTMS. Use after routing to a live-media workflow when processing real-time audio, video, chat, transcripts, screen share, or contact-center voice streams. Read `references/skills/rtms/SKILL.md` when this workflow is relevant.
- `scribe`: Reference skill for Zoom AI Services Scribe. Use after routing to a transcription workflow when handling uploaded or stored media, Build-platform JWT auth, fast mode transcription, batch jobs, or transcript pipeline design. Read `references/skills/scribe/SKILL.md` when this workflow is relevant.
- `setup-zoom-mcp`: Decide when Zoom MCP is the right fit and produce a safe setup plan for Claude. Use when planning AI workflows over Zoom data, deciding between MCP and REST, or defining a hybrid MCP architecture. Read `references/skills/setup-zoom-mcp/SKILL.md` when this workflow is relevant.
- `setup-zoom-oauth`: Implement Zoom authentication correctly. Use when setting up app credentials, choosing an OAuth grant, requesting scopes, handling token refresh, or debugging auth failures. Read `references/skills/setup-zoom-oauth/SKILL.md` when this workflow is relevant.
- `start`: Start here for any Zoom integration or app idea. Use when you need to choose the right Zoom surface, shape the architecture, or route into the correct implementation skill without reading the whole Zoom doc set first. Read `references/skills/start/SKILL.md` when this workflow is relevant.
- `build-zoom-team-chat-app`: Reference skill for Zoom Team Chat. Use after routing to a chat workflow when building user-scoped messaging integrations, chatbot experiences, rich cards, buttons, slash commands, or chat webhooks. Read `references/skills/team-chat/SKILL.md` when this workflow is relevant.
- `ui-toolkit/web`: Reference skill for Zoom Video SDK UI Toolkit. Use after routing to a web video workflow when you want prebuilt React UI instead of building a fully custom Video SDK interface. Read `references/skills/ui-toolkit/SKILL.md` when this workflow is relevant.
- `build-zoom-video-sdk-app`: Reference skill for Zoom Video SDK. Use after routing to a custom-session workflow when the user needs full control over the video experience rather than an actual Zoom meeting. Read `references/skills/video-sdk/SKILL.md` when this workflow is relevant.
- `build-zoom-virtual-agent`: Reference skill for Zoom Virtual Agent. Use after routing to a virtual-agent workflow when implementing web embeds, Android or iOS wrapper integrations, knowledge-base sync, lifecycle handling, or troubleshooting. Read `references/skills/virtual-agent/SKILL.md` when this workflow is relevant.
- `setup-zoom-webhooks`: Reference skill for Zoom webhooks. Use after routing to an event-driven workflow when implementing subscriptions, signature verification, delivery handling, retries, or event-type selection. Read `references/skills/webhooks/SKILL.md` when this workflow is relevant.
- `setup-zoom-websockets`: Reference skill for Zoom WebSockets. Use after routing to a low-latency event workflow when persistent connections, faster event delivery, or security constraints make WebSockets preferable to webhooks. Read `references/skills/websockets/SKILL.md` when this workflow is relevant.
- `zoom-apps-sdk`: Reference skill for Zoom Apps SDK. Use after routing to an in-client app workflow when building web apps that run inside Zoom meetings, webinars, the main client, or Zoom Phone. Read `references/skills/zoom-apps-sdk/SKILL.md` when this workflow is relevant.
- `zoom-mcp`: Guidance for the bundled Zoom MCP connectors. Use after routing to an MCP workflow when planning or troubleshooting tool-based access to meetings, recordings, meeting assets, or transcripts. Route Zoom Docs requests to the dedicated Docs MCP server and Whiteboard-specific requests to `zoom-mcp/whiteboard`. Read `references/skills/zoom-mcp/SKILL.md` when this workflow is relevant.

## Connector Notes

The source plugin declares MCP connectors in `references/mcp.json`.
These are not automatically installed into Codex. Use currently available tools first; otherwise explain the missing connector and request exported or pasted context.

Declared connectors:
- `zoom-docs-mcp`: http (https://mcp.zoom.us/mcp/docs/streamable)
- `zoom-mcp`: http (https://mcp-us.zoom.us/mcp/zoom/streamable)
- `zoom-whiteboard-mcp`: http (https://mcp-us.zoom.us/mcp/whiteboard/streamable)

For connector setup and semantics, read `references/CONNECTORS.md` when needed.

## Safety And Adaptation Rules

- Do not claim access to tools, SaaS data, email, calendar, CRM, warehouse, or documents unless the current Codex session actually exposes that access.
- Do not invent account, customer, financial, legal, medical, or HR facts. Ask for source material or clearly label assumptions.
- Keep user data and client data scoped to the active task.
- For external-facing deliverables, separate sourced facts from recommendations.
- For financial, legal, HR, security, healthcare, or regulated content, treat the workflow as analysis support unless the user has provided authoritative policy and approval context.

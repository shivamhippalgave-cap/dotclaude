---
name: feedback-mcp-edit-form
description: "Never \"re-save\" a shared connector (MCP server) through a platform's edit form without reading its change diff: it can silently drop who has access"
type: feedback
---

**Rule:** never save a shared MCP server through the hosting platform's UI edit form without reading the "review
changes" diff first.

**Why:** a hung connector needed a restart, and "re-save with the same settings" was the plan. The edit form's diff
would have **deleted the whole access list**, cutting every agent (production included) off from that connector.
It was cancelled in time.

**How to apply:** for a restart, ask the platform's support or apply the full config (access list included) from a
file. Always read the diff before saving. Related: [[feedback-shared-connectors]].

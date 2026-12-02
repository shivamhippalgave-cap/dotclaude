---
name: feedback-shared-connectors
description: "Never point a shared connector at a laptop or tunnel; check every connector at session start"
type: feedback
---

**Rule:** a connector shared with production always points at a stable server, never at this laptop or a tunnel to it.

**Why:** a shared MCP server used by both the test and production agents was pointed at a tunnel to this laptop. The
session ended without cleanup, the tunnel died, and the connector failed for everyone until it was re-pointed. My
words: "how tf was it broken and you did not tell me… today we cannot afford to have it broken".

**How to apply:** anything local-only (a tunnel, a laptop server) breaks production silently when the laptop session
ends. At the start of any session and before a demo, call every connector with a cheap read and run a quick health
check on the agents; report any failure immediately. Related: [[feedback-mcp-edit-form]].

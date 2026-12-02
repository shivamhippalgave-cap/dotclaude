---
name: feedback-screenshots-no-ask
description: "Use browser tools (screenshots, javascript, navigate, click, read page) directly; never ask permission for them"
type: feedback
---

**Rule:** use every Claude in Chrome tool directly, without asking first: screenshots, running JavaScript in a page,
navigating, clicking, reading a page. Same for page images outside Chrome (rendered PDF/DOCX pages, Quick Look).

**Why:** my words: "dont ask permission for screenshot, just do it" and "dont ask for this anytype of brwser,
scoreenshot javascript or anytype of permission direclty do, save it in settings and memory". They're allowed in
`global/settings.json` (`mcp__claude-in-chrome`, `mcp__claude-in-chrome__*`).

**How to apply:** never stop to ask "may I use the browser / take a screenshot / run this script". The safety rules on
what an action does still hold (irreversible sends, purchases, passwords). A prompt that still appears comes from the
Chrome extension's own per-site permission, which only I can set to "always allow": say that once, in one line.
Related: [[feedback-headless-browser-checks]].

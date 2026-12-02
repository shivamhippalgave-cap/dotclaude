---
name: feedback-test-failure-paths
description: "Test every user-facing failure path in the real UI (sign-in removed mid-chat, service down, retries, reload) before calling a feature done; errors as plain lines, never cards"
type: feedback
---

**Rule:** before reporting a feature done, write the user paths down and run each one in Chrome.

**Why:** I removed my sign-in and kept chatting: I got a raw 502 error three times, text overflowing the page, and no
way back to sign in. "why didn't you test all these paths?" The first fix used a boxed card with a coloured side
stripe: "no not that ugly ai gen card type".

**How to apply:** test sign-in removed mid-chat, service down, auto-retry, reload/history, the header at narrow widths,
dark theme, and long raw errors wrapping. Error UI is a plain line with a text button: no cards, stripes or chips.
Never edit a running server's files while live tests are running (a watch restart cuts the streams).
Related: [[feedback-ui-look-at-real-screen]].

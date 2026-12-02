---
name: feedback-long-runs-keep-awake
description: "The Mac idle-sleeps (lid open, on AC) when Claude is idle; long background runs freeze. Start caffeinate -ims -t <secs> first"
type: feedback
---

**Rule:** before any background job longer than a few minutes, keep the Mac awake.

**Why:** the Mac slept with the lid open on AC. Claude Code's own `caffeinate` runs only while it is generating, so
the Mac sleeps once the turn ends. Every background eval froze for about an hour and the whole run was wasted.
Network errors around that time were the network dropping across sleep and wake.

**How to apply:** run `caffeinate -ims -t <seconds>` in the background first. It's a user-level assertion, not a
settings change. When a run stalls, check for sleep with `pmset -g log | grep "Entering Sleep"`.

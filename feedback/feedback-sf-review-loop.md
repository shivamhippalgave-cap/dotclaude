---
name: feedback-sf-review-loop
description: "Every UI change goes through a blind review loop (review blind, fix, verify blind, repeat) with machine UI guards, so I never have to find visual or flow problems myself"
type: feedback
---

**Rule:** for any user-facing change, run the loop: a blind reviewer on a fresh test copy walks the written user
journeys; a fixer fixes at the cause, with a test and an automated UI guard; a *different* blind reviewer verifies.
Repeat until there is no blocker.

**Why:** I found misaligned rows, a label I'd asked to change still showing, and contradicting counts myself. Agents'
own captures and tests passed while real screens were wrong. A change was also called done when only part of it was.
I asked for reviews "with a very good brain", "in such a way that we won't have to look into this problem ever again".

**How to apply:** before saying a change is done, find every place the thing is shown (grep the wording) and look at
each in a capture. Never push before the typecheck passes. Related: [[feedback-ui-look-at-real-screen]].

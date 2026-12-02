---
name: feedback-subagents-lower-models
description: "Pick the cheapest model that keeps quality: think on the top model myself; clear implementation to Opus agents, mechanical work to Sonnet/Haiku; never trade quality, only cut waste"
type: feedback
---

**Rule:** manage tokens properly, but never cut quality to save them.

**Why:** subagents kept hitting usage limits. My words over time: "always run sub tasks on lower models, saving usage
tokens"; "dont make quality output and reasoning traded off"; and "if you have to think think with [the top model],
but if you have to do some simple obvious implementation use agents of opus. means dont cutoff quality in the name of
token saving, but just dont waste" (very important).

**How to apply:**
- Thinking stays in the main session: design, hard decisions, reviewing reports, judging what a test result means.
- Straightforward, well-specified implementation goes to Opus agents; purely mechanical work (searches, running tests,
  screenshots, find-and-replace) goes to Sonnet or Haiku. Subagents never run on the top model.
- Set `model` explicitly on every Agent call; give each one a narrow job with exact verify steps.
- Cut only waste: no duplicate runs, no agents that aren't needed, no re-reading what's already known; resume a
  finished agent with SendMessage instead of starting a fresh one. Don't run more than about 3 at once.

---
name: feedback-never-cut-tests-or-reviews
description: "Hard rule: never cut tests, reviews or verification rounds to save tokens; save tokens only by cutting waste"
type: feedback
---

**Rule:** my words: "do the full thing, don't compromise in tests and reviews; just save wherever possible, and don't
compromise quality." This one is a hard rule.

**Why:** I once asked Claude to save tokens, and it proposed skipping re-verification rounds and running fewer tests.
I said no straight away: a bug that reaches me costs far more than the tokens a test or a review would have used.

**How to apply:**
- Never skip the full relevant test suites, the independent review of a change, or the verification round after
  fixes. Keep going until it passes with nothing serious left.
- Save only on waste: short reports (findings and counts, no prose), no re-reading files already read, no duplicate
  agents on the same question, no idle polling, briefs that point to a file instead of repeating it.
- Use a cheaper model only where the work is truly mechanical and the result is the same (see
  feedback-subagents-lower-models); anything that needs judgement keeps the strong model.
- If a deadline really forces a cut, say exactly what was not run, and let me decide.

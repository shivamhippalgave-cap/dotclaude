---
name: feedback-ci-save-minutes
description: "CI minutes are precious (2,000/month on GitHub Free): diagnose from logs for free, re-run only a known-good blocked run, never push or re-run to \"see\""
type: feedback
---

**Rule:** don't waste CI minutes.

**Why:** GitHub Free gives 2,000 minutes a month, and one full run of a 20-job CI costs about 100 billed minutes. Once
the month's minutes run out, every run fails with a "spending limit" note. That looks red but is not a code failure.

**How to apply:**
1. Diagnose for free first: `gh run list`, `gh run view <id> --json jobs`, the jobs API and annotations. A job with 0
   steps and a billing annotation means minutes ran out, not a test failure.
2. Prove the code passes before spending: a green PR run whose merge tree equals the branch head already proves it;
   otherwise run the failing CI commands locally (format check, lint, typecheck, the failing test files).
3. At most one run per branch: re-run the blocked run of a known-good commit. Never push a commit or re-run just to see
   what happens; never re-run a real failure before fixing it locally.
4. Don't add triggers or empty commits just to get a tick.
5. Batch work into one PR where it fits; each PR push is a run. Related: [[feedback-ci-20-jobs]], [[feedback-ci-on-every-push]].

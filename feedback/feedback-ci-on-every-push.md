---
name: feedback-ci-on-every-push
description: "When CI runs on every push, pushing a known-red commit (even as a backup) makes a red run and a failure email"
type: feedback
---

**Rule:** before pushing any branch or tag to a repo whose CI runs on every push, check the commit is green.

**Why:** a backup branch of a known-red commit was pushed; CI ran on it, failed, and I got a "Run failed" email I did
not expect. I don't want surprise red runs that teammates can also see.

**How to apply:** for a backup of a red commit, say up front that it will make one failed run, or keep the backup
local or as a ref that CI skips. GitHub emails Actions results only to the person who triggered the run.
A macOS job "Cancelled after 15m" with 0 steps run means GitHub had no free runner, not a code failure: re-run only
the failed jobs. Related: [[feedback-ci-save-minutes]].

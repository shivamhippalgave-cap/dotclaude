---
name: feedback-global-safety-guard
description: "Global safety rules + a deny-only PreToolUse hook (hooks/safety-guard.py): paid APIs, secrets, publishing, production, endpoint-security triggers, risky git pushes"
type: feedback
---

**Rule:** the "Safety" section at the top of `global/CLAUDE.md` and the hook `hooks/safety-guard.py` must stop these
things in every session and agent, without ever asking me.

**Why:** real incidents: a key got hardcoded (and had to be rotated); an agent ran overnight tests on a paid model API
(bill spike); and AI-written commands set off the Mac's endpoint-security software (a bulk copy of the home folder, a
downloaded installer run straight away, a delete inside the Trash).

**How to apply:** the hook runs on Bash, Write, Edit, MultiEdit and NotebookEdit. It only ever *denies* with a reason
(never "ask"), lets the action through if the script itself errors, and logs blocks to `~/.claude/hooks/safety-guard.log`.
When a block appears: take the safe path, or skip the step and report it in one line. Never retry or work around it.
To extend it, add a pattern to the script and re-run its tests.

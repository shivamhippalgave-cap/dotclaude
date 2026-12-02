---
name: feedback-sf-dev-restart
description: "Restarting a dev app must stop every supervisor/watcher process too; orphans relaunched the window and stole focus"
type: feedback
---

**Rule:** when restarting a dev app, first stop every supervisor process, the dev runner and the app itself, then check
that only one supervisor remains.

**Why:** orphaned supervisors from earlier restarts kept relaunching the desktop app every ~2 seconds. The window stole
focus and un-minimised thousands of times. It was reported as "fixed" while the real cause was still running.

**How to apply:**
- After any restart, sample `ps` for app processes younger than 5 s for 30 s; the expected count is 0.
- Never claim a UI bug is fixed without reproducing the cause and measuring it.
- Killing the app can leave its web dev server and watchers running. Before the final report, stop every background
  stack you started except the one in use; check with `lsof -iTCP -sTCP:LISTEN`. List PIDs first, then stop them
  (a filter by command text can also match your own shell).
- Never run a second dev window beside mine that builds into the same output folder: rebuilds restart both apps.
  Use a separate worktree with its own output and state folder.
- A test person's app never uses a copy of my sign-in. Related: [[feedback-dont-drive-live-app]].

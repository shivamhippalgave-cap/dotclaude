---
name: feedback-push-feature-branch
description: "Pushing my own feature branches needs no extra question once a push is asked for; main/release/prod branches, force pushes and deletes always do"
type: feedback
---

**Rule:** when I've asked for a push, push my own feature branch without asking again.

**Why:** after OKing a push to a feature branch I said "ok dont ask again this again". Repeated push questions are
annoying; the real risk is only shared or release branches and force pushes.

**How to apply:** still ask for main/master/develop/release*/prod*/staging/hotfix* and any branch a teammate deploys
from, force pushes, branch deletes, `--all`, release tags and pull requests. Never push or merge into `main` unless I
say so. Related: [[feedback-ci-on-every-push]].

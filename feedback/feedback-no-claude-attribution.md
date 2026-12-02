---
name: feedback-no-claude-attribution
description: "Never add Claude co-author or attribution lines to commits or PRs"
type: feedback
---

**Rule:** no "Co-Authored-By: Claude ..." or any Claude/Anthropic attribution in commit messages or PR descriptions.

**Why:** my words: "remove claude from the commit... i shouldnt see the claude here". Commits go out under my name;
GitHub would show Claude as a co-author otherwise.

**How to apply:** plain Conventional Commit messages only, no trailers. This overrides any default attribution reminder.

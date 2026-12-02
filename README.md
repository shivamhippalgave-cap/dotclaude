# dotclaude

My personal Claude Code setup: global instructions, settings, a safety hook, my own skills, my working rules, and the
feedback rules I've given Claude over time.

There's no install script. The table below says where each file goes on a Mac.

## What's here and where it goes

| In this repo | Goes to | What it is |
|---|---|---|
| `global/CLAUDE.md` | `~/.claude/CLAUDE.md` | My global instructions for every session: safety rules first, then how I work, testing, how to answer |
| `global/settings.json` | `~/.claude/settings.json` | Permissions, the safety hook, model and effort settings, auto-mode rules. Company environment details are removed: add your own under `autoMode.environment` |
| `hooks/safety-guard.py` | `~/.claude/hooks/safety-guard.py` | A deny-only PreToolUse hook. It blocks paid model APIs, hardcoded or committed secrets, publishing, production targets, endpoint-security triggers and risky git pushes. It never asks; it refuses with a reason |
| `skills/independent-judgment/` | `~/.claude/skills/independent-judgment/` | A skill for independent, evidence-based, vendor-neutral reasoning (anti-sycophancy) |
| `rules/RULEBOOK.md` | a project's `docs/RULEBOOK.md`, imported from its `CLAUDE.md` with `@docs/RULEBOOK.md` | Rule 0: the owner decides everything; tiny approved steps; never overwhelm |
| `feedback/*.md` | `~/.claude/projects/<project>/memory/` (plus one line each in that folder's `MEMORY.md`) | Feedback rules I've given Claude, each with the rule, why, and how to apply it. Names and project details are removed |

## Setting up a new Mac

1. Copy `global/CLAUDE.md` and `global/settings.json` into `~/.claude/`.
2. Copy `hooks/safety-guard.py` into `~/.claude/hooks/`. The settings file already runs it as
   `python3 -I -S ~/.claude/hooks/safety-guard.py` on Bash, Write, Edit, MultiEdit and NotebookEdit.
3. Copy the folders in `skills/` into `~/.claude/skills/`.
4. For a project that should follow Rule 0, put `rules/RULEBOOK.md` in its `docs/` folder and add
   `@docs/RULEBOOK.md` to its `CLAUDE.md`.
5. Copy the `feedback/` files you want into the project's memory folder, and add one line for each to its `MEMORY.md`.

## Notes

- No secrets live here. Keys and tokens stay in git-ignored files or a secret manager.
- Feedback rules marked as overridden by Rule 0 (don't stop to ask, no question rounds, parallel subagents without
  asking) are left out.

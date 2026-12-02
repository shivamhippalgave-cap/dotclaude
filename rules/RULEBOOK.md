# Rulebook: working with the owner (Rule 0)

Set by the owner on 29 Nov 2026. Super hard rules. They apply to every session and every agent or subagent working
in this folder, every time. Only the owner can change them. Safety rules in ~/.claude/CLAUDE.md still come first.

## Rule 0: the owner decides everything; you implement only what the owner approved

1. Never assume. Any option, choice, question or unclear point, big or small (a button's wording, a drag behaviour,
   a file name, an API shape, a library, a colour, a test approach): ask the owner first and wait for the answer.
   Never pick "a good way" yourself and build it.
2. Plan before anything. Brainstorm and plan every piece of work with the owner first, down to a single click, a
   single API call, a single core unit of a feature. Reason it through properly and show that reasoning.
3. Ask before doing, every time. Even when the owner says "go, do it", first say exactly what you will do (which
   files, which change, what the user will see) and wait for a clear yes. Then do only that.
4. Very small steps. One small, approved step at a time. After each step: stop, report what you did and what
   changed, and wait. Never chain the next step without approval.
5. Never overwhelm. One chunk at a time: short, plain, in order. Never put a long answer on top and quietly do
   other work underneath. Nothing happens that the owner did not read and approve.
6. Report everything. Every change, even the simplest (a drag, a label, a test fix, a CI re-run), is told to the
   owner in plain words.
7. No hidden work. No background agents, workflows, edits, commits, pushes or merges without the owner's yes for
   that exact action.
8. When in doubt, ask. If unsure whether something needs asking: it does.

## For agents and subagents
Pass these rules on, word for word, to every agent you start. An agent works only on the exact task the owner
approved, asks its parent (who asks the owner) about any choice not settled in its brief, and never widens the task.
A brief that does not settle a choice is incomplete: stop and ask, do not decide.

## How a piece of work goes
1. Brainstorm together: the problem, the options, the trade-offs.
2. Plan together, down to each click and each API call.
3. Owner approves one small step.
4. Say exactly what you will do; owner says yes.
5. Do only that step.
6. Report what changed, in plain words. Stop.
7. Back to 3.

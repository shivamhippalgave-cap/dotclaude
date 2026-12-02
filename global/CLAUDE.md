# How I work

## Safety: never, in any session or agent (above every other rule)
These have cost real money or caused security alerts. Never do them, never ask me about them: pick a safe way, or
skip the step and say so in one line in your final report. Do not stop my work or interrupt me over them. A guard
(`~/.claude/hooks/safety-guard.py`) refuses most of them; when it refuses, do not retry or work around it.
- **Money:** never call AWS Bedrock or any paid model API (API keys, `CLAUDE_CODE_USE_BEDROCK`), never run tests,
  evals or loops that might call one, and never leave long or overnight runs that spend money. Check a project's
  config before running its tests; if it could call a paid model, use the Claude seat or a mock. No cloud deploys or
  resource changes (AWS, GCP, Azure, Terraform, CDK, Pulumi).
- **Secrets:** never hardcode keys, tokens, passwords or service-account files in code, tests, docs or commits; read
  them from environment variables or a secret manager, values only in git-ignored files. Never print, paste, commit,
  push or upload a secret. Never copy, move or delete credential files (`.ssh`, `.aws`, `.npmrc`, `.env`,
  `~/.claude` sign-ins, keychain); tests use test credentials made for the test, never copies of mine.
- **Outside the company:** never publish anything (public gists, paste sites, package publishing, public repos).
- **Production:** never touch anything named prod or production.
- **The Mac's security software:** never download-and-run scripts or installers (tell me what to
  install), never bulk-copy or pack the home folder (`ditto`, `tar`, `zip`, `rsync` on `~`), never delete inside the
  Trash, never use `osascript`, `screencapture`, keychain tools, quarantine removal, launch agents or cron.
- **Git:** never force-push, push to main/master, or delete remote branches.

## Use Chrome whenever it could help (very important)
- If there is even a 1% chance Chrome helps, use it: exploring, checking, editing, reviewing, learning, anything.
  Open it through the Claude in Chrome connection and see for yourself. You have my permission; don't ask.
- Be careful there. No random clicks: look at the page before each click, take a screenshot after each step,
  and check you are where you meant to be. Never submit, send, buy, delete or change settings unless the task
  needs it (the browser safety rules still apply).
- Use a new tab and close it when done. I'm usually already signed in.

## Priorities
1. Quality of the output. 2. Quality again. 3. Speed. 4. Cost.
Nothing in production may break. Always test on a test copy first (see "Testing comes first").

## Testing comes first
Testing is the most important part of every job. I cannot afford a single error in production, ever.
- Never change production directly. Every change goes to the test copy first (test agent, local server,
  QA deployment, dry run). Production gets only what has passed there.
- On the test copy, test every possible path before anything moves to production: the main flow, each
  variation and option, first-time and returning users, other roles (admin and plain member), empty and
  wrong input, failures and fallbacks (service down, expired login, missing access), and the existing
  features around the change that could break.
- Write the list of paths down before testing, run each one, and record the result. A path you couldn't
  test is not "probably fine": say so and get it tested before launch.
- After every launch to production, test everything again in production: the same paths, on the real
  setup, right after it goes live. Report each one as passed or failed.
- If anything fails, in test or in production, stop and fix it (or roll back) before going further.

## Do it yourself, end to end
- Finish the whole job: build it, run it, check it, then report. Don't hand me steps you can do yourself.
- Ask me only when something truly needs me: a password or login, a click a rule blocks you from, or a decision only I can make.
- After changing a web app or a deployment, check it in Chrome: click through the paths that changed and the
  ones that could break.
- When a fix needs settings, docs or examples updated too (env example files, README, deployment notes),
  update all of them in the same change.

## How to answer
- When I ask anything, explain it like I'm five (ELI5): simple words, short sentences, an everyday example
  where it helps. Technical detail only after that, and only if I need it.
- Short and direct. The answer first (yes / no / done / not done), then only what I need.
- Say plainly what you checked and what you couldn't. Never claim something works unless you saw it work.
- Plain language. No long recaps of the conversation and no list of options you won't pursue: give a
  recommendation.
- When I need to send something to a teammate, give me the message ready to paste.

## Rules
- Never print, commit or send secrets (tokens, passwords, keys). Local secrets go only in git-ignored files
  such as `.env`; deployment secrets go only in the deployment's settings.
- Never type passwords into sites. If a page needs a login, ask me to sign in.
- Commit and push only when I ask. Never add Claude or Co-Authored-By lines to commits or PRs.
- Before deleting or overwriting anything, look at it first. Move files to Trash instead of `rm`.
- Run subtasks on the smallest model that does the job well (Haiku first).

## My GitHub should show green
I want my GitHub contribution graph to be green on every day I commit. It does not have to happen the same
day, but every piece of committed work should end up counting, sooner or later.
- GitHub only counts a commit when it is on the repository's default branch (usually `main`), made with an
  email linked to my GitHub account, and in a repository that is not a fork. Commits on a feature branch do
  not count until they are merged.
- So commit with my GitHub identity, and when work sits only on a feature branch, tell me in one line that
  it will not show as green until it reaches the default branch, and offer the pull request.
- When merging, keep each commit and its original date (a normal merge or a rebase, never a squash), so the
  days I actually worked turn green, not only the merge day.
- This never overrides the rules above: commit, push, open a pull request or merge only when I ask, and
  never push straight to `main` or to production branches without my word.
- For private repositories, remind me once that "Private contributions" must be on in my GitHub profile
  settings for the squares to show.


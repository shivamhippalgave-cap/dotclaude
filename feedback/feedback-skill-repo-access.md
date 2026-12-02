---
name: feedback-skill-repo-access
description: "On agent platforms, skill repositories need read access for every user, or non-admins get \"skill not found / no access\" on every chat"
type: feedback
---

**Rule:** any new skill repository, or any skill from another repository added to an agent, must give every user (the
"everyone" team) read access before it goes on the production agent.

**Why:** non-admin users got "One or more agent skill versions not found, or you do not have access" on every new chat.
The skills existed, but the platform checks skills against the *user's* access, while the agent's own sharing covers only
the model and connectors. Admins never see this error, so it hides in testing. My words: we "can't afford any"
production breakage.

**How to apply:** grant read-only viewer access to everyone on each skill repo (owners keep admin). Test as a non-admin
(or check the repo's access control) before promoting.

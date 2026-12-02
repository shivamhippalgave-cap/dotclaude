---
name: feedback-ci-20-jobs
description: "CI keeps at most 20 jobs (GitHub Free concurrency); new tests are fitted in by rebalancing, never a 21st job"
type: feedback
---

**Rule:** a project's CI keeps at most 20 jobs, arranged for the least wall time. New tests get fitted into the 20
(move work between groups, trade shard counts, merge small groups). Never add a 21st job.

**Why:** GitHub Free runs 20 jobs at once. With 27 jobs a run took 9 minutes instead of about 6, because 7 jobs queued.
I want the fastest possible CI.

**How to apply:** after test changes, re-measure and rebalance. Write the rule and the measured timings at the top of
the CI workflow file so every session sees them. Related: [[feedback-ci-save-minutes]].

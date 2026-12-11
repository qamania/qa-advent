---
name: analyzing-regression-scope
description: Turn a pull request, diff, or change summary into a risk-ranked regression retest plan. Use before merging or releasing a change when you need to trace affected flows and decide what to retest first.
license: MIT
---

# Analyzing regression scope

Identify the smallest set of checks that gives the reviewer confidence in the change. Rank checks by user impact and by the evidence that the change reaches each flow.

## Trace the change

- Read the diff and any stated intent. Name the behavior that changes, including changes to shared helpers, data contracts, state or configuration where relevant. Identify the critical journeys and acceptance criteria supplied by the user or repository.
- When you have repository access, find callers, dependent screens or services, and relevant tests. Follow each material dependency to a behavior a tester can observe. Cite the diff hunk, call site, contract or criterion that supports the finding. For existing tests, say which part of the changed behavior they actually assert.
- With a diff alone, confirm the facts visible in the patch. Mark suspected consumers, priorities that depend on business context, and coverage as provisional. Name the next source that would settle each important unknown, such as a call-site search, a flow requirement or a test suite. Give a conditional first check when the available evidence supports one.

## Rank the retest

- **Must retest.** Start with a critical behavior the change reaches. When the same dependency affects both sides of a transition, try one end-to-end check that verifies the invariant across both sides.
- **Should retest.** Cover adjacent consumers or meaningful variations that the first check leaves open.
- **Can sample.** Spot-check lower-impact surfaces that share the changed dependency.
- **Defer.** Explain why a broader or lower-impact check can wait and what new evidence would move it up. Keep consequential unknowns visible even when the diff is small.

For each important item, give the setup or test data, what to do, the observable expected result and the reason for its priority. Label execution evidence separately from proposed checks. If an expected result depends on an unconfirmed requirement, state the assumption and its effect on the plan.

Return a short change summary, the ordered retest list and the remaining questions. Omit empty categories. For a worked example with and without repository context, see [Returns Desk input](examples/input.md) and [sample analysis](examples/output.md).

## Origin

Adapted from jaktestowac’s [analyzing-regression-scope](https://github.com/jaktestowac/awesome-copilot-for-testers/tree/8910672e674853caf0e68dbffc59c39869990203/skills/analyzing-regression-scope). QA Advent added guidance for diff-only reviews and a reproducible Returns Desk example. See [LICENSE.txt](LICENSE.txt) for the upstream MIT license and copyright notice.

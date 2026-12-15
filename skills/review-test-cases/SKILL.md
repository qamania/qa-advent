---
name: review-test-cases
description: Independently review existing manual test cases against acceptance criteria and strategy risks. Use before regression to find unsupported coverage, weak assertions and reproducibility gaps, or return a justified pass.
---

# Review test cases

Read the cases, in-scope AC, relevant rules, fixtures and strategy supplied by the user. For remote sources use read-only access. Identify missing or inaccessible sources and limit the conclusion accordingly. A case may contain useful strategy excerpts even when the strategy document is absent.

Review before reading the case author's verdict or a sample answer. Prefer a fresh session when independence matters. If you already helped write the cases or saw the expected findings, disclose that limitation. Do not execute cases or change remote cases unless requested.

Use these checks internally; report material findings or a short justified pass, without a T1–T9 status table:

- **T1:** Each in-scope AC has actual steps and assertions, or an explicitly accepted exclusion or blocked reason. An AC label is not evidence of coverage.
- **T2:** Each actionable strategy risk is triggered and its required outcome asserted, even without an AC ID.
- **T3:** Preconditions, data, ordered actions and per-step expectations let another tester repeat the case.
- **T4:** Cases work independently of execution order; setup and cleanup are defined.
- **T5:** Negative, boundary, role/state and regression checks fit the story and strategy. Do not expand scope without a reason.
- **T6:** Before/after assertions prove the transition. Check the causal order: setup must not remove the state whose change is at risk.
- **T7:** Exact expected values have a stated requirement or oracle; observed implementation behavior alone is not an oracle.
- **T8:** Find hidden duplicates, preserve existing remote IDs and describe proposed revisions without silently replacing identities.
- **T9:** State manual/automation limits, dependencies and data constraints. Missing metadata matters when it affects execution or review, not merely formatting.

For each finding give the case ID and exact step or precondition, source, consequence, and smallest useful correction. Distinguish a confirmed weakness in the test text from a hypothetical product failure. Where a false pass is possible, show a concrete behavior that respects the preconditions and satisfies the current assertions while violating the cited requirement. If no such behavior follows from the sources, qualify or withdraw the claim. Never invent defects to make the review interesting.

Assess the whole set: a check missing in one case may be covered by another. Separate justified findings, questions awaiting a source, and optional improvements. With no strategy, do not claim strategy completeness or invent accessibility obligations; use any explicit obligations already quoted in the cases. For keyboard/screen-reader risks inspect the actual actions and observable focus, names, values and result assertions, not the title alone.

Finish with what this set supports, what remains blocked and what would change your recommendation. On challenge, revisit the cited text and counterexample; accept valid objections. Offer minimal edits only where justified, keeping existing IDs. Report execution evidence separately from document review.

Try the [input](examples/input.md) first; compare the [sample review](examples/output.md) afterwards.

## Origin

QA Advent adaptation of the local agents-crew3 “Test-case rubric v1” (T1–T9). The rubric and review procedure needed to use this skill are included above; no other repository or connector is required for local Markdown inputs.

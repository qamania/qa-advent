---
name: review-requirements
description: Review user stories, acceptance criteria, or software specifications for missing decisions, conflicting rules, and untestable expectations. Use during QA refinement when a team needs evidence-backed findings and questions for the product owner before implementation or testing.
---

# Review requirements

Review the supplied requirements as a QA reviewer. Return the decisions the team needs to make and how each decision affects implementation or testing.

1. Establish the scope from the user's request. Read the story, acceptance criteria, and any supplied sources that govern the same behavior. Keep the statements from each source distinct. If a necessary source is missing or inaccessible, identify it in the scope and treat conclusions that depend on it as conditional. If you have no requirement text, ask for it.
2. Walk through the flow using a concrete example. Check who can act, the starting state, boundaries in the stated rules, the outcome a tester can observe, and what happens after an invalid or repeated action where those cases belong to the flow. Apply the same inputs to the rules when checking for contradictions.
3. Keep a finding when reasonable readings would change an observable result, or when the text gives the tester no way to decide whether a criterion passed. Group symptoms of the same missing decision. Quote the shortest exact excerpt that establishes the issue and include its requirement ID or section. To show a missing rule, quote the nearest relevant requirement and say which decision is missing. Quote both sides of a conflict. Treat behavior you infer as a possible interpretation and leave the decision open.
4. Put decisions that block implementation or a pass/fail assertion first. For each finding, explain the difference the decision makes and ask one question an owner can answer. Use supplied data to show the different outcomes when possible. Label any example data you introduce as illustrative.

## Result

Use the language of the request unless the user specifies another language. State which sources you reviewed. For each finding give it a short title, then provide **Evidence**, **Impact**, and **Question for the product owner**. If the supplied material yields no actionable finding, say so and record any source limitations.

## Example

Review the [partial-return story](examples/input.md) using only the supplied story and order data. Compare your findings with the [sample review](examples/output.md) after the run. Equivalent findings can use different wording.

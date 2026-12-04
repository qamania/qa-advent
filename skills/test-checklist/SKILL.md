---
name: test-checklist
description: Turn a user story and its acceptance criteria into a short manual test checklist of When / Then items, each naming the criterion it checks, shaped by the test strategy when one is provided. Use when a tester needs a quick pass/fail list to take to a test stand, for example before a sprint demo, from a Jira story or a story pasted as text.
---

# Test checklist

Write a short manual checklist a tester can take to the test environment and complete in one sitting. Each item is one check written as When / Then: the When part is a state the tester can set up plus one action, the Then part is a result the tester can see, and the item names the acceptance criterion it covers.

1. Establish the scope from the user's request. Read the story and its acceptance criteria. If the user gives an issue key and you have a Jira connection, read the issue there. Note any supplied test data, environment rules, or demo decisions separately from the story. If you have no requirement text, ask for it.
2. Check the skill's `references/` folder for a test strategy (a file whose name contains `strategy`). If one exists, read it before writing items and apply what it says about scope, test levels, techniques, priorities, environments, and data. The strategy shapes which checks you write and how; it does not change an expected result the story or a supplied rule defines. When an item exists because of a strategy rule, name that rule in the item. If the strategy conflicts with the story or a supplied rule, keep the story's expected result and record the conflict under Open questions. If the folder has no strategy, continue without one and do not mention it.
3. Give every acceptance criterion at least one item. In the When part, put the starting state the tester can set up with the supplied data and then one action. In the Then part, put the result to observe. Use exact values when a source supports them, and say which source an expected value comes from when it is not the story itself. Describe controls, messages, and errors only as far as a source describes them. Otherwise state what the tester must or must not be able to do. Label example data you introduce as illustrative.
4. Keep the list short. Prefer one item per criterion and stay within two per criterion. Add the second only when a boundary, a repeated action, or a negative case changes what the tester would see for that criterion. A test strategy may require more; add those items and name the rule. Merge items that check the same observation. Leave out implementation detail.
5. When the story leaves a decision open that changes an expected result, do not choose an answer. Keep the item, point to the source you used for the local check if one was supplied, and record the open decision under the checklist.

## Result

Write the whole result in English, whatever language the request is in, and keep the keywords exactly as **When** and **then**. Start with a one-line title naming the story and the data you used. Then give the checklist as Markdown task items in this form:

`- [ ] <criterion ID> — **When** <starting state and one action>, **then** <expected observable result>.`

Put a strategy rule or a supplied rule in brackets after the final full stop of the item, for example `(RET-RULE-03)`. Keep each item to one When and one Then; do not chain several actions or results.

After the checklist, add **Coverage**, listing each criterion with its items, and **Open questions**, with the open decision and the criterion it affects. Write "None" when there are no open questions.

If the user asks you to save the checklist in Jira or another tool, show the exact text and the target first. Save it only after the user approves both, and then report where it was saved.

## Example

Run the skill on the [partial-return story](examples/input.md) using only the supplied story, order data, and demo rule, plus the strategy in [references/test-strategy.md](references/test-strategy.md). The sample therefore contains accessibility items. Compare your checklist with the [sample checklist](examples/output.md) after the run. Equivalent items can use different wording.

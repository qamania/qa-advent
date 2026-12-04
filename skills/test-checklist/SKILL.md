---
name: test-checklist
description: Turn a user story and its acceptance criteria into a short manual test checklist where every item names the criterion it checks. Use when a tester needs a quick pass/fail list to take to a test stand, for example before a sprint demo, from a Jira story or a story pasted as text.
---

# Test checklist

Write a short manual checklist a tester can take to the test environment and complete in one sitting. Each item is one check with an action and a result the tester can see, and it names the acceptance criterion it covers.

1. Establish the scope from the user's request. Read the story and its acceptance criteria. If the user gives an issue key and you have a Jira connection, read the issue there. Note any supplied test data, environment rules, or demo decisions separately from the story. If you have no requirement text, ask for it.
2. Give every acceptance criterion at least one item. Start each item from a state the tester can set up with the supplied data. Write one action and the result to observe. Use exact values when a source supports them, and say which source an expected value comes from when it is not the story itself. Describe controls, messages, and errors only as far as a source describes them. Otherwise state what the tester must or must not be able to do. Label example data you introduce as illustrative.
3. Keep the list short. Prefer one item per criterion and stay within two per criterion. Add the second only when a boundary, a repeated action, or a negative case changes what the tester would see for that criterion. Merge items that check the same observation. Leave out implementation detail.
4. When the story leaves a decision open that changes an expected result, do not choose an answer. Keep the item, point to the source you used for the local check if one was supplied, and record the open decision under the checklist.

## Result

Use the language of the request unless the user specifies another language. Start with a one-line title naming the story and the data you used. Then give the checklist as Markdown task items in this form:

`- [ ] <criterion ID> — <starting state and action>. <expected observable result>.`

After the checklist, add **Coverage**, listing each criterion with its items, and **Open questions**, with the open decision and the criterion it affects. Write "None" when there are no open questions.

If the user asks you to save the checklist in Jira or another tool, show the exact text and the target first. Save it only after the user approves both, and then report where it was saved.

## Example

Run the skill on the [partial-return story](examples/input.md) using only the supplied story, order data, and demo rule. Compare your checklist with the [sample checklist](examples/output.md) after the run. Equivalent items can use different wording.

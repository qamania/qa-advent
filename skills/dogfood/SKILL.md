---
name: dogfood
description: Explore a web application in a browser to investigate a user goal, find defects, and produce a report with reproduction steps and screenshots. Use for exploratory testing, dogfooding, or investigating a browser workflow when the next checks should follow observed behavior.
---

# Dogfood

Explore the application through its UI and leave evidence another tester can follow. Start from the user's goal and choose further checks from what the browser reveals.

Adapted by QA Advent from Vercel's dogfood skill. This version changes browser tooling, exploration scope, reporting, and evidence defaults. See [UPSTREAM.md](UPSTREAM.md) and [LICENSE.txt](LICENSE.txt).

## Start a session

Use the supplied URL, goal, test data, and time limit. If only a URL is supplied, begin with a short exploration of the main user workflow. Start when these inputs are sufficient. Ask for missing access or a decision only when it prevents progress.

Use the available browser tool, such as agent-browser, Playwright, or a browser connector. Read its operating instructions and inspect the current page before interacting. If browser access is unavailable, report the blocker and which checks remain unperformed.

Create a local session directory in the user's requested location or the project's working-artifact directory. Otherwise use `dogfood-output/<session>/`. Give sessions distinct names to preserve earlier evidence. Keep `report.md` and `screenshots/` together. Record the URL, date, browser, viewport, starting state, scope, and any supplied requirement or build reference. Record a build revision only when verified. Create `report.md` at the start with the session header and placeholders. When a time limit is given, record the start time in the session directory.

Keep video recording and browser tracing off. Enable either only when the user explicitly requests it for the current task. Screenshots and numbered steps are the default evidence.

Use test accounts and synthetic data when available. Perform state-changing actions within the user's authorization. Ask before an action that exceeds it, such as a real purchase, refund, deletion of shared data, or external ticket creation. Local report preparation grants no permission to publish it. Keep credentials and authentication state out of the evidence directory. Capture screens without exposing secrets or unrelated personal data.

## Explore and adapt

1. Inspect the starting page, its main actions, messages, and existing data. Follow the workflow relevant to the user's goal. Use UI snapshots or DOM inspection to locate controls and read visible state. Base findings on behavior in the browser. Consult supplied requirements for expected results.
2. Before a meaningful check, briefly record the observation that prompted it and the question it will answer. Tag the entry with the technique it applies: `flow` (a workflow step), `BVA` (boundary values), `EP` (equivalence classes), `state` (repeat, back, reload, sign out and in), or `error-guess`. For example, an existing return may suggest checking whether the available quantity accounts for prior returns. Let the application's response determine the next check.
3. Exercise realistic actions and relevant boundaries, errors, or state transitions. For a numeric rule, try min-1, min, max, and max+1. For an input field, try one valid value and one value per invalid class that applies. For example, the rule "quantity from 1 to 10" leads to 0, 1, 10, and 11. After each action, wait for the resulting UI state and inspect it again. Choose checks that can resolve the user's question or investigate a surprising result. Within a broad exploration, prioritize the main workflow and follow consequential anomalies.
4. Capture evidence as you go. For a state transition, preserve enough of the starting state, action, and result to explain what happened. A static visual issue may need one screenshot. Use readable framing that includes the relevant identifiers and values. Link screenshots from the corresponding steps in the report.
5. When behavior appears wrong, compare it with a named requirement, a supplied rule, or an observable consistency constraint. State that basis. If the expected behavior is unclear, record the observation and the open question. Keep a possible cause labeled as a hypothesis.
6. Retry suspected defects when safe, restoring or documenting the preconditions. Run a suspected defect three times in total and record the result as "reproduced N of M". Keep retries out of the trail as separate entries, so trail counts stay comparable. Preserve intermittent or once-seen observations with their evidence and confidence. If resetting data would exceed authorization, explain why the retry was skipped.
7. Where available, inspect console errors and failed requests relevant to the action under investigation. Clear or mark the console and request logs before the action and read them right after it, so each error belongs to one step rather than to the whole page. Read response bodies only for failed requests and never for sign-in requests. Relate them to the UI outcome before treating them as defects. Record any diagnostic access limitation that affects the conclusion.
8. Update the report after each finding or resolved question. Append each trail entry to the end of `report.md` as it happens, so a session that stops halfway still leaves its trail. When a time limit is given, compare the elapsed time with it after each trail entry. Finish when the goal is answered with evidence, the requested time limit is reached, or a concrete blocker prevents further useful investigation. Treat a goal as answered when its workflow ran end to end, every numeric rule in it got `BVA`, every input field got `EP`, the result was checked with `state`, and at least one `error-guess` was tried. For URL-only exploration, finish after a coherent main workflow and its relevant follow-ups. A session can conclude with zero defects.

## Report the result

Write in the user's language unless they specify another. Keep the report understandable without the chat history. Include the following information in a concise structure appropriate to the session.

- **Session and scope.** Environment, starting data, goal, and expected-result sources.
- **Summary.** The main result and counts: findings, open questions, and trail entries per technique.
- **Findings.** Give each defect a title, user impact, severity with a reason, preconditions, reproduction steps, expected result with its basis, actual result, evidence, and reproduction frequency. Label known training defects on first use. A replay of one stays a replay in the report.
- **Verified conclusions.** State which checks passed and what the evidence establishes. Limit conclusions to the tested data and actions.
- **Open questions and limits.** State what remains uncertain, untested, or blocked. Include any state changes made during the session and the final data state needed for a repeat.
- **Exploration trail.** Keep it as the last section, so entries can be appended. Each entry has its technique tag, what you observed, which next action it prompted, and what that action established. Include enough numbered UI steps and screenshot links to repeat the checks.

Check that every screenshot link resolves, steps match the evidence, and summary counts match the findings. In the final reply link the local report and the clearest evidence, state the main result, and mention material limits. Close browser sessions you created when finished, preserving any user-owned session. Remove helper files such as the start-time record.

## Example

Try the [returns exploration request](examples/input.md). Use the [sample output](examples/output.md) after your run to compare the reasoning and level of evidence. The sample describes a historical run and does not determine the result of a fresh session.

To check a change to this skill, run it against the [mock shop eval](evals/expected.md). The mock has planted defects and decoys, so a run shows both a missed defect and a false finding.

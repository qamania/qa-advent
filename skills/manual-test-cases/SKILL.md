---
name: manual-test-cases
description: Turn a Jira story or Markdown requirements into repeatable manual test cases with independent test data, numbered actions, per-step expectations and source references.
---

# Manual test cases

## 1. Read the story and rules

- For a Jira key, read the current summary, description, acceptance criteria (AC), and relevant decisions in comments. With pasted or local Markdown, use the same inputs from the supplied material. Read the referenced business rules, SRS sections, test strategy, and fixture data needed for this scope.
- Keep requirements, approved clarifications, fixtures, demo rules and open questions distinct. If a requirement leaves the exact result open, assert what the requirement establishes and label any additional demo-specific expectation with its source.

## 2. Design and review the cases

- Map the in-scope criteria to proposed cases. Cover the main flow and applicable negative and boundary behavior. Include validation, permissions, audit, integrations, notifications or other non-functional checks where the story, rules or strategy call for them. If the user asks for specific cases, stay in scope and flag material coverage gaps separately.
- Give each case a title that names the action and outcome, and independently reproducible preconditions and concrete data. State the reset, user role or starting state when it affects the result. Use the exact terms from the requirements and UI.
- Put one test action in each numbered step and pair it with an observable pass/fail expectation. Cite the AC, rule or SRS section at the step that depends on it. For a calculated amount, show the inputs and arithmetic. For a state change, state the expected before and after values. Use Given/When/Then in a step when it makes a condition clearer.
- Before delivery, check that a colleague can run each case from a clean start, tell whether each step passed, and trace the covered criteria. List unresolved decisions and gaps outside the case steps. Report any actual execution separately from the expected results.

Use this Markdown structure for each case. The heading gives the title, and `Requirements` holds preconditions and test data.

```markdown
# <Action and outcome>

Source: <story, AC IDs, and relevant rule or SRS references>

### Requirements
- <Preconditions and test data>

### Steps
1. <Tester action>

   **Expected:** <Observable result and its source>
```

For an offline example, try the [input](examples/input.md) and compare the [sample case](examples/output.md).

## 3. Save to Testomat.io when requested

Follow the [Testomat.io adapter](references/testomat.md). Show the exact case text and destination for approval before any write.

## Origin

QA Advent adaptation of the Detailed Test Cases workflow in Aperture’s `qa-design-tests`. Its `quality-standards.md` and `test-case-format.md` inform case design. Its `publish-testomatio.md` informs the optional save workflow.

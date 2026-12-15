# QA Advent — Agent Skills for QA

A library of Agent Skills and walkthroughs for everyday software testing.

## Releases

The release index records each example or walkthrough and its verified agent environments.

| Day | Skill or guide | Example | Agent environments |
| --- | --- | --- | --- |
| 01 | [Review requirements](skills/review-requirements/SKILL.md) | [Return story](skills/review-requirements/examples/input.md) and [sample review](skills/review-requirements/examples/output.md) | Codex CLI 0.171.0-alpha.13.2, GitHub Copilot CLI 1.0.115-7 |
| 02 | [Connect Jira and Testomat.io over MCP](guides/day-02-mcp.md) | Review a Jira story and check a Testomat.io project | Codex CLI 0.172.0, Codex Desktop |
| 03 | [Reporting bugs](skills/reporting-bugs/SKILL.md) | [Return notes](skills/reporting-bugs/examples/input.md) and [sample bug report](skills/reporting-bugs/examples/output.md) | Codex Desktop |
| 04 | [Test checklist](skills/test-checklist/SKILL.md) | [Return story](skills/test-checklist/examples/input.md) and [sample checklist](skills/test-checklist/examples/output.md) | Codex CLI 0.173.0, Claude Code 2.1.336 |
| 05 | [Dogfood](skills/dogfood/SKILL.md) | [Returns exploration](skills/dogfood/examples/input.md) and [sample report](skills/dogfood/examples/output.md) | Claude Desktop (Sonnet 5.5) |
| 06 | [Manual test cases](skills/manual-test-cases/SKILL.md) | [Notebook return requirements](skills/manual-test-cases/examples/input.md) and [sample test case](skills/manual-test-cases/examples/output.md) | Verification pending for this revision |
| 07 | [Analyzing regression scope](skills/analyzing-regression-scope/SKILL.md) | [Returns Desk formatter change](skills/analyzing-regression-scope/examples/input.md) and [sample retest plan](skills/analyzing-regression-scope/examples/output.md) | Verification pending for installed invocation |
| 08 | [Review test cases](skills/review-test-cases/SKILL.md) | [Partial-return cases](skills/review-test-cases/examples/input.md), [strategy](skills/review-test-cases/examples/strategy.md) and [sample review](skills/review-test-cases/examples/output.md) | Local repository discovery checked in Codex; installed invocation pending |

## Use a skill

In this repository, `skills/` is the source of truth. Relative links expose the entire directory to Codex through `.agents/skills` and to Claude Code through `.claude/skills`, so new skills are available to both. On Windows, Git must be configured to check out symbolic links (see [Git for Windows](https://gitforwindows.org/symbolic-links.html)).

You can install any skill from this repository with `gh skill install`. From the Git project where you want to use the skill, set `SKILL_ID` to the folder name under `skills/` and run the command for your agent. [GitHub CLI installation reference](https://cli.github.com/manual/gh_skill_install)

```sh
SKILL_ID='replace-with-a-skill-folder-name'

# Codex
gh skill install qamania/qa-advent "$SKILL_ID" --agent codex

# Claude Code
gh skill install qamania/qa-advent "$SKILL_ID" --agent claude-code

# GitHub Copilot
gh skill install qamania/qa-advent "$SKILL_ID" --agent github-copilot

# Antigravity
gh skill install qamania/qa-advent "$SKILL_ID" --agent antigravity
```

These commands install into the current project. Add `--scope user` to install for your user account across projects. For manual installation, copy the entire `skills/<id>/` folder, including its examples, into the skill directory your agent uses. [Agent Skills specification](https://agentskills.io/specification)

To try day 01, give your agent `skills/review-requirements/examples/input.md` and ask it to use `review-requirements` to review the story. The skill needs local Markdown access. Both verified environments identified the missing handling-fee rule, cited RET-AC-02, and asked the product owner how the fee should be handled on a partial return. Compare the decisions your agent identifies with the sample review after the run.

To try day 03, give your agent `skills/reporting-bugs/examples/input.md` and ask it to use `reporting-bugs` to draft a bug report. Compare its steps, actual result, and expected result with the sample. The example includes the relevant requirement and evidence as text.

To try day 04, give your agent `skills/test-checklist/examples/input.md` and ask it to use `test-checklist` to make a short manual checklist. Both verified environments gave every acceptance criterion an item that cites its ID, took the EUR 20.00 expectation from the demo stand rule, and kept the handling-fee question open. Compare your checklist with the sample after the run.

To try day 05, give your browser agent `skills/dogfood/examples/input.md` and ask it to use `dogfood`. In the demo, investigate how an earlier return affects the quantity you can return next. Check the report for the observation that prompted each follow-up and screenshots that support the result.

To try day 06, give your agent `skills/manual-test-cases/examples/input.md` and ask it to use `manual-test-cases`. Check that a colleague can repeat the case from its preconditions and tell whether each step passed. You can also use a Jira story. To save approved cases in Testomat.io, connect it as described in the [day 02 guide](guides/day-02-mcp.md).

To try day 08, start a fresh session in this checkout and ask `$review-test-cases` to review `skills/review-test-cases/examples/input.md` before regression. Read the separate strategy afterwards and ask which conclusions it changes. Ask for a counterexample if you disagree with a finding. Compare with the sample review after your own run. This example is a document review; it does not certify the application or screen-reader behavior.

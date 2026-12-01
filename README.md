# QA Advent — Agent Skills for QA

A library of Agent Skills for everyday software testing. Each release includes a skill, a synthetic example you can run, and a sample result.

## Releases

The release index records the example and the agent environments verified for each skill.

| Day | Skill | Example | Agent environments |
| --- | --- | --- | --- |
| 01 | [Review requirements](skills/review-requirements/SKILL.md) | [Return story](skills/review-requirements/examples/input.md) and [sample review](skills/review-requirements/examples/output.md) | Codex CLI 0.171.0-alpha.13.2, GitHub Copilot CLI 1.0.115-7 |

## Use a skill

Install the entire `skills/<id>/` folder in an Agent Skills directory supported by your agent. Follow the agent's installation instructions, then provide your input and ask it to use the skill. Keep the example files with the folder to reproduce the published result. [Agent Skills specification](https://agentskills.io/specification)

To try day 01, give your agent `skills/review-requirements/examples/input.md` and ask it to use `review-requirements` to review the story. The skill needs local Markdown access. Both verified environments identified the missing handling-fee rule, cited RET-AC-02, and asked the product owner how the fee should be handled on a partial return. Compare the decisions your agent identifies with the sample review after the run.

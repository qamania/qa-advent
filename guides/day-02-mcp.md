# Day 02 — Connect Jira and Testomat.io over MCP

Connect Jira and Testomat.io to Codex with OAuth. Both connections work in Codex CLI and in the Codex Desktop app. Use Jira to read a story and add a question for the product owner after reviewing the draft. Use Testomat.io to check the selected test project.

You need a Jira Cloud account that can view the story and add comments, and access to a Testomat.io project with **MCP Server** available from its Tests page. Install the day 01 requirements review skill in the repository you open in Codex. [Skill installation](../README.md#use-a-skill) · [Requirements review skill](../skills/review-requirements/SKILL.md)

## Jira

```sh
codex mcp add atlassian --url https://mcp.atlassian.com/v2/mcp
```

In the browser, select the Jira Cloud site that contains your story. Review the requested permissions and approve access if you want Codex to read the story and post your approved comment. If the server is already configured and needs a new login, run `codex mcp login atlassian`. [Atlassian MCP setup](https://support.atlassian.com/atlassian-ai-gateway/docs/get-started-with-the-atlassian-remote-mcp-server)

## Testomat.io

Open **Tests → ⋯ → MCP Server → Chats** in the project you want to use. Copy the connector URL. Replace the placeholder below with the project ID from that URL or paste your copied URL in full. [Testomat.io connector URL](https://docs.testomat.io/tutorials/connect-chatgpt-to-testomat/#copy-the-connector-url)

```sh
codex mcp add testomat-io --url 'https://mcp.testomat.io/mcp/<TESTOMAT_PROJECT_ID>'
```

Sign in and review the OAuth grant in your browser. The URL selects the project for requests. The grant can cover other projects your account can access, as described on the consent screen.

## Use the connections in Codex Desktop

Codex Desktop and Codex CLI share MCP settings on the same local Codex host. After running the commands above, open **Settings → MCP servers** in the desktop app and check that `atlassian` and `testomat-io` are enabled. If a server asks you to sign in, select **Authenticate**. [Codex MCP configuration](https://developers.openai.com/codex/mcp)

You can also add the servers directly in Desktop. In **Settings → MCP servers**, select **Add server**, choose **Streamable HTTP**, and enter each server name and URL from the commands above. Save the settings, restart the app when prompted, and complete OAuth. [Desktop setup](https://learn.chatgpt.com/docs/extend/mcp#configure-in-the-chatgpt-desktop-app)

In the demo, a Codex Desktop chat identified the connected Testomat.io project and reported its test-case count. You can use the same Jira and Testomat.io prompts below in either client.

## Try both connections

Open a new chat for your repository in Codex Desktop or start a fresh `codex` session from the repository in a terminal. Type `/mcp` to check the servers, then verify access with the prompts below.

> In Jira MCP, open `<JIRA_ISSUE_KEY>` on `<JIRA_SITE>`. Use `review-requirements` to review the story. Draft a short English comment for the product owner. Quote the relevant acceptance criterion, explain how its wording affects a pass/fail assertion, and ask one question. Show me the draft and wait for approval.

Check the quote against the Jira story. After approving the text, send a separate request.

> Check the current comments on `<JIRA_ISSUE_KEY>` via Jira MCP. If the approved comment is absent, post exactly the approved text. Return the direct link to the comment.

Open the link to check that the comment appears on the same story. For the day 01 example, the unresolved €4 fee changes the expected preview of a partial refund and the amount that QA checks in the order history. [Example story](../skills/review-requirements/examples/input.md)

Run this separately for Testomat.io.

> Use Testomat.io MCP to read the connected project. Report its name and the total test-case count if the server gives one. Otherwise, list its suites. Use read operations only.

Verify the project name against the Tests page you started from. An empty project can return a total of zero.

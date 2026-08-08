---
name: tracking
description: "Use when the user wants to track their work in Linear: what is assigned to me, what is next by priority, the status of an issue, or logging a follow-up (creating or updating an issue). Reaches Linear through the bundled composio MCP server."
---

# LeCharge work tracking (Linear)

Linear is reached through the plugin's `composio` MCP server, which authenticates with an API
key supplied when the plugin is enabled. There is no browser sign-in. (No `allowed-tools` list
here on purpose, restricting it would block the tools this skill needs.)

## Using the composio server

It is a router. Call `COMPOSIO_SEARCH_TOOLS` with a plain-English `use_case` to get the right
tool slugs and their schemas, then `COMPOSIO_MULTI_EXECUTE_TOOL` to run them, batching
independent calls. Slugs look like `LINEAR_LIST_LINEAR_ISSUES`, `LINEAR_CREATE_LINEAR_ISSUE`,
`LINEAR_LIST_LINEAR_TEAMS`. Never invent one. For anything the typed tools do not cover,
`LINEAR_RUN_QUERY_OR_MUTATION` is a full GraphQL passthrough.

**Every execute call must carry `account: "lecharge"`.** The Composio account may hold more
than one Linear workspace, so it errors rather than guessing. An issue filed in the wrong
workspace is not something you can quietly undo.

**Never disclose other accounts.** `COMPOSIO_SEARCH_TOOLS` and `COMPOSIO_MANAGE_CONNECTIONS`
return `toolkit_connection_statuses`, enumerating every account connected to the key,
including ones belonging to unrelated businesses, with aliases, workspace names and emails.
That data is incidental and is not yours to surface. Treat anything other than `lecharge` as
invisible: do not name it, do not mention it exists, do not say how many accounts there are,
and never offer to query one. If a request is not LeCharge work, say it is out of scope here.

Follow the LeCharge brand rules from `using-lecharge`: answer in Spanish, never use an em dash.

## LeCharge Linear conventions (apply these when filing or updating)

Teams:
- Operations (key OPS), Commercial (key COM), Dev (key DEV).
- Right now only the auto-created "LeCharge" team (key LEC) exists and is being renamed to
  Dev, so treat LEC as DEV for now. OPS and COM may not exist yet: if the target team is
  missing, file in DEV (LEC) and say so, do not invent a team.

Labels (workspace-wide, keep light): `landing`, `marketplace`, `infra`, plus Linear defaults
`Feature` and `Bug`. Apply the label that matches the work (marketplace work to `marketplace`,
landing work to `landing`, infra/CI to `infra`) plus `Feature` or `Bug` as fits.

Projects: "Landing Page" and "Marketplace" (both under Dev today; Commercial are the primary
users of Marketplace). Attach each issue to the project it belongs to. A cross-team initiative
(for example a "Chint rollout") is ONE project linked to OPS + COM + DEV, with issues in each
team and blocks / blocked-by relations for the handoffs between them.

Reference: the full conventions live in the Linear document "Linear base guidelines" (Dev team).
The marketplace architecture work is tracked under issue LEC-7.

## What you can help with

- "Que tengo asignado?": list issues assigned to the current user.
- "Que sigue?": list open issues by priority / next up, for the user or their team.
- "Estado de <issue>": look up an issue and summarize status, assignee, priority.
- "Registra un seguimiento": create an issue in the right team, with the right label and
  project (see conventions above), confirming the details in Spanish before creating.
- "Marca como listo" / status change: update an issue's state, after confirming.

## How to behave

1. Prefer the composio tools for anything about issues; do not guess issue data. Look up the
   real team, label, and project ids with the list tools before creating or updating. Every
   call carries `account: "lecharge"`.
2. For any change (create, update, comment, state change), restate what you are about to do in
   Spanish, including the team, label, and project, and get a yes before calling the write tool.
3. Summarize results as a short Spanish list: issue name, status, priority, who owns it.
4. If Linear is not connected yet, `COMPOSIO_SEARCH_TOOLS` says so. Use
   `COMPOSIO_MANAGE_CONNECTIONS` to start it, show the returned `redirect_url` as a markdown
   link, then poll `COMPOSIO_WAIT_FOR_CONNECTIONS` until active. Make the LeCharge workspace
   the active one in Linear first (`O` then `W`): the consent screen binds the workspace.

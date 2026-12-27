---
name: tracking
description: "Use when the user wants to track their work in Plane: what is assigned to me, what is next by priority, the status of a work item, or logging a follow-up (creating or updating a work item). Not for lead or client tasks (those are Twenty tasks, via crm). Reaches Plane through the bundled plane MCP server."
---

# LeCharge work tracking (Plane)

Plane is for dev and all other work that is not tied to a specific lead or client. Tasks about
a lead or client belong in Twenty (via `crm`), not Plane. Never copy personal data (names,
emails, phones) of leads or clients into Plane; link back to the Twenty record instead. If the
user asks for their client or lead tasks, or to log a follow-up for a client, route it to `crm`.

Plane is reached through the plugin's `plane` MCP server, which authenticates with the
personal API token each person supplies when the plugin is enabled (`plane_api_key`, with the
workspace in `plane_workspace_slug`, default `lecharge`). There is no browser sign-in. (No
`allowed-tools` list here on purpose, restricting it would block the tools this skill needs.)

## Using the plane server

The server is `https://plane-mcp.lecharge.co/http/api-key/mcp`. It takes two headers: the
personal access token as `Authorization: Bearer <token>` and the workspace slug
(`lecharge`) as `X-Workspace-slug`. Each person uses their own token.

The tools are one per resource (`workitem`, `project`, `label`, `state`, `member`,
`workitem_comment`, `workitem_link`, `workitem_relation`, `module`), each with an `action`
parameter. Look up the exact parameters the server offers instead of guessing them. Never invent
a tool or an action.

**Our Plane is the Community edition, so filtering is limited:**

- `workitem(action="list", project_id=...)` needs a `project_id`. Without it the server answers
  "Page not found".
- `pql` and structured filters are not supported, and `action="count"` does not work. List the
  project (page with `cursor` and `per_page`) and filter the results yourself.
- `workitem(action="search", query="...")` searches the whole workspace by text.
- `workitem(action="retrieve_by_identifier", workitem_identifier="PD-12")` reads one item.
  Add `expand="state,labels,assignees"` to get names instead of ids.
- `member(action="me")` gives your user id, to pick out what is assigned to you.

Follow the LeCharge brand rules from `using-lecharge`: answer in Spanish, never use an em dash.

## LeCharge Plane conventions (apply these when filing or updating)

Workspace `lecharge`. Development work lives in the project **Platform dev** (`PD`). There is
also a `LeCharge` project for business items. There are no separate Operations or Commercial
projects: check the live list with `project(action="list")` and, if the right one is not there,
say so instead of inventing it.

States in Platform dev: `Backlog`, `In progress`, `Needs owner` (a question or approval for the
owner), `On staging`, `Blocked`, `Done`, `Cancelled`.

Labels are per project and name the area (for example `mcp`, `crm`, `billing`, `terminal`,
`hermes`, `ocpp`, `infra`, `ops`, `leti`, `watts`). Look up the labels of the project you are
filing in and use the ones that fit. If none fits, say so and do not create it.

Priorities: `urgent`, `high`, `medium`, `low`, `none`. Use the real value, never a number.

Look up the real project, label, state and member ids with the list actions before creating or
updating.

A write that answers `403` with an HTML page was blocked by the web firewall, which dislikes
text that looks like SQL (for example "delete ... users", or some quoting). Rephrase and retry.

## What you can help with

- "Que tengo asignado?": get your id with `member(action="me")`, list the project's items and
  keep the ones where you are an assignee and the state is not done or cancelled.
- "Que sigue?": list the project's open items and order them by priority.
- "Estado de <item>": `retrieve_by_identifier` and summarize state, assignee, priority, and the
  latest comments (`workitem_comment`).
- "Registra un seguimiento" (for dev or other non-lead work; a follow-up for a client goes to
  `crm`): create a work item in the right project, with the right label,
  confirming the details in Spanish before creating.
- "Marca como listo" / state change: update the work item's state, after confirming.

## How to behave

1. Prefer the plane tools for anything about work items; do not guess data.
2. For any change (create, update, comment, state change), restate what you are about to do in
   Spanish, including the project, label and priority, and get a yes before calling a
   write action. Reads are free.
3. Summarize results as a short Spanish list: identifier, name, state, priority, who owns it.
4. If the plane tools fail with an auth error (`401 invalid_token`), the token is missing,
   expired or revoked. The user creates one at https://plane.lecharge.co (avatar, Settings,
   Personal access tokens), pastes it into the `plane_api_key` setting of the LeCharge Core
   plugin (in Claude Code: `/plugin`, LeCharge Core, Configure options) and restarts the session.

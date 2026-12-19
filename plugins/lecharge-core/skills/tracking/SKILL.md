---
name: tracking
description: "Use when the user wants to track their work in Plane: what is assigned to me, what is next by priority, the status of a work item, or logging a follow-up (creating or updating a work item). Reaches Plane through the bundled plane MCP server."
---

# LeCharge work tracking (Plane)

Plane is reached through the plugin's `plane` MCP server, which authenticates with the
personal API token each person supplies when the plugin is enabled (`plane_api_key`, with the
workspace in `plane_workspace_slug`, default `lecharge`). There is no browser sign-in. (No
`allowed-tools` list here on purpose, restricting it would block the tools this skill needs.)

## Using the plane server

The tools are one per resource, each with an `action` parameter. Examples:

- `workitem(action="list", project_id=..., pql='state__group = "started"')`
- `workitem(action="create", project_id=..., name=...)`

Look up the exact tool names and parameters the server offers instead of guessing them. For
filtering, call `get_pql_reference`: it documents the PQL query language used by the `pql`
parameter. Never invent a tool, an action or a PQL field.

Follow the LeCharge brand rules from `using-lecharge`: answer in Spanish, never use an em dash.

## LeCharge Plane conventions (apply these when filing or updating)

Projects (they replace the old Linear teams):
- `DEV` (Dev, today's LEC), `OPS` (Operations) and `COM` (Commercial).
- File each work item in the project that owns the work. If the target project is missing,
  file in DEV and say so, do not invent a project.

Labels (keep light): `landing`, `marketplace`, `infra`, plus `Feature` and `Bug`. Apply the
label that matches the work (marketplace work to `marketplace`, landing work to `landing`,
infra or CI to `infra`) plus `Feature` or `Bug` as fits.

Priorities: `urgent`, `high`, `medium`, `low`, `none`. Use the real value, never a number.

Modules: use a Plane module for the grouping Linear called a project ("Landing Page",
"Marketplace"). A cross-team initiative (for example a "Chint rollout") is ONE module with work
items in OPS, COM and DEV, and blocking relations for the handoffs between them.

Look up the real project, label, state and module ids with the list actions before creating or
updating.

## What you can help with

- "Que tengo asignado?": list work items assigned to the current user, for example with a PQL
  filter on the assignee.
- "Que sigue?": list open work items by priority, for the user or a project, for example
  `state__group = "started"` ordered by priority.
- "Estado de <item>": look up a work item and summarize state, assignee, priority.
- "Registra un seguimiento": create a work item in the right project, with the right label and
  module, confirming the details in Spanish before creating.
- "Marca como listo" / state change: update the work item's state, after confirming.

## How to behave

1. Prefer the plane tools for anything about work items; do not guess data.
2. For any change (create, update, comment, state change), restate what you are about to do in
   Spanish, including the project, label, priority and module, and get a yes before calling a
   write action. Reads are free.
3. Summarize results as a short Spanish list: work item name, state, priority, who owns it.
4. If the plane server answers with an authentication error, the API token is missing or
   wrong: ask the user to create a personal token in Plane (Profile settings, then Personal
   access tokens) and set it in the plugin settings.

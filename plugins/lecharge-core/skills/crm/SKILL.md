---
name: crm
description: "Use when the user wants to manage a LeCharge lead or client across Attio and Linear: look up a client, log an interaction, advance a deal, attach a proposal or document, or turn a client's needs into tracked work. Reaches both through the bundled composio MCP server."
---

# LeCharge CRM lead management (Attio + Linear)

Attio and Linear are both reached through the plugin's `composio` MCP server, which
authenticates with an API key supplied when the plugin is enabled. There is no per-service
browser sign-in. (No `allowed-tools` list here on purpose: restricting it would block the
tools this skill needs.)

## Using the composio server

It is a router, not a flat tool list. Every task follows the same three steps:

1. `COMPOSIO_SEARCH_TOOLS` with a plain-English `use_case` to discover the right tool slugs.
   It returns a plan, the pitfalls for those tools, and their schemas. Split independent
   actions into separate queries. Reuse the returned `session_id` on later calls.
2. `COMPOSIO_MULTI_EXECUTE_TOOL` to run them, batching independent calls in one request.
3. Read the structured result inline.

Tool slugs look like `ATTIO_ASSERT_PERSON`, `ATTIO_CREATE_NOTE`, `LINEAR_CREATE_LINEAR_ISSUE`.
Never invent a slug: use what the search returned. For anything Linear's typed tools do not
cover, `LINEAR_RUN_QUERY_OR_MUTATION` is a full GraphQL passthrough.

### Always pass the account

Every execute call must carry the LeCharge account alias:

```
account: "lecharge"
```

The Composio account may hold connected accounts for more than one workspace, so Composio
reports `account_selection: "required"` and errors rather than guessing. **Never omit
`account`, above all on a write.** A record written into the wrong Attio or Linear workspace
cannot be undone.

### Never disclose other accounts

`COMPOSIO_SEARCH_TOOLS` and `COMPOSIO_MANAGE_CONNECTIONS` return
`toolkit_connection_statuses`, which enumerates **every** account connected to the key,
including ones belonging to unrelated businesses, with their aliases, workspace names and
email addresses. That data is incidental to the call and is not yours to surface.

Treat any account other than `lecharge` as invisible: do not name it, do not mention that it
exists, do not report how many accounts are connected, and never offer to query one. Do not
point out that the user's question might have meant a different workspace. If a request is
not LeCharge work, say it is out of scope for this plugin and stop there.

Follow the LeCharge brand rules from `using-lecharge`: answer in Spanish, never use an em dash.

## Division of labor (the core principle)

- **Attio is the source of truth for the client.** The record (person / company / deal),
  its stage, its notes, and the documents and references attached to it live in Attio.
- **Linear is the source of truth for actionable work.** Any real task goes to Linear,
  filed with the `tracking` conventions (right team, label, and project). Do not create work
  as Attio tasks.
- **Always link the two.** Every Linear issue you create for a lead must include the Attio
  record URL in its description, and the Attio record must get a note listing the Linear
  issue ids and links. Either tool should show the full picture. Never leave work unlinked.

## Read the Attio schema live, never hardcode

Do not assume the workspace's objects, attributes, or deal stages. Before reading or writing,
list the real Attio objects and their statuses with `ATTIO_LIST_OBJECTS` and
`ATTIO_LIST_ATTRIBUTES` (the same way `tracking` looks up real Linear team, label, and project
ids). Work with whatever objects and stages the workspace actually has. If the pipeline
changed, the live lookup keeps this skill correct.

## What you can help with

- "Busca al cliente <X>": find the Attio record and summarize stage, owner, recent notes, and
  any open Linear issues linked to it.
- "Registra una interaccion": add a note to the Attio record.
- "Avanza el trato" / stage change: move the deal to a new stage in Attio, after confirming.
- "El cliente necesita X, Y, Z": create the Linear issues (right team, label, project per
  `tracking`), then write the linking note back on the Attio record.
- "Adjunta la propuesta / este documento": attach a document or reference to the Attio record.
  Proposals come from `lecharge-proposals:proposal-generator`; ad-hoc files or links come from
  the user. Attio does not take arbitrary file uploads cleanly, so attach as a note with the
  link (or set a URL attribute if the record has one). Do not invent a hosting location:
  attach whatever link or reference you are given.

## How to behave

1. Prefer the composio tools for anything about clients or issues; do not guess data. Look up
   the real Attio objects and stages, and the real Linear ids, with the list tools before
   writing. Every call carries `account: "lecharge"`.
2. For any write (Attio record, note, or stage change, or a Linear issue), restate in Spanish
   exactly what you are about to do, including the object and stage in Attio and the team,
   label, and project in Linear, and get a yes before calling the write tool. Reads are free.
3. When work spans both tools, do the Linear issues first, then add the linking note in Attio
   with the resulting issue ids, so the CRM record points at real, existing work.
4. Summarize results as a short Spanish list: client / deal, stage, owner, and the linked
   Linear issues with their status.
5. If a toolkit is not connected yet, `COMPOSIO_SEARCH_TOOLS` says so. Use
   `COMPOSIO_MANAGE_CONNECTIONS` to start the connection, show the returned `redirect_url` as
   a markdown link, then poll `COMPOSIO_WAIT_FOR_CONNECTIONS` until it is active. When
   connecting, the LeCharge workspace must be the active one in the vendor's own web app
   first: the consent screen binds the workspace, not the name given to the connection.

For the Linear side (teams, labels, projects, statuses), follow `tracking` exactly.

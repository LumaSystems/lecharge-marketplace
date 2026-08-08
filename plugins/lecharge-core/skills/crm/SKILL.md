---
name: crm
description: "Use when the user wants to manage a LeCharge lead or client across Attio and Linear: look up a client, log an interaction, advance a deal, attach a proposal or document, or turn a client's needs into tracked work. Uses the bundled Attio and Linear MCP tools together."
---

# LeCharge CRM lead management (Attio + Linear)

The `lecharge-core` plugin connects both Attio and Linear through its MCP server. The Attio
tools (`mcp__attio__*`) and Linear tools (`mcp__linear-server__*`) appear automatically once
the plugin is enabled. The first time each is used it opens a browser to sign in (OAuth);
after that it is remembered. Everything a rep can see or change is scoped to their own Attio
and Linear permissions. (No `allowed-tools` list here on purpose: restricting it would block
the MCP tools this skill needs.)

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
list the real Attio objects and their statuses with the Attio tools (the same way `tracking`
looks up real Linear team, label, and project ids). Work with whatever objects and stages the
workspace actually has. If the pipeline changed, the live lookup keeps this skill correct.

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

1. Prefer the MCP tools for anything about clients or issues; do not guess data. Look up the
   real Attio objects and stages, and the real Linear ids, with the list tools before writing.
2. For any write (Attio record, note, or stage change, or a Linear issue), restate in Spanish
   exactly what you are about to do, including the object and stage in Attio and the team,
   label, and project in Linear, and get a yes before calling the write tool. Reads are free.
3. When work spans both tools, do the Linear issues first, then add the linking note in Attio
   with the resulting issue ids, so the CRM record points at real, existing work.
4. Summarize results as a short Spanish list: client / deal, stage, owner, and the linked
   Linear issues with their status.
5. If Attio or Linear is not connected yet, tell the user to enable the plugin and complete the
   sign-in for that service, then retry.

For the Linear side (teams, labels, projects, statuses), follow `tracking` exactly.

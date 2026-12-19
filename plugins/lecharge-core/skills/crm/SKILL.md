---
name: crm
description: "Use when the user wants to manage a LeCharge lead or client across Twenty and Plane: look up a client, log an interaction, advance a deal, attach a proposal or document, or turn a client's needs into tracked work. Reaches both through the bundled twenty and plane MCP servers."
---

# LeCharge CRM client management (Twenty + Plane)

Twenty is the CRM and Plane is the work tracker. They are reached through the plugin's two MCP
servers:

- `twenty`: signs in with OAuth (Google sign-in) the first time it connects, and then acts as
  that person with that person's role.
- `plane`: authenticates with the personal API token supplied when the plugin is enabled.

(No `allowed-tools` list here on purpose: restricting it would block the tools these servers
offer.) Look up the exact tool names and parameters each server offers instead of guessing
them. Plane's tools are one per resource with an `action` parameter, and `get_pql_reference`
documents its query language. Never invent a tool.

Follow the LeCharge brand rules from `using-lecharge`: answer in Spanish, never use an em dash.

## Division of labor (the core principle)

- **Twenty is the source of truth for the client.** The record, its stage, its notes, and the
  documents and references attached to it live in Twenty.
- **Plane is the source of truth for actionable work.** Any real task goes to Plane, filed with
  the `tracking` conventions (right project, label, priority and module). Do not create work
  as Twenty tasks.
- **Always link the two.** Every Plane work item you create for a lead must include the Twenty
  record URL in its description, and the Twenty record must get a note listing the Plane work
  item ids and links. Either tool should show the full picture. Never leave work unlinked.

## The Twenty model

- **Companies** carry the custom field `tipoCompania` (Cliente, Partner or Interno) and the
  relation `partner`, which points to another company (the partner that brought or serves the
  client).
- **People** are the contacts, linked to their company.
- **Opportunities** are the deals, with the stages Lead, In Progress, Won, Lost and Repetido.
- **Notes and attachments** hang from any of the above.

Read the live schema before reading or writing (the metadata tools of the twenty server list
the real objects, fields and stages), the same way `tracking` looks up real Plane ids. If the
pipeline changed, the live lookup keeps this skill correct.

## What you can help with

- "Busca al cliente <X>": find the company, its people and opportunities in Twenty, and
  summarize type, partner, stage, owner, recent notes, and any open Plane work items linked to
  it.
- "Registra una interaccion": add a note to the Twenty record.
- "Avanza el trato" / stage change: move the opportunity to a new stage in Twenty, after
  confirming.
- "El cliente necesita X, Y, Z": create the Plane work items (right project, label, priority
  and module per `tracking`), then write the linking note back on the Twenty record.
- "Adjunta la propuesta / este documento": attach the document or reference to the Twenty
  record, as an attachment if you have the file, or as a note with the link. Proposals come
  from `lecharge-proposals:proposal-generator`; ad-hoc files or links come from the user. Do
  not invent a hosting location: attach whatever file or link you are given.

## How to behave

1. Prefer the twenty and plane tools for anything about clients or work; do not guess data.
   Look up the real Twenty objects and stages, and the real Plane ids, before writing.
2. For any write (Twenty record, note, attachment or stage change, or a Plane work item),
   restate in Spanish exactly what you are about to do, including the object and stage in
   Twenty and the project, label, priority and module in Plane, and get a yes before calling
   the write tool. Reads are free.
3. When work spans both tools, create the Plane work items first, then add the linking note in
   Twenty with the resulting ids, so the CRM record points at real, existing work.
4. Summarize results as a short Spanish list: client or deal, type, stage, owner, and the
   linked Plane work items with their state.
5. If the twenty server asks to sign in, tell the user to complete the Google sign-in in the
   browser. If the plane tools fail with an auth error, tell the user to set their Plane token in
   the plugin settings (create it in Plane, Profile settings, then Personal access tokens).

For the Plane side (projects, labels, priorities, modules), follow `tracking` exactly.

---
name: crm
description: "Use when the user wants to manage a LeCharge lead or client in Twenty (the CRM): look up a client, log an interaction, advance a deal, attach a proposal or document, or create tasks for a lead or client (call back, send a proposal, visit, quote). Tasks about a lead or client are Twenty Tasks. Product or dev work is handed off to Plane through tracking. Reaches both through the bundled twenty and plane MCP servers."
---

# LeCharge CRM client management (Twenty)

Twenty is the CRM, and it also holds the tasks about leads and clients. Plane is the work
tracker for dev and all other work. They are reached through the plugin's two MCP servers:

- `twenty`: signs in with OAuth (Google sign-in) the first time it connects, and then acts as
  that person with that person's role.
- `plane`: authenticates with the personal API token supplied when the plugin is enabled.

(No `allowed-tools` list here on purpose: restricting it would block the tools these servers
offer.) Look up the exact tool names and parameters each server offers instead of guessing
them. Plane's tools are one per resource with an `action` parameter, and `get_pql_reference`
documents its query language. Never invent a tool.

Follow the LeCharge brand rules from `using-lecharge`: answer in Spanish, never use an em dash.

## Division of labor (the core principle)

- **Twenty is the source of truth for the client and for the work about the client.** The
  record, its stage, its notes, its documents, and the follow-up tasks (call back, send a
  proposal, visit, quote) all live in Twenty. A follow-up for a lead or client is a **Twenty
  Task**, linked to the company, person or opportunity it is about through the task's targets
  (task targets).
- **Plane is for dev and all other work** that is not tied to a specific lead or client. If a
  client's need is really product or dev work (a feature, a bug, an integration), hand it off
  to `tracking` to create the Plane work item. Do not create Plane work items for lead work.
- **Link back, without personal data.** When you hand work off to Plane, add a note on the
  Twenty record with the Plane work item URL. Do not copy personal data (names, phones,
  emails) into the Plane item: describe the need generically.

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
  summarize type, partner, stage, owner, recent notes, open tasks, and any linked Plane work
  item URLs.
- "Registra una interaccion": add a note to the Twenty record.
- "Avanza el trato" / stage change: move the opportunity to a new stage in Twenty, after
  confirming.
- "El cliente necesita X, Y, Z" / "Hay que llamarlo, enviar propuesta, visitar": create one
  Twenty Task per follow-up on that record (title, due date and assignee when known), linked
  to the company, person or opportunity through the task targets. If one of the needs is
  product or dev work, hand that one to `tracking` for a Plane work item, then add a note on
  the Twenty record with the Plane item URL.
- "Adjunta la propuesta / este documento": attach the document or reference to the Twenty
  record, as an attachment if you have the file, or as a note with the link. Proposals come
  from `lecharge-proposals:proposal-generator`; ad-hoc files or links come from the user. Do
  not invent a hosting location: attach whatever file or link you are given.

## How to behave

1. Prefer the twenty tools for anything about clients and their tasks; do not guess data.
   Look up the real Twenty objects, stages and workspace members before writing.
2. For any write (Twenty record, note, attachment, stage change or task), restate in Spanish
   exactly what you are about to do, including the object, stage, task target, due date and
   assignee, and get a yes before calling the write tool. Reads are free.
3. For dev work, create the Plane work item through `tracking` first, then add the note with
   its URL on the Twenty record, so the CRM points at real, existing work.
4. Summarize results as a short Spanish list: client or deal, type, stage, owner, open tasks
   with due date, and any linked Plane item.
5. If the twenty server asks to sign in, tell the user to complete the Google sign-in in the
   browser. If the plane tools fail with an auth error, tell the user to set their Plane token in
   the plugin settings (create it in Plane, Profile settings, then Personal access tokens).

For the Plane side (projects, labels, priorities, modules), follow `tracking` exactly.

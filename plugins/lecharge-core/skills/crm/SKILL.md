---
name: crm
description: "Use when the user wants to manage a LeCharge lead or client in Twenty (the CRM): look up a client, log an interaction, advance a deal, attach a proposal or document, list their own open tasks, or create tasks for a lead or client (call back, send a proposal, visit, quote). Triggers in Spanish: tarea, seguimiento, llamar, cliente, lead. Tasks about a lead or client are Twenty Tasks. Product or dev work is handed off to Plane through tracking. Reaches both through the bundled twenty and plane MCP servers."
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
  Twenty record with the Plane work item URL. Never copy personal data (names, emails, phones) of leads or clients into Plane; link back to the Twenty record instead.

## The Twenty model

- **Companies** carry the custom field `tipoCompania` (Cliente, Partner or Interno) and the
  relation `partner`, which points to another company (the partner that brought or serves the
  client).
- **People** are the contacts, linked to their company.
- **Opportunities** are the deals, with the stages Lead, In Progress, Won, Lost and Repetido.
- **Notes and attachments** hang from any of the above.

Read the live schema before reading or writing: call `get_workspace_schema` (objects, fields,
relations and select values in one call), the same way `tracking` looks up real Plane ids.
`get_tool_catalog` is the fallback. If the pipeline changed, the live lookup keeps this skill
correct.

## Twenty tool names

Record tools follow the grammar `{operation}_{object}`, for example `find_many_people`. The
operations are `find_one`, `find_many`, `create_one`, `create_many`, `update_one`,
`update_many` and `delete_one`. The `_many` reads and writes take the plural object name
(`find_many_companies`), the `_one` ones the singular (`create_one_attachment`). Build the name
from that grammar for `task`, `taskTarget`, `note`, `noteTarget` and `attachment`, and confirm
it with `learn_tools` (pass your guessed name and it returns the closest real names) before the
first write. When the server shows only `learn_tools` and `execute_tool`, call each tool through
`execute_tool`. Never invent a tool.

To create a task: create the `task` first, then one `taskTarget` record per company, person or
opportunity it is linked to. A note works the same way with `note` and `noteTarget`.

## What you can help with

- "Qué tareas tengo?": list the current workspace member's open Twenty Tasks across clients,
  with due date and the company, person or opportunity each is linked to, soonest due first.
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
- "Adjunta la propuesta / este documento": upload the file and hang it from the deal or the
  company, following "Attach a proposal" below. Offer this after
  `lecharge-proposals:proposal-generator` finishes.

## Attach a proposal

1. Find the company with `find_many_companies`, then its open opportunities. Attach to the
   opportunity when there is one, otherwise to the company. If nothing matches, or several
   do, ask; do not create a company or a deal on your own.
2. Say in Spanish what you will do (file name, size, company or deal) and **get a yes**. Nothing
   is uploaded or written before that.
3. `create_file_upload` with `filename` and `size` (the exact byte length, `wc -c < file`). It
   returns `fileId`, `uploadUrl` and `contentType`.
4. Upload the bytes, without printing the URL:
   `curl -sf -X PUT -H "Content-Type: <contentType>" --data-binary @"<file.pdf>" "<uploadUrl>"`
5. `complete_file_upload` with `fileId`.
6. `create_one_attachment` with `name` (the file name), `file: [{"fileId": "<fileId>",
   "label": "<file name>"}]` and `targetOpportunityId` or `targetCompanyId`.
7. Read the attachment back and report the record it hangs from.

If the upload tools are not offered (they need the "upload file" permission), or the upload
fails from this environment (Cowork may block the network), say so, leave a note on the record
with the file name and where it is saved, and ask the user to drag the PDF onto the record in
Twenty. Do not claim it was attached. Do not invent a hosting location or link. Never create
test records in the live CRM.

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

For the Plane side (projects, states, labels, priorities), follow `tracking` exactly.

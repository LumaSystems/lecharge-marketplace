# CRM lead management skill (Attio + Linear) — design

Date: 2026-07-27
Status: Approved

## Goal

Let Cowork manage a LeCharge lead across two systems working together:
- **Attio** as the source of truth for the client (People/Company/Deal record, stage, notes, attached documents/references).
- **Linear** as the source of truth for actionable work (tasks/issues in the right team + project).

When a lead needs work done, create the tasks in Linear and update the client in Attio with the documents/references and a link back to the Linear work, so either tool shows the full picture.

## Placement & wiring

- New skill `crm` inside the existing **`lecharge-core`** plugin, beside `tracking`. Core is "install first" and already carries the Linear MCP, so the CRM skill inherits both integrations with no extra install.
- Add Attio to `plugins/lecharge-core/.mcp.json` alongside Linear:
  ```json
  "attio": { "type": "http", "url": "https://mcp.attio.com/mcp" }
  ```
  Official hosted Attio MCP. First use opens an OAuth browser sign-in (like Linear); actions run as the signed-in rep, scoped to their Attio permissions. Tools surface as `mcp__attio__*` automatically.
- `using-lecharge` router gains one line so "manage a lead / update a client / CRM" routes to `crm`.
- Update `lecharge-core` plugin.json keywords to include `attio` / `crm`.

## Division of labor (core principle)

- **Attio = client record**: the record, its deal stage, notes, attached documents/references.
- **Linear = actionable work**: any real task goes to Linear using the existing `tracking` conventions (LEC→Dev for now, correct label + project, Spanish confirmation before writes).
- **Cross-linking is mandatory**: every Linear issue created for a lead includes the Attio record URL in its description; the Attio record gets a note listing the Linear issue IDs/links. No orphaned work.

## Schema discovery (no hardcoding)

The skill never assumes objects or deal stages. On each run it lists Attio objects/attributes/statuses live (the way `tracking` looks up real Linear ids) and works with whatever exists. Pipeline changes do not break the skill.

## Documents & references

- **Proposals** from `proposal-generator`: attach the PDF/link to the Attio record (a note with the link, or a URL attribute if the record has one) and optionally create the delivery follow-ups in Linear.
- **Ad-hoc**: any file URL or reference the user provides is attached the same way.
- Attach mechanism = Attio **note-with-link** (Attio's API does not take arbitrary file uploads cleanly). The skill does not invent a hosting location; it attaches whatever link/reference it is given.

## Operations

- **Look up a lead**: find the Attio record; summarize stage, owner, recent notes, and open Linear issues.
- **Log an interaction**: add a note to the Attio record.
- **Advance the deal**: change the Attio stage (after Spanish confirmation).
- **Turn needs into work**: given "this client needs X, Y, Z," create Linear issues (right team/label/project) + write the linking note back in Attio.
- **Attach a document/reference** to the record.

## Behavior guardrails

- Follows all LeCharge brand rules: Spanish, never an em dash (from `using-lecharge`).
- Every write (record/note/stage change in Attio, or Linear issue) is restated in Spanish for a yes before executing. Reads are free.
- If Attio or Linear is not connected, tell the user to enable the plugin and finish the sign-in, then retry.
- No `allowed-tools` restriction (would block the MCP tools the skill needs), matching `tracking`.

## Testing

Extend `scripts/test/` (manifest/lint style) to assert:
- the new `crm` SKILL.md frontmatter is valid (name + description present),
- `plugins/lecharge-core/.mcp.json` contains both `linear` and `attio` servers,
- `using-lecharge` references `crm`.

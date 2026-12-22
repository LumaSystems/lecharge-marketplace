---
name: using-lecharge
description: Use at the start of ANY LeCharge work: proposals, landing-page edits, blogs, on-brand content; investigating why a charging session, payment, charger, invoice or message failed; CRM, lead or client work in Twenty; tracking work in Plane. Establishes the brand rules and routes to the right LeCharge skill.
---

# Using LeCharge

You are working on LeCharge, an EV-charging company. Everything you produce must be
on-brand and consistent across skills. Read this before acting.

## Non-negotiable brand rules

These apply to every LeCharge skill and every piece of output:

1. **Language: Spanish.** All client-facing and site copy is Spanish.
2. **Never use em dashes.** Use commas, colons, or parentheses instead. This is a hard rule.
3. **Design system, exactly.** Near-monochrome with one green accent `#00a15c`
   (`--accent`), SF Pro type, generous whitespace. Use the design tokens verbatim;
   do not invent colors, fonts, or spacing.
4. **Live reference:** https://lecharge.co. When unsure how something should look, match the live site.

The design system is single-sourced in `packages/lecharge-ui` in the marketplace repo
and vendored into each plugin's `assets/`. Each skill reads the copy in its own
`assets/` folder (`tokens.css`, `components.css`, the proposal chassis `proposal-doc.css`
and `proposal-deck.css`, `sprite.svg`, `brand/` logos, and `COMPONENTS.md`).

## Routing: pick the right skill

- The user wants an **on-brand client proposal** (a quote, a commercial proposal, a PDF for a client):
  use `lecharge-proposals:proposal-generator`.
- The user wants to **edit the landing site**: a new blog post, a new landing section,
  a copy change on lecharge.co: use `lecharge-landing:landing-editor`.
- The user wants to **track dev or other non-lead work**: what is assigned to me, what is next,
  work item status, logging a follow-up in Plane: use `lecharge-core:tracking`.
- The user wants to **manage a lead or client** (CRM) in Twenty: look up a client, log an
  interaction, advance a deal, attach a proposal or document, or create tasks for a lead or
  client (call back, send a proposal, visit, quote), which are Twenty Tasks: use
  `lecharge-core:crm`. Sales and commercial tasks go in Twenty; Plane is for dev and all other
  work not tied to a specific lead or client.
- The user asks **why something failed or behaved strangely**: a charging session, payment, charger,
  invoice or message (for example "why was CS-743 cancelled?"): use `lecharge-core:session-investigation`,
  which reads the bundled `lecharge` MCP server (new platform) and the legacy LeCharge Ops
  connector for sessions before the cutover.
- The user wants to **change the tooling itself**: add or edit a skill, add a plugin, change
  the design system, or release so Cowork picks it up: use `lecharge-core:marketplace`.

If the intent is ambiguous, ask one clarifying question, then route.

## First use

This plugin bundles three MCP servers: `lecharge` (platform data), `twenty` (CRM) and `plane`
(work tracking). On first use of `lecharge`, sign in with your @lecharge.co Google account;
the tools you see follow your Hermes role (ADMIN, COMERCIAL or LECTOR). `twenty` signs in the
same way. `plane` uses the API token set when the plugin is enabled.

## How to behave

- Announce which LeCharge skill you are using and why.
- Follow that skill's steps exactly.
- Re-check the brand rules above before you emit any final copy or file.

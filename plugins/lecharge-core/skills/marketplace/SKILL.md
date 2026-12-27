---
name: marketplace
description: Use when changing the LeCharge marketplace repo itself: adding or editing a skill, adding a plugin, changing the design system (tokens, chassis, components, logos), or releasing so Cowork picks the change up. Covers the sync rule that silently reverts edits made in the wrong place.
---

# Updating the LeCharge marketplace

This repo (`lecharge-marketplace`) is the source of every LeCharge Cowork plugin. Read this
before changing anything in it. It exists because two mistakes here are silent: editing a
vendored file that gets overwritten, and shipping a change nobody can install.

## The one rule that bites everyone

**The design system is single-sourced in `packages/lecharge-ui/` and vendored into each
plugin's `assets/`. Edit the source, never the copy.**

These files are vendored, so editing them under `plugins/**/assets/` gets silently reverted
the next time anyone runs `npm run sync`:

```
tokens.css   components.css   proposal-doc.css   proposal-deck.css
sprite.svg   COMPONENTS.md    brand/logo.svg     brand/logo-white.svg
```

Right way:

```bash
# 1. edit the source
$EDITOR packages/lecharge-ui/proposal-deck.css
# 2. push it into every plugin that vendors it
npm run sync
# 3. prove there is no drift
npm run check-sync
```

`npm run check-sync` is the guard. If it reports `design drift detected`, someone edited a
copy. Move the change into `packages/lecharge-ui/` and re-run `npm run sync`.

Anything NOT on that list is plugin-local and is edited in place: `SKILL.md`, the proposal
`builders/` and `contacts.json`, the worked examples under `example/`, `render-pdf.mjs`, and
the product captures under `assets/producto/` (each file needs its entry in `catalog.json`). The sync config lives in `scripts/design-config.mjs`, which is the
authoritative list.

## Repo layout

```
.claude-plugin/marketplace.json     the catalog Cowork reads
packages/lecharge-ui/               design system SOURCE (see the rule above)
plugins/<plugin>/
  .claude-plugin/plugin.json        name, version, deps, userConfig, mcpServers
  .mcp.json                         MCP servers, lecharge-core only
  skills/<skill>/SKILL.md           the skill itself
  skills/<skill>/assets/            vendored design system + plugin-local assets
scripts/                            sync, drift check, tests
```

Three plugins today: `lecharge-core` (orientation, brand, tracking, CRM; everything depends
on it), `lecharge-proposals`, `lecharge-landing`.

## Adding a skill to an existing plugin

1. Create `plugins/<plugin>/skills/<name>/SKILL.md` with frontmatter:
   ```yaml
   ---
   name: <name>
   description: Use when <trigger>. <what it does>.
   ---
   ```
   The `description` is what makes the skill fire, so write it as triggers, not as a
   summary. Add `allowed-tools:` only if the skill should be restricted.
2. If the skill is user facing, route to it from
   `plugins/lecharge-core/skills/using-lecharge/SKILL.md` under "Routing". A skill nobody
   routes to will rarely fire.
3. Bump the plugin `version` (see Releasing).
4. `npm test`.

## Adding a plugin

1. `plugins/<name>/.claude-plugin/plugin.json`:
   ```json
   {
     "name": "lecharge-<name>",
     "displayName": "LeCharge <Name>",
     "version": "0.1.0",
     "description": "<one line>",
     "author": { "name": "LeCharge SAS" },
     "homepage": "https://lecharge.co",
     "keywords": ["lecharge"],
     "dependencies": [{ "name": "lecharge-core" }]
   }
   ```
2. Register it in `.claude-plugin/marketplace.json`. **The `source` must start with `./`**
   (`"./plugins/lecharge-<name>"`). Omitting the `./` makes the Cowork sync hang with no
   error.
3. If it vendors the design system, add its `assets/` dir to `TARGET_DIRS` in
   `scripts/design-config.mjs`, then `npm run sync`.
4. `npm test`.

## What Cowork will silently refuse to ship

Installing a marketplace in Cowork is a server-side clone and index, not a local checkout.
The backend **drops a plugin without reporting it** if the plugin ships heavy or unexpected
content. The symptom is a sync that reports success while one plugin is simply missing, and
the dropped plugin's name never appears in the logs.

Keep every plugin to `.claude-plugin/` plus `skills/`. In particular:

- No `package.json` or lockfile inside a plugin. Declare no npm dependencies. Install what
  you need on demand at runtime, into a cache dir, the way `proposal-generator` installs
  Puppeteer into `~/.cache/lecharge-render`.
- No `bin/` directory. Helper scripts live inside the skill folder and are invoked through
  `${CLAUDE_PLUGIN_ROOT}`.
- Keep binary assets small and few. The product screenshots in `lecharge-proposals` are
  downscaled on purpose.

`claude plugin validate` passes even when the backend rejects a plugin, so it does not
prove anything. If a plugin goes missing, check `~/Library/Logs/Claude/main.log` for
`remoteMarketplace`, `PluginsFetcher` and `RemotePluginManager`, and compare the plugin
count in `fetchAccountScopedRemotePlugins`.

**Fallback that always works:** zip the plugin folder and upload it directly in Cowork
under Plugins, which bypasses marketplace delivery entirely.

## Rendering environment

Cowork blocks Puppeteer's Chrome download but ships a preinstalled Chromium under
`/opt/pw-browsers/`. Install with `PUPPETEER_SKIP_DOWNLOAD=1` and let the renderer find the
browser. `render-pdf.mjs` already auto-detects it and honours `PUPPETEER_EXECUTABLE_PATH`.
Any new skill that renders must do the same rather than assuming a downloadable browser.

## Brand rules apply to this repo too

Everything in `using-lecharge` holds here. The one the tests enforce is **no em dashes**,
in any authored content file, including `SKILL.md` and `COMPONENTS.md`. `npm test` fails on
a single one.

## Releasing so Cowork picks the change up

1. **Bump the version in the changed plugin's `plugin.json`.** Without a bump, installed
   copies keep the old content. Patch for a fix, minor for new capability.
2. Run the full gate:
   ```bash
   npm run check-sync && npm test
   ```
3. Commit on a branch, with the version in the subject, matching the existing history:
   `feat(lecharge-proposals): ship product screenshots (v0.2.0)`.
4. Merge to `main` and push. The marketplace tracks the default branch, so nothing ships
   until it is on `main`.
5. In Cowork, re-sync the marketplace and confirm the plugin count is what you expect.

## Before you call it done

- `npm run check-sync` says `design in sync`.
- `npm test` is fully green.
- The changed plugin's `version` went up.
- If you touched a chassis, `COMPONENTS.md` or a builder, you rendered the three base decks
  and the study document, and looked at every page image. The builders are what every proposal
  is made from, so a broken one ships broken proposals.
- This repo is **public**. No client names, client rates, bank details, client or driver
  personal data, in files or in captures.

import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFile } from 'node:fs/promises';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..', '..');
const read = (p) => readFile(path.join(root, p), 'utf8');
const readJSON = async (p) => JSON.parse(await read(p));
const CORE = 'plugins/lecharge-core';

test('.mcp.json declares plane (header auth) and twenty (OAuth)', async () => {
  const mcp = await readJSON(`${CORE}/.mcp.json`);
  const plane = mcp.mcpServers?.plane;
  assert.ok(plane, 'missing mcpServers.plane');
  assert.equal(plane.type, 'http');
  assert.equal(plane.url, 'https://plane-mcp.lecharge.co/http/api-key/mcp');
  assert.equal(plane.headers?.Authorization, 'Bearer ${user_config.plane_api_key}');
  assert.equal(plane.headers?.['X-Workspace-slug'], '${user_config.plane_workspace_slug}');
  const twenty = mcp.mcpServers?.twenty;
  assert.ok(twenty, 'missing mcpServers.twenty');
  assert.equal(twenty.type, 'http');
  assert.equal(twenty.url, 'https://crm.lecharge.co/mcp');
  assert.equal(twenty.headers, undefined, 'twenty is OAuth only, no header');
});

test('plugin.json userConfig, keywords and version for Plane and Twenty', async () => {
  const m = await readJSON(`${CORE}/.claude-plugin/plugin.json`);
  assert.equal(m.userConfig.plane_api_key.sensitive, true);
  assert.equal(m.userConfig.plane_api_key.required, false, 'a required token would block the whole plugin');
  assert.equal(m.userConfig.plane_workspace_slug.default, 'lecharge');
  for (const k of ['plane', 'twenty']) assert.ok(m.keywords.includes(k), `keyword ${k}`);
  for (const k of ['linear', 'attio']) assert.ok(!m.keywords.includes(k), `keyword ${k} dropped`);
  assert.equal(m.mcpServers, './.mcp.json');
  const [maj, min] = m.version.split('.').map(Number);
  assert.ok(maj > 0 || min >= 7, `version ${m.version} not bumped to 0.7.0 or later`);
});

for (const skill of ['tracking', 'crm']) {
  test(`${skill} SKILL.md uses Plane/Twenty only, no em dash, no vendor slugs`, async () => {
    const md = await read(`${CORE}/skills/${skill}/SKILL.md`);
    assert.match(md, new RegExp(`^---[\\s\\S]*\\bname:\\s*${skill}\\b`, 'm'));
    assert.match(md, /\bdescription:/);
    assert.equal(md.includes('—'), false, 'em dash found');
    assert.doesNotMatch(md, /COMPOSIO_|LINEAR_|ATTIO_/);
    assert.doesNotMatch(md, /state__group/);
    assert.match(md, /auth error/);
    assert.match(md, /Plane/);
    if (skill === 'crm') assert.match(md, /Twenty/);
  });
}

for (const skill of ['tracking', 'crm']) {
  test(`${skill} SKILL.md has no Attio or Linear reference`, async () => {
    const md = await read(`${CORE}/skills/${skill}/SKILL.md`);
    assert.doesNotMatch(md, /attio|linear/i);
  });
}

test('crm creates Twenty Tasks on the record and hands dev work to tracking', async () => {
  const md = await read(`${CORE}/skills/crm/SKILL.md`);
  assert.match(md, /Twenty Tasks?/);
  assert.match(md, /task targets/i);
  assert.match(md, /`tracking`/);
  assert.match(md, /Do not create Plane work items for lead work/);
});

test('tracking says lead and client tasks go to Twenty', async () => {
  const md = await read(`${CORE}/skills/tracking/SKILL.md`);
  assert.match(md, /lead or client[\s\S]{0,40}Twenty/);
  assert.match(md, /not Plane/);
});

test('using-lecharge routes lead tasks to Twenty and has no Attio or Linear', async () => {
  const md = await read(`${CORE}/skills/using-lecharge/SKILL.md`);
  assert.doesNotMatch(md, /attio|linear/i);
  assert.match(md, /Twenty Tasks/);
});

const PD = /Never copy personal data \(names, emails, phones\) of leads or clients into Plane; link back to the Twenty record instead\./;
const flat = (md) => md.replace(/\s+/g, ' ');
const desc = (md) => md.match(/^description: "(.*)"$/m)[1];

test('both skills carry the full personal-data rule', async () => {
  for (const skill of ['crm', 'tracking']) {
    assert.match(flat(await read(`${CORE}/skills/${skill}/SKILL.md`)), PD, skill);
  }
});

test('tracking description has the Twenty boundary and routes client follow-ups to crm', async () => {
  const md = await read(`${CORE}/skills/tracking/SKILL.md`);
  assert.match(desc(md), /Not for lead or client tasks \(those are Twenty tasks, via crm\)/);
  assert.match(flat(md), /route it to `crm`/);
  assert.match(md, /pql` and structured filters are not supported/);
});

test('crm description has Spanish triggers; body names the Twenty tool grammar and task flow', async () => {
  const md = await read(`${CORE}/skills/crm/SKILL.md`);
  for (const t of ['tarea', 'seguimiento', 'llamar', 'cliente', 'lead']) assert.match(desc(md), new RegExp(t), t);
  assert.match(md, /learn_tools/);
  assert.match(md, /get_workspace_schema/);
  assert.match(md, /\{operation\}_\{object\}/);
  assert.match(md, /taskTarget/);
  assert.match(md, /Qué tareas tengo\?/);
  assert.doesNotMatch(md, /as an attachment if you have the file/);
});

test('crm attaches the proposal with the upload tools, after confirmation', async () => {
  const md = await read(`${CORE}/skills/crm/SKILL.md`);
  for (const t of ['create_file_upload', 'complete_file_upload', 'create_one_attachment', 'targetOpportunityId']) assert.match(md, new RegExp(t));
  assert.match(flat(md), /get a yes\*\*\. Nothing is uploaded or written before that/);
});

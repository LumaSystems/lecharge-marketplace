import { test } from 'node:test';
import assert from 'node:assert/strict';
import { execFile } from 'node:child_process';
import { promisify } from 'node:util';
import { readFile, readdir, writeFile, mkdtemp, rm } from 'node:fs/promises';
import os from 'node:os';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const run = promisify(execFile);
const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..', '..');
const SKILL = path.join(root, 'plugins/lecharge-proposals/skills/proposal-generator');
const env = { ...process.env, PYTHONDONTWRITEBYTECODE: '1' };

async function build(params) {
  const dir = await mkdtemp(path.join(os.tmpdir(), 'lc-'));
  const file = path.join(dir, 'params.json');
  await writeFile(file, JSON.stringify(params));
  try {
    const r = await run('python3', [path.join(SKILL, 'builders/build.py'), file, '--out', dir, '--no-render'], { env });
    const folder = path.join(dir, (await readdir(dir, { withFileTypes: true })).find((e) => e.isDirectory()).name);
    const html = (await readdir(folder)).filter((f) => f.endsWith('.html'));
    return { code: 0, stdout: r.stdout, pages: await Promise.all(html.map((f) => readFile(path.join(folder, f), 'utf8'))) };
  } catch (e) {
    return { code: e.code, stdout: e.stdout, stderr: e.stderr, pages: [] };
  } finally {
    await rm(dir, { recursive: true, force: true });
  }
}

const deck = { cliente: 'Cliente Ejemplo', logo: 'sin', comision: { pct: 4, fijo_cop: 100 } };
const SAMPLES = {
  cpo: { base: 'cpo', ...deck },
  espacios: { base: 'espacios', ...deck, precio_venta_kwh: [1700, 2000], energia_kwh: [750, 800], con: ['tabla_inversion'] },
  flotas: { base: 'flotas', ...deck, comision: 'abierta' },
  estudio: {
    base: 'estudio', cliente: 'Edificio Ejemplo', direccion: 'Calle 1', apartamentos: 10, parqueaderos: 10,
    transformador_kva: 75, valor_cop: 1000000, descuento: 'sin', forma_pago: [50, 50], iva: 'antes de IVA',
    banco: 'omitir', aliado_medicion: 'sin',
  },
};

for (const [name, params] of Object.entries(SAMPLES)) {
  test(`base ${name} builds and passes the brand gate`, async () => {
    const r = await build(params);
    assert.equal(r.code, 0, r.stderr);
    assert.equal(r.pages.length, 1);
    assert.match(r.pages[0], /Vigencia/);
  });
}

test('a missing commission is asked for, never defaulted', async () => {
  const r = await build({ base: 'cpo', cliente: 'Cliente Ejemplo', logo: 'sin' });
  assert.equal(r.code, 2);
  assert.deepEqual(JSON.parse(r.stdout).faltan.map((f) => f.campo), ['comision']);
});

test('one deck per salesperson', async () => {
  const r = await build({ ...SAMPLES.cpo, una_por_vendedor: true });
  assert.equal(r.code, 0, r.stderr);
  assert.equal(r.pages.length, 2);
});

test('the brand gate rejects usted, marca blanca, em dash and missing accents', async () => {
  for (const bad of ['usted puede', 'una marca blanca', 'a \u2014 b', 'la solucion']) {
    const r = await build({ ...SAMPLES.cpo, extra: { portada: [`<section class="slide"><p>${bad}</p></section>`] } });
    assert.equal(r.code, 1, bad);
    assert.match(r.stderr, /compuerta de marca/);
  }
});

test('every product capture has a catalog entry and the reverse', async () => {
  const base = path.join(SKILL, 'assets/producto');
  const files = [];
  for (const d of await readdir(base, { withFileTypes: true })) {
    if (d.isDirectory()) for (const f of await readdir(path.join(base, d.name))) if (!f.startsWith('.')) files.push(`${d.name}/${f}`);
  }
  const catalog = JSON.parse(await readFile(path.join(base, 'catalog.json'), 'utf8'));
  assert.deepEqual(catalog.entries.map((e) => e.file).sort(), files.sort());
  for (const e of catalog.entries) for (const k of ['shows', 'use', 'caption', 'refresh']) assert.ok(e[k], `${e.file}: ${k}`);
});

test('client-assets pages pass the brand gate and load without a browser', async () => {
  const code = [
    'import sys; sys.path.insert(0, sys.argv[1])',
    'import assets, brand_gate',
    'logo = {"archivo": "x.png", "estilo": "normal", "ficha": True}',
    'for d in (assets.group_page(logo), assets.season_page(logo, "Feliz", "Navidad", "Que llegue con la carga llena.")):',
    '    assert brand_gate.check(d)[0] == []',
  ].join('\n');
  await run('python3', ['-c', code, path.join(SKILL, '../client-assets')], { env });
});

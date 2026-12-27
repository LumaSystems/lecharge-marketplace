#!/usr/bin/env python3
"""Imágenes de cliente: grupo de WhatsApp, saludo de temporada y logos LeCharge."""
import argparse
import html
import os
import shutil
import subprocess
import sys
from pathlib import Path

SKILL = Path(__file__).resolve().parent
PROPOSALS = SKILL.parent / "proposal-generator"
sys.path.insert(0, str(PROPOSALS / "builders"))

import brand_gate  # noqa: E402
import lc  # noqa: E402

BASE_CSS = """*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1080px;background:#0b0b0b;overflow:hidden;color:#fff;
font-family:-apple-system,BlinkMacSystemFont,"SF Pro Display",Helvetica,Arial,sans-serif;-webkit-font-smoothing:antialiased}
.client{display:flex;align-items:center;justify-content:center;border-radius:40px}
.client.light{background:#fff;padding:48px 56px}
.client.dark{background:#1d1d1f;padding:48px 56px}
.client.bare{border-radius:80px;overflow:hidden}
.client img{display:block;object-fit:contain}"""


def client_block(logo, max_w, max_h):
    if logo["estilo"] == "cuadrado":  # avatar con fondo propio
        return f'<div class="client bare"><img src="{logo["archivo"]}" style="width:{max_h}px;height:{max_h}px" alt=""></div>'
    tone = "dark" if logo["ficha"] else "light"
    return f'<div class="client {tone}"><img src="{logo["archivo"]}" style="width:{max_w}px;max-height:{max_h}px" alt=""></div>'


def page(css, body):
    return f'<!doctype html><html lang="es"><head><meta charset="utf-8"><style>{BASE_CSS}{css}</style></head><body>{body}</body></html>'


def group_page(logo):
    css = """body{display:flex;flex-direction:column;align-items:center;justify-content:center}
.sep{width:190px;height:3px;background:#00a15c;margin:60px 0 64px}.lc{height:170px}"""
    return page(css, client_block(logo, 560, 300) + '<div class="sep"></div><img class="lc" src="lc-white.svg" alt="LeCharge">')


def season_page(logo, title, accent, message):
    css = """.glow{position:absolute;left:50%;top:-320px;width:1100px;height:820px;transform:translateX(-50%);
background:radial-gradient(closest-side,rgba(0,161,92,.30),rgba(0,161,92,0))}
.wrap{position:relative;height:100%;padding:150px 90px 110px;display:flex;flex-direction:column;align-items:center;text-align:center}
h1{font-size:140px;font-weight:800;letter-spacing:-.045em;line-height:.95}h1 span{color:#12b06a;display:block}
p{margin-top:44px;font-size:30px;line-height:1.5;color:rgba(255,255,255,.76);max-width:880px}
.lock{margin-top:auto;display:flex;align-items:center;gap:46px}.lock .sep{width:2px;height:92px;background:#00a15c}
.lock .client{border-radius:22px}.lock .client.light,.lock .client.dark{padding:16px 26px}.lock .lc{height:96px}"""
    body = (f'<div class="glow"></div><div class="wrap"><h1>{html.escape(title)}<span>{html.escape(accent)}</span></h1>'
            f'<p>{html.escape(message)}</p><div class="lock">{client_block(logo, 240, 96)}<div class="sep"></div>'
            '<img class="lc" src="lc-white.svg" alt="LeCharge"></div></div>')
    return page(css, body)


SHOOT = r"""
const path = require('path'), { pathToFileURL } = require('url');
const [home, out, ...jobs] = process.argv.slice(1);
const puppeteer = require(path.join(home, 'node_modules', 'puppeteer'));
const fs = require('fs');
const chrome = process.env.PUPPETEER_EXECUTABLE_PATH || [
  '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', '/usr/bin/chromium', '/usr/bin/chromium-browser',
  '/usr/bin/google-chrome', '/opt/pw-browsers/chromium'].find((p) => { try { return fs.statSync(p).isFile(); } catch { return false; } });
(async () => {
  const b = await puppeteer.launch({ headless: true, args: ['--no-sandbox'], ...(chrome ? { executablePath: chrome } : {}) });
  const p = await b.newPage();
  for (const job of jobs) {
    const [src, png, w, h, transparent] = job.split('|');
    await p.setViewport({ width: +w, height: +h });
    await p.goto(pathToFileURL(src).href, { waitUntil: 'networkidle0' });
    const broken = await p.evaluate(() => [...document.images].some((i) => !i.naturalWidth));
    if (broken) throw new Error('an image did not load in ' + src);
    await p.screenshot({ path: path.join(out, png), omitBackground: transparent === '1' });
  }
  await b.close();
})().catch((e) => { console.error(e.message); process.exit(1); });
"""


def shoot(folder, jobs):
    home = Path(os.environ.get("LECHARGE_RENDER_HOME") or Path.home() / ".cache" / "lecharge-render")
    if not (home / "node_modules" / "puppeteer").is_dir():
        home.mkdir(parents=True, exist_ok=True)
        subprocess.run(["npm", "install", "--prefix", str(home), "puppeteer"], check=True,
                       env=dict(os.environ, PUPPETEER_SKIP_DOWNLOAD="1"))
    subprocess.run(["node", "-e", SHOOT, str(home), str(folder), *jobs], check=True)


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("what", choices=["grupo", "temporada", "logos"])
    ap.add_argument("cliente", nargs="?")
    ap.add_argument("--logo")
    ap.add_argument("--ficha", choices=["si", "no"])
    ap.add_argument("--titulo", default="Feliz")
    ap.add_argument("--destacado", default="Navidad")
    ap.add_argument("--mensaje")
    ap.add_argument("--out")
    a = ap.parse_args(argv)
    if a.what != "logos" and not (a.cliente and a.logo):
        ap.error("grupo y temporada necesitan el nombre del cliente y --logo")
    if a.what == "temporada" and not a.mensaje:
        ap.error("temporada necesita --mensaje")

    slug = lc.slug(a.cliente) if a.what != "logos" else "logos-lecharge"
    folder, delivery = lc.carpetas(a.out, slug)
    folder.mkdir(parents=True, exist_ok=True)
    brand = PROPOSALS / "assets" / "brand"

    if a.what == "logos":
        jobs = []
        for name, source in (("lecharge", "logo.svg"), ("lecharge-blanco", "logo-white.svg")):
            src = folder / f"{name}.html"
            shutil.copyfile(brand / source, folder / f"{name}.svg")
            src.write_text(f'<!doctype html><body style="margin:0"><img src="{name}.svg" style="display:block;width:1200px;height:1200px;object-fit:contain">')
            jobs.append(f"{src}|{name}.png|1200|1200|1")
        made = ["lecharge.png", "lecharge-blanco.png"]
    else:
        shutil.copyfile(brand / "logo-white.svg", folder / "lc-white.svg")
        logo = lc.logo_intake.intake(a.logo, slug, folder)
        if a.ficha:
            logo["ficha"] = a.ficha == "si"
        doc = group_page(logo) if a.what == "grupo" else season_page(logo, a.titulo, a.destacado, a.mensaje)
        errors, _ = brand_gate.check(doc)
        if errors:
            sys.exit("la compuerta de marca falló: " + "; ".join(errors))
        name = f"{'Grupo WhatsApp' if a.what == 'grupo' else a.destacado} - {lc.safe_name(a.cliente)}"
        src = folder / f"{a.what}.html"
        src.write_text(doc, encoding="utf-8")
        made = [f"{name}.png"]
        jobs = [f"{src}|{made[0]}|1080|1080|0"]

    shoot(folder, jobs)
    delivery.mkdir(parents=True, exist_ok=True)
    for f in made:
        if delivery.resolve() != folder.resolve():
            shutil.copyfile(folder / f, delivery / f)
        print(delivery / f)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

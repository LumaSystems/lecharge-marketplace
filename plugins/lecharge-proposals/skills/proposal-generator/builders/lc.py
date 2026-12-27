"""Piezas compartidas por los constructores de propuestas: parámetros, contactos,
bloques de diapositiva, bloques comerciales y la salida (HTML, compuerta, PDF)."""
import datetime
import html
import json
import os
import re
import shutil
import subprocess
import sys
import unicodedata
from pathlib import Path

import brand_gate
import logo as logo_intake

BUILDERS = Path(__file__).resolve().parent
SKILL = BUILDERS.parent
MESES = "enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre".split()


class Faltan(Exception):
    def __init__(self, items):
        super().__init__("faltan parámetros")
        self.items = items


class Invalido(Exception):
    pass


def esc(s):
    return html.escape(str(s), quote=True)


def slug(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-") or "propuesta"


def num(v, dec=None):
    """1.234.567 y 3,8 (formato colombiano)."""
    if dec is None:
        dec = 0 if float(v) == int(float(v)) else len(str(float(v)).split(".")[1])
    s = f"{float(v):,.{dec}f}"
    return s.replace(",", "X").replace(".", ",").replace("X", ".")


def cop(v):
    return f"${num(round(v), 0)}"


def hoy_largo():
    d = datetime.date.today()
    return f"{d.day} de {MESES[d.month - 1]} de {d.year}"


def mes_anio():
    d = datetime.date.today()
    return f"{MESES[d.month - 1].capitalize()} {d.year}"


# ------------------------------------------------------------------ parámetros
def falta(p, campo, pregunta, missing):
    v = p.get(campo)
    if v is None or v == "" or v == [] or v == {}:
        missing.append({"campo": campo, "pregunta": pregunta})


def comision_valida(c):
    """'abierta' o {'pct': x, 'fijo_cop': y}. No hay valor por defecto."""
    if c == "abierta":
        return c
    if isinstance(c, dict) and isinstance(c.get("pct"), (int, float)) and isinstance(c.get("fijo_cop"), (int, float)):
        return c
    raise Invalido('comision debe ser "abierta" o {"pct": número, "fijo_cop": número}')


def texto_comision(c):
    if c == "abierta":
        return "Lo acordamos juntos"
    partes = []
    if c["pct"]:
        partes.append(f"{num(c['pct'])} %")
    if c["fijo_cop"]:
        partes.append(f"{cop(c['fijo_cop'])} COP por kWh")
    return " + ".join(partes) or "$0"


def contactos():
    return json.loads((SKILL / "contacts.json").read_text(encoding="utf-8"))


def persona(key):
    people = contactos()["people"]
    if key not in people:
        raise Invalido(f"contacto desconocido: {key} (disponibles: {', '.join(people)})")
    return people[key]


def contactos_de(p, base):
    """Lista de claves: una propuesta por cada una."""
    reg = contactos()
    if p.get("una_por_vendedor"):
        keys = [k for k, v in reg["people"].items() if v.get("sales")]
    else:
        keys = p.get("contacto") or reg["defaults"][base]
        keys = [keys] if isinstance(keys, str) else keys
    for k in keys:
        persona(k)
    return keys


def linea_contacto(key):
    c = persona(key)
    title = f", {c['title']}" if c.get("title") == "CEO" else ""
    return " &middot; ".join([esc(c["name"]) + title, esc(c["email"]), esc(c["phone"])])


# ------------------------------------------------------------------ íconos y piezas
def svg(body):
    return f'<svg viewBox="0 0 24 24">{body}</svg>'


CHECK = svg('<path d="M20 6 9 17l-5-5"/>')
CK = f'<span class="ck">{CHECK}</span>'
ICONS = {
    "totem": svg('<rect x="6" y="2" width="12" height="13" rx="2"/><path d="M12 15v6M8 21h8M9 6h6"/>'),
    "precio": svg('<path d="M3 17l6-6 4 4 8-8"/><path d="M14 7h7v7"/>'),
    "tarjeta": svg('<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 10h18M7 15h4"/>'),
    "soporte": svg('<path d="M21 12a8 8 0 0 1-8 8H4l2-3a8 8 0 1 1 15-5z"/>'),
    "flota": svg('<rect x="3" y="4" width="18" height="13" rx="2"/><path d="M3 11h18M7 17v3M17 17v3M7 8h.01M17 8h.01"/>'),
    "medidor": svg('<path d="M4 14a8 8 0 0 1 16 0"/><path d="M12 14l4-4"/><path d="M2 20h20"/>'),
    "ruta": svg('<path d="M5 21 9 3h6l4 18"/><path d="M12 6v2M12 11v2M12 16v2"/>'),
    "apoyo": svg('<circle cx="12" cy="12" r="10"/><path d="M8 12l3 3 5-6"/>'),
    "rayo": svg('<path d="M13 2 3 14h7l-1 8 10-12h-7z"/>'),
    "ajuste": svg('<circle cx="12" cy="12" r="3"/><path d="M12 2v4M12 18v4M2 12h4M18 12h4M5 5l3 3M16 16l3 3M19 5l-3 3M8 16l-3 3"/>'),
    "persona": svg('<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>'),
}


def li(b, t):
    return f'<div class="li">{CK}<div><b>{b}</b> {t}</div></div>'


def checks(items):
    return '<div class="checks">' + "".join(li(b, t) for b, t in items) + "</div>"


def keys(items):
    return '<div class="keys">' + "".join(
        f'<div class="k">{CK}<div><b>{b}</b><span>{t}</span></div></div>' for b, t in items) + "</div>"


def scard(n, title, text, icon=None, key=False):
    ico = f'<div class="ico">{ICONS[icon]}</div>' if icon else ""
    return f'<div class="scard{" key" if key else ""}">{ico}<div class="n">{n}</div><h4>{title}</h4><p>{text}</p></div>'


def fstep(i, title, text):
    return f'<div class="fstep"><div class="ix">{i}</div><h4>{title}</h4><p>{text}</p></div>'


def flow(steps):
    return f'<div class="flow f{len(steps)}">' + "".join(fstep(i + 1, *s) for i, s in enumerate(steps)) + "</div>"


def callout(text, dark=True, gap="6mm"):
    ico = f'<span class="ico">{CHECK}</span>' if dark else ""
    return f'<div class="scallout{" dark" if dark else ""}" style="margin-top:{gap}">{ico}<p>{text}</p></div>'


def shot(src, url, alt, cls="shot"):
    return (f'<div class="{cls}"><div class="chrome"><i></i><i></i><i></i><span class="url">{url}</span></div>'
            f'<img src="assets/producto/{src}" alt="{esc(alt)}"></div>')


def split_cap(headline, items, image, tall=False):
    return f"""<div class="split cap{' tall' if tall else ''}">
      <div class="rail"><h4>{headline}</h4>{checks(items)}</div>
      {image}
    </div>"""


class Deck:
    """Arma las diapositivas de un cliente."""

    def __init__(self, ctx):
        self.ctx = ctx

    def client_logo(self):
        lg = self.ctx.get("logo")
        if not lg:
            return ""
        cls = "client-logo" + (" tile" if lg["ficha"] else "") + (" sq" if lg["estilo"] == "cuadrado" else "")
        height = {"ancho": 30, "cuadrado": 54, "normal": 44}[lg["estilo"]]
        return f'<img class="{cls}" style="--cl-h:{height}px" src="{esc(lg["archivo"])}" alt="{esc(self.ctx["cliente"])}">'

    def foot(self):
        return ('<div class="s-foot"><span class="b"><img src="assets/brand/logo.svg" alt="LeCharge">'
                f'<span class="sub">Confidencial</span></span><span class="r">{self.client_logo()}'
                '<span class="pg"></span></span></div>')

    def slide(self, kicker, title, body, lead=None, top=False):
        lead_html = f'<p class="s-lead">{lead}</p>' if lead else ""
        sm = "" if kicker == "La propuesta" else " sm"
        return f"""<section class="slide">
  <div class="s-head">
    <div class="s-kicker">{kicker}</div>
    <h2 class="s-title{sm}">{title}</h2>{lead_html}
  </div>
  <div class="s-body{' top' if top else ''}">
    {body}
  </div>
  {self.foot()}
</section>"""

    def cover(self, kind, eyebrow, h1, sub, meta):
        lock = self.client_logo()
        lock = f'<span class="div"></span>{lock}' if lock else ""
        cells = "".join(f'<div class="cell"><div class="lbl">{a}</div><div class="val">{b}</div></div>' for a, b in meta)
        return f"""<section class="slide cover">
  <div class="glow"></div>
  <div class="cover-inner">
    <div class="lock"><img src="assets/brand/logo.svg" alt="LeCharge">{lock}<span class="div"></span><span class="kind">{kind}</span></div>
    <div class="eyebrow">{eyebrow}</div>
    <h1>{h1}</h1>
    <p class="sub">{sub}</p>
    <div class="meta">{cells}</div>
  </div>
</section>"""

    def cierre(self, big, sub, contact_key):
        return f"""<section class="slide">
  <div class="s-body cierre">
    <div class="big">{big}</div>
    <p class="sub">{sub}</p>
    <div class="scallout dark" style="margin-top:10mm;max-width:215mm">
      <span class="ico">{CHECK}</span>
      <p><b>Contacto:</b> <span class="g">{linea_contacto(contact_key)}</span></p>
    </div>
  </div>
  {self.foot()}
</section>"""

    # ---------------------------------------------- diapositivas comunes
    def resultados(self):
        return self.slide("Resultados &middot; Lo que ya medimos", "Sin aplicación se vende más", """<div class="res">
      <div class="hero">
        <div class="stat"><div class="num">90 %</div><div class="what">de la energía vendida en una estación compartida con cargadores con app</div><div class="how">Mismos conductores, misma estación: la gran mayoría elige el cargador que cobra en el datáfono.</div></div>
        <div class="stat"><div class="num">+39 %</div><div class="what">más ventas que los cargadores con aplicación</div><div class="how">Medido en la misma estación, frente a cargadores vecinos que exigen descargar una aplicación.</div></div>
      </div>
      <div class="quote-card">
        <div class="n">Lo que dicen los conductores &middot; WhatsApp</div>
        <div class="qchat">
          <div class="m us">¿Qué te pareció nuestro servicio de carga sin aplicación?</div>
          <div class="m them">Espectacular</div>
          <div class="m them">Ojalá estén en varios cc de Bogotá</div>
        </div>
        <div class="src">Conversación real de la encuesta que Leti envía al terminar la carga.</div>
      </div>
    </div>""")

    def pago(self):
        def step(img, alt, b, t):
            return (f'<div class="step"><div class="phone sm"><img src="assets/producto/terminal/{img}.webp" alt="{alt}"></div>'
                    f'<p class="cap"><b>{b}</b>{t}</p></div>')
        return self.slide("Experiencia del conductor &middot; Datáfono y Bre-B", "Toca, paga y carga", '<div class="phones g3">'
                          + step("02-eleccion-de-monto", "Elección del monto", "1. Elige cuánto cargar", "Ve kWh, tiempo y costo antes de pagar.")
                          + step("04-metodo-de-pago", "Método de pago", "2. Paga como prefieras", "Datáfono, débito o crédito, o QR de Bre-B.")
                          + step("07-confirmacion", "Carga iniciada", "3. Carga y sigue el avance", "Por WhatsApp con Leti y por QR en el celular.")
                          + "</div>")

    def totem(self, kicker, title, intro):
        items = [("Pantalla táctil.", "El conductor elige el cargador y el monto."),
                 ("Datáfono.", "Débito, crédito o Bre&#8209;B, sin descargar nada."),
                 ("QR de Leti.", "Soporte por WhatsApp desde el mismo tótem.")]
        return self.slide(kicker, title, f"""<div class="totem">
      <div class="rail"><p>{intro}</p>{checks(items)}</div>
      <div class="ph"><img src="assets/producto/totem/totem-sitio.webp" alt="Tótem LeCharge instalado junto a un cargador"><div class="cap">En el sitio</div></div>
      <div class="ph"><img src="assets/producto/totem/totem-detalle.webp" alt="Detalle del tótem: pantalla, datáfono y QR de Leti"><div class="cap">De cerca</div></div>
    </div>""")

    def lealtad(self, flota=False):
        sfx = "-flota" if flota else ""
        if flota:
            title, kicker = "El conductor también puede iniciar", "Conductores &middot; Tarjeta LeCharge y Leti"
            head = "Cada conductor recibe su tarjeta LeCharge por WhatsApp y la guarda en Apple Wallet o Google Wallet."
            items = [("Inicia la carga él mismo.", "Si el bus no se identifica solo, el conductor usa su tarjeta y la sesión queda a nombre del bus y del conductor."),
                     ("Sirve fuera del patio.", "En cualquier punto de la red LeCharge carga con la misma tarjeta y su saldo."),
                     ("Leti, 24 horas por WhatsApp.", "Lee el estado real del cargador, desbloquea el conector, reinicia y pasa el caso a una persona cuando toca.")]
        else:
            title, kicker = "Tu tarjeta en la billetera", "Lealtad &middot; Tarjeta LeCharge"
            head = "El conductor recibe su tarjeta LeCharge por WhatsApp y la guarda en Apple Wallet o Google Wallet."
            items = [("Se identifica con un QR.", "Lo escanea en la pantalla del cargador y su saldo se aplica solo, sin escribir su número."),
                     ("Saldo y vehículo a la vista.", "El crédito que no usó vuelve a la tarjeta y lo ve sin abrir ninguna aplicación."),
                     ("Watts, muy pronto.", "Puntos por cada carga que sirven para pagar las siguientes. Un motivo para volver al mismo punto.")]
        cards = "".join(
            f'<div class="wcard"><img src="assets/producto/lealtad/{k}{sfx}.webp" alt="Tarjeta LeCharge en {n}"><div class="cap">{n}</div></div>'
            for k, n in (("apple", "Apple Wallet"), ("google", "Google Wallet")))
        return self.slide(kicker, title, f'<div class="lealtad"><div class="rail"><h4>{head}</h4>{checks(items)}</div><div class="cards">{cards}</div></div>')

    def leti(self):
        items = [("Consulta antes de responder.", "Lee el estado real de la carga, del cargador y del pago. No inventa."),
                 ("Resuelve en el sitio.", "Desbloquea el conector, reinicia el cargador y envía el video de cómo cargar."),
                 ("Cierra el ciclo.", "Devuelve el saldo no usado como código de crédito y pide una calificación."),
                 ("Escala cuando toca.", "Si el caso lo requiere, pasa la conversación a una persona del equipo LeCharge.")]
        def msg(who, text, t):
            return f'<div class="msg {who}">{text}<span class="tm">{t}</span></div>'
        chat = (msg("me", "Hola Leti, necesito ayuda", "11:42 p.&nbsp;m.")
                + msg("bot", "Hola, soy Leti. Tu carga lleva 8,4 kWh y la batería va en 64 %.", "11:42 p.&nbsp;m.")
                + msg("me", "Detenla, ya me voy", "11:43 p.&nbsp;m.")
                + msg("bot", "Carga detenida, ya puedes desconectar. Lo que no usaste vuelve como crédito.", "11:43 p.&nbsp;m."))
        return self.slide("Soporte al conductor &middot; Leti", "Leti atiende al conductor 24 horas", f"""<div class="split leti">
      <div class="rail"><h4>Un QR en el tótem abre el chat de WhatsApp. Leti ya sabe en qué cargador está el conductor.</h4>{checks(items)}</div>
      <div class="phone"><div class="screen">
        <div class="wa-head"><div class="av">L</div><div><div class="nm">Leti &middot; LeCharge</div><div class="st">en línea</div></div></div>
        <div class="wa-body">{chat}</div>
        <div class="wa-foot"><div class="in">Escribe un mensaje</div><div class="send"></div></div>
      </div></div>
    </div>""")

    # ---------------------------------------------- bloques comerciales
    def condiciones(self, comision, contact_key, cliente, vigencia):
        fila = ("Por cada transacción de carga cobrada en el tótem" if comision != "abierta"
                else "Un porcentaje por transacción, solo cuando se vende")
        rows = [("Comisión LeCharge", fila, texto_comision(comision)),
                ("Equipo en sitio", "Tótem, datáfono e internet, instalados y mantenidos por LeCharge", "Incluido"),
                ("Plataforma", "Panel, precios dinámicos, tarjeta de lealtad y Leti", "Incluida"),
                ("Permanencia", "Cualquiera de las partes puede terminar el acuerdo", "Ninguna"),
                ("Revisión de precios", "Revisamos juntos las tarifas con los datos reales", "A los 30 días")]
        body = "".join(f'<tr><td class="svc">{a}</td><td>{b}</td><td class="num">{c}</td></tr>' for a, b, c in rows)
        para = f"para {esc(cliente)}" if cliente else "mensual"
        return self.slide("Condiciones comerciales", "Sin costos fijos ni permanencia", f"""<table class="stbl">
      <thead><tr><th>Concepto</th><th>Detalle</th><th class="num">Valor</th></tr></thead>
      <tbody>{body}
        <tr class="total"><td class="svc">Costo fijo {para}</td><td>Solo se paga cuando un conductor carga</td><td class="num">$0</td></tr>
      </tbody>
    </table>
    {callout(f'<b>Vigencia {vigencia} días.</b> Contacto: <span class="g">{linea_contacto(contact_key)}</span>', gap="5mm")}""",
                          top=True)


# ------------------------------------------------------------------ salida
def document(title, body, chassis, footer=None):
    meta = f'\n<meta name="lc-footer" content="{esc(footer)}">' if footer else ""
    return f"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<title>{esc(title)}</title>{meta}
<link rel="stylesheet" href="assets/tokens.css">
<link rel="stylesheet" href="assets/{chassis}">
</head>
<body>
{body}
</body>
</html>
"""


def copy_assets(page, folder):
    for rel in sorted(set(re.findall(r'(?:src|href)="(assets/[^"]+)"', page))):
        src = SKILL / rel
        if not src.is_file():
            raise Invalido(f"no existe el archivo {rel}")
        (folder / rel).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src, folder / rel)


def safe_name(s):
    return re.sub(r'[\\/:*?"<>|]+', " ", s).strip()


def carpetas(out, cliente_slug):
    """(carpeta del cliente, carpeta de entrega)."""
    out = out or os.environ.get("LECHARGE_OUTPUT_DIR")
    if out:
        out = Path(out).expanduser().resolve()
        return out / cliente_slug, out
    mac = Path.home() / "Documents" / "LeCharge"
    if mac.is_dir():
        return mac / "clientes" / cliente_slug, Path.home() / "Downloads"
    base = Path("/mnt/outputs") if Path("/mnt/outputs").is_dir() else Path.cwd() / "outputs"
    return base / cliente_slug, base


def render(page_path, pdf_path, png_dir):
    home = Path(os.environ.get("LECHARGE_RENDER_HOME") or Path.home() / ".cache" / "lecharge-render")
    if not (home / "node_modules" / "puppeteer").is_dir():
        home.mkdir(parents=True, exist_ok=True)
        env = dict(os.environ, PUPPETEER_SKIP_DOWNLOAD="1")
        if not (home / "package.json").exists():
            subprocess.run(["npm", "init", "-y"], cwd=home, check=True, capture_output=True)
        subprocess.run(["npm", "install", "puppeteer"], cwd=home, check=True, env=env)
    r = subprocess.run(["node", str(SKILL / "render-pdf.mjs"), str(page_path), str(pdf_path), "--png", str(png_dir)],
                       env=dict(os.environ, LECHARGE_RENDER_HOME=str(home)))
    if r.returncode != 0:
        raise Invalido(f"el render falló (código {r.returncode}); revisa los mensajes de arriba")


BUILD_TEMPLATE = '''#!/usr/bin/env python3
"""{title}. Edita PARAMS y vuelve a correr este archivo para regenerar."""
import glob, os, sys

PARAMS = {params}


def skill_dir():
    cache = glob.glob(os.path.expanduser("~/.claude/plugins/cache/lecharge/lecharge-proposals/*/skills/proposal-generator"))
    cache.sort(key=lambda p: [int(x) for x in p.split(os.sep)[-3].split(".") if x.isdigit()], reverse=True)
    for d in [os.environ.get("LECHARGE_SKILL_DIR"), *cache, {here!r}]:
        if d and os.path.isfile(os.path.join(d, "builders", "build.py")):
            return d
    sys.exit("No encuentro la skill proposal-generator: define LECHARGE_SKILL_DIR")


sys.path.insert(0, os.path.join(skill_dir(), "builders"))
import build

sys.exit(build.run(PARAMS, carpeta=os.path.dirname(os.path.abspath(__file__))))
'''

#!/usr/bin/env python3
"""Compuerta de marca. Uso: brand_gate.py archivo.html [...]

Errores (salida 1): raya larga, "usted", "marca blanca", palabras sin tilde,
títulos más largos que su clase.
Avisos: Watts sin "pronto", promesas sobre la app de un cliente.
"""
import re
import sys
from html.parser import HTMLParser

# Caracteres máximos por clase de título antes de que se desborde.
TITLE_LIMITS = {
    "s-title sm": 34,   # una sola línea en la diapositiva
    "s-title": 44,      # dos líneas
    "cover-h1": 90,     # portada del deck
    "doc-h1": 75,       # portada del documento
    "cierre": 70,       # frase de cierre
    "h": 60,            # sección del documento
}

SIN_TILDE = """informacion solucion tambien energia vehiculo vehiculos estacion electrico electrica
electricos sesion comision facturacion instalacion operacion economica economico
transaccion totem datafono pagina telefono credito debito numero segun conexion ubicacion
tecnico analisis medicion garantia politica politicas automatico codigo linea kilometro
bateria dinamico dinamicos proximos aplicacion dias aqui asi capacitacion reunion atencion
decision gestion plataforma-no electronica confirmacion identificacion potencia-no
administracion rapido""".split()
SIN_TILDE = [w for w in SIN_TILDE if "-no" not in w]

VOID = {"br", "img", "meta", "link", "hr", "input", "source", "path", "circle", "rect", "line"}


class Text(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []      # (tag, classes)
        self.skip = 0
        self.chunks = []
        self.titles = []     # [kind, text, depth]
        self.open_titles = []
        self.sections = [[]]

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        for k in ("alt", "title"):
            if a.get(k):
                self.add(" " + a[k] + " ")
        if tag == "meta" and a.get("name") == "lc-footer":
            self.add(" " + a.get("content", "") + " ")
        if tag in VOID:
            return
        cls = (a.get("class") or "").split()
        self.stack.append((tag, cls))
        if tag in ("style", "script"):
            self.skip += 1
        if tag == "section":
            self.sections.append([])
        parents = [c for _, cs in self.stack[:-1] for c in cs]
        kind = None
        if "s-title" in cls:
            kind = "s-title sm" if "sm" in cls else "s-title"
        elif tag == "h1" and "cover-card" in parents:
            kind = "doc-h1"
        elif tag == "h1":
            kind = "cover-h1"
        elif "big" in cls and "cierre" in parents:
            kind = "cierre"
        elif tag == "h2" and "h" in cls:
            kind = "h"
        if kind:
            self.open_titles.append([kind, "", len(self.stack)])

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                for t in [t for t in self.open_titles if t[2] > i]:
                    self.titles.append((t[0], " ".join(t[1].split())))
                    self.open_titles.remove(t)
                if tag in ("style", "script"):
                    self.skip -= 1
                del self.stack[i:]
                return

    def add(self, s):
        if not self.skip:
            self.chunks.append(s)
            self.sections[-1].append(s)

    def handle_data(self, data):
        self.add(data)
        for t in self.open_titles:
            t[1] += data


def check(html):
    """Devuelve (errores, avisos)."""
    errors, warnings = [], []
    if "\u2014" in html or "&mdash;" in html or "&#8212;" in html:
        errors.append("raya larga (em dash): usa coma, dos puntos o paréntesis")
    p = Text()
    p.feed(html)
    text = "".join(p.chunks).replace("\u2011", "-").replace("\xa0", " ")
    clean = re.sub(r"\S+@\S+|https?://\S+|\S+\.(?:co|com|html|png|webp|jpg|svg)\S*", " ", text)
    if re.search(r"\busted(es)?\b", clean, re.I):
        errors.append('"usted": la marca tutea')
    if re.search(r"marca\s+blanca", clean, re.I):
        errors.append('"marca blanca": no se usa nunca')
    bad = sorted({m.group(0) for w in SIN_TILDE for m in re.finditer(rf"\b{w}\b", clean, re.I)})
    if bad:
        errors.append("palabras sin tilde: " + ", ".join(bad))
    for kind, title in p.titles:
        if len(title) > TITLE_LIMITS[kind]:
            errors.append(f"título {kind} de {len(title)} caracteres (máximo {TITLE_LIMITS[kind]}): {title}")
    for sec in p.sections:
        s = "".join(sec)
        if re.search(r"\bWatts\b", s) and not re.search(r"\bpronto\b", s, re.I):
            warnings.append('Watts sin "pronto": todavía no se ofrecen como disponibles')
    if re.search(r"(su|tu) (app|aplicaci[oó]n)[^.]{0,30}(sigue|seguir[aá]|funciona)", clean, re.I):
        warnings.append("no afirmes que la app del cliente sigue funcionando")
    return errors, warnings


def main(paths):
    failed = False
    for path in paths:
        with open(path, encoding="utf-8") as fh:
            errors, warnings = check(fh.read())
        for w in warnings:
            print(f"AVISO {path}: {w}")
        for e in errors:
            print(f"ERROR {path}: {e}")
        failed = failed or bool(errors)
    if not failed:
        print("compuerta de marca: ok")
    return 1 if failed else 0


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    sys.exit(main(sys.argv[1:]))

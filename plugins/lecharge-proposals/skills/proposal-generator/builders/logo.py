#!/usr/bin/env python3
"""Recibe el logo de un cliente (URL o archivo), lo recorta y decide cómo mostrarlo.

Uso: logo.py <url-o-archivo> <slug> <carpeta-destino>
Imprime JSON: {"archivo", "estilo": "normal"|"ancho"|"cuadrado", "ficha": bool}
  ficha  = va sobre un fondo oscuro (logo solo blanco)
"""
import io
import json
import re
import sys
import urllib.request
from pathlib import Path


def read(source):
    if re.match(r"https?://", source):
        req = urllib.request.Request(source, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.read(20_000_000)
    return Path(source).expanduser().read_bytes()


def shape(ratio):
    if ratio >= 3:
        return "ancho"
    return "normal"


def light(rgb):
    """Un color que se pierde sobre blanco."""
    r, g, b = rgb
    return 0.299 * r + 0.587 * g + 0.114 * b > 185


def hex_rgb(c):
    c = {"white": "#fff", "black": "#000"}.get(c, c).lstrip("#")
    if len(c) == 3:
        c = "".join(x * 2 for x in c)
    return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))


def svg_intake(data, out):
    text = data.decode("utf-8", "replace")
    colors = {c.lower() for c in re.findall(r"(?:fill|stroke|stop-color)\s*[:=]\s*[\"']?\s*(#[0-9a-fA-F]{6}|#[0-9a-fA-F]{3}|white|black)", text)}
    white = bool(colors) and all(light(hex_rgb(c)) for c in colors)
    box = re.search(r"viewBox\s*=\s*[\"']\s*[\d.-]+[ ,]+[\d.-]+[ ,]+([\d.]+)[ ,]+([\d.]+)", text)
    ratio = float(box.group(1)) / float(box.group(2)) if box else 2.0
    out.write_bytes(data)
    return {"archivo": out.name, "estilo": shape(ratio), "ficha": white}


def raster_intake(data, out):
    try:
        from PIL import Image, ImageChops, ImageFilter
    except ImportError:
        sys.exit("Falta Pillow: python3 -m pip install --user pillow")
    im = Image.open(io.BytesIO(data)).convert("RGBA")
    transparent = im.getchannel("A").getextrema()[0] < 250
    opaque_square = False
    if transparent:
        box = im.getchannel("A").point(lambda a: 255 if a > 12 else 0).getbbox()
    else:
        corner = im.getpixel((0, 0))[:3]
        if min(corner) > 240:   # fondo blanco: se puede recortar
            diff = ImageChops.difference(im.convert("RGB"), Image.new("RGB", im.size, corner))
            box = diff.convert("L").point(lambda v: 255 if v > 12 else 0).getbbox()
        else:                   # avatar con fondo de color: se deja completo
            box = None
            opaque_square = abs(im.width / im.height - 1) < 0.15
    if box:
        im = im.crop(box)
    # Ficha oscura si buena parte del borde visible del logo se perdería sobre blanco.
    small = im.copy()
    small.thumbnail((400, 400))
    solid = small.getchannel("A").point(lambda v: 255 if v > 128 else 0)
    padded = Image.new("L", (solid.width + 4, solid.height + 4), 0)
    padded.paste(solid, (2, 2))
    inner = padded.filter(ImageFilter.MinFilter(3)).crop((2, 2, 2 + solid.width, 2 + solid.height))
    edge = ImageChops.subtract(solid, inner).load()
    rgb = small.convert("RGB").load()
    border = [rgb[x, y] for y in range(small.height) for x in range(small.width) if edge[x, y]]
    # Un rectángulo lleno trae su propio fondo: no necesita ficha.
    bbox = solid.getbbox()
    filled = bbox and solid.crop(bbox).histogram()[255] / ((bbox[2] - bbox[0]) * (bbox[3] - bbox[1])) > 0.85
    white = transparent and not filled and bool(border) and sum(light(c) for c in border) / len(border) > 0.35
    if im.height > 240:
        im = im.resize((round(im.width * 240 / im.height), 240), Image.LANCZOS)
    im.save(out, optimize=True)
    style = "cuadrado" if opaque_square else shape(im.width / im.height)
    return {"archivo": out.name, "estilo": style, "ficha": white}


def intake(source, slug, folder):
    data = read(source)
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    head = data[:600].lstrip().lower()
    if head.startswith((b"<svg", b"<?xml")) or b"<svg" in head:
        return svg_intake(data, folder / f"{slug}-logo.svg")
    return raster_intake(data, folder / f"{slug}-logo.png")


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    print(json.dumps(intake(*sys.argv[1:]), ensure_ascii=False))

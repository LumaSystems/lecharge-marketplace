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


def svg_intake(data, out):
    text = data.decode("utf-8", "replace")
    colors = {c.lower() for c in re.findall(r"(?:fill|stroke)\s*[:=]\s*[\"']?\s*(#[0-9a-fA-F]{3,6}|white|black)", text)}
    white = bool(colors) and colors <= {"#fff", "#ffffff", "white"}
    box = re.search(r"viewBox\s*=\s*[\"']\s*[\d.-]+[ ,]+[\d.-]+[ ,]+([\d.]+)[ ,]+([\d.]+)", text)
    ratio = float(box.group(1)) / float(box.group(2)) if box else 2.0
    out.write_bytes(data)
    return {"archivo": out.name, "estilo": shape(ratio), "ficha": white}


def raster_intake(data, out):
    try:
        from PIL import Image, ImageChops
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
    small = im.copy()
    small.thumbnail((200, 200))
    px = [p for p in small.get_flattened_data()] if hasattr(small, "get_flattened_data") else list(small.getdata())
    solid = [p for p in px if p[3] > 128]
    white = transparent and bool(solid) and sum(min(p[:3]) > 225 for p in solid) / len(solid) > 0.95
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

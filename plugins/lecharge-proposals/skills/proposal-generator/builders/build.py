#!/usr/bin/env python3
"""Arma una propuesta LeCharge desde una base.

  build.py params.json [--out CARPETA] [--no-render]
  build.py --plantilla cpo|espacios|flotas|estudio

Salida 2 con JSON {"faltan": [...]} si faltan parámetros: pregunta solo eso.
En el Mac de la empresa deja todo en ~/Documents/LeCharge/clientes/<slug>/ y copia el
PDF a ~/Downloads. En Cowork pasa --out con la carpeta de salidas.
"""
import argparse
import json
import pprint
import shutil
import sys
from pathlib import Path

import base_cpo
import base_espacios
import base_estudio
import base_flotas
import lc

BASES = {"cpo": base_cpo, "espacios": base_espacios, "flotas": base_flotas, "estudio": base_estudio}


def missing_params(p):
    missing = []
    base = p.get("base")
    if base not in BASES:
        return [{"campo": "base", "pregunta": "¿Qué base? cpo (operador o comercio), espacios, flotas o estudio"}]
    if not p.get("generico"):
        lc.falta(p, "cliente", "Nombre del cliente", missing)
        if base != "estudio":
            lc.falta(p, "logo", 'Logo del cliente: archivo o URL, o "sin"', missing)
    BASES[base].faltantes(p, missing)
    return missing


def deck_html(mod, p, ctx, contact, title):
    wanted = [s for s in (p.get("slides") or mod.SLIDES + p.get("con", [])) if s not in p.get("sin", [])]
    unknown = [s for s in wanted if s not in mod.SLIDES + mod.OPCIONALES]
    if unknown:
        raise lc.Invalido(f"diapositivas desconocidas: {unknown}; disponibles: {mod.SLIDES + mod.OPCIONALES}")
    available = list(mod.slides(p, ctx, contact))
    # El orden es el de la base, salvo que "slides" pida otro.
    by_id = dict(available)
    order = wanted if p.get("slides") else [k for k, _ in available if k in wanted]
    out = []
    for key in order:
        if key in by_id:
            out.append(by_id[key])
        out.extend(p.get("extra", {}).get(key, []))  # HTML propio después de esa diapositiva
    return lc.document(title, "\n\n".join(out), "proposal-deck.css")


def run(params, out=None, carpeta=None, render=True):
    p = dict(params)
    missing = missing_params(p)
    if missing:
        print(json.dumps({"faltan": missing}, ensure_ascii=False, indent=2))
        return 2
    try:
        base = p["base"]
        mod = BASES[base]
        cliente = None if p.get("generico") else p["cliente"]
        tema = p.get("tema") or mod.TEMA
        cslug = lc.slug(cliente or f"generica-{base}")
        if carpeta:
            folder, delivery = Path(carpeta), lc.carpetas(out, cslug)[1]
            if str(folder.parent) != str(lc.carpetas(None, cslug)[0].parent):
                delivery = folder.parent
        else:
            folder, delivery = lc.carpetas(out, cslug)
        folder.mkdir(parents=True, exist_ok=True)

        ctx = {"cliente": cliente, "logo": None}
        logo = p.get("logo")
        if cliente and logo and logo != "sin":
            if isinstance(logo, dict) and (folder / logo.get("archivo", "?")).is_file():
                ctx["logo"] = logo
            else:
                source = logo.get("origen") if isinstance(logo, dict) else logo
                ctx["logo"] = lc.logo_intake.intake(source, cslug, folder)
                if isinstance(logo, dict):
                    ctx["logo"].update({k: logo[k] for k in ("estilo", "ficha") if k in logo})
                p["logo"] = ctx["logo"]

        keys = lc.contactos_de(p, base)
        results = []
        for key in keys:
            suffix = f" - {lc.persona(key)['name'].split()[0]}" if len(keys) > 1 else ""
            parts = ["Propuesta LeCharge", cliente, tema] if cliente else ["Propuesta LeCharge", tema]
            name = lc.safe_name(" - ".join(parts) + suffix)
            title = f"Propuesta LeCharge, {cliente}" if cliente else "Propuesta LeCharge"
            page = (mod.html_page(p, ctx, key) if base == "estudio" else deck_html(mod, p, ctx, key, title))
            errors, warnings = lc.brand_gate.check(page)
            for w in warnings:
                print(f"AVISO: {w}")
            if errors:
                raise lc.Invalido("la compuerta de marca falló:\n  " + "\n  ".join(errors))
            lc.copy_assets(page, folder)
            html_path = folder / f"{name}.html"
            html_path.write_text(page, encoding="utf-8")
            if render:
                pdf = folder / f"{name}.pdf"
                pages = folder / "paginas" / lc.slug(name)
                lc.render(html_path, pdf, pages)
                delivery.mkdir(parents=True, exist_ok=True)
                if delivery.resolve() != folder.resolve():
                    shutil.copyfile(pdf, delivery / pdf.name)
                results.append({"pdf": str(delivery / pdf.name), "carpeta": str(folder), "paginas": str(pages)})
            else:
                results.append({"html": str(html_path)})

        build_py = folder / f"build_{cslug.replace('-', '_')}.py"
        if not carpeta:  # al regenerar no se pisa el script que el usuario pudo editar
            build_py.write_text(lc.BUILD_TEMPLATE.format(
                title=f"Propuesta LeCharge, {cliente or tema}",
                params=pprint.pformat(p, width=110, sort_dicts=False), here=str(lc.SKILL)), encoding="utf-8")
        print(json.dumps({"listo": results, "script": str(build_py),
                          "siguiente": "mira TODAS las imágenes de cada carpeta de páginas antes de entregar"},
                         ensure_ascii=False, indent=2))
        return 0
    except (lc.Invalido, KeyError, ValueError, TypeError, OSError) as err:
        print(f"ERROR: {err if isinstance(err, lc.Invalido) else repr(err)}", file=sys.stderr)
        return 1


PLANTILLAS = {
    "cpo": {"base": "cpo", "cliente": None, "logo": None, "comision": None},
    "espacios": {"base": "espacios", "cliente": None, "logo": None, "comision": None,
                 "precio_venta_kwh": None, "energia_kwh": None},
    "flotas": {"base": "flotas", "cliente": None, "logo": None, "comision": None, "cliente_construye": False},
    "estudio": {"base": "estudio", "cliente": None, **{c: None for c, _ in base_estudio.CAMPOS}},
}
OPTIONAL = {"tema": None, "fecha": None, "alcance": None, "contacto": None, "una_por_vendedor": False,
            "vigencia_dias": 30, "con": [], "sin": [], "generico": False}


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("params", nargs="?")
    ap.add_argument("--plantilla", choices=sorted(PLANTILLAS))
    ap.add_argument("--out")
    ap.add_argument("--no-render", action="store_true")
    a = ap.parse_args(argv)
    if a.plantilla:
        mod = BASES[a.plantilla]
        extra = {"diapositivas": mod.SLIDES, "opcionales": mod.OPCIONALES} if a.plantilla != "estudio" else {}
        print(json.dumps({"parametros": PLANTILLAS[a.plantilla], "opcionales": OPTIONAL, **extra}, ensure_ascii=False, indent=2))
        return 0
    if not a.params:
        ap.error("falta params.json")
    text = sys.stdin.read() if a.params == "-" else Path(a.params).read_text(encoding="utf-8")
    return run(json.loads(text), out=a.out, render=not a.no_render)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

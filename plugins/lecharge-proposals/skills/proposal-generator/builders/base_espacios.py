"""Base dueños de espacios: parqueaderos, edificios y comercios que ponen el sitio."""
import lc
from lc import esc

TEMA = "Para dueños de espacios"
SLIDES = ["portada", "totem", "resultados", "reparto", "condiciones", "vias", "pasos", "cierre"]
OPCIONALES = ["tabla_inversion", "pago", "lealtad", "leti"]


def faltantes(p, missing):
    lc.falta(p, "comision", 'Cobro de LeCharge por kWh: ¿porcentaje y COP fijos? (o "abierta")', missing)
    if p.get("comision") not in (None, "abierta"):
        lc.falta(p, "precio_venta_kwh", "Precio de venta al conductor, en COP por kWh: [mínimo, máximo]", missing)
        lc.falta(p, "energia_kwh", "Costo de la energía, en COP por kWh: [mínimo, máximo]", missing)


def rango(v):
    a, b = (v, v) if isinstance(v, (int, float)) else (v[0], v[-1])
    return a, b


def texto_rango(v):
    a, b = rango(v)
    return f"{lc.num(a)}" if a == b else f"{lc.num(a)} a {lc.num(b)}"


def reparto(d, p, comision):
    precio = sum(rango(p["precio_venta_kwh"])) / 2
    energia = sum(rango(p["energia_kwh"])) / 2
    cobro = comision["fijo_cop"] + comision["pct"] * precio / 100
    pe = round(100 * energia / precio)
    pl = round(100 * cobro / precio)
    ph = 100 - pe - pl
    if ph <= 0:
        raise lc.Invalido("con esos precios al dueño del cargador no le queda margen")
    part = lambda i, t, text, v, u: (f'<div class="part"><div class="t"><i>{i}</i>{t}</div><p>{text}</p>'
                                     f'<div class="v">{v}</div><div class="u">{u}</div></div>')
    body = f"""<div class="kwh">
      <div class="total"><span class="n">Venta al conductor</span><span class="big">{texto_rango(p["precio_venta_kwh"])} COP<small>por kWh, aprox.</small></span></div>
      <div class="pct"><div style="flex:{pe}">&asymp; {pe} %</div><div style="flex:{pl}">&asymp; {pl} %</div><div style="flex:{ph}">&asymp; {ph} %</div></div>
      <div class="bar"><div class="s1" style="flex:{pe}">{lc.ICONS["rayo"]}</div><div class="s2" style="flex:{pl}">{lc.ICONS["ajuste"]}</div><div class="s3" style="flex:{ph}">{lc.ICONS["persona"]}</div></div>
      <div class="parts">
        {part(1, "Energía", "Pago al comercializador por los kWh que consume el cargador.", texto_rango(p["energia_kwh"]) + " COP", "por kWh")}
        {part(2, "Cobro de LeCharge", "Operación y plataforma: tótem, internet, sistema de cobro y Leti.", lc.texto_comision(comision).replace(" por kWh", ""), "sobre cada kWh vendido")}
        {part(3, "Dueño del cargador", "Lo que queda después de la energía y del cobro de LeCharge.", f"&asymp; {ph} % de margen", "restante del ingreso")}
      </div>
    </div>"""
    return d.slide("Economía &middot; Cada kWh", "Así se divide cada kWh", body, top=True), ph


def slides(p, ctx, contact):
    d = lc.Deck(ctx)
    cliente = ctx.get("cliente")
    comision = lc.comision_valida(p["comision"])
    margen = None
    reparto_slide = None
    if comision != "abierta":
        reparto_slide, margen = reparto(d, p, comision)

    yield "portada", d.cover(
        "Propuesta comercial", "Para dueños de espacios",
        'Cargadores en tu parqueadero, <span class="g">ganancia por cada kWh</span>',
        "Tú pones el espacio. LeCharge pone el tótem, el internet y el sistema de cobro. Tú eliges si inviertes en los equipos o no.",
        [("Para", esc(cliente or "Dueños de espacios")), ("Por", "LeCharge SAS"),
         ("Fecha", esc(p.get("fecha") or lc.mes_anio())), ("Alcance", esc(p.get("alcance") or "Colombia"))])
    yield "totem", d.totem("Qué pone LeCharge", "Tótem, internet y cobro incluidos",
                           "Un tótem blanco al lado del cargador, con pantalla, datáfono y el QR de Leti. LeCharge lo instala, le pone el internet y lo mantiene. Tú no compras equipo de cobro.")
    yield "resultados", d.resultados()
    if reparto_slide:
        yield "reparto", reparto_slide
    else:
        yield "condiciones", d.condiciones(comision, contact, cliente, p.get("vigencia_dias", 30))
    yield "pago", d.pago()
    yield "lealtad", d.lealtad()
    yield "leti", d.leti()

    gana = f"cerca del {margen} % de cada venta" if margen else "lo que queda de cada venta"
    cobro = lc.texto_comision(comision).replace(" por kWh", "") + " por kWh" if comision != "abierta" else "Lo acordamos juntos"
    via = lambda hi, n, t, items: f'<div class="scard big{" hi" if hi else ""}"><div class="n">{n}</div><h4>{t}</h4>{lc.checks(items)}</div>'
    vias = via(True, "Vía 1 &middot; Tú inviertes", "Compras los equipos y la instalación",
               [("Recibes la ganancia del dueño del cargador,", gana + "."),
                ("LeCharge cobra:", cobro + "."),
                ("El cargador es tuyo", "y LeCharge lo opera, lo cobra y lo soporta.")])
    vias += via(False, "Vía 2 &middot; LeCharge invierte", "LeCharge corre con la implementación",
                [("Tú no inviertes nada.", "Equipos e instalación van por cuenta de LeCharge."),
                 ("Tú recibes un porcentaje mucho más bajo,", "por definir, o un arriendo por el espacio."),
                 ("LeCharge te paga la energía", "que consumen los cargadores.")])
    yield "vias", d.slide("Dos vías &middot; Tú eliges", "Invertir o no, tú decides",
                          f'<div class="grid g2 vias">{vias}</div>' + lc.callout("<b>En las dos vías</b> LeCharge pone el tótem, el internet y el sistema de cobro."))
    rows = [("Cargadores e instalación", "Tú", "LeCharge"), ("Tótem, internet y cobro", "LeCharge", "LeCharge"),
            ("Energía que consumen", "Tú", "LeCharge te la paga"), ("Operación y soporte", "LeCharge", "LeCharge"),
            ("Lo que recibes", gana.capitalize(), "Un porcentaje menor o un arriendo")]
    table = "".join(f'<tr><td>{a}</td><td class="{"yes" if b.startswith("LeCharge") else ""}">{b}</td>'
                    f'<td class="{"yes" if c.startswith("LeCharge") else ""}">{c}</td></tr>' for a, b, c in rows)
    yield "tabla_inversion", d.slide("Quién pone qué", "Las dos vías, lado a lado",
                                     f'<table class="stbl invest"><thead><tr><th>Concepto</th><th>Tú inviertes</th><th>LeCharge invierte</th></tr></thead><tbody>{table}</tbody></table>')
    yield "pasos", d.slide("Cómo arrancamos", "Tres pasos para empezar a vender", lc.flow([
        ("Análisis de red", "Revisamos la capacidad eléctrica disponible en tu espacio y cuántos cargadores soporta."),
        ("Propuesta de implementación", "Con esos datos definimos equipos, ubicación, la vía elegida y los números."),
        ("Cierre y arranque", "Firmamos, instalamos el tótem y el internet, y los cargadores empiezan a vender.")]),
        lead="Primero miramos la red, después armamos la propuesta y por último cerramos para arrancar.")
    yield "cierre", d.cierre('Tú pones el espacio. <span class="g">LeCharge pone el resto.</span>',
                             f"Tótem, internet, sistema de cobro y soporte 24 horas con Leti. Sin costos fijos ni permanencia. Vigencia {p.get('vigencia_dias', 30)} días.", contact)

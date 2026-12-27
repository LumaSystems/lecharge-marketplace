"""Base CPO / retail: operadores de puntos de carga y comercios con cargadores."""
import lc
from lc import esc

TEMA = "Propuesta comercial"
SLIDES = ["portada", "piezas", "resultados", "pago", "totem", "lealtad", "leti", "precios", "condiciones"]
OPCIONALES = ["panel"]


def faltantes(p, missing):
    lc.falta(p, "comision", 'Comisión LeCharge: ¿qué porcentaje y cuántos COP por kWh? (o "abierta" si se acuerda después)', missing)


def slides(p, ctx, contact):
    d = lc.Deck(ctx)
    cliente = ctx.get("cliente")
    nombre = esc(cliente) if cliente else "cualquier red de carga"
    el = esc(cliente) if cliente else "El operador"
    comision = lc.comision_valida(p["comision"])

    yield "portada", d.cover(
        "Propuesta comercial", "Propuesta de solución",
        f'Pago en sitio y precios dinámicos para <span class="g">{nombre}</span>',
        "LeCharge pone el tótem, el datáfono, el internet y la plataforma en cada punto. El conductor carga y paga sin descargar nada, guarda su tarjeta LeCharge en el celular y Leti lo atiende 24 horas por WhatsApp.",
        [("Para", esc(cliente or "Operadores de puntos de carga")), ("Por", "LeCharge SAS"),
         ("Fecha", esc(p.get("fecha") or lc.mes_anio())), ("Alcance", esc(p.get("alcance") or "Colombia"))])

    cards = (lc.scard("Equipo", "Tótem, datáfono e internet", f"LeCharge instala el tótem con datáfono y la conectividad en cada punto. {el} no compra ni mantiene equipo de cobro.", "totem", key=True)
             + lc.scard("Precios dinámicos", "El precio sigue la bolsa", "Tarifa ligada al precio de bolsa de XM, hora a hora, con el margen que definas. Se cobra sola en el datáfono.", "precio")
             + lc.scard("Lealtad", "Tarjeta en el celular", "El conductor guarda su tarjeta LeCharge en Apple Wallet o Google Wallet, ve su saldo y se identifica con un QR.", "tarjeta")
             + lc.scard("Soporte", "Leti, 24 horas por WhatsApp", "Agente de LeCharge que resuelve en el cargador: estado de la carga, pagos, desbloqueos y reinicios, a cualquier hora.", "soporte"))
    yield "piezas", d.slide("La propuesta", "Cuatro piezas, un solo acuerdo", f'<div class="grid g4">{cards}</div>',
                            lead="Cada cargador cobra solo, el precio sigue la energía y el conductor tiene soporte a cualquier hora.")
    yield "resultados", d.resultados()
    yield "pago", d.pago()
    yield "totem", d.totem("Equipo en sitio &middot; Tótem LeCharge", "Así queda el tótem en el sitio",
                           "Un tótem blanco al lado del cargador, con pantalla, datáfono y el QR de Leti. LeCharge lo instala, lo conecta y lo mantiene.")
    panel = lc.split_cap("Ingresos, sesiones y estado de cada cargador, en vivo.",
                         [("Toda la red.", "Energía, ingresos, sesiones y utilización por sitio."),
                          ("Cada sesión.", "Con su energía, su pago y su estado.")],
                         lc.shot("admin/01-resumen.webp", "Panel de administración", "Resumen del panel de administración"))
    yield "panel", d.slide("Plataforma &middot; Panel", "Tu red en una pantalla", panel)
    yield "lealtad", d.lealtad()
    yield "leti", d.leti()
    # Las cifras acompañan las gráficas de assets/producto/precios: si se refrescan, actualízalas.
    precios = """<div class="shots2">
      <div>
        <div class="chart-card">
          <div class="chart-head"><div><div class="n">Precio de bolsa &middot; 60 días</div><h4>Promedio diario y rango del día</h4></div>
            <span class="chip-ok">""" + lc.CHECK + """Datos reales de XM</span></div>
          <img src="assets/producto/precios/bolsa-60-dias.webp" alt="Precio de bolsa de XM, últimos 60 días">
        </div>
        <div class="scallout stat-callout" style="margin-top:5mm"><div class="big">992<small>COP/kWh</small></div>
          <p><b>De 17 a 21 h</b> la bolsa cuesta en promedio 68 % más que el resto del día.</p></div>
      </div>
      <div>
        <div class="chart-card">
          <div class="chart-head"><div><div class="n">Precio por hora &middot; 2 semanas</div><h4>Las horas caras se repiten</h4></div></div>
          <img src="assets/producto/precios/bolsa-mapa-de-calor.webp" alt="Mapa de calor del precio de bolsa por hora y por día">
        </div>
        <p class="figcap"><b>Cada celda es una hora.</b> Las más oscuras son las más caras. Fuente: XM, SiMEM, dataset EC6945.</p>
      </div>
    </div>"""
    yield "precios", d.slide("Precio de la energía &middot; XM", "Energía más cara de 17 a 21 h", precios,
                             lead="Leemos la bolsa de XM cada hora. El precio de la carga puede seguirla, con el margen que definas.")
    yield "condiciones", d.condiciones(comision, contact, cliente, p.get("vigencia_dias", 30))

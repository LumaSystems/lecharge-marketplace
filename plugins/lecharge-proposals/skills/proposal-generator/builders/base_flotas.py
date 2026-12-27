"""Base flotas: operadores de buses o vehículos eléctricos y quienes construyen sus patios.
Las pantallas son de Orion sobre un patio de demostración; sus cifras salen de esas capturas."""
import lc
from lc import esc

TEMA = "Flotas eléctricas"
SLIDES = ["portada", "necesidades", "funciona", "resumen", "plan", "llegadas", "cargadores", "flota",
          "costos", "simulador", "conductores", "etapas", "condiciones", "cierre"]
OPCIONALES = []


def faltantes(p, missing):
    lc.falta(p, "comision", 'Cobro de LeCharge: ¿porcentaje y COP por kWh? (o "abierta" si la economía se arma después)', missing)


def slides(p, ctx, contact):
    d = lc.Deck(ctx)
    cliente = ctx.get("cliente")
    quien = esc(cliente or "tu operación")
    obra = bool(p.get("cliente_construye"))  # el cliente es quien diseña o construye el patio
    comision = lc.comision_valida(p["comision"])
    para_patios = f"para los patios que {quien} diseña y construye" if obra else f"para {quien}"

    yield "portada", d.cover(
        "Propuesta para flotas", "Carga de flotas eléctricas",
        'Cada bus sale cargado a su hora, <span class="g">al menor costo de energía</span>',
        f"La plataforma de flotas de LeCharge {para_patios}: identifica cada bus al conectarse, reparte la capacidad contratada, carga en las horas baratas y muestra el consumo por kilómetro.",
        [("Para", esc(cliente or "Operadores de flotas")), ("Por", "LeCharge SAS"),
         ("Fecha", esc(p.get("fecha") or lc.mes_anio())), ("Alcance", esc(p.get("alcance") or "Patios de buses eléctricos"))])

    cards = (lc.scard("Control", "Control de la flota", "Qué bus está cargando, cuál espera, cuál sale primero y con cuánta batería. Todo el patio en una pantalla.", "flota")
             + lc.scard("Energía", "Eficiencia energética", "Cuánta energía entra por la estación y cuánta llega a cada bus, noche por noche, al precio real de XM.", "medidor")
             + lc.scard("Kilómetros", "Consumo por kilómetro", "Kilómetros del servicio y kWh cargados por bus: de ahí salen el consumo y la salud de la batería.", "ruta")
             + lc.scard("Acompañamiento", "Alguien pendiente", "Diseño, instalación, operación y mantenimiento operativo. Un equipo atento antes y después de arrancar.", "apoyo", key=True))
    yield "necesidades", d.slide("Punto de partida", "Lo que pide quien opera la flota", f'<div class="grid g4">{cards}</div>'
                                 + lc.callout("<b>Las siguientes páginas son pantallas reales</b> sobre un patio de ejemplo de 48 buses, 16 cargadores de 150 kW y 1.500 kW contratados, con precio de bolsa real de XM."))
    yield "funciona", d.slide("Cómo funciona &middot; Una noche en el patio", "Llega, se conecta y sale cargado", lc.flow([
        ("Llega y se conecta", "El personal conecta el bus al cargador libre. No hay que asignar cargadores por adelantado."),
        ("Se identifica solo", "Por Autocharge, tarjeta RFID o la tarjeta del conductor. La plataforma sabe qué bus es y cuándo sale."),
        ("El plan reparte la potencia", "Cada 15 minutos recalcula: respeta la capacidad contratada y busca las horas baratas."),
        ("Sale cargado a su hora", "Si hay más buses que cupo, los encola. Si uno llega tarde o con poca carga, genera una alerta.")])
        + lc.callout("<b>Cargadores de cualquier marca.</b> La plataforma los maneja por OCPP 1.6J o 2.0.1: iniciar, detener, limitar potencia, reiniciar y desbloquear. Sin equipos propietarios.", dark=False, gap="8mm"))
    yield "resumen", d.slide("Plataforma &middot; Resumen", "Todo el patio en una pantalla", lc.split_cap(
        "Lo primero que ve el supervisor: salidas cubiertas, potencia contratada y lo que requiere atención.",
        [("En vivo.", "Listos para salir, buses cargando, potencia y primera salida."),
         ("La línea roja.", "Potencia medida y plan hasta las 08:00, con la capacidad como techo."),
         ("Lo urgente arriba.", "Próximas salidas y alertas en la misma vista.")],
        lc.shot("orion/01-resumen-del-patio.webp", "Resumen del patio &middot; 23:30", "Resumen del patio")))
    yield "plan", d.slide("Plataforma &middot; Plan de carga", "Carga barata, sin pasar el límite", lc.split_cap(
        "El plan de la noche del ejemplo: 47 salidas cubiertas y 9,5 % menos costo que cargar sin control.",
        [("Sigue el precio.", "La carga se mueve a donde la energía está más barata."),
         ("Nunca pasa el límite.", "El patio no supera la capacidad contratada."),
         ("Se recalcula solo.", "Con cada llegada y cada 15 minutos.")],
        lc.shot("orion/02-plan-de-carga.webp", "Plan de carga", "Plan de carga frente a sin control")))
    yield "llegadas", d.slide("Plataforma &middot; Identificación", "Cada bus se identifica solo", lc.split_cap(
        "Qué buses esperan cargador, cuál es el más urgente y antes de qué hora debe conectarse.",
        [("Tres formas.", "Autocharge, tarjeta RFID del bus o tarjeta del conductor."),
         ("Cargador sugerido.", "Según su hora de salida y la prioridad."),
         ("Fila en vivo.", "Quién se conecta cuando se libera un cargador.")],
        lc.shot("orion/03-llegadas.webp", "Llegadas &middot; 23:31", "Buses que esperan cargador")))
    yield "cargadores", d.slide("Plataforma &middot; Cargadores y alertas", "Cargadores y alertas al día", f"""<div class="shots2 cc">
      <div><div class="chart-card"><div class="chart-head"><div><div class="n">Cargadores</div><h4>Estado, potencia y último latido</h4></div></div>
        <img src="assets/producto/orion/04-cargadores.webp" alt="Cargadores del patio con su estado OCPP"></div>
        <p class="figcap"><b>Pausado por el plan</b> es un bus esperando su hora barata. No es una falla.</p></div>
      <div><div class="chart-card"><div class="chart-head"><div><div class="n">Alertas</div><h4>Cada una con responsable y estado</h4></div></div>
        <img src="assets/producto/orion/05-alertas.webp" alt="Alertas abiertas con patio, hora, estado y responsable"></div>
        {lc.callout("<b>Comandos por OCPP</b> desde la plataforma: iniciar, detener, limitar, reiniciar y desbloquear.", gap="5mm")}</div>
    </div>""", lead="Cada cargador en vivo por OCPP. Las alertas se generan solas.")
    yield "flota", d.slide("Plataforma &middot; Flota y consumo", "Consumo y salud de cada bus", '<div class="flota2">'
                           + lc.shot("orion/06-flota.webp", "Flota &middot; 48 buses", "Tabla de la flota")
                           + lc.shot("orion/07-detalle-de-bus.webp", "Detalle del bus", "Detalle de un bus con su consumo por kilómetro")
                           + "</div>" + lc.keys([
                               ("Consumo por kilómetro", "kWh cargados contra los kilómetros del servicio, bus por bus."),
                               ("Salud de la batería", "Estado de salud y carga objetivo por bus."),
                               ("Desde tu Excel", "La flota y el calendario entran desde la hoja que ya usas.")]),
                           lead="Energía, kilómetros, consumo en kWh/km y salud de la batería.")
    yield "costos", d.slide("Plataforma &middot; Costos y ahorro", "Lo que cuesta cada noche", lc.split_cap(
        "Gasto en energía, ahorro frente a cargar sin control y precio efectivo por kWh.",
        [("En el patio de ejemplo.", "$301,2 M en 30 noches, $33,0 M menos que sin control."),
         ("Cada noche con su estado.", "Estimada, provisional, revisada o liquidada, según XM."),
         ("Para contabilidad.", "Resumen mensual por correo y exportación a CSV.")],
        lc.shot("orion/08-costos-y-ahorro.webp", "Costos y ahorro &middot; 30 días", "Costo por noche con y sin plan")))
    ing = f"Para la ingeniería de {quien}" if obra else "Antes de comprar o instalar"
    yield "simulador", d.slide("Antes de construir &middot; Simulador", "Dimensiona antes de instalar", lc.split_cap(
        f"{ing}: cuántos cargadores, de qué potencia y con qué capacidad contratada.",
        [("Compara estrategias.", "Con plan y sin control: listos, costo, pico y espera."),
         ("Dimensiona.", "Cuántos buses salen listos con cada opción."),
         ("Decide el contrato.", "Tarifa fija o bolsa más margen.")],
        lc.shot("orion/09-simulador.webp", "Simulador", "Simulador de dimensionamiento del patio"), tall=True))
    yield "conductores", d.lealtad(flota=True)
    title = f"{quien} construye, LeCharge opera" if obra and cliente and len(f"{cliente} construye, LeCharge opera") <= 34 else "Contigo en todas las etapas"
    yield "etapas", d.slide("Acompañamiento", title, lc.flow([
        ("Diseño", "Estudio de carga del patio, simulación de la noche y dimensionamiento de cargadores y contrato."),
        ("Instalación", "Integramos los cargadores por OCPP, configuramos patio, flota y calendario y capacitamos."),
        ("Operación", "Plan de carga cada noche, alertas y reportes. Leti para los conductores, 24 horas."),
        ("Mantenimiento operativo", "Monitoreo permanente, diagnóstico remoto y aviso cuando hay que ir al sitio.")])
        + lc.callout("<b>Un solo interlocutor</b> desde el diseño hasta la operación de cada noche.", gap="8mm"))
    if comision != "abierta":
        yield "condiciones", d.slide("Condiciones comerciales", "Se paga por lo que se carga",
            f"""<table class="stbl"><thead><tr><th>Concepto</th><th>Detalle</th><th class="num">Valor</th></tr></thead><tbody>
            <tr><td class="svc">Cobro de LeCharge</td><td>Sobre la energía cargada en el patio</td><td class="num">{lc.texto_comision(comision)}</td></tr>
            <tr><td class="svc">Plataforma</td><td>Plan de carga, alertas, reportes y Leti</td><td class="num">Incluida</td></tr>
            </tbody></table><div style="margin-top:5mm"><span class="vig">Vigencia de la oferta: <b>{p.get("vigencia_dias", 30)} días</b></span></div>""", top=True)
    sigue = ("Con eso simulamos la noche y armamos juntos la propuesta económica."
             if comision == "abierta" else "Con eso simulamos la noche y confirmamos los números.")
    yield "cierre", d.cierre('Cada bus cargado a su hora. <span class="g">Cada kilovatio, medido.</span>',
                             f"El siguiente paso es una sesión de trabajo con un patio real: buses, calendario de servicio y capacidad contratada. {sigue} Vigencia {p.get('vigencia_dias', 30)} días.", contact)

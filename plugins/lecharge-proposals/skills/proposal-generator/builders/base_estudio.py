"""Documento de estudio de carga con valor fijo (A4)."""
import lc
from lc import esc

TEMA = "Estudio de carga"
CAMPOS = [
    ("direccion", "Dirección del edificio o sitio"),
    ("apartamentos", "Número de apartamentos o unidades"),
    ("parqueaderos", "Número de parqueaderos"),
    ("transformador_kva", "Capacidad del transformador en kVA"),
    ("valor_cop", "Valor del estudio en COP (antes de descuento)"),
    ("descuento", 'Descuento: {"pct": número, "concepto": "..."} o "sin"'),
    ("forma_pago", "Forma de pago en porcentajes, por ejemplo [anticipo, contra entrega]"),
    ("iva", '¿El valor es "antes de IVA" o "con IVA incluido"?'),
    ("banco", 'Datos bancarios {"banco","tipo","numero","titular","nit"} o "omitir"'),
    ("aliado_medicion", 'Empresa que hace la medición, o "sin"'),
]


def faltantes(p, missing):
    for campo, pregunta in CAMPOS:
        lc.falta(p, campo, pregunta, missing)


def html_page(p, ctx, contact):
    cliente = esc(ctx["cliente"])
    valor = float(p["valor_cop"])
    desc = p["descuento"]
    pct = 0 if desc == "sin" else float(desc["pct"])
    rebaja = valor * pct / 100
    total = valor - rebaja
    forma = [float(x) for x in p["forma_pago"]]
    if round(sum(forma)) != 100:
        raise lc.Invalido("forma_pago debe sumar 100")
    dias = int(p.get("dias_medicion", 7))
    vig = int(p.get("vigencia_dias", 30))
    apts = int(p["apartamentos"])
    kva = lc.num(p["transformador_kva"])
    hoy = p.get("situacion") or "Antes de que lleguen los siguientes vehículos eléctricos, hay que saber cuánta capacidad queda libre."
    person = lc.persona(contact)

    rows = f'<tr><td class="svc">Estudio de carga eléctrica</td><td>Medidor instalado y retirado, medición de {dias} días, informe y recomendación</td><td class="num">{lc.cop(valor)}</td></tr>'
    if pct:
        rows += f'<tr><td class="svc">{esc(desc.get("concepto") or "Descuento")}</td><td>{lc.num(pct)} % sobre el valor del estudio</td><td class="num neg">-{lc.cop(rebaja)}</td></tr>'
    rows += f'<tr class="total"><td class="svc">Total</td><td>Equivale a {lc.cop(total / apts)} por apartamento</td><td class="num">{lc.cop(total)}</td></tr>'

    momentos = ["al aprobar la propuesta", "a la entrega del informe"] if len(forma) == 2 else [f"pago {i + 1}" for i in range(len(forma))]
    pagos = "".join(f'<tr><td class="svc">{lc.num(f)} %</td><td>{m.capitalize()}</td><td class="num">{lc.cop(total * f / 100)}</td></tr>'
                    for f, m in zip(forma, momentos))
    banco = ""
    if p["banco"] != "omitir":
        b = p["banco"]
        cells = [("Banco", b["banco"]), ("Cuenta", f'{b["tipo"]} {b["numero"]}'), ("Titular", b["titular"]), ("NIT", b["nit"])]
        banco = '<div class="bank">' + "".join(f'<div class="cell"><div class="lbl">{a}</div><div class="val">{esc(v)}</div></div>' for a, v in cells) + "</div>"
    aliado = "" if p["aliado_medicion"] == "sin" else f'<div class="li"><span class="mk"></span><div>La medición y el análisis técnico los hace {esc(p["aliado_medicion"])}, aliado de LeCharge.</div></div>'
    footer = f"Propuesta estudio de carga, {ctx['cliente']}"

    body = f"""<section class="page">
  <div class="cover-card">
    <div class="glow"></div>
    <img class="doc-logo" src="assets/brand/logo-white.svg" alt="LeCharge">
    <div class="eyebrow">Propuesta de estudio de carga</div>
    <h1>Estudio de carga eléctrica para <span class="g">{cliente}</span></h1>
    <p class="lede">Una medición real en el transformador para saber cuántos cargadores de vehículos eléctricos caben hoy, a qué hora y con qué potencia, antes de invertir en uno solo.</p>
  </div>
  <div class="meta">
    <div class="cell"><div class="lbl">Preparado para</div><div class="val">{cliente}, {esc(p["direccion"])}</div></div>
    <div class="cell"><div class="lbl">Preparado por</div><div class="val">LeCharge SAS</div></div>
    <div class="cell"><div class="lbl">Fecha</div><div class="val">{esc(p.get("fecha") or lc.hoy_largo())}</div></div>
    <div class="cell"><div class="lbl">Documento</div><div class="val">Propuesta comercial, Confidencial</div></div>
  </div>
  <div class="mt">
    <div class="sec"><span class="kicker">Resumen</span></div>
    <h2 class="h">Antes de instalar, medir</h2>
    <hr class="rule">
    <p class="lead">{cliente} tiene {apts} apartamentos, {int(p["parqueaderos"])} parqueaderos y un transformador de {kva} kVA. {esc(hoy)} El estudio responde con datos cuánta capacidad libre hay para cargar sin ampliar la subestación.</p>
    <div class="stats">
      <div class="stat"><div class="num">{apts}</div><div class="cap">Apartamentos</div></div>
      <div class="stat"><div class="num">{int(p["parqueaderos"])}</div><div class="cap">Parqueaderos</div></div>
      <div class="stat"><div class="num">{kva} kVA</div><div class="cap">Transformador</div></div>
      <div class="stat"><div class="num">{dias} días</div><div class="cap">De medición real</div></div>
    </div>
    <div class="two mt">
      <div><h4>Dónde está el edificio hoy</h4><p>Cada propietario que compre un carro eléctrico va a pedir un cargador. Sin saber cuánta capacidad queda libre, la administración no puede decir cuántos caben ni dónde conectarlos sin poner en riesgo la red común.</p></div>
      <div><h4>Lo que proponemos</h4><p>Medir durante {dias} días el consumo real del transformador y entregar un informe claro: cuántos cargadores caben, a qué horas, en qué fase y cuál es el modelo de instalación que más conviene.</p></div>
    </div>
  </div>
</section>

<section class="page">
  <div class="sec"><span class="badge">1</span><span class="kicker">El estudio</span></div>
  <h2 class="h">Qué medimos y qué recibe la administración</h2>
  <hr class="rule">
  <p class="lead">Instalamos un medidor trifásico certificado en el breaker principal del transformador y registramos el consumo durante {dias} días continuos. Con esa medición calculamos la capacidad libre para cargar vehículos eléctricos.</p>
  <div class="cards c3">
    <div class="card"><div class="n">Medición</div><h4>Consumo real</h4><p>{dias} días continuos, día y noche, entre semana y fin de semana, sobre el transformador de {kva} kVA.</p></div>
    <div class="card"><div class="n">Análisis</div><h4>Capacidad libre por horario</h4><p>Cuánta capacidad queda siempre libre, cuánta en la noche y cuánta con gestión inteligente de carga.</p></div>
    <div class="card"><div class="n">Informe</div><h4>Cuántos cargadores caben</h4><p>Cantidad de cargadores por potencia y la fase donde conviene conectarlos.</p></div>
  </div>
  <div class="list mt">
    <div class="li"><span class="mk"></span><div>Revisión de caídas o elevaciones de tensión durante los días medidos.</div></div>
    <div class="li"><span class="mk"></span><div>Recomendación para el edificio: cargadores individuales por propietario o cargadores comunitarios compartidos.</div></div>
    <div class="li"><span class="mk"></span><div>Equipo sugerido con precios y las opciones de inversión: el edificio compra el cargador o LeCharge financia el equipo.</div></div>
    {aliado}
  </div>
  <div class="mt">
    <div class="sec"><span class="badge">2</span><span class="kicker">Inversión</span></div>
    <h2 class="h">Valor del estudio</h2>
    <hr class="rule">
    <table class="tbl"><thead><tr><th>Concepto</th><th>Detalle</th><th class="num">Valor</th></tr></thead><tbody>{rows}</tbody></table>
    <p class="note">Valores {esc(p["iva"])}.</p>
  </div>
</section>

<section class="page">
  <div class="sec"><span class="badge">3</span><span class="kicker">Forma de pago</span></div>
  <h2 class="h">Condiciones de pago</h2>
  <hr class="rule">
  <table class="tbl"><thead><tr><th>Parte</th><th>Momento</th><th class="num">Valor</th></tr></thead><tbody>{pagos}</tbody></table>
  {banco}
  <p><span class="vig">Vigencia de la oferta: <b>{vig} días</b></span></p>
  <div class="mt">
    <div class="sec"><span class="kicker">Próximos pasos</span></div>
    <h2 class="h">Cómo arrancamos</h2>
    <hr class="rule">
    <div class="steps">
      <div class="step"><span class="ix">1</span><p><b>Aprobación.</b> La administración aprueba la propuesta.</p></div>
      <div class="step"><span class="ix">2</span><p><b>Agenda de la visita.</b> Acordamos la fecha y el acceso a la subestación y al cuarto de medidores.</p></div>
      <div class="step"><span class="ix">3</span><p><b>Medición e informe.</b> Instalamos el medidor y, una semana después de retirarlo, entregamos el informe.</p></div>
    </div>
    <div class="endblock">
      <div class="c"><div class="lbl">Contacto</div><b>{esc(person["name"])}</b><p>LeCharge SAS</p></div>
      <div class="c"><div class="lbl">Escríbenos</div><b>{esc(person["phone"])}</b><p>{esc(person["email"])}</p></div>
      <div class="c"><div class="lbl">Sitio web</div><b>lecharge.co</b></div>
    </div>
  </div>
</section>"""
    return lc.document(f"Propuesta LeCharge, {ctx['cliente']}", body, "proposal-doc.css", footer=footer)

# LeCharge proposal block catalog

Start from a base (`builders/`, see the proposal-generator skill). Use this catalog only to add
or change a slide or block. A deck is the default format. All copy is Spanish, with accents, addressing the reader as "tú". Never use
an em dash.

- **Documento vertical (A4)**: a print document, chassis `proposal-doc.css`. Best for a
  full written proposal the client reads or prints. Worked example:
  `example/documento-estudio-ejemplo.html`.
- **Presentación horizontal (16:9)**: a slide deck, chassis `proposal-deck.css`. Best for
  pitching live or sending a short visual deck. Worked example:
  `example/presentacion-cliente-ejemplo.html`.

Both link `tokens.css` first, then their chassis. Assets (`tokens.css`, the chassis,
`brand/logo.svg`, `brand/logo-white.svg`, `producto/`) are siblings of the generated HTML
under `assets/`.

**Product screenshots ship with the plugin.** Real captures of the admin panel and the
self-service terminal live in `assets/producto/`. Read `assets/producto/CATALOGO.md` to
choose one, it lists what every image shows and a ready Spanish caption. Do not open the
images to decide. Both formats have screenshot blocks, listed at the end of each section.

Pagination is protected by the chassis: in the document, every block has `break-inside:
avoid` so nothing is cut across a page; in the deck, each `.slide` is a fixed page. After
rendering the PDF, still review the pages (see the skill) and move a block to the next
page or slide if a page is overfull.

---

## Components from the real client decks (in the chassis)

The builders in `builders/lc.py` emit these. Add them by hand only for a custom slide.

| Class | What it is |
|---|---|
| `.client-logo` (`.tile`, `.sq`) | Client mark in the cover lock and footer. `--cl-h` is the cover height. `.tile` for white-only logos, `.sq` for square avatars |
| `.flow.f3`, `.flow.f4` | Numbered flow of three or four steps |
| `.split.cap` (`.tall`) | Short rail plus one tall capture that never touches the footer |
| `.checks` | Check list inside a rail or a `.scard` |
| `.keys` | Three short claims under a wide capture |
| `.flota2`, `.shots2.cc` | Two captures or two chart cards side by side |
| `.chart-card`, `.chart-head`, `.chip-ok`, `.stat-callout` | A chart or capture inside a bordered card, with a big figure under it |
| `.res`, `.hero`, `.quote-card`, `.qchat` | Results slide: big measured figures and a real chat quote |
| `.lealtad`, `.wcard` | Wallet card slide (Apple and Google) |
| `.totem`, `.ph` | Totem photo slide |
| `.split.leti`, `.phone .screen`, `.msg` | WhatsApp conversation drawn in HTML inside a phone |
| `.diag` | Diagram slide: inline SVG themed by classes (`.box`, `.t`, `.s`, `.ln`, `.chipbg`) |
| `.cierre` | Closing slide: one big line and the dark contact bar |

## Commercial blocks (in the chassis)

| Class | What it is |
|---|---|
| `.stbl` commission row | `x % + $y COP por kWh`, or "Lo acordamos juntos" when open. Never invent a rate |
| `.kwh` | Split of one kWh: energy, LeCharge, charger owner |
| `.stbl.invest`, `.vias` | Host invests or LeCharge invests |
| `.tbl td.neg`, `.tbl tr.total` | Fixed-fee study table with discount |
| `.vig` | Validity line ("Vigencia 30 días") |
| `.bank` | Bank data block. Values come from the parameters, never from the repo |

Print rule for both chassis: no `box-shadow` and no `filter: blur`.

---

# Format A: documento vertical (proposal-doc.css)

Document shell. A `<meta name="lc-footer">` drives the native PDF page footer (title left,
Confidencial and page number right), so do not add an HTML footer.

```html
<!doctype html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <title>Propuesta LeCharge, {{cliente}}</title>
  <meta name="lc-footer" content="Propuesta comercial, {{cliente}}">
  <link rel="stylesheet" href="assets/tokens.css">
  <link rel="stylesheet" href="assets/proposal-doc.css">
</head>
<body>
  <!-- ordered blocks, grouped into <section class="page"> where a new page should start -->
</body>
</html>
```

Group blocks inside `<section class="page">` where a new printed page should begin. The
first `.page` holds the cover. Use `<div class="page-break"></div>` for a manual break.

## portada
Cover: dark cover card with the white logo, then the metadata grid. Use `logo-white.svg`
here because the card is dark.
```html
<section class="page">
  <div class="cover-card">
    <div class="glow"></div>
    <img class="doc-logo" src="assets/brand/logo-white.svg" alt="LeCharge">
    <div class="eyebrow">Propuesta de solución</div>
    <h1>{{titulo}} <span class="g">{{cliente}}</span></h1>
    <p class="lede">{{resumen_corto}}</p>
  </div>
  <div class="meta">
    <div class="cell"><div class="lbl">Preparado para</div><div class="val">{{cliente}}, {{sector}}</div></div>
    <div class="cell"><div class="lbl">Preparado por</div><div class="val">LeCharge SAS</div></div>
    <div class="cell"><div class="lbl">Fecha</div><div class="val">{{fecha}}</div></div>
    <div class="cell"><div class="lbl">Documento</div><div class="val">Propuesta comercial, Confidencial</div></div>
  </div>
</section>
```

## resumen-ejecutivo
Kicker + headline + lead, a green stat row, optional two-column prose and a callout.
```html
<div class="sec"><span class="kicker">Resumen ejecutivo</span></div>
<h2 class="h">{{titulo_resumen}}</h2>
<hr class="rule">
<p class="lead">{{parrafo_resumen}}</p>
<div class="stats">
  <div class="stat"><div class="num">{{n1}}</div><div class="cap">{{cap1}}</div></div>
  <div class="stat"><div class="num">{{n2}}</div><div class="cap">{{cap2}}</div></div>
  <div class="stat"><div class="num">{{n3}}</div><div class="cap">{{cap3}}</div></div>
  <div class="stat"><div class="num">{{n4}}</div><div class="cap">{{cap4}}</div></div>
</div>
<div class="callout"><h4>{{callout_titulo}}</h4><p>{{callout_texto}}</p></div>
```

## solucion
Numbered section header, lead, three cards, and a checklist.
```html
<div class="sec"><span class="badge">1</span><span class="kicker">La solución</span></div>
<h2 class="h">{{titulo_solucion}}</h2>
<hr class="rule">
<p class="lead">{{descripcion_solucion}}</p>
<div class="cards c3">
  <div class="card"><div class="n">Hardware</div><h4>{{hw_titulo}}</h4><p>{{hw_desc}}</p></div>
  <div class="card"><div class="n">Software</div><h4>{{sw_titulo}}</h4><p>{{sw_desc}}</p></div>
  <div class="card"><div class="n">Operación</div><h4>{{op_titulo}}</h4><p>{{op_desc}}</p></div>
</div>
<div class="list mt">
  <div class="li"><span class="mk"></span><div>{{punto_1}}</div></div>
  <div class="li"><span class="mk"></span><div>{{punto_2}}</div></div>
</div>
```

## roi
Return projection as a table with a highlighted total row.
```html
<div class="sec"><span class="badge">2</span><span class="kicker">Retorno</span></div>
<h2 class="h">Proyección de retorno</h2>
<hr class="rule">
<table class="tbl">
  <thead><tr><th>Concepto</th><th class="num">Año 1</th><th class="num">Año 2</th><th class="num">Año 3</th></tr></thead>
  <tbody>
    <tr><td class="svc">{{fila_1}}</td><td class="num">{{a1_1}}</td><td class="num">{{a2_1}}</td><td class="num">{{a3_1}}</td></tr>
    <tr class="total"><td class="svc">{{fila_total}}</td><td class="num">{{a1_t}}</td><td class="num">{{a2_t}}</td><td class="num">{{a3_t}}</td></tr>
  </tbody>
</table>
```

## precios
Pricing as a table.
```html
<div class="sec"><span class="badge">3</span><span class="kicker">Inversión</span></div>
<h2 class="h">Propuesta económica</h2>
<hr class="rule">
<table class="tbl">
  <thead><tr><th>Componente</th><th>Detalle</th><th class="num">Valor</th></tr></thead>
  <tbody>
    <tr><td class="svc">Equipamiento</td><td>{{detalle_equipo}}</td><td class="num">{{precio_equipo}}</td></tr>
    <tr><td class="svc">Instalación</td><td>{{detalle_instalacion}}</td><td class="num">{{precio_instalacion}}</td></tr>
    <tr class="total"><td class="svc">Inversión inicial</td><td></td><td class="num">{{precio_total}}</td></tr>
  </tbody>
</table>
```

## cronograma
Deployment as three roadmap phase cards (first one highlighted).
```html
<div class="sec"><span class="badge">4</span><span class="kicker">Despliegue</span></div>
<h2 class="h">Cronograma de puesta en marcha</h2>
<hr class="rule">
<div class="road">
  <div class="ph now"><div class="pt">{{fase_1}}</div><div class="pd">{{fase_1_dur}}</div><div class="ps">{{fase_1_desc}}</div></div>
  <div class="ph"><div class="pt">{{fase_2}}</div><div class="pd">{{fase_2_dur}}</div><div class="ps">{{fase_2_desc}}</div></div>
  <div class="ph"><div class="pt">{{fase_3}}</div><div class="pd">{{fase_3_dur}}</div><div class="ps">{{fase_3_desc}}</div></div>
</div>
```

## segmentos
Use cases as cards.
```html
<div class="sec"><span class="kicker">Casos de uso</span></div>
<h2 class="h">Aplicaciones para {{cliente}}</h2>
<hr class="rule">
<div class="cards c3">
  <div class="card"><h4>{{seg_1}}</h4><p>{{seg_1_desc}}</p></div>
  <div class="card"><h4>{{seg_2}}</h4><p>{{seg_2_desc}}</p></div>
  <div class="card"><h4>{{seg_3}}</h4><p>{{seg_3_desc}}</p></div>
</div>
```

## cita
Positioning quote as a callout.
```html
<div class="callout"><h4>{{cita_autor}}, {{cita_cargo}}</h4><p>{{cita_texto}}</p></div>
```

## condiciones
Terms as a checklist.
```html
<div class="sec"><span class="kicker">Condiciones</span></div>
<h2 class="h">Términos de la propuesta</h2>
<hr class="rule">
<div class="list">
  <div class="li"><span class="mk"></span><div>{{condicion_1}}</div></div>
  <div class="li"><span class="mk"></span><div>{{condicion_2}}</div></div>
</div>
```

## contacto
Closing steps and a contact block.
```html
<div class="sec"><span class="kicker">Próximos pasos</span></div>
<h2 class="h">Cómo arrancamos</h2>
<hr class="rule">
<div class="steps">
  <div class="step"><span class="ix">1</span><p><b>{{paso_1_titulo}}.</b> {{paso_1_desc}}</p></div>
  <div class="step"><span class="ix">2</span><p><b>{{paso_2_titulo}}.</b> {{paso_2_desc}}</p></div>
</div>
<div class="endblock">
  <div class="c"><div class="lbl">Contacto</div><b>{{contacto_nombre}}</b><p>{{contacto_cargo}}</p></div>
  <div class="c"><div class="lbl">Correo</div><b>{{contacto_email}}</b></div>
  <div class="c"><div class="lbl">Teléfono</div><b>{{contacto_tel}}</b></div>
</div>
```

## producto-panel (capturas del panel)
A screenshot of the admin panel with a caption. `.figure` keeps the image and its caption
together across a page break. Use `.figure.half` when the shot sits beside prose.
```html
<div class="sec"><span class="kicker">El producto</span></div>
<h2 class="h">{{titulo_producto}}</h2>
<hr class="rule">
<p class="lead">{{descripcion_producto}}</p>
<div class="figure">
  <div class="shot">
    <div class="chrome"><i></i><i></i><i></i><span class="url">admin.lecharge.co</span></div>
    <img src="assets/producto/admin/01-resumen.webp" alt="Panel de administración LeCharge">
  </div>
  <p class="figcap"><b>Panel.</b> {{pie_de_foto}}</p>
</div>
```
Two panel captures side by side (each still gets its own caption):
```html
<div class="shots2">
  <div>
    <div class="shot"><div class="chrome"><i></i><i></i><i></i></div><img src="assets/producto/admin/02-sesiones.webp" alt="Sesiones en vivo"></div>
    <p class="figcap">{{pie_1}}</p>
  </div>
  <div>
    <div class="shot"><div class="chrome"><i></i><i></i><i></i></div><img src="assets/producto/admin/02-sesiones.webp" alt="Sesiones de carga"></div>
    <p class="figcap">{{pie_2}}</p>
  </div>
</div>
```

## producto-terminal (capturas del terminal)
The self-service flow as a row of phone frames. Use `g3` for a short flow and `g5` for the
full one, matching the count of `.step` children.
```html
<div class="sec"><span class="kicker">Experiencia del conductor</span></div>
<h2 class="h">{{titulo_flujo}}</h2>
<hr class="rule">
<div class="phones g3">
  <div class="step">
    <div class="phone"><img src="assets/producto/terminal/01-seleccion-de-cargador.webp" alt="Selección de cargador"></div>
    <p class="cap"><b>1. Elige</b>{{paso_1}}</p>
  </div>
  <div class="step">
    <div class="phone"><img src="assets/producto/terminal/04-metodo-de-pago.webp" alt="Método de pago"></div>
    <p class="cap"><b>2. Paga</b>{{paso_2}}</p>
  </div>
  <div class="step">
    <div class="phone"><img src="assets/producto/terminal/07-confirmacion.webp" alt="Carga iniciada"></div>
    <p class="cap"><b>3. Carga</b>{{paso_3}}</p>
  </div>
</div>
```

---

# Format B: presentacion horizontal (proposal-deck.css)

Deck shell. Each `<section class="slide">` is one 16:9 page. Slides carry their own
in-canvas footer (`.s-foot`) with the logo and an automatic page number, so this format
does NOT use `<meta name="lc-footer">`.

```html
<!doctype html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <title>Presentación LeCharge, {{cliente}}</title>
  <link rel="stylesheet" href="assets/tokens.css">
  <link rel="stylesheet" href="assets/proposal-deck.css">
</head>
<body>
  <!-- one <section class="slide"> per slide -->
</body>
</html>
```

**Vertical balance.** `.s-body` centers its content in the space the header leaves, which
is what you want almost always: a short table or a three card grid sits in the optical
middle of the slide instead of hanging under the title with a void beneath it. Only add
`.top` when the block is tall enough to nearly fill the slide (a table past six rows, a
gantt past four rows) and would otherwise push against the footer.

Reusable slide footer (put on every slide except the cover):
```html
<div class="s-foot"><span class="b"><img src="assets/brand/logo.svg" alt="LeCharge"><span class="sub">Confidencial</span></span><span class="pg"></span></div>
```

## slide-cover
```html
<section class="slide cover">
  <div class="glow"></div>
  <div class="cover-inner">
    <div class="lock"><img src="assets/brand/logo.svg" alt="LeCharge"><span class="div"></span><span class="kind">Propuesta comercial</span></div>
    <div class="eyebrow">Propuesta de solución</div>
    <h1>{{titulo}} <span class="g">{{cliente}}</span></h1>
    <p class="sub">{{resumen_corto}}</p>
    <div class="meta">
      <div class="cell"><div class="lbl">Para</div><div class="val">{{cliente}}</div></div>
      <div class="cell"><div class="lbl">Por</div><div class="val">LeCharge SAS</div></div>
      <div class="cell"><div class="lbl">Fecha</div><div class="val">{{fecha}}</div></div>
      <div class="cell"><div class="lbl">Sector</div><div class="val">{{sector}}</div></div>
    </div>
  </div>
</section>
```

## slide-resumen
Header plus a big stat row.
```html
<section class="slide">
  <div class="s-head">
    <div class="s-kicker">Resumen ejecutivo</div>
    <h2 class="s-title">{{titulo_resumen}}</h2>
    <p class="s-lead">{{parrafo_resumen}}</p>
  </div>
  <div class="s-body">
    <div class="sstats">
      <div class="sstat"><div class="num">{{n1}}</div><div class="cap">{{cap1}}</div></div>
      <div class="sstat"><div class="num">{{n2}}</div><div class="cap">{{cap2}}</div></div>
      <div class="sstat"><div class="num">{{n3}}</div><div class="cap">{{cap3}}</div></div>
      <div class="sstat"><div class="num">{{n4}}</div><div class="cap">{{cap4}}</div></div>
    </div>
  </div>
  <div class="s-foot"><span class="b"><img src="assets/brand/logo.svg" alt="LeCharge"><span class="sub">Confidencial</span></span><span class="pg"></span></div>
</section>
```

## slide-solucion
Header plus a three card grid (mark the standout card with `key`).
```html
<section class="slide">
  <div class="s-head"><div class="s-kicker">La solución</div><h2 class="s-title sm">{{titulo_solucion}}</h2></div>
  <div class="s-body">
    <div class="grid g3">
      <div class="scard"><div class="n">Hardware</div><h4>{{hw_titulo}}</h4><p>{{hw_desc}}</p></div>
      <div class="scard"><div class="n">Software</div><h4>{{sw_titulo}}</h4><p>{{sw_desc}}</p></div>
      <div class="scard key"><div class="n">Operación</div><h4>{{op_titulo}}</h4><p>{{op_desc}}</p></div>
    </div>
  </div>
  <div class="s-foot"><span class="b"><img src="assets/brand/logo.svg" alt="LeCharge"><span class="sub">Confidencial</span></span><span class="pg"></span></div>
</section>
```

## slide-retorno
Header plus a return table.
```html
<section class="slide">
  <div class="s-head"><div class="s-kicker">Retorno</div><h2 class="s-title sm">Proyección de retorno</h2></div>
  <div class="s-body">
    <table class="stbl">
      <thead><tr><th>Concepto</th><th class="num">Año 1</th><th class="num">Año 2</th><th class="num">Año 3</th></tr></thead>
      <tbody>
        <tr><td class="svc">{{fila_1}}</td><td class="num">{{a1_1}}</td><td class="num">{{a2_1}}</td><td class="num">{{a3_1}}</td></tr>
        <tr class="total"><td class="svc">{{fila_total}}</td><td class="num">{{a1_t}}</td><td class="num">{{a2_t}}</td><td class="num">{{a3_t}}</td></tr>
      </tbody>
    </table>
  </div>
  <div class="s-foot"><span class="b"><img src="assets/brand/logo.svg" alt="LeCharge"><span class="sub">Confidencial</span></span><span class="pg"></span></div>
</section>
```

## slide-cronograma
Header plus a gantt (set `--cols` to the number of months).
```html
<section class="slide">
  <div class="s-head"><div class="s-kicker">Despliegue</div><h2 class="s-title sm">Cronograma de puesta en marcha</h2></div>
  <div class="s-body">
    <div class="gantt" style="--cols:3">
      <div class="head"><span class="lh"></span><span>Mes 1</span><span>Mes 2</span><span>Mes 3</span></div>
      <div class="row"><div class="rl">{{fase_1}}</div><div class="cells"><div class="c"></div><div class="c"></div><div class="c"></div><div class="bar" style="left:0;width:66%">{{fase_1_dur}}</div></div></div>
    </div>
  </div>
  <div class="s-foot"><span class="b"><img src="assets/brand/logo.svg" alt="LeCharge"><span class="sub">Confidencial</span></span><span class="pg"></span></div>
</section>
```

## slide-panel (captura del panel, pantalla completa)
One admin capture as the whole point of the slide. **The explanation goes above the
capture, in the `.s-lead`, not in a caption below it.** That is the LeCharge convention:
the reader gets the claim, then sees the proof. Do not add a `.figcap` here as well.
```html
<section class="slide">
  <div class="s-head">
    <div class="s-kicker">Panel, tiempo real</div>
    <h2 class="s-title sm">{{titulo_panel}}</h2>
    <p class="s-lead">{{explicacion}}</p>
  </div>
  <div class="s-body">
    <div class="shot">
      <div class="chrome"><i></i><i></i><i></i><span class="url">admin.lecharge.co</span></div>
      <img src="assets/producto/admin/01-resumen.webp" alt="Panel de administración LeCharge">
    </div>
  </div>
  <div class="s-foot"><span class="b"><img src="assets/brand/logo.svg" alt="LeCharge"><span class="sub">Confidencial</span></span><span class="pg"></span></div>
</section>
```

## slide-panel-split (captura del panel con argumentos al lado)
Copy rail beside the capture. Use this when the screenshot needs three selling points next
to it. Max three `.li`, the rail gets cramped past that. Add `rev` to `.split` to put the
capture on the left.
```html
<section class="slide">
  <div class="s-head"><div class="s-kicker">{{kicker}}</div><h2 class="s-title sm">{{titulo}}</h2></div>
  <div class="s-body">
    <div class="split">
      <div class="rail">
        <h4>{{rail_titulo}}</h4>
        <p>{{rail_texto}}</p>
        <div class="li"><span class="mk"></span><div>{{punto_1}}</div></div>
        <div class="li"><span class="mk"></span><div>{{punto_2}}</div></div>
        <div class="li"><span class="mk"></span><div>{{punto_3}}</div></div>
      </div>
      <div class="shot fill">
        <div class="chrome"><i></i><i></i><i></i><span class="url">admin.lecharge.co</span></div>
        <img src="assets/producto/admin/02-sesiones.webp" alt="Sesiones de carga">
      </div>
    </div>
  </div>
  <div class="s-foot"><span class="b"><img src="assets/brand/logo.svg" alt="LeCharge"><span class="sub">Confidencial</span></span><span class="pg"></span></div>
</section>
```

## slide-terminal (flujo del conductor, compacto)
The whole terminal flow compressed into one slide, as a row of phone frames. **This is the
short form.** When the terminal is the point of the deck, use `slide-pasos-resumen`
followed by one `slide-paso` per step instead: that is how the LeCharge product deck does
it and it reads far better. Reach for this block only when the terminal is a supporting
argument inside a priced proposal and you can spare exactly one slide.

Set the count class on `.phones` to match the number of `.step` children: `g3` (three,
roomy) or `g5` (five, tight). Never more than five, and never a single phone alone here.
```html
<section class="slide">
  <div class="s-head"><div class="s-kicker">Experiencia del conductor</div><h2 class="s-title sm">{{titulo_flujo}}</h2></div>
  <div class="s-body">
    <div class="phones g3">
      <div class="step">
        <div class="phone"><img src="assets/producto/terminal/01-seleccion-de-cargador.webp" alt="Selección de cargador"></div>
        <p class="cap"><b>1. Elige el cargador</b>{{paso_1}}</p>
      </div>
      <div class="step">
        <div class="phone"><img src="assets/producto/terminal/04-metodo-de-pago.webp" alt="Método de pago"></div>
        <p class="cap"><b>2. Paga</b>{{paso_2}}</p>
      </div>
      <div class="step">
        <div class="phone"><img src="assets/producto/terminal/07-confirmacion.webp" alt="Carga iniciada"></div>
        <p class="cap"><b>3. Carga</b>{{paso_3}}</p>
      </div>
    </div>
  </div>
  <div class="s-foot"><span class="b"><img src="assets/brand/logo.svg" alt="LeCharge"><span class="sub">Confidencial</span></span><span class="pg"></span></div>
</section>
```

## slide-dos-capturas
Two panel captures side by side, each with a short caption.
```html
<section class="slide">
  <div class="s-head"><div class="s-kicker">{{kicker}}</div><h2 class="s-title sm">{{titulo}}</h2></div>
  <div class="s-body">
    <div class="shots2">
      <div>
        <div class="shot fill"><div class="chrome"><i></i><i></i><i></i></div><img src="assets/producto/admin/02-sesiones.webp" alt="Sesiones en vivo"></div>
        <p class="figcap">{{pie_1}}</p>
      </div>
      <div>
        <div class="shot fill"><div class="chrome"><i></i><i></i><i></i></div><img src="assets/producto/admin/04-config-sitio.webp" alt="Configuración del sitio"></div>
        <p class="figcap">{{pie_2}}</p>
      </div>
    </div>
  </div>
  <div class="s-foot"><span class="b"><img src="assets/brand/logo.svg" alt="LeCharge"><span class="sub">Confidencial</span></span><span class="pg"></span></div>
</section>
```

## slide-divisor (separador de parte)
Announces a part of the deck. Nothing else on the slide. Use one before the panel run and
one before the terminal run, so the deck reads as chapters.
```html
<section class="slide divisor">
  <div class="s-head">
    <div class="s-kicker">Parte 1 &middot; Para el operador</div>
    <h2>{{titulo}} <span class="g">{{titulo_verde}}</span></h2>
    <p class="sub">{{bajada}}</p>
  </div>
  <div class="s-foot"><span class="b"><img src="assets/brand/logo.svg" alt="LeCharge"><span class="sub">Confidencial</span></span><span class="pg"></span></div>
</section>
```

## slide-paso (un paso del flujo: telefono + argumentos)
**This is the block for the terminal flow, one slide per step.** A single phone beside a
copy rail, with a big pale step numeral behind the rail. Alternate `.paso-grid` and
`.paso-grid.rev` down the deck, and move `.ghost` between `.r` and `.l` to match: the
numeral always sits on the rail's side.
```html
<section class="slide paso">
  <div class="ghost r">01</div>
  <div class="s-body">
    <div class="paso-grid">
      <div class="phone lg"><img src="assets/producto/terminal/01-seleccion-de-cargador.webp" alt="Selección de cargador"></div>
      <div class="rail">
        <div class="s-kicker">Paso 1 &middot; Cargador</div>
        <h2>{{titulo_paso}}</h2>
        <p class="s-lead">{{descripcion_paso}}</p>
        <div class="checks">
          <div class="li"><span class="ck"><svg viewBox="0 0 24 24"><path d="M20 6 9 17l-5-5"/></svg></span><div>{{punto_1}}</div></div>
          <div class="li"><span class="ck"><svg viewBox="0 0 24 24"><path d="M20 6 9 17l-5-5"/></svg></span><div>{{punto_2}}</div></div>
          <div class="li"><span class="ck"><svg viewBox="0 0 24 24"><path d="M20 6 9 17l-5-5"/></svg></span><div>{{punto_3}}</div></div>
        </div>
      </div>
    </div>
  </div>
  <div class="s-foot"><span class="b"><img src="assets/brand/logo.svg" alt="LeCharge"><span class="sub">Confidencial</span></span><span class="pg"></span></div>
</section>
```
Next step flips both: `<div class="ghost l">02</div>` and `<div class="paso-grid rev">`, with
the `.rail` written first and the `.phone` second.

## slide-pasos-resumen (los pasos en una sola diapositiva)
The whole flow as a numbered strip, before the individual step slides. Use `.flow.f5` for
five steps, plain `.flow` for four.
```html
<section class="slide">
  <div class="s-head">
    <div class="s-kicker">Parte 2 &middot; Para el conductor</div>
    <h2 class="s-title">{{titulo}}</h2>
    <p class="s-lead">{{bajada}}</p>
  </div>
  <div class="s-body">
    <div class="flow f5">
      <div class="fstep"><div class="ix">1</div><h4>{{p1}}</h4><p>{{p1_desc}}</p></div>
      <div class="fstep"><div class="ix">2</div><h4>{{p2}}</h4><p>{{p2_desc}}</p></div>
      <div class="fstep"><div class="ix">3</div><h4>{{p3}}</h4><p>{{p3_desc}}</p></div>
      <div class="fstep"><div class="ix">4</div><h4>{{p4}}</h4><p>{{p4_desc}}</p></div>
      <div class="fstep"><div class="ix">5</div><h4>{{p5}}</h4><p>{{p5_desc}}</p></div>
    </div>
  </div>
  <div class="s-foot"><span class="b"><img src="assets/brand/logo.svg" alt="LeCharge"><span class="sub">Confidencial</span></span><span class="pg"></span></div>
</section>
```

## slide-dos-experiencias (dos tarjetas grandes + barra oscura)
Two audiences, side by side, each with an icon, and one dark bar underneath carrying the
line that must land. Mark the card you want to lead with as `key`.
```html
<section class="slide">
  <div class="s-head">
    <div class="s-kicker">Cómo funciona</div>
    <h2 class="s-title">{{titulo}}</h2>
    <p class="s-lead">{{bajada}}</p>
  </div>
  <div class="s-body">
    <div class="grid g2">
      <div class="scard big key">
        <div class="ico"><svg viewBox="0 0 24 24"><rect x="2" y="3" width="20" height="14" rx="2"/><path d="M8 21h8M12 17v4"/></svg></div>
        <div class="n">El operador</div><h4>{{titulo_a}}</h4>
        <div class="checks">
          <div class="li"><span class="ck"><svg viewBox="0 0 24 24"><path d="M20 6 9 17l-5-5"/></svg></span><div>{{a1}}</div></div>
          <div class="li"><span class="ck"><svg viewBox="0 0 24 24"><path d="M20 6 9 17l-5-5"/></svg></span><div>{{a2}}</div></div>
        </div>
      </div>
      <div class="scard big">
        <div class="ico mute"><svg viewBox="0 0 24 24"><path d="M13 2 4 14h7l-1 8 9-12h-7z"/></svg></div>
        <div class="n">El conductor</div><h4>{{titulo_b}}</h4>
        <div class="checks">
          <div class="li"><span class="ck"><svg viewBox="0 0 24 24"><path d="M20 6 9 17l-5-5"/></svg></span><div>{{b1}}</div></div>
          <div class="li"><span class="ck"><svg viewBox="0 0 24 24"><path d="M20 6 9 17l-5-5"/></svg></span><div>{{b2}}</div></div>
        </div>
      </div>
    </div>
    <div class="scallout dark" style="margin-top:7mm">
      <span class="ico"><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="10"/><path d="M12 16v-4M12 8h.01"/></svg></span>
      <p><b>{{frase_fuerte}}</b> <span class="g">{{frase_verde}}</span></p>
    </div>
  </div>
  <div class="s-foot"><span class="b"><img src="assets/brand/logo.svg" alt="LeCharge"><span class="sub">Confidencial</span></span><span class="pg"></span></div>
</section>
```

## slide-configuracion (dos capturas recortadas, cada una con su punto)
For settings screens, where only the top of the page matters. `.shot.crop` clips the
capture to a fixed height with no browser chrome, and `.capblock` gives each one its own
kicker, title and description.
```html
<section class="slide">
  <div class="s-head">
    <div class="s-kicker">Configuración</div>
    <h2 class="s-title sm">{{titulo}}</h2>
    <p class="s-lead">{{bajada}}</p>
  </div>
  <div class="s-body">
    <div class="shots2">
      <div>
        <div class="shot crop"><img src="assets/producto/admin/04-config-sitio.webp" alt="Tarifas"></div>
        <div class="capblock"><div class="n">Precios y facturación</div><h4>{{titulo_1}}</h4><p>{{texto_1}}</p></div>
      </div>
      <div>
        <div class="shot crop"><img src="assets/producto/admin/03-sitios-mapa.webp" alt="Políticas"></div>
        <div class="capblock"><div class="n">Políticas y tarifas</div><h4>{{titulo_2}}</h4><p>{{texto_2}}</p></div>
      </div>
    </div>
  </div>
  <div class="s-foot"><span class="b"><img src="assets/brand/logo.svg" alt="LeCharge"><span class="sub">Confidencial</span></span><span class="pg"></span></div>
</section>
```

## slide-capacidades (rejilla de tarjetas con icono)
Capabilities as a 3 by 2 grid. Tint the icon (`.ico`) for one audience and mute it
(`.ico.mute`) for the other, so the two groups read apart without extra headings.
```html
<section class="slide">
  <div class="s-head"><div class="s-kicker">Capacidades</div><h2 class="s-title">{{titulo}}</h2></div>
  <div class="s-body">
    <div class="grid g3">
      <div class="scard">
        <div class="ico"><svg viewBox="0 0 24 24"><rect x="2" y="3" width="20" height="14" rx="2"/><path d="M8 21h8M12 17v4"/></svg></div>
        <div class="n">Operador</div><h4>{{c1}}</h4><p>{{c1_desc}}</p>
      </div>
      <!-- repeat, switching .ico to .ico mute for the conductor row -->
    </div>
  </div>
  <div class="s-foot"><span class="b"><img src="assets/brand/logo.svg" alt="LeCharge"><span class="sub">Confidencial</span></span><span class="pg"></span></div>
</section>
```

## slide-cierre-chips (cierre con sellos cortos)
A closing statement with three short proof points as pills. Use instead of `slide-cierre`
when the deck is a product showcase rather than a priced proposal.
```html
<section class="slide statement">
  <div class="s-body">
    <div class="big">{{cierre}} <span class="g">{{cierre_verde}}</span></div>
    <p class="sub">{{bajada}}</p>
    <div class="chips">
      <span class="chip"><svg viewBox="0 0 24 24"><path d="M13 2 4 14h7l-1 8 9-12h-7z"/></svg>{{sello_1}}</span>
      <span class="chip"><svg viewBox="0 0 24 24"><path d="M3 3v18h18"/><path d="m19 9-5 5-4-4-3 3"/></svg>{{sello_2}}</span>
      <span class="chip"><svg viewBox="0 0 24 24"><path d="M20 6 9 17l-5-5"/></svg>{{sello_3}}</span>
    </div>
  </div>
  <div class="s-foot"><span class="b"><img src="assets/brand/logo.svg" alt="LeCharge"><span class="sub">Confidencial</span></span><span class="pg"></span></div>
</section>
```

## Capturas como apoyo, sin diapositiva propia
When the user wants screenshots as supporting imagery rather than a dedicated section, drop
a `.shot fill` or a `.phone` into an existing block instead of adding slides. Two patterns
that work:

- Inside `slide-solucion`, replace the third `.scard` with a capture so the grid reads
  claim, claim, proof.
- Inside `slide-retorno`, put the return table in a `.split` rail and
  `02-sesiones.webp` beside it, so the numbers sit next to the screen they come
  from.

```html
<div class="split rev">
  <div class="rail"><h4>{{titulo}}</h4><p>{{texto}}</p></div>
  <div class="shot fill"><div class="chrome"><i></i><i></i><i></i></div><img src="assets/producto/admin/02-sesiones.webp" alt="Sesiones en vivo"></div>
</div>
```

## slide-cierre
Header plus a contact strip.
```html
<section class="slide">
  <div class="s-head"><div class="s-kicker">Próximos pasos</div><h2 class="s-title">Avancemos juntos</h2><p class="s-lead">{{cierre_texto}}</p></div>
  <div class="s-body top">
    <div class="endrow">
      <div><div class="lbl">Contacto</div><b>{{contacto_nombre}}</b><p>{{contacto_cargo}}</p></div>
      <div><div class="lbl">Correo</div><b>{{contacto_email}}</b></div>
      <div><div class="lbl">Teléfono</div><b>{{contacto_tel}}</b></div>
    </div>
  </div>
  <div class="s-foot"><span class="b"><img src="assets/brand/logo.svg" alt="LeCharge"><span class="sub">Confidencial</span></span><span class="pg"></span></div>
</section>
```

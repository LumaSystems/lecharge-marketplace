---
name: proposal-generator
description: Use when the user needs to create an on-brand LeCharge client proposal (commercial quote, propuesta). Asks whether they want a vertical document or a landscape deck, collects the details in a Spanish conversation, builds an on-brand HTML from the LeCharge design system, and renders it to PDF.
allowed-tools:
  - Read
  - Write
  - Bash
---

# LeCharge proposal generator

Produce a client proposal as HTML first (clean structure), then a PDF. Follow the LeCharge
brand rules from `using-lecharge`: Spanish copy, never an em dash, design tokens exactly.

Your design assets are next to this file under `assets/`: `tokens.css`, the two chassis
`proposal-doc.css` and `proposal-deck.css`, `brand/logo.svg`, `brand/logo-white.svg`,
`COMPONENTS.md` (the block catalog for both formats), and `producto/` (real screenshots of
the product, with `producto/CATALOGO.md` describing each one). Two worked examples live in
`example/`: `documento-grupo-andes.html` and `presentacion-grupo-andes.html`. Read the
matching example before you build, it is the reference for structure and quality.

The screenshots ship inside the plugin, so every proposal can show the real product without
anyone keeping local copies of anything.

## Step 1: Ask the format first

Ask, in Spanish, which format the user wants:

- **Documento vertical (PDF A4)**: a full written proposal to read or print. Chassis
  `proposal-doc.css`.
- **Presentacion horizontal (PDF 16:9)**: a slide deck to present or send. Chassis
  `proposal-deck.css`.

Do not continue until they pick one. It decides the chassis and the block set.

## Step 2: Collect the details (Spanish, one topic at a time)

Ask for, and confirm back, these fields. Move topic by topic, do not dump every question at once:

- Cliente: nombre, sector, contacto (nombre, cargo, email, telefono).
- Objetivo de la propuesta.
- Solucion / producto elegido.
- Especificaciones tecnicas: kW, conectores, numero de cargadores.
- Terminos comerciales y precios (equipamiento, instalacion, operacion).
- Cifras de retorno (ROI) por ano y sus etiquetas.
- Cronograma de despliegue (fases, duracion).
- Casos de uso / segmentos (opcional).
- Condiciones y proximos pasos.

## Step 3: Ask about the product screenshots

Never skip this. The plugin ships real captures of the admin panel and of the self service
terminal, so every proposal can show the product. Ask, in Spanish, how the user wants them:

> Tenemos capturas reales del producto. Como las quieres usar?
>
> 1. **Seccion dedicada**: diapositivas propias que muestran el panel de administracion y
>    el terminal del conductor.
> 2. **Imagenes de apoyo**: las capturas van dentro de las secciones que ya tienes, para
>    respaldar lo que dice el texto.
> 3. **Sin capturas**: la propuesta va solo con texto y cifras.

If they pick 1 or 2, ask which surfaces: **panel de administracion**, **terminal del
conductor**, or **ambos**. If they pick 3, move on and use no images.

Then read `assets/producto/CATALOGO.md` and pick the specific files. That catalog says what
each image shows and gives a ready Spanish caption, so **do not open the images**. Match the
capture to the argument the proposal is making: sesiones e ingresos for a revenue pitch,
monitoreo en vivo for an operations pitch, tarifas for a pricing pitch.

## Step 4: Build the HTML

Read `assets/COMPONENTS.md` and use the section for the chosen format:

- **Documento**: use the Format A shell. Set `<meta name="lc-footer" content="Propuesta
  comercial, {{cliente}}">` (this drives the native PDF footer). Group blocks into
  `<section class="page">` where each printed page should start. Default block order:
  portada, resumen-ejecutivo, solucion, roi, precios, cronograma, segmentos, cita,
  condiciones, contacto. Drop any block the user has no data for.
- **Presentacion**: use the Format B shell. One `<section class="slide">` per slide, each
  with the `.s-foot` footer (except the cover). Default slides: cover, resumen, solucion,
  retorno, cronograma, cierre.

Where the screenshots go, based on the answer in Step 3:

- **Seccion dedicada, deck**: add `slide-panel` (or `slide-panel-split`) and
  `slide-terminal` after `slide-solucion`. Two to three screenshot slides is the ceiling,
  more and the deck turns into a product tour instead of a proposal.
- **Seccion dedicada, documento**: add the `producto-panel` and `producto-terminal` blocks
  after `solucion`.
- **Imagenes de apoyo**: no new slides or sections. Fold a `.shot fill` or a `.phone` into
  blocks that already exist, as shown at the end of each format in `COMPONENTS.md`.

Link `assets/tokens.css` then the chosen chassis by relative path. Fill every
`{{placeholder}}` with the confirmed Spanish copy. Before rendering, search the HTML and
confirm there is not a single em dash.

### Copy budget for the deck (this is what keeps slides readable)

The deck type is sized for projection, so a slide holds far less text than a page. Stay
inside these limits. **When copy does not fit, split the slide or cut words. Never shrink
the type, and never override a font size from the chassis.**

| Element | Limit |
|---|---|
| `.s-title` | 8 words |
| `.s-lead` | 30 words |
| `.scard p` | 22 words |
| `.fstep p` | 18 words |
| Cards in one `.grid` | 4 |
| Rows in one `.stbl` | 6 plus the total row |
| `.figcap` | 20 words |
| `.phones .cap` | 10 words after the bold label |
| `.split .rail` bullets | 3 |

Balance rules: on a screenshot slide the explanation goes **above** the capture, in the
`.s-lead`, never as a caption below it. A `.split` rail holds either prose or bullets, not
both at length. If a slide has one short sentence floating in the middle of the canvas, it
wants to be a `statement` or `divisor` slide, not an underfilled body slide.

### Showing the terminal flow

When the driver experience is a real part of the proposal, do not squeeze it onto one
slide. Use the showcase pattern:

1. `slide-divisor` announcing the part (`Parte 2 &middot; Para el conductor`).
2. `slide-pasos-resumen`, the five steps as a numbered strip, so the audience sees the
   whole shape before the detail.
3. One `slide-paso` per step, alternating `.paso-grid` and `.paso-grid.rev`, with the
   `.ghost` numeral moving between `.r` and `.l` to follow the rail.

Use the compact `slide-terminal` only when the terminal is a side argument and you have
exactly one slide for it. The same pattern works for the panel: a `slide-divisor` for
`Parte 1 &middot; Para el operador`, then the panel slides.

### Page budget for the document

A `<section class="page">` is a grouping, not a fixed height: put more in it than an A4
holds and the overflow spills onto the next page, usually as one lonely block. Budget each
`.page` at roughly **two headed sections**, and count the cover as a full section:

- The first `.page` holds the cover, the metadata grid and the resumen, and that is all.
  A callout or a third block after the resumen will not fit.
- After that, two sections per page is the norm. Three only when both are short (a table of
  four rows plus a three card roadmap).
- A block that follows a full table or a card grid almost never fits on the same page. Give
  it the next `.page`.

If the render shows a page holding one orphaned block, the fix is to move that block into
the following `<section class="page">`, not to shrink anything.

Save the HTML next to the assets (for example `propuesta-<cliente>.html` in the skill
folder) so the `assets/...` relative links resolve.

## Step 5: Render the PDF

The renderer uses headless Chrome through Puppeteer, installed on demand into a cache
folder so the plugin itself stays lightweight (no bundled dependencies). Set it up once,
then reuse it for every proposal:

```bash
RENDER_HOME="$HOME/.cache/lecharge-render"
mkdir -p "$RENDER_HOME"
# Cowork blocks Puppeteer's Chrome download but ships a preinstalled Chromium, so install
# WITHOUT downloading Chrome. The renderer finds the preinstalled browser automatically.
[ -d "$RENDER_HOME/node_modules/puppeteer" ] || ( cd "$RENDER_HOME" && npm init -y >/dev/null && PUPPETEER_SKIP_DOWNLOAD=1 npm install puppeteer )
```

Then render (the renderer sits next to this skill, referenced via `${CLAUDE_PLUGIN_ROOT}`):

```bash
LECHARGE_RENDER_HOME="$RENDER_HOME" node "${CLAUDE_PLUGIN_ROOT}/skills/proposal-generator/render-pdf.mjs" <input.html> <output.pdf>
```

The renderer respects each chassis page size (A4 or 16:9), adds the native footer for
documents, and auto-detects a preinstalled browser (it checks `PUPPETEER_EXECUTABLE_PATH`
and locations like `/opt/pw-browsers`). If it reports no browser was found (a plain machine
with no Chrome), install Puppeteer's own Chromium instead and retry:
`( cd "$RENDER_HOME" && npm install puppeteer )`. If rendering still fails, tell the user
the HTML is ready and they can open it and use the browser "Guardar como PDF". Do not fail
silently.

## Step 6: Verify the pagination and the images (catch layout errors)

Open the rendered PDF and review every page (Read the PDF pages). Confirm:

- No block is cut across a page or slide boundary (title on one page, body on the next).
- No heading is left orphaned at the very bottom of a page.
- Nothing overlaps the footer, and no page is awkwardly overfull or almost empty.
- Every screenshot rendered. A missing image means the relative path is wrong: the HTML
  must sit in the skill folder so `assets/producto/...` resolves.
- No screenshot is cropped by the slide edge or pushed under the footer. If one is, drop
  the `.shot` to `.sm` or the `.phones` row to the next size down, or move it to its own
  slide. Do not stretch or squash a capture, the frames preserve aspect ratio on purpose.
- Text in a screenshot is legible at full page width. If it is not, the wrong capture was
  chosen: pick a denser one from `assets/producto/CATALOGO.md` or use `slide-panel` so it
  gets the whole slide.

The chassis prevents most splits (`break-inside: avoid` in the document, fixed-size
slides in the deck). If a page is still overfull, move a block to the next `<section
class="page">` (document) or the next `<section class="slide">` (deck), or add a
`<div class="page-break"></div>` in the document, then re-render and check again. Repeat
until every page is clean.

## Step 7: Deliver

Give the user both files: the HTML (reusable, editable) and the final PDF. Summarize in
Spanish which format, which sections, and which product captures were included.

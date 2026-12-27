---
name: proposal-generator
description: Use when the user needs an on-brand LeCharge client proposal (propuesta, cotización, presentación, deck, estudio de carga). Starts from a ready base (operators and retail, space owners, fleets, or the fixed-fee load study), asks only for what is missing and renders the PDF.
allowed-tools:
  - Read
  - Write
  - Bash
---

# LeCharge proposal generator

Do not interview the user and do not write slides from a blank page. Pick a base, fill its
parameters from what the user already said (a message, a pasted transcript, "igual que la
de X pero para Y"), ask **only** for what the builder reports as missing, render, and look at
every page. Follow the brand rules in `using-lecharge`: Spanish with accents, tuteo, never an
em dash, never "marca blanca".

## Step 1: pick the base

| Base | For |
|---|---|
| `cpo` | Charging operators and retailers with chargers |
| `espacios` | Parking lots, buildings and shops that put the site (kWh split, host invests or LeCharge invests) |
| `flotas` | Electric bus or vehicle fleets, and whoever builds their depot (Orion screens) |
| `estudio` | Fixed-fee load study for a building: a vertical A4 document |

A deck is the default. Only the load study is a document. Do not ask about format.

## Step 2: write the parameters and run

```bash
SKILL="${CLAUDE_PLUGIN_ROOT}/skills/proposal-generator"
python3 "$SKILL/builders/build.py" --plantilla cpo      # parameters and slide ids of a base
python3 "$SKILL/builders/build.py" params.json          # owner's Mac
python3 "$SKILL/builders/build.py" params.json --out <outputs folder>   # Cowork
```

Write `params.json` in a temporary folder. With a missing parameter the builder prints
`{"faltan": [...]}` and exits 2: ask those questions, in Spanish, in one message, and run
again.

Rules for the parameters:

- **Rates are never assumed.** `comision` is `{"pct": x, "fijo_cop": y}` (shown as
  `x % + $y COP por kWh`) or `"abierta"` (shown as "Lo acordamos juntos"). Do not copy a
  rate from another client, a previous deck or an example. For `espacios` with a rate, ask
  also the sale price and energy cost per kWh.
- **Bank data** (`estudio`) is asked every time, or `"omitir"`. Never write it into the
  plugin or the marketplace repo.
- **Contact.** Defaults come from `contacts.json` (Margie for operators and space owners,
  Alvin for fleets, Carolina for load studies). Say which one you used. `"contacto"` takes
  a key or a list. `"una_por_vendedor": true` emits one deck per salesperson.
- **Logo.** A file path or URL, or `"sin"`. The builder trims it, detects white-only marks
  (dark chip) and wide wordmarks, and saves it as `<cliente>-logo.*`. To find one: the
  client's site (SVG first), then their social avatar. If the result is wrong, pass
  `{"origen": "...", "ficha": true|false, "estilo": "normal"|"ancho"|"cuadrado"}`.
- **Slides.** `"con": ["panel"]` adds an optional slide, `"sin": ["precios"]` drops one,
  `"slides": [...]` sets the exact order. `"extra": {"<slide id>": ["<section class=\"slide\">..."]}`
  adds your own slide after one (classes in `assets/COMPONENTS.md`).
- **Offer validity** is 30 days (`vigencia_dias`).
- Never put drivers' personal data in a proposal.

## Step 3: what comes out

`Propuesta LeCharge - <Cliente> - <Tema>.pdf`, plus a client folder with the build script
(`build_<cliente>.py`), the logo, the HTML, the used assets and the page images.

- Owner's Mac (when `~/Documents/LeCharge` exists): the folder is
  `~/Documents/LeCharge/clientes/<slug>/` and the PDF is also copied to `~/Downloads`.
- Cowork: pass `--out` with the outputs folder of the session.

To change a proposal later, edit `PARAMS` in its `build_<cliente>.py` and run it. Do not
save client files inside the plugin folder: an update deletes them.

## Step 4: look at every page (required)

The builder runs the brand gate (em dash, "usted", "marca blanca", missing accents, title
length per class) and the renderer writes one PNG per page under `<carpeta>/paginas/` and
prints `LAYOUT` warnings. **Read every PNG before delivering.** Check:

- nothing touches or covers the footer, no text is cut inside a card or the phone;
- no gray boxes, every image is there, the client logo reads well in cover and footer;
- no page is half empty by mistake or holds one orphaned block.

Fix the cause (shorter words, one slide fewer, a slide split in two), never a smaller font,
and render again. A `LAYOUT` warning is not done until the page looks right.

If you write HTML by hand, run the gate yourself:
`python3 "$SKILL/builders/brand_gate.py" file.html`. Then
`node "$SKILL/render-pdf.mjs" file.html file.pdf`.

## Rendering setup

The builder installs Puppeteer into `~/.cache/lecharge-render` the first time, without
downloading Chrome, and finds an installed browser (Cowork ships one under
`/opt/pw-browsers`). If none is found, run `npm install puppeteer` inside that folder. Page
images use `pdftoppm` or `pypdfium2`. The logo step needs Pillow.

## Deliver

Give the PDF first (it is what goes out by WhatsApp and email), then the folder. Say in a few
lines which base, contact and commission you used. If the client is in the CRM, offer to
attach the proposal with `lecharge-core:crm`. For the WhatsApp group image, a seasonal image
or a logo pack, use `client-assets`.

## Design assets

`assets/` holds `tokens.css`, the chassis, `brand/`, `COMPONENTS.md` and `producto/` (real
product captures, described in `producto/CATALOGO.md`: choose by the catalog, without opening
images). `example/` has one anonymised deck and one study document.

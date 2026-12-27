---
name: client-assets
description: Use when the user wants images or files that go with a LeCharge client - the WhatsApp group picture (imagen del grupo), a seasonal greeting (Navidad, fin de año, aniversario), or a LeCharge logo pack (logo en PNG, logo blanco). Builds them from the client's logo and renders PNGs.
allowed-tools:
  - Read
  - Write
  - Bash
---

# LeCharge client assets

Square images and logo files for a client. Spanish with accents, tuteo, no em dash. Never put
personal data in an image.

```bash
SKILL="${CLAUDE_PLUGIN_ROOT}/skills/client-assets"
python3 "$SKILL/assets.py" grupo "Cliente" --logo <file or URL>                # WhatsApp group, 1080x1080
python3 "$SKILL/assets.py" temporada "Cliente" --logo <file or URL> \
    --titulo "Feliz" --destacado "Navidad" --mensaje "Que el próximo año llegue con la carga llena."
python3 "$SKILL/assets.py" logos                                                # LeCharge logo pack
```

Add `--out <outputs folder>` in Cowork. On the owner's Mac files go to
`~/Documents/LeCharge/clientes/<slug>/` with a copy in `~/Downloads`.

- **Group picture:** client logo, green line, LeCharge in white, on black. No text.
- **Seasonal image:** a short greeting and one line of message, then both logos. No date label.
  Make the message about charging or energy. Ask for it, or propose one and let them choose.
- **Logo pack:** `lecharge.png` (for light backgrounds) and `lecharge-blanco.png` (for dark).

Open every PNG and look at it before delivering: the client logo must read clearly and be
centred. If a white-only mark got no dark tile, or a wide wordmark looks small, pass
`--ficha si|no`.

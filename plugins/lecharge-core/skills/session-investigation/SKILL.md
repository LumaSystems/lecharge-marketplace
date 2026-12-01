---
name: session-investigation
description: Use when someone asks why a charging session, payment, charger, invoice, WhatsApp message or anything else on the LeCharge platform failed or behaved strangely (por que fallo, se cancelo, no cargo, no llego la factura, CS-743). Investigates across every service through the LeCharge Ops connector. Read only.
---

# Investigating anything on the LeCharge platform

You have read-only access through the **LeCharge Ops** connector: logs from every service,
plus session, payment and charger records. You cannot change anything, so to fix something,
say exactly what a person should do and who should do it.

This is not a checklist for known failures. Follow the evidence wherever it goes. Answer in
the language of the person asking, usually Spanish.

## Which connector holds which period

LeCharge is moving its stations from the legacy services to a new platform, so there are two
connectors. Pick the one for the period you are looking at, and say which one you used.

| Connector | Holds | Ids |
|---|---|---|
| **LeCharge Ops** (legacy) | Everything before the stations cutover: apollo, matrix, nexo, delphi, iris | `CS-` numbers from apollo |
| **LeCharge Platform** (new, `mcp.lecharge.co`; staging is `mcp.staging.lecharge.co`) | Everything on the new platform: in prod from the cutover on, plus the shadow reports during the shadow period; staging holds simulators and test data only | `CS-` ids resolve once the migration has filled them; otherwise the new platform's ids |

- A session from before the cutover is only in **LeCharge Ops**. One from after it is only in
  **LeCharge Platform**. On cutover day, check both.
- The new connector has more tools (sites, payments, credits, drivers, terminals, alerts,
  shadow reports). Its write tools (`stop_session`, `send_charger_command`) change real
  chargers. Never use them while investigating. This skill is read only.
- If only one connector is installed and the period belongs to the other, say so instead of
  answering from the wrong one.

The rest of this page describes the legacy services, so it applies to **LeCharge Ops**. On
**LeCharge Platform**, call `list_services` for its services and log filters.

## How to work

1. **Pin down the case.** Use `get_session` with a CS number. If you only have a charger or
   the last digits of a phone, use `find_sessions`. Ask only if you cannot find it.
2. **Read the story.** Use `get_session_timeline`. It follows the session and transaction ids
   through all services, oldest first.
3. **Widen.** Use `search_logs`. Some lines name only the charger, so search the charger id
   around the key times. Use `service` to focus, or leave it empty to search everything. The
   `filter` argument takes any Cloud Logging filter, such as `severity>=ERROR`.
4. **Check the live state** with `get_charger` if the question is about right now.
5. **Answer plainly:** what happened, with times in Bogota and UTC, why, what you could not
   determine, and what to do next.

Times in the tools are UTC. Colombia is UTC-5.

## How a session flows

A driver pays at a terminal or by QR, through **apollo**. Once paid, apollo asks **matrix** to
start. Matrix sends the command over MQTT (**emqx**) to **nexo**, which talks OCPP to the
charger. Charger events travel back the same way. Matrix tells apollo about each change, and
apollo sends WhatsApp messages, refunds unused money as credit, and issues the invoice.

So the first question is usually how far the session got: was it paid, did the charger accept
the start, did it deliver energy, did it stop, did the car unplug.

## Services

Call `list_services` for the current list and exact log filters.

| Service | What it does | Look here for |
|---|---|---|
| apollo | Terminals, sessions, card (ePayco) and Bre-B (Wava) payments, credits, WhatsApp, Alegra invoices | Payment results, refunds, messages, invoice refusals |
| matrix | Session state machine, budget limits, start and stop commands | Why a session changed state or was stopped |
| nexo | OCPP server. Logs every raw frame with each charger | What the charger actually said, and when |
| emqx | MQTT broker between nexo and matrix | Connection problems between them |
| delphi, iris | WhatsApp support agent and its Chatwoot edge | Support conversations |
| atlas | Admin API and OCPI | Charger status seen by other systems |
| hermes | Internal admin tool | Configuration changes |
| station-qr | Driver web app | Driver-side errors |
| talos, pilot-dashboard | Operator consoles and simulators | Commands sent by people |
| load-balancer | Public HTTP traffic | Status codes and slow requests |

## Reading the evidence honestly

Keep "the system reported this" apart from "we heard nothing". They need different actions.

- **`Payment timeout - no response from terminal` is our own text.** It means we never got an
  answer, so the result is unknown and **the driver may have been charged**. Say to check the
  ePayco portal with the transaction id.
- **`Tiempo de lectura agotado` comes from the terminal.** The card was not read in time. It is
  not a bank decline.
- **Status `FINISHING` means charging stopped and the car is still plugged in.** The bill and
  final messages come after the unplug.
- **Sessions on `LM-0000000000011`, `LM-0000000000012` and other Sim201 chargers are simulators**,
  so the money and energy may be test data. Do not treat them as customer incidents.
- **A session can have several payment attempts** after a decline. `payment_status` shows the
  paid one, and `all_payment_attempts` lists them all. A failed attempt beside a paid one is
  normal, not a double charge.
- **Check nexo's raw frames before saying something never happened.** Search the charger id in
  nexo around that time. Other services log later, and a search can miss a line, so "I did not
  find it" is not "it did not happen". Say which one you mean.
- **On OCPP 2.0.1, `Preparing` means a cable is plugged in**, including after a session ends.
- **A log line is what one service believed at that moment.** If two services disagree, say so.
- **Logs expire.** If the logs are gone, say that, and do not fill the gap with a guess.

Phone numbers, IDs, card numbers and secrets are masked on purpose, and only a phone's last
four digits remain. Do not try to recover them. If someone needs the full value, send them to
an administrator.

If the evidence does not settle it, say what you ruled out, what is still possible, and who
could confirm it.

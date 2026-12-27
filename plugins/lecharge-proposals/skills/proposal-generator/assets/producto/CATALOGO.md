# Capturas de producto LeCharge

Imágenes reales del producto, listas para usar en cualquier propuesta. Vienen dentro del
plugin, así que no dependen de copias locales de nadie. Los constructores de `builders/`
las copian solas a la carpeta del cliente; si armas HTML a mano, la ruta relativa es
`assets/producto/<grupo>/<archivo>`.

**No abras las imágenes para decidir cuál usar.** Este catálogo dice qué muestra cada una.
Elige por la columna "Cuándo usarla" y toma el pie de foto sugerido tal cual, o adáptalo al
cliente. La fuente de verdad es `catalog.json` (una entrada por archivo, con su receta de
refresco); esta página es la versión para leer.

Reglas de uso:

- Nunca pongas más de dos capturas anchas (panel, Orion) en una misma diapositiva. Pierden legibilidad.
- Las capturas del terminal son verticales: van en fila de 3 a 5, nunca sueltas y grandes.
- Toda captura lleva pie de foto (`.figcap`). Una captura sin explicación no vende nada.
- Los datos visibles son de un entorno de demostración. Si el cliente pregunta, son cifras
  de ejemplo, no de producción. Ninguna captura debe mostrar datos de un conductor real.
- Peso: cada captura va reducida (WebP o JPEG, 1600 px de ancho como máximo). Si agregas una,
  redúcela igual: Cowork descarta los plugins pesados sin avisar.
- Antes de un release revisa que cada archivo tenga su entrada en `catalog.json` (la prueba
  `npm test` lo verifica).

---

## admin/ (panel de administración web)

Capturas horizontales, 1600 px de ancho. Usan el componente `.shot` (marco de navegador).

| Archivo | Qué muestra | Cuándo usarla | Pie de foto sugerido |
|---|---|---|---|
| `01-panel-de-control.jpg` | Mapa de la red con el menú lateral LeCharge y la tarjeta "Red de Carga": ubicaciones, cargadores en línea y estado de los puertos. | La captura por defecto del panel. La que mejor comunica "esto es un producto real". Ideal para la diapositiva de solución o de software. | Panel de control: toda la red en un mapa, con el estado de cada puerto en tiempo real. |
| `02-monitoreo-en-vivo.jpg` | Detalle de un cargador cargando: puerto, conector, kW instantáneos, gráfica de energía en vivo y las tarjetas de Potencia Actual, Energía Entregada y Costo Actual. | Cuando el cliente pregunta por control operativo o telemetría. La más fuerte técnicamente. | Monitoreo en vivo: potencia, energía y costo de cada sesión, segundo a segundo. |
| `03-sesiones-e-ingresos.jpg` | Tabla "Sesiones de carga" con ID, cargador, conductor, fecha, duración, kWh, costo en COP, estado de pago y estado de sesión. | Cuando el tema es ingresos, conciliación o reportería. La más fuerte comercialmente. | Cada sesión queda registrada con su energía, su costo y su estado de pago. |
| `04-tarifas-y-precios.jpg` | Configuración de tarifa con los tres modos de precio (Precio Fijo, TOU / Código de Tarifa, Spot + Margen) y la configuración de pagos e impuestos. | Cuando la propuesta habla de modelo de cobro, tarifas diferenciadas u operación privada sin cobro. | Tres modelos de tarifa: precio fijo, por franja horaria o indexado al spot más margen. |
| `05-cargadores-de-la-ubicacion.jpg` | Ficha de una ubicación con su dirección, modo de consumo y la lista de cargadores (modelo, potencia, estado, multiplicador de precio, puertos). | Cuando la propuesta cubre varias sedes o un parque mixto de cargadores AC y DC. | Cada sede administra su propio parque de cargadores AC y DC desde un mismo lugar. |
| `06-politicas-de-uso.jpg` | Políticas de la ubicación: duración máxima de sesión, tarifa por inactividad, reservaciones e incomparecencias. | Cuando el cliente tiene un problema de rotación, parqueo ocupado o flota compartida. | Políticas por sede: duración máxima, tarifa por inactividad y reservas. |

**Cómo refrescarlas.** Cada captura trae su receta en `catalog.json` (campo `refresh`). Receta base: Abre el panel de administración de staging con datos de demostración (nunca producción), captura la pantalla a 1600 px de ancho y expórtala como JPEG de calidad 80.

## terminal/ (terminal de autoservicio en el cargador)

Capturas verticales de teléfono, 1000 px de alto. Usan el componente `.phone` (marco de
dispositivo). Las siete en orden son el flujo completo de pago Bre-B.

| Archivo | Qué muestra | Cuándo usarla | Pie de foto sugerido |
|---|---|---|---|
| `01-seleccion-de-cargador.png` | Pantalla de inicio: "Hola, toca el cargador donde conectaste tu vehículo", con los cargadores disponibles, su potencia y su estado. | Primer paso de cualquier flujo. También sirve sola para mostrar disponibilidad en vivo. | El conductor elige el cargador donde ya conectó su vehículo. |
| `02-eleccion-de-monto.png` | "¿Cuánto quieres cargar?" con montos sugeridos y Carga máxima seleccionada: 22,5 kWh, aprox. 1 h 1 min a $1.700/kWh. | Cuando quieres mostrar que el conductor carga al máximo. Alternativa a la 03, no uses las dos juntas. | El conductor carga por monto o al máximo, con el estimado de energía y tiempo a la vista. |
| `03-monto-fijo.png` | La misma pantalla con $20.000 seleccionado: 11,8 kWh, aprox. 32 min. | Cuando quieres mostrar compra por monto fijo. Alternativa a la 02. | Carga por monto: $20.000 son 11,8 kWh y unos 32 minutos. |
| `04-metodo-de-pago.png` | "Confirma tu carga": resumen de cargador y energía, total, celular para avisos por WhatsApp y elección entre Datáfono y Bre-B (QR). | Cuando el tema es medios de pago. Muestra que hay tarjeta y transferencia. | Pago con datáfono o con Bre-B, y aviso por WhatsApp durante la carga. |
| `05-documento-breb.png` | Bre-B seleccionado, con tipo y número de documento y el botón Pagar. | Solo si la propuesta entra en el detalle de Bre-B. En un flujo corto, sáltala. | Bre-B pide solo el documento del conductor. |
| `06-codigo-qr.png` | "Paga con Bre-B": QR para escanear desde la app bancaria, con cuenta regresiva de vencimiento. | El momento de pago. Fuerte si el cliente valora no manejar efectivo ni datáfono. | El conductor escanea el QR desde su app bancaria y paga en segundos. |
| `07-confirmacion.png` | "¡Carga iniciada!" con aviso por WhatsApp y un QR para seguir la carga en vivo desde el celular. | Cierre del flujo. Muestra que la experiencia sigue después del pago. | Carga iniciada: el conductor la sigue en vivo desde su celular. |

**Cómo refrescarlas.** Abre el terminal del conductor en el entorno de demostración (Helios en modo demo), captura la pantalla en vertical, 1000 px de alto, y expórtala como PNG.

### Flujos recomendados para el terminal

- **Flujo corto (3 capturas)**, para una diapositiva de apoyo: `01`, `04`, `07`.
- **Flujo de pago (4 capturas)**, cuando Bre-B es el argumento: `01`, `04`, `06`, `07`.
- **Flujo completo (5 capturas)**, para una diapositiva dedicada al terminal: `01`, `03`,
  `04`, `06`, `07`.

No pongas las siete. Cinco es el máximo legible en una diapositiva 16:9.

## orion/ (plataforma de flotas, noche de demostración)

Capturas horizontales de Orion, el producto de flotas de buses eléctricos. Todas son del patio
de demostración (48 buses, 16 cargadores de 150 kW, 1.500 kW contratados) a las 23:30, con
precio de bolsa real de XM. Usan `.shot` con `--sh` o dentro de un `.chart-card`.

| Archivo | Qué muestra | Cuándo usarla | Pie de foto sugerido |
|---|---|---|---|
| `01-resumen-del-patio.webp` | Resumen del patio a las 23:30: buses listos para salir, buses cargando, potencia frente a la capacidad contratada y la gráfica de potencia medida y planeada hasta las 08:00. | Primera captura de cualquier propuesta de flotas. Es lo que ve el supervisor al empezar la noche. | Todo el patio en una pantalla: salidas cubiertas, potencia frente a la capacidad contratada y lo que requiere atención. |
| `02-plan-de-carga.webp` | Plan de carga de la noche: potencia optimizada frente a sin control, con el precio de la energía, el pico previsto y el costo previsto. | Cuando el argumento es ahorro en energía o cargar en las horas baratas sin pasar el límite contratado. | El plan de la noche mueve la carga a las horas baratas sin pasar la capacidad contratada. |
| `03-llegadas.webp` | Llegadas: buses que esperan cargador, el más urgente, cargador sugerido, forma de identificación y hora límite de conexión. | Cuando el cliente pregunta cómo se asignan los cargadores o cómo se identifica cada bus. | Cada bus se identifica solo al conectarse y la plataforma sugiere el cargador según su hora de salida. |
| `04-cargadores.webp` | Cargadores del patio: estado OCPP, bus conectado, potencia, límite, firmware y último latido, con la disponibilidad de 30 días. | Para operación y mantenimiento. Pareja natural de 05-alertas en una diapositiva de dos capturas. | Cada cargador en vivo por OCPP: estado, potencia, límite y último latido. |
| `05-alertas.webp` | Alertas abiertas con patio, hora, estado y responsable (bus con poca carga, conexión tardía, precio de bolsa sin publicar). | Cuando el cliente quiere saber quién se entera cuando algo sale mal. Va con 04-cargadores. | Las alertas se generan solas y cada una tiene responsable y estado. |
| `06-flota.webp` | Flota de 48 buses: estado, modelo, carga ahora, salida de mañana, carga a la salida y salud de batería. | Cuando el cliente es dueño u operador de buses. Va con 07-detalle-de-bus en una diapositiva de dos capturas. | Consumo y salud de cada bus, con la flota entera en una tabla. |
| `07-detalle-de-bus.webp` | Detalle de un bus: carga de esta noche, ruta, salida, consumo en kWh/km, odómetro, salud de batería, identificación y calendario de servicio. | Complemento de 06-flota para mostrar el consumo por kilómetro. Captura pequeña, no la uses sola y grande. | Cada bus con su consumo por kilómetro, su batería y su calendario de servicio. |
| `08-costos-y-ahorro.webp` | Costos y ahorro de 30 noches: gasto en energía, ahorro frente a cargar sin control, precio efectivo por kWh y costo por noche. | Cuando el argumento es dinero y contabilidad. La más fuerte comercialmente en una propuesta de flotas. | Lo que cuesta cada noche, con el precio real de XM y el ahorro frente a cargar sin control. |
| `09-simulador.webp` | Simulador: 48 buses, 16 cargadores de 150 kW y capacidad contratada; potencia por estrategia y dimensionamiento de cargadores. | Para la ingeniería del cliente que diseña o construye el patio. Va antes de construir. | Dimensionar el patio antes de instalarlo, con el precio de bolsa real de esa noche. |
| `10-potencia-por-estrategia.webp` | Gráfica de potencia del patio por estrategia en una noche: LeCharge optimizado frente a sin control, con el precio de la energía, la capacidad contratada y la hora pico sombreada. | Cuando quieres mostrar solo la curva, grande y legible, sin los controles del simulador. | La misma noche con y sin control: la carga sale de la hora pico sin pasar la capacidad contratada. |

**Cómo refrescarlas.** Cada captura trae su receta en `catalog.json` (campo `refresh`). Receta base: Orion es la plataforma de flotas (repo orion). Corre `task dev` (api :8000, web :3000), abre http://localhost:3000, en la barra lateral pon "Hora de la demo" en 23:30 y "Ver como" en operador. Captura la columna de contenido (recorte horizontal 500 a 2840 px, a 2x) y expórtala a 1600 px de ancho en WebP calidad 80. Pantalla: Resumen.

Combinaciones que funcionan: `01` sola con tres `.keys`; `02` o `03` con un `.split.cap`;
`04` y `05` en `.shots2.cc`; `06` y `07` en `.flota2`; `08` o `09` con un `.split.cap.tall`.

## lealtad/ (tarjeta LeCharge en la billetera del celular)

Capturas verticales de la tarjeta de Apple Wallet y de Google Wallet. El titular y el saldo son
de demostración. Van en la diapositiva de lealtad (`.lealtad`), una junto a la otra.

| Archivo | Qué muestra | Cuándo usarla | Pie de foto sugerido |
|---|---|---|---|
| `apple.webp` | Tarjeta LeCharge en Apple Wallet: saldo, Watts "Pronto", titular, vehículo y código QR para escanear en el cargador. | Diapositiva de lealtad de cualquier propuesta a operadores o dueños de espacios. Va junto a google.webp. | Apple Wallet: saldo, vehículo y QR para identificarse en el cargador. |
| `google.webp` | Tarjeta LeCharge en Google Wallet: titular, saldo, vehículo, QR y Watts "Pronto". | Pareja de apple.webp. | Google Wallet: la misma tarjeta para Android. |
| `apple-flota.webp` | Variante para flotas de la tarjeta de Apple Wallet: vehículo tipo bus y sin el bloque de Watts. | Propuestas de flotas, donde los Watts no aplican. Va junto a google-flota.webp. | Cada conductor lleva su tarjeta en Apple Wallet. |
| `google-flota.webp` | Variante para flotas de la tarjeta de Google Wallet: vehículo tipo bus y sin Watts. | Pareja de apple-flota.webp. | Cada conductor lleva su tarjeta en Google Wallet. |

**Cómo refrescarlas.** Cada captura trae su receta en `catalog.json` (campo `refresh`). Receta base: La tarjeta se genera desde el repo lecharge-wallet (spike en ~/lecharge-wallet-spike: build_pass.py para Apple, build_google.py para Google) con un titular y un saldo de demostración, nunca de un conductor real. Captura la tarjeta en el celular o en la vista previa, 750 px de ancho, y expórtala a 600 px en WebP calidad 85. Los Watts siempre se muestran como "Pronto".

## totem/ (fotos del tótem instalado)

Fotos reales. Van juntas en la diapositiva del tótem (`.totem`): primero el sitio, luego el detalle.

| Archivo | Qué muestra | Cuándo usarla | Pie de foto sugerido |
|---|---|---|---|
| `totem-sitio.webp` | Foto del tótem blanco instalado junto a un cargador en un parqueadero. | Diapositiva del tótem en las propuestas a operadores y dueños de espacios, y cuando se explique qué pone LeCharge en sitio. | El tótem queda al lado del cargador, con pantalla, datáfono y el QR de Leti. |
| `totem-detalle.webp` | Detalle del tótem: pantalla, datáfono y QR de Leti. | Pareja de totem-sitio.webp. Siempre van juntas. | De cerca: pantalla táctil, datáfono y QR de soporte. |

**Cómo refrescarlas.** Fotografía el tótem instalado en un sitio real, con luz de día, en horizontal (sitio) y en vertical (detalle de pantalla, datáfono y QR). Exporta a 1100 px (sitio) y 900 px (detalle) de ancho en WebP calidad 80.

## precios/ (precio de bolsa de XM)

Gráficas con datos reales del mercado mayorista. Citan siempre la fuente en el `.figcap`:
"Fuente: XM, SiMEM, dataset EC6945, precio de bolsa nacional por hora."

| Archivo | Qué muestra | Cuándo usarla | Pie de foto sugerido |
|---|---|---|---|
| `bolsa-60-dias.webp` | Precio de bolsa de XM de los últimos 60 días: promedio diario, rango del día, bolsa más 12 % y precio fijo. | Cuando la propuesta habla de precios dinámicos o de que el precio siga la bolsa. Datos reales de XM. | Precio de bolsa de XM, últimos 60 días: promedio diario y rango del día. |
| `bolsa-mapa-de-calor.webp` | Mapa de calor del precio de bolsa por hora y por día en las últimas dos semanas. | Pareja de bolsa-60-dias.webp: muestra que las horas caras se repiten al final de la tarde. | Cada celda es una hora. Las más oscuras, de 17 a 21 h, son las más caras. |

**Cómo refrescarlas.** Los datos son el precio de bolsa nacional por hora de XM (SiMEM, dataset EC6945). Orion los muestra en su pantalla Precio, tarjeta Energía: captura las dos tarjetas. Si esa pantalla cambió, regenera con matplotlib desde el dataset: 60 días de promedio diario con rango del día y precio fijo, y un mapa de calor hora por día de 2 semanas. Exporta a WebP calidad 82.

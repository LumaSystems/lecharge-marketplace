# Capturas de producto LeCharge

Imagenes reales del producto, listas para usar en cualquier propuesta. Vienen dentro del
plugin, asi que no dependen de copias locales de nadie. Rutas relativas al HTML generado:
`assets/producto/admin/...` y `assets/producto/terminal/...`.

**No abras las imagenes para decidir cual usar.** Este catalogo dice que muestra cada una.
Elige por la columna "Cuando usarla" y toma el pie de foto sugerido tal cual, o adaptalo al
cliente.

Reglas de uso:

- Nunca pongas mas de dos capturas del panel en una misma diapositiva. Pierden legibilidad.
- Las capturas del terminal son verticales: van en fila de 3 a 5, nunca sueltas y grandes.
- Toda captura lleva pie de foto (`.figcap`). Una captura sin explicacion no vende nada.
- Los datos visibles son de un entorno de demostracion. Si el cliente pregunta, son cifras
  de ejemplo, no de produccion.

---

## admin/ (panel de control web, horizon)

Capturas horizontales, 1600px de ancho. Usan el componente `.shot` (marco de navegador).

| Archivo | Que muestra | Cuando usarla | Pie de foto sugerido |
|---|---|---|---|
| `01-panel-de-control.jpg` | Mapa de la red con el menu lateral LeCharge y la tarjeta "Red de Carga": ubicaciones, cargadores en linea, estado de puertos. | La captura por defecto del panel. Es la que mejor comunica "esto es un producto real". Ideal para la diapositiva de solucion o la de software. | Panel de control: toda la red en un mapa, con estado de cada puerto en tiempo real. |
| `02-monitoreo-en-vivo.jpg` | Detalle de un cargador cargando: puerto, tipo de conector, kW instantaneos, grafica de energia en vivo y las tarjetas de Potencia Actual, Energia Entregada y Costo Actual. | Cuando el cliente pregunta por control operativo o telemetria. La mas fuerte tecnicamente. | Monitoreo en vivo: potencia, energia y costo de cada sesion, segundo a segundo. |
| `03-sesiones-e-ingresos.jpg` | Tabla "Sesiones de carga" con ID, cargador, conductor, fecha, duracion, kWh, costo en COP, estado de pago y estado de sesion. | Cuando el tema es ingresos, conciliacion o reporteria. La mas fuerte comercialmente. | Cada sesion queda registrada con su energia, su costo y su estado de pago. |
| `04-tarifas-y-precios.jpg` | Configuracion de tarifa con los tres modos de precio (Precio Fijo, TOU / Codigo de Tarifa, Spot + Margen) y la configuracion de pagos e impuestos. | Cuando la propuesta habla de modelo de cobro, tarifas diferenciadas u operacion privada sin cobro. | Tres modelos de tarifa: precio fijo, por franja horaria o indexado al spot mas margen. |
| `05-cargadores-de-la-ubicacion.jpg` | Ficha de una ubicacion con su direccion, modo de consumo y la lista de cargadores (modelo, potencia, estado, multiplicador de precio, puertos). | Cuando la propuesta cubre varias sedes o un parque mixto de cargadores AC y DC. | Cada sede administra su propio parque de cargadores AC y DC desde un mismo lugar. |
| `06-politicas-de-uso.jpg` | Politicas de la ubicacion: duracion maxima de sesion, tarifa por inactividad, reservaciones e incomparecencias. | Cuando el cliente tiene un problema de rotacion, parqueo ocupado o flota compartida. | Politicas por sede: duracion maxima, tarifa por inactividad y reservas. |

## terminal/ (terminal de autoservicio en el cargador)

Capturas verticales de telefono, 1000px de alto. Usan el componente `.phone` (marco de
dispositivo). Las siete en orden son el flujo completo de pago Bre-B.

| Archivo | Que muestra | Cuando usarla | Pie de foto sugerido |
|---|---|---|---|
| `01-seleccion-de-cargador.png` | Pantalla de inicio: "Hola, toca el cargador donde conectaste tu vehiculo", con los cargadores disponibles, su potencia y su estado (Listo para cargar, Fuera de servicio). | Primer paso de cualquier flujo. Tambien sirve sola para mostrar disponibilidad en vivo. | El conductor elige el cargador donde ya conecto su vehiculo. |
| `02-eleccion-de-monto.png` | "Cuanto quieres cargar?" con montos sugeridos y Carga maxima seleccionada: 22.5 kWh, aprox 1 h 1 min a $1.700/kWh. | Cuando quieres mostrar que el conductor carga al maximo. Alternativa a la 03, no uses las dos juntas. | El conductor carga por monto o al maximo, con el estimado de energia y tiempo a la vista. |
| `03-monto-fijo.png` | La misma pantalla con $20.000 seleccionado: 11.8 kWh, aprox 32 min. | Cuando quieres mostrar compra por monto fijo. Alternativa a la 02. | Carga por monto: $20.000 son 11.8 kWh y unos 32 minutos. |
| `04-metodo-de-pago.png` | "Confirma tu carga": resumen de cargador y energia, total, celular para avisos por WhatsApp y eleccion entre Datafono y Bre-B (QR). | Cuando el tema es medios de pago. Muestra que hay tarjeta y transferencia. | Pago con datafono o con Bre-B, y aviso por WhatsApp durante la carga. |
| `05-documento-breb.png` | Bre-B seleccionado, con tipo y numero de documento y el boton Pagar. | Solo si la propuesta entra en el detalle de Bre-B. En un flujo corto, saltala. | Bre-B pide solo el documento del conductor. |
| `06-codigo-qr.png` | "Paga con Bre-B": QR para escanear desde la app bancaria, con cuenta regresiva de vencimiento. | El momento de pago. Fuerte si el cliente valora no manejar efectivo ni datafono. | El conductor escanea el QR desde su app bancaria y paga en segundos. |
| `07-confirmacion.png` | "Carga iniciada!" con aviso por WhatsApp y un QR para seguir la carga en vivo desde el celular. | Cierre del flujo. Muestra que la experiencia sigue despues del pago. | Carga iniciada: el conductor la sigue en vivo desde su celular. |

### Flujos recomendados para el terminal

- **Flujo corto (3 capturas)**, para una diapositiva de apoyo: `01`, `04`, `07`.
- **Flujo de pago (4 capturas)**, cuando Bre-B es el argumento: `01`, `04`, `06`, `07`.
- **Flujo completo (5 capturas)**, para una diapositiva dedicada al terminal: `01`, `03`,
  `04`, `06`, `07`.

No pongas las siete. Cinco es el maximo legible en una diapositiva 16:9.

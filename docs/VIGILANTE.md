# Vigilante de las automatizaciones

Pedido de Emi (10/12/2026): alguien que vigile «que todo vaya perfecto, esté actualizado, todo corra bien y si algo falla que lo arregle y que lo supla».

## Cómo trabaja

Tres niveles, del más barato al más caro.

| Nivel | Quién | Cada cuánto | Qué hace | Costo |
| --- | --- | --- | --- | --- |
| 1 | `tools/vigilante.py`, dentro de «Actualizar la Matriz» | Cada 10 minutos | Revisa todo, relanza lo simple y abre el aviso | Ninguno (sin IA) |
| 2 | Rutina de Claude «Vigilante · relevo» | A las 07:50 y a las 19:50 | Deja el latido de las rutinas y repara lo que pide criterio | Suscripción |
| 2b | `tools/relevo_api.py`, dentro de «Actualizar la Matriz» | Solo si el nivel 2 no dejó su latido en su turno | Relanza lo pasajero y le avisa a Emi lo que necesita una persona | API, Haiku 5.5, tope de USD 1 al mes |
| 3 | Emi | Solo si hace falta | Lo que nadie más puede: llaves, topes de gasto, la suscripción | — |

El resultado al día está en [`automatizaciones/VIGILANTE.md`](../automatizaciones/VIGILANTE.md) (para leer) y en `automatizaciones/vigilante.json` (para las máquinas).

## Qué revisa

| Área | Qué | Cómo lo sabe |
| --- | --- | --- |
| Matriz | Que el bucle de 10 minutos no se detenga | Corridas de «Actualizar la Matriz» |
| Matriz | Publicación del panel, Guardián, integración de tareas programadas | Su última corrida y `guardian/estado.json` |
| DOF, INDEP, TFCA, inteligencia semanal | Que cada tarea por API del lanzador haya corrido bien en su última ventana | Corridas del workflow de cada tarea (`tools/lanzador.py`) |
| INDEP | Lectura del boletín de la Junta y del TFCA | Fecha y estado de `ESTADO_API.json` y `tfca/ESTADO_TFCA.json` |
| INDEP | Tablas al corriente y correo diario enviado | `ACTUAL.json` y `OPERACION.json` |
| INDEP | Reporte de expedientes regenerado | `reporte/ESTADO_REPORTE.json` |
| Cerebro | Cierre diario, auditoría de hashes, integración | Último cambio en `cerebro/cierres` y corridas |
| Redes | Inspiración por API | `automatizaciones/redes-api.json` |
| Paneles | Que respondan en línea | Una petición a cada panel |
| Paneles | Panel de la firma: que sus datos se carguen | `ESTADO_PANEL.json` de su repositorio (en espera hasta que exista) |
| Vencimientos | Llaves, tokens y conexiones por vencer (10 días antes) | `inventario.json` y la fecha que GitHub declara para cada token |
| Claude | Que las rutinas de la suscripción corran y que el relevo deje su latido en cada turno | Latido en `automatizaciones/rutinas.json` |

Un workflow que termina «en verde» no basta: el vigilante lee el archivo de estado que deja cada programa, porque varios terminan bien aunque no hayan podido trabajar.

## Qué repara solo

- Una tarea por API que no corrió en su ventana: la relanza una vez, hasta tres horas después.
- La publicación del panel que falló: la vuelve a lanzar una vez.

Lo demás (una lectura que falló, un correo que no salió, un cierre que falta) lo toma el relevo de Claude. El vigilante no envía correos, no llama a la API de Claude y no toca llaves, secretos ni topes.

## Lo que está en pausa

Pedido de Emi del 28/12/2026. Un cerebro con el bloque `pausa` en `matriz.config.json` no se lanza, no se revisa, no se repara y no avisa. El estado lo dice en su propio apartado, «En pausa». Cómo se pausa y se reactiva: [`docs/continuidad/PAUSAR_UN_TRABAJO.md`](continuidad/PAUSAR_UN_TRABAJO.md).

## Cómo avisa

Un único Issue en este repositorio, «Vigilante: algo necesita atención». Se abre cuando algo necesita a Emi o cuando un problema lleva horas sin resolverse, se actualiza en silencio, comenta solo si aparece algo nuevo y se cierra solo cuando todo vuelve a estar en orden.

El correo depende de GitHub: solo llega si la cuenta de Emi vigila este repositorio con aviso por correo (Watch → All activity). Comprobado el 10/12/2026: sin esa opción el Issue se abre pero no llega correo. Por eso la rutina «Vigilante · relevo» también le escribe a su Gmail personal cuando hay un aviso abierto.

El panel de la Matriz muestra el mismo semáforo en la tarjeta «Vigilante · tus automatizaciones» de la vista «Hoy», con cada renglón que no está en orden y quién lo atiende. Lo que falla o le toca a Emi sube también a «Necesita tu atención». `tools/generar.py` copia a `matriz.json` solo área, nombre, estado, detalle y quién, pasados por el mismo filtro de datos reservados.

Decidido por Emi el 14/12/2026: avisos por correo con las dos vías (Watch de GitHub, que activa él, y el correo del relevo a su Gmail personal), el Panel de la firma vigilado por `ESTADO_PANEL.json`, la tarjeta en el panel de la Matriz y ningún diagnóstico con la API de Claude. El mismo día, más tarde, Emi pidió además un relevo por API («y además hazlo tú en API»): es el nivel 2b, que solo entra cuando falta el relevo de la suscripción.

Lo que necesita a Emi avisa de inmediato: el bucle detenido, una llave o un tope de gasto, un vencimiento, las rutinas de Claude sin señal por más de 30 horas.

## Decisiones que esperan a Emi

Pedido de Emi del 21/12/2026 («Hazlo y continúa con absolutamente TODO», sobre la propuesta de un vigilante que le pida las decisiones pendientes). No son fallas: el sistema corre, pero algo se queda parado hasta que Emi decide. El vigilante revisa en cada vuelta:

| Qué | Cómo lo sabe |
| --- | --- |
| Renglones de la agenda del reporte INDEP cuya fecha ya pasó | `reporte/datos/agenda.json` de INDEP; solo cuenta cuántos y desde cuándo |
| Una carga de INDEP en espera de revisión en el Panel de la firma | `ESTADO_PANEL.json` del Panel en «parcial» |
| Propuestas de cambio (PR) abiertas hace más de dos días en DOF, INDEP, el Panel, el Cerebro o la Matriz | Lista de PR abiertos, sin borradores; solo cuántos y desde cuándo, nunca el título |

Van en su propio Issue, «Vigilante: decisiones que esperan a Emi», separado del de fallas. Se abre con la primera decisión, se edita en silencio, comenta (y por tanto notifica) solo cuando se suma una nueva y se cierra solo cuando ya no queda nada. También aparecen en `automatizaciones/VIGILANTE.md` y en `vigilante.json` (`decisiones`). Como este repositorio es público, solo llevan conteos y fechas.

## Relevo por API (nivel 2b)

Pedido de Emi el 14/12/2026. Si «Vigilante · relevo» no deja su latido una hora después de su turno (por ejemplo, porque se agotó el límite semanal de la suscripción), `tools/relevo_api.py` entra una sola vez por ese turno, en la misma vuelta de 10 minutos y después del vigilante:

1. Toma de `automatizaciones/vigilante.json` lo que quedó para el relevo o para Emi.
2. De lo que tiene un flujo que se puede relanzar (tareas del lanzador y `FLUJOS`), lee la bitácora de la última corrida fallida en el runner y la reduce a etiquetas fijas: red, límite, permiso, llave, crédito, código, conflicto. La bitácora no sale del runner.
3. Le pregunta a Haiku 5.5, con solo identificadores, nombres públicos y etiquetas, si relanzar, avisar a Emi o esperar. Una regla fija manda sobre el modelo: nunca relanza por llave, permiso, crédito o código, ni más de dos flujos por turno. Sin llave, sin respuesta de la API o con el tope del mes usado, decide la regla fija.
4. Escribe en su propio Issue, «Relevo por API: el relevo de Claude no corrió», con textos fijos (nunca texto del modelo); le llega a Emi por su Watch. El Issue se cierra solo cuando el relevo de la suscripción vuelve a dar señal.

No ve las rutinas de Claude ni el correo; eso queda para el relevo de la suscripción. Usa la llave `ANTHROPIC_API_KEY` y el token del lanzador que ya existen; no crea ni cambia llaves ni topes. Lleva su gasto en `automatizaciones/relevo-api.json` y se detiene solo en USD 1 al mes. Costo esperado: unos USD 0.001 por turno cubierto; aun si faltaran los dos turnos de todos los días, unos USD 0.06 al mes.

```
python3 tools/relevo_api.py --seco --ahora 2026-12-15T09:00  # qué haría, sin llamar a nadie
python3 -m unittest tools.test_relevo_api
```

Prueba real: «Actualizar la Matriz» → Run workflow → `relevo_prueba` con cualquier texto. Hace una llamada a la API con tres asuntos ficticios e imprime solo decisiones, tokens y costo; no relanza ni avisa.

## Privacidad

MATRIZ es público. De los repositorios privados el vigilante solo publica estados de una lista cerrada, fechas y conteos. Nunca copia motivos, textos, asuntos ni expedientes; un estado que no conoce lo escribe como «desconocido». Los nombres de las rutinas pasan por el filtro de privacidad de la Matriz antes de guardarse.

## Latido de las rutinas

La rutina «Vigilante · relevo» lista las rutinas de Claude y manda su resultado como entrada `rutinas` de «Actualizar la Matriz». Formato:

```json
{"rutinas": [{"nombre": "…", "horario": "…", "ultima": "AAAA-MM-DD", "resultado": "ok"}]}
```

`resultado` es `ok`, `fallo`, `sin_correr`, `pausada` o `sin_dato`. Cualquier otro campo se descarta. El texto de las rutinas nunca se manda ni se guarda aquí.

La rutina existe desde el 10/12/2026 y corre a las 07:50 y a las 19:50 (hora de México). El vigilante espera su latido una hora después de cada turno. Si el relevo se salta un turno, el renglón pasa a «Atención» y entra al aviso si sigue así 12 horas. Si nunca ha dejado latido, o el último tiene más de 30 horas, pasa a «Falla» y entra al aviso de inmediato. Si cambia el horario de la rutina, se cambia `RELEVO_TURNOS` en `tools/vigilante.py`.

La rutina se rehízo el 14/12/2026 (pedido de Emi). La primera versión estaba atada a una sesión que no alcanzaba los repositorios y se apoyaba en `add_repo`, que no existe en una ejecución programada; nunca mandó su latido (el último despacho con latido fue del 10/12 a las 23:49 UTC, de la prueba manual). La nueva trae MATRIZ y Cerebro-Castorena- entre sus repositorios y alcanza INDEP y dof-trabajo por la computadora virtual (box «main»), con la llave «Matriz administración (Claude)», que ve y lanza workflows en todos los repositorios pero no lee archivos. Si el despacho del latido falla desde su sesión, lo repite por el box, y después comprueba que `automatizaciones/rutinas.json` se actualizó. La versión anterior quedó pausada con el nombre «Vigilante · relevo (anterior, reemplazada el 14/12)».

## Probarlo

```
python3 tools/vigilante.py --seco                           # qué ve ahora, sin cambiar nada
python3 tools/vigilante.py --seco --ahora 2026-12-14T21:30  # como si fuera esa hora
python3 -m unittest tools.test_vigilante
```

Simulacro de punta a punta: «Actualizar la Matriz» → Run workflow → `vigilante_simulacro` con una fecha y hora. No guarda nada, relanza de verdad una tarea como máximo y abre y cierra un aviso de prueba.

## Agregar algo a la vigilancia

- Una tarea por API nueva en `tools/lanzador.py` queda vigilada sola.
- Otro workflow: un renglón en `FLUJOS`.
- Un panel sin candado que no conviene nombrar aquí: el secreto `VIGILANTE_PANELES` («Nombre=https://…», separados por coma). Es secreto y no variable porque las variables se imprimen en la bitácora pública.
- Un panel con candado de acceso, o cualquier pieza de un repositorio privado: que deje un archivo de estado con `fecha` (AAAA-MM-DD) y `estado` (`ok`, `fallo`…) y se suma un chequeo que lo lee. El Panel de la firma se vigila así: `ESTADO_PANEL.json` en la raíz de su repositorio, que debe escribir su carga de datos. Mientras no exista, el renglón queda «En espera».
- Un vencimiento: `inventario.json`, en `vencimientos`.

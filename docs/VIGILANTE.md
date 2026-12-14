# Vigilante de las automatizaciones

Pedido de Emi (10/12/2026): alguien que vigile «que todo vaya perfecto, esté actualizado, todo corra bien y si algo falla que lo arregle y que lo supla».

## Cómo trabaja

Tres niveles, del más barato al más caro.

| Nivel | Quién | Cada cuánto | Qué hace | Costo |
| --- | --- | --- | --- | --- |
| 1 | `tools/vigilante.py`, dentro de «Actualizar la Matriz» | Cada 10 minutos | Revisa todo, relanza lo simple y abre el aviso | Ninguno (sin IA) |
| 2 | Rutina de Claude «Vigilante · relevo» | A las 07:50 y a las 19:50 | Deja el latido de las rutinas y repara lo que pide criterio | Suscripción |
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

## Cómo avisa

Un único Issue en este repositorio, «Vigilante: algo necesita atención». Se abre cuando algo necesita a Emi o cuando un problema lleva horas sin resolverse, se actualiza en silencio, comenta solo si aparece algo nuevo y se cierra solo cuando todo vuelve a estar en orden.

El correo depende de GitHub: solo llega si la cuenta de Emi vigila este repositorio con aviso por correo (Watch → All activity). Comprobado el 10/12/2026: sin esa opción el Issue se abre pero no llega correo. Por eso la rutina «Vigilante · relevo» también le escribe a su Gmail personal cuando hay un aviso abierto.

El panel de la Matriz muestra el mismo semáforo en la tarjeta «Vigilante · tus automatizaciones» de la vista «Hoy», con cada renglón que no está en orden y quién lo atiende. Lo que falla o le toca a Emi sube también a «Necesita tu atención». `tools/generar.py` copia a `matriz.json` solo área, nombre, estado, detalle y quién, pasados por el mismo filtro de datos reservados.

Decidido por Emi el 14/12/2026: avisos por correo con las dos vías (Watch de GitHub, que activa él, y el correo del relevo a su Gmail personal), el Panel de la firma vigilado por `ESTADO_PANEL.json`, la tarjeta en el panel de la Matriz y ningún diagnóstico con la API de Claude.

Lo que necesita a Emi avisa de inmediato: el bucle detenido, una llave o un tope de gasto, un vencimiento, las rutinas de Claude sin señal por más de 30 horas.

## Privacidad

MATRIZ es público. De los repositorios privados el vigilante solo publica estados de una lista cerrada, fechas y conteos. Nunca copia motivos, textos, asuntos ni expedientes; un estado que no conoce lo escribe como «desconocido». Los nombres de las rutinas pasan por el filtro de privacidad de la Matriz antes de guardarse.

## Latido de las rutinas

La rutina «Vigilante · relevo» lista las rutinas de Claude y manda su resultado como entrada `rutinas` de «Actualizar la Matriz». Formato:

```json
{"rutinas": [{"nombre": "…", "horario": "…", "ultima": "AAAA-MM-DD", "resultado": "ok"}]}
```

`resultado` es `ok`, `fallo`, `sin_correr`, `pausada` o `sin_dato`. Cualquier otro campo se descarta. El texto de las rutinas nunca se manda ni se guarda aquí.

La rutina existe desde el 10/12/2026 y corre a las 07:50 y a las 19:50 (hora de México). El vigilante espera su latido una hora después de cada turno. Si el relevo se salta un turno, el renglón pasa a «Atención» y entra al aviso si sigue así 12 horas. Si nunca ha dejado latido, o el último tiene más de 30 horas, pasa a «Falla» y entra al aviso de inmediato. Si cambia el horario de la rutina, se cambia `RELEVO_TURNOS` en `tools/vigilante.py`.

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

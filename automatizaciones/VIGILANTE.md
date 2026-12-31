# Vigilante de las automatizaciones

Última novedad registrada el 31/12/2026 a las 04:50 (hora de México). 10 en orden, 1 en espera, 3 con atención y 0 con falla.

Lo escribe `tools/vigilante.py` en cada vuelta de «Actualizar la Matriz». Cómo funciona: `docs/VIGILANTE.md`.

## Qué necesita atención

- **Rutinas de Claude (suscripción)** · Atención (lo toma el relevo de Claude). 1 de 27 rutinas fallaron o no corrieron en su último turno («Box · aviso de renovación de la conexión con Claude»). Desde 14/12 a las 19:51.
- **Sitio de la Asociación (vista previa)** · Atención. No respondió en esta revisión; lo vuelvo a probar en la siguiente. Desde 31/12 a las 04:50.
- **Renovación de la conexión Claude–box** · Atención (necesita a Emi). Vence en 7 día(s), el 07/01/2027. Desde 28/12 a las 00:03.

## Decisiones que esperan a Emi

- **DOF · monitor.** 3 propuestas de cambio (PR) abiertas esperan que las revises, las unas o las cierres. Desde el 15/12.

## En pausa

- **Castorena**, desde el 28/12/2026. INDEP, boletines de la Junta y del TFCA, Cerebro y carga de datos del Panel de la firma. El DOF y el Semanario siguen activos.

No se vigila ni se relanza. Cómo reactivarlo: `docs/continuidad/PAUSAR_UN_TRABAJO.md`.

## Todo lo que se vigila

| Área | Qué | Estado | Detalle |
| --- | --- | --- | --- |
| Claude | Rutinas de Claude (suscripción) | Atención | 1 de 27 rutinas fallaron o no corrieron en su último turno («Box · aviso de renovación de la conexión con Claude»). |
| DOF | Lector del DOF por API | En orden | Su turno de ayer corrió bien. |
| Matriz | Bucle de la Matriz (cada 10 minutos) | En orden | Corre sin huecos. |
| Matriz | Guardián (revisión diaria de seguridad) | En orden | Revisó hoy. |
| Matriz | Integración de tareas programadas (Matriz) | En espera | Sin corridas todavía. |
| Matriz | Inteligencia semanal (API) | En orden | Su turno del domingo 27/12 corrió bien. |
| Matriz | Publicación del panel de la Matriz | En orden | Su última corrida terminó bien. |
| Paneles | Panel de Redes | En orden | Responde. |
| Paneles | Panel de la Matriz | En orden | Responde. |
| Paneles | Panel de la firma | En orden | Responde. |
| Paneles | Sitio de Acción Política Juvenil | En orden | Responde. |
| Paneles | Sitio de la Asociación (vista previa) | Atención | No respondió en esta revisión; lo vuelvo a probar en la siguiente. |
| Redes | Redes · inspiración por API | En orden | Al día («sin_novedades»). |
| Vencimientos | Renovación de la conexión Claude–box | Atención | Vence en 7 día(s), el 07/01/2027. |

## Reparaciones automáticas

- panel-publicar: relanzada el 15/12 a las 12:42 (salió el lanzamiento).

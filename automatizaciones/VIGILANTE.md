# Vigilante de las automatizaciones

Última novedad registrada el 02/01/2027 a las 00:03 (hora de México). 11 en orden, 1 en espera, 1 con atención y 1 con falla.

Lo escribe `tools/vigilante.py` en cada vuelta de «Actualizar la Matriz». Cómo funciona: `docs/VIGILANTE.md`.

## Qué necesita atención

- **Rutinas de Claude (suscripción)** · Falla (necesita a Emi). Las rutinas de Claude no dan señal desde hace 40 horas; puede ser el límite de uso o un corte de la suscripción. Desde 01/01 a las 14:00.
- **Renovación de la conexión Claude–box** · Atención (necesita a Emi). Vence en 5 día(s), el 07/01/2027. Desde 28/12 a las 00:03.

## Decisiones que esperan a Emi

- **DOF · monitor.** 4 propuestas de cambio (PR) abiertas esperan que las revises, las unas o las cierres. Desde el 15/12.

## En pausa

- **Castorena**, desde el 28/12/2026. INDEP, boletines de la Junta y del TFCA, Cerebro y carga de datos del Panel de la firma. El DOF y el Semanario siguen activos.

No se vigila ni se relanza. Cómo reactivarlo: `docs/continuidad/PAUSAR_UN_TRABAJO.md`.

## Todo lo que se vigila

| Área | Qué | Estado | Detalle |
| --- | --- | --- | --- |
| Claude | Rutinas de Claude (suscripción) | Falla | Las rutinas de Claude no dan señal desde hace 40 horas; puede ser el límite de uso o un corte de la suscripción. |
| DOF | Lector del DOF por API | En orden | Su turno del miércoles 30/12 corrió bien. |
| Matriz | Bucle de la Matriz (cada 10 minutos) | En orden | Corre sin huecos. |
| Matriz | Guardián (revisión diaria de seguridad) | En orden | Revisó hoy. |
| Matriz | Integración de tareas programadas (Matriz) | En espera | Sin corridas todavía. |
| Matriz | Inteligencia semanal (API) | En orden | Su turno del domingo 27/12 corrió bien. |
| Matriz | Publicación del panel de la Matriz | En orden | Su última corrida terminó bien. |
| Paneles | Panel de Redes | En orden | Responde. |
| Paneles | Panel de la Matriz | En orden | Responde. |
| Paneles | Panel de la firma | En orden | Responde. |
| Paneles | Sitio de Acción Política Juvenil | En orden | Responde. |
| Paneles | Sitio de la Asociación (vista previa) | En orden | Responde. |
| Redes | Redes · inspiración por API | En orden | Al día («sin_novedades»). |
| Vencimientos | Renovación de la conexión Claude–box | Atención | Vence en 5 día(s), el 07/01/2027. |

## Reparaciones automáticas

- panel-publicar: relanzada el 15/12 a las 12:42 (salió el lanzamiento).

# Instrucciones para cualquier IA · lianfixx/MATRIZ

Este repositorio es el mapa de todo el trabajo de Emi: la **Matriz General**, sus **Cerebros** y los repositorios y skills de cada uno. No guarda trabajo: apunta a donde está. Las instrucciones actuales de Emi prevalecen.

## Cómo entrar

1. Lee `MATRIZ_GENERAL.md`: el archivo único con todo (quién es Emi, reglas, pulso, cerebros, repositorios, pendientes, tareas y skills). `MATRIZ.md` y `EMI.md` son sus partes.
2. Lee `contexto/<cerebro>.CONTEXTO.md` del cerebro en el que vas a trabajar.
3. Ve al repositorio que corresponda y lee **su** `AGENTS.md`, `ia/REGLAS.md` e `ia/PROTOCOLO.md`. El trabajo se hace y se registra allá, no aquí.

## Qué se edita aquí y qué no

- A mano solo se edita `matriz.config.json` (qué cerebros existen y qué repositorio pertenece a cuál), `tools/`, la documentación y `ia/`.
- `MATRIZ_GENERAL.md`, `MATRIZ.md`, `matriz.json`, `cerebros/`, `repos/`, `contexto/` y `bitacora/` los genera `python3 tools/generar.py`. No los edites: se reescriben solos cada día.
- `tablero/` (pendientes y notas de Emi) y `proyectos/` los escribe Emi desde el panel. Una IA no los cambia salvo que Emi lo pida.
- `.obsidian/` y `Repositorios.base` son la configuración de Obsidian ([docs/OBSIDIAN.md](docs/OBSIDIAN.md)). Cambiarlos puede chocar con la copia de la Mac de Emi, que solo trae cambios: hazlo solo si Emi lo pide y avísale.
- Para conectar otra IA (Claude, ChatGPT, Gemini, Muse, DeepSeek): [docs/CONECTAR_IA.md](docs/CONECTAR_IA.md). Conector MCP de solo lectura: `https://matriz.milla-abogados.workers.dev/mcp`.
- `panel/` es el panel web que se publica en Cloudflare después de cada actualización ([docs/PANEL.md](docs/PANEL.md)). Publica solo lo que ya es público aquí. `worker/` sirve el conector MCP y la edición con contraseña; sus pruebas: `node worker/prueba.mjs` (después de `python3 tools/panel.py`).
- `tools/inteligencia.py` usa la API de Claude (créditos de API, no la suscripción) para la segunda red de privacidad, la retroalimentación semanal y la propuesta de clasificación; solo avisa y propone. Cómo funciona, cuánto cuesta y cómo apagarlo: [docs/INTELIGENCIA.md](docs/INTELIGENCIA.md). `revisiones/*-ia.md` y `.json` los escribe ese script: no los edites.
- `tools/guardian.py` es el **Guardián**: una vez al día audita la seguridad y la privacidad de todos los repositorios (llaves, historial de Git, credenciales, accesos, qué sale, datos de clientes en repositorios públicos, memoria para IA y origen de las skills) y escribe en `guardian/` solo el puntaje y los conteos. Solo lee y aconseja; el detalle es privado y nunca va a este repositorio. Ver [docs/GUARDIAN.md](docs/GUARDIAN.md). `guardian/` lo escribe ese script: no lo edites.
- `skills/api-relevo/` es la skill **api-relevo** (25/11/2026): el método para pasar cualquier proyecto a la API de Claude con relevo de la suscripción, elegir modelos, medir costos y proponer mejoras; sirve a cualquier IA. `tools/redes_api.py` es su primer caso aquí (inspiración y notas del panel de Redes); su estado público va a `automatizaciones/` (lo escribe el script: no lo edites).
- `docs/continuidad/` (10/12/2026) dice cómo **abrir un trabajo nuevo, cerrar uno y cambiar de IA**: qué de cada skill es método que se va con Emi y qué es de cada trabajo, y la ficha de cierre de cada uno ([docs/continuidad/README.md](docs/continuidad/README.md)). Un cierre siempre empieza en seco y nada se borra sin el sí de Emi en cada grupo. El método jurídico que se va con Emi está en `skills/nucleo-juridico/` (11/12/2026); los datos de cada trabajo de un tercero van en un repositorio privado, nunca aquí.
- `notas/` es privada de Emi y está fuera de git. No la leas ni la subas.
- Este repositorio es público. De los repositorios privados solo se publica nombre, cerebro, fecha y conteos de actividad (commits por semana y qué IA trabajó); de un privado nuevo sin cerebro, ni el nombre. Si GitHub no confirma que un repositorio es público, se trata como privado. No copies aquí datos de clientes, expedientes ni secretos.
- Un repositorio nuevo de Emi se agrega a un cerebro en `matriz.config.json`. Un cerebro nuevo requiere confirmación de Emi.
- Emi pidió (11/11/2026) que la Matriz se revise **todas las semanas** y tenga toda su información: el procedimiento está en `docs/REVISION_SEMANAL.md` y lo ejecuta una tarea programada cada domingo. `inventario.json` guarda tareas programadas y skills instaladas: solo nombres, horarios y resultados.

## Trabajo entre IA (obligatorio para cualquier IA o persona)

Este repositorio sigue el protocolo común de `ia/PROTOCOLO.md`; las reglas concretas están en `ia/REGLAS.md`.
- Al empezar, ejecuta `python3 ia/verificar.py inicio`: resume rama, último commit y su IA, reglas y registro, y activa los hooks de git si faltan (en Claude Code corre solo).
- Fuente de verdad: el repositorio remoto y su estado vigente (`matriz.config.json` y `CHANGELOG.md`), no la memoria de una conversación.
- Todo cambio hecho a mano se registra en el mismo commit, con la línea `Agente:` (protocolo, sección 3). Los archivos generados están exentos: su registro es `bitacora/`. Sin escritura, entrega un «Registro pendiente para el repositorio».
- Lo prohibido y lo que requiere confirmación de Emi vale en Claude, ChatGPT, Codex, Gemini, Muse, DeepSeek y cualquier otra IA. Con terminal, ejecuta `sh ia/instalar.sh` una vez por copia. GitHub revisa cada push con `registro-ia.yml`.
- Para pasar trabajo a otra IA: `ia/plantillas/PETICION.md` y `ia/plantillas/ENTREGA.md`.

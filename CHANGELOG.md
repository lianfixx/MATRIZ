# Cambios

## 2026-12-31 · MILLA ABOGADOS con dominio y correo nuevos

- Agente: Claude Code (sesión en la nube con Emi)
- Solicitud: Emi, 30/12/2026, en chat, que el dominio anterior de MILLA no aparezca; y 28/12/2026, guardar sus instrucciones para cualquier página «y vayamos mejorándolas».
- Cambios: el canal de atención de la ficha de MILLA; un punto en «Antes de decir listo» y un renglón en la bitácora del estándar de páginas.
- Archivos: `skills/nucleo-juridico/fichas/milla-abogados.datos.md`, `docs/ESTANDAR_PAGINAS.md`, `CHANGELOG.md`.
- Verificación: `python3 -m unittest discover -s tools -p 'test_*.py'` y `python3 ia/test_guard.py`.
- Pendiente: la skill de asesorías de MILLA todavía cita el correo anterior para licencias.

## 2026-12-30 · Estándar de páginas: fluidez medida

- Agente: Claude Code (sesión en la nube con Emi)
- Solicitud: Emi, 30/12/2026, en chat: «Sin quitar calidad ni nada, hazme más fluida la página por favor»; y 28/12/2026, guardar sus instrucciones para cualquier página «y vayamos mejorándolas».
- Cambios: cuatro reglas en «Movimiento y 3D» y un renglón en la bitácora de `docs/ESTANDAR_PAGINAS.md`.
- Archivos: `docs/ESTANDAR_PAGINAS.md`, `CHANGELOG.md`.
- Verificación: `python3 -m unittest discover -s tools -p 'test_*.py'` y `python3 ia/test_guard.py`.
- Pendiente: ninguno.

## 2026-12-29 · Estándar de páginas: el camino de MILLA ABOGADOS

- Agente: Claude Code (sesión en la nube con Emi)
- Solicitud: Emi, 29/12/2026, en chat: «Le diste en el punto exacto, realmente me encanta la página, […] guarda en donde va cómo llegaste a darle al clavo», «para que sea un tipo check en cada página que haga y pase todas las pruebas».
- Cambios en `docs/ESTANDAR_PAGINAS.md`: apartado «Cuando la marca ya tiene su esencia», con lo que funcionó y lo que Emi quitó; tres reglas en «Textos»; ocho en «Seguridad», salidas de la auditoría del sitio y del Panel; nueve puntos en «Antes de decir listo», y siete renglones en la bitácora. No se borró ninguna línea.
- `tools/revisar-pagina.mjs`: el revisor vive ahora aquí. Parte de la última versión de Sistemas Digitales y corrige dos falsas alarmas, el área de toque (se mide donde cae el dedo) y las imágenes que se pasan menos de 2 px. El de Sistemas Digitales no se tocó.
- Archivos: `docs/ESTANDAR_PAGINAS.md`, `tools/revisar-pagina.mjs` (nuevo), `CHANGELOG.md`.
- Verificación: `python3 ia/test_guard.py` y `python3 -m unittest discover -s tools -p 'test_*.py'` → aprobado. El revisor, en las páginas de MILLA → nada por arreglar.
- Pendiente: ninguno.

## 2026-12-29 · Estándar de páginas: responsive medido de verdad

- Agente: Claude Code (sesión en la nube con Emi)
- Solicitud: Emi, 29/12/2026, en chat, auditar a fondo el responsive de Sistemas Digitales; y 28/12/2026, guardar sus instrucciones para cualquier página «y vayamos mejorándolas».
- Cambios: tres puntos nuevos y uno ampliado en «Antes de decir listo», y un renglón en la bitácora de `docs/ESTANDAR_PAGINAS.md`.
- Verificación: `python3 -m unittest discover -s tools -p 'test_*.py'` y `python3 ia/test_guard.py`.
- Pendiente: ninguno.

## 2026-12-29 · Estándar de páginas: lo que enseñaron dos auditorías

- Agente: Claude Code (sesión en la nube con Emi)
- Solicitud: Emi, 28/12/2026, en chat: guardar sus instrucciones para cualquier página «y vayamos mejorándolas»; y el 29/12/2026, auditar a fondo Sistemas Digitales.
- Cambios: cuatro puntos nuevos en «Antes de decir listo» y tres renglones en la bitácora de `docs/ESTANDAR_PAGINAS.md`.
- Verificación: `python3 -m unittest discover -s tools -p 'test_*.py'` y `python3 ia/test_guard.py`.
- Pendiente: ninguno.

## 2026-12-29 · Pausa de Castorena, segunda parte: puente de correo apagado y DOF solo para Emi

- Agente: Claude Code (sesión en la nube con Emi, claude-opus-5-6)
- Solicitud: Emi, 28/12/2026, en chat: que la IA apagara por su cuenta el puente de correo del despacho y que el DOF es «solo para mí justamente».
- Cambios: la ficha `cierres/castorena.cierre.json` y la guía `PAUSAR_UN_TRABAJO.md` recogen el puente apagado; la guía suma el paso de puentes y conectores propios y dice para quién es hoy el DOF.
- Fuera de este repositorio: el puente de correo quedó sin dirección pública en Cloudflare, sin borrarse; los demás sitios siguen respondiendo. La skill `dof-castorena` 1.7.0 ya no redacta nada para el Licenciado y las dos tareas de cierre tienen el texto nuevo.
- Verificación: el puente responde 404 en sus tres rutas; el correo del DOF del 29/12/2026 llegó solo a Emi con el formato nuevo; `python3 -m unittest discover -s tools -p 'test_*.py'` y `python3 ia/test_guard.py`.
- Pendiente: decisión de Emi sobre la visibilidad de los repositorios públicos del trabajo.

## 2026-12-29 · Estándar de páginas, segunda vuelta: la idea, los textos, la seguridad y el revisor

- Agente: Claude Code (sesión en la nube con Emi)
- Solicitud: Emi, 29/12/2026, en chat: guardar «en donde va cómo llegaste a darle al clavo», con seguridad y servidor fuerte, «para que sea un tipo check en cada página que haga y pase todas las pruebas».
- Cambios: `docs/ESTANDAR_PAGINAS.md` gana los apartados «Cómo encontrar la idea», «Textos», «Seguridad, en cada página» y «El revisor», dos renglones en la revisión final y seis en la bitácora con sus correcciones. `EMI.md` resume lo nuevo en la regla que ya existía.
- Archivos: `docs/ESTANDAR_PAGINAS.md`, `EMI.md`, `CHANGELOG.md`.
- Verificación: `python3 ia/test_guard.py` y `python3 -m unittest discover -s tools -p 'test_*.py'` → aprobado. El revisor se probó contra una página rota a propósito y detectó sus fallas.
- Pendiente: cuando la rama de Sistemas Digitales llegue a `main`, cambiar los dos enlaces a esa rama.

## 2026-12-29 · Estándar de Emi para páginas y todo lo que se ve

- Agente: Claude Code (sesión en la nube con Emi)
- Solicitud: Emi, 28/12/2026, en chat: «estas instrucciones, guárdalas, por favor, en tu memoria para cualquier página o cosa que hagamos y vayamos mejorándolas».
- Cambios: `docs/ESTANDAR_PAGINAS.md` guarda sus instrucciones, qué significa cada una al trabajar, el método, lo que se rechaza, la revisión final y una bitácora que crece con cada corrección. `EMI.md` gana una regla que lo resume, para que la lea cualquier IA y el conector de la Matriz.
- Archivos: `docs/ESTANDAR_PAGINAS.md`, `EMI.md`, `CHANGELOG.md`.
- Verificación: `python3 ia/test_guard.py` y `python3 -m unittest discover -s tools -p 'test_*.py'` → aprobado. `MATRIZ_GENERAL.md` y el panel la recogen en la siguiente actualización automática; no se editaron a mano.
- Pendiente: ninguno.

## 2026-12-28 · Pausa del trabajo de Castorena, con un solo interruptor

- Agente: Claude Code (sesión en la nube con Emi, claude-opus-5-6)
- Solicitud: Emi, 28/12/2026: pausar, no eliminar, lo que ya no necesita de Castorena, dejar el DOF, que la pausa quede dentro de las mismas skills y que después cambien de nombre para el trabajo siguiente.
- Cambios: `matriz.config.json` estrena el bloque `pausa` en el cerebro Castorena; `tools/lanzador.py` no lanza lo pausado y `tools/vigilante.py` no lo revisa, no lo repara, no avisa y lo muestra en su apartado «En pausa». Guía nueva `docs/continuidad/PAUSAR_UN_TRABAJO.md` (pausar, reactivar y pasar una skill al trabajo siguiente). Al día `docs/continuidad/README.md`, `docs/VIGILANTE.md`, `EMI.md`, `inventario.json` y `cierres/castorena.cierre.json`, donde lo que decía «borrar» pasa a «pausar» o «conservar».
- Fuera de este repositorio: cuatro tareas programadas de Claude apagadas (INDEP seguimiento, Aviso boletines JFCA, Boletín TFCA y Cierre diario de la matriz) y seis flujos de GitHub desactivados sin tocar sus archivos (en INDEP, `seguimiento-api.yml`, `boletin-tfca.yml`, `precotejo.yml` y `panel.yml`; en Cerebro-Castorena-, `auditoria-hashes.yml`; en PANEL-FIRMA-, `estado-panel.yml`). El lector del DOF y sus tareas siguen activos.
- Verificación: `python3 -m unittest discover -s tools -p 'test_*.py'` con cuatro pruebas nuevas, `python3 ia/test_guard.py` y `tools/lanzador.py --seco` en las ventanas de INDEP, TFCA y DOF.
- Pendiente: decisiones de Emi sobre la visibilidad de los repositorios públicos del trabajo, el puente de correo en Cloudflare y los avisos de una sola vez.

## 2026-12-27 · Revisión semanal de la Matriz

- Agente: Claude Code (ejecución programada)
- Solicitud: Emi, 11/11/2026: revisar la Matriz todas las semanas (docs/REVISION_SEMANAL.md).
- Cambios: `revisiones/2026-12-27.md`; `inventario.json` con la última corrida y el resultado de cada tarea programada, la tarea nueva «Bandeja de MILLA», la copia pausada de «Vigilante · relevo», la skill `canal-emi` (sin repositorio) y `revisado` al 27/12. Sin cambios en `matriz.config.json`: los dos repositorios privados nuevos siguen sin cerebro hasta que Emi lo diga.
- Verificación: tareas contra el latido de «Vigilante · relevo» de hoy (19:52) y `list_triggers`; skills instaladas contra los repositorios a los que llega esta sesión; corridas de «Actualizar la Matriz» desde el 21/12; saldo del box en su facturación.
- Pendiente: decisiones de Emi en el informe (cerebro de dos repositorios, rehacer tres tareas que no dejan cambios, reinstalar tres skills, repositorio de `canal-emi`, saldo del box).

## 2026-12-27 · Revisión semanal de la IA (API)

- Agente: GitHub Actions · API de Claude (claude-sonnet-5-5)
- Solicitud: Emi, 23/11/2026: retroalimentación semanal y propuesta de clasificación con la API.
- Cambios: `revisiones/2026-12-27-ia.md` y `.json`. Solo propone; no cambia la configuración.
- Verificación: 7 puntos comprobados contra la bitácora, 0 descartados. Costo: USD 0.0273.
- Pendiente: la revisión semanal de Claude decide qué aplicar.

## 2026-12-21 · El vigilante dice en su bitácora dónde no pudo ver los PR

- Agente: Claude Code (hilo de auditoría técnica en Claude Duet, canal indep-castorena)
- Solicitud: misma petición del 21/12; comprobación en uso real del cambio anterior.
- Cambios: las decisiones pendientes también miran los PR de `dof-juridico-monitor`, y la bitácora del workflow dice cuántas decisiones hay y en qué repositorios no se pudieron consultar los PR (solo el nombre del repositorio), para saber si a la llave le falta ese permiso.
- Verificación: `python3 -m unittest discover -s tools -p 'test_*.py'` e `ia/test_guard.py`.

## 2026-12-21 · El vigilante pide las decisiones que esperan a Emi

- Agente: Claude Code (hilo de auditoría técnica en Claude Duet, canal indep-castorena)
- Solicitud: Emi, 21/12/2026: «Hazlo y continúa con absolutamente TODO», sobre la propuesta de que el vigilante le pida las decisiones pendientes.
- Cambios: `tools/vigilante.py` junta en cada vuelta lo que se queda parado hasta que Emi decide (renglones vencidos de la agenda del reporte INDEP, carga de INDEP en espera en el Panel de la firma y PR abiertos hace más de dos días) y lo lleva a su propio Issue, «Vigilante: decisiones que esperan a Emi», que solo notifica lo nuevo y se cierra solo. Sale también en `automatizaciones/VIGILANTE.md`. Solo conteos y fechas: este repositorio es público. `docs/VIGILANTE.md` lo explica.
- Verificación: `python3 -m unittest discover -s tools -p 'test_*.py'` (155 pruebas, cuatro nuevas, incluida la de privacidad) e `ia/test_guard.py`.

## 2026-12-20 · Revisión semanal de la Matriz

- Agente: Claude Code (ejecución programada)
- Solicitud: Emi, 11/11/2026: revisar la Matriz todas las semanas (docs/REVISION_SEMANAL.md).
- Cambios: `revisiones/2026-12-20.md`; `inventario.json` con la última corrida y el resultado de cada tarea programada, `panel-firma` entre las skills instaladas y `revisado` al 20/12. Sin cambios en `matriz.config.json`: el repositorio privado nuevo sigue sin cerebro hasta que Emi lo diga.
- Verificación: tareas contra el latido de «Vigilante · relevo» de hoy y `list_triggers`; skills instaladas contra los repositorios a los que llega esta sesión; corridas de «Actualizar la Matriz» desde el 14/12.
- Pendiente: decisiones de Emi en el informe (cerebro del repositorio nuevo, rehacer tres tareas que no dejan cambios, reinstalar tres skills, llave de X).

## 2026-12-20 · Revisión semanal de la IA (API)

- Agente: GitHub Actions · API de Claude (claude-sonnet-5-5)
- Solicitud: Emi, 23/11/2026: retroalimentación semanal y propuesta de clasificación con la API.
- Cambios: `revisiones/2026-12-20-ia.md` y `.json`. Solo propone; no cambia la configuración.
- Verificación: 10 puntos comprobados contra la bitácora, 0 descartados. Costo: USD 0.0299.
- Pendiente: la revisión semanal de Claude decide qué aplicar.

## 2026-12-16 · El vigilante revisa que respondan el Panel de la firma, la Asociación y APJ

- Agente: Claude (hilo de Claude Duet, auditoría técnica del canal de Castorena)
- Solicitud: Emi, 16/12/2026, sobre los pendientes de la auditoría: «haz un plan y haz paso por paso bien auditado por favor, actualizado, conectado y perfecto».
- Cambios: el secreto `VIGILANTE_PANELES` ya lleva tres sitios (Panel de la firma, vista previa de la Asociación y sitio de APJ); sus direcciones viven solo en el secreto. Un panel que responde 404 o 410 ya no cuenta como «Responde»: la primera vez queda en atención y la segunda en falla, como cuando no contesta.
- Archivos: tools/vigilante.py, tools/test_vigilante.py, CHANGELOG.md.
- Verificación: `python3 -m unittest discover -s tools -p 'test_*.py'` → 151 aprobadas; `python3 ia/test_guard.py` aprobado; las tres direcciones respondieron 200 desde el box con el mismo agente del vigilante.

## 2026-12-15 · Segundo factor: recorrido en navegador y aviso de códigos nuevos

- Agente: Claude Code (claude-opus-5-5)
- Solicitud: la misma del segundo factor; Emi pidió probar con datos ficticios antes de publicar.
- Cambios: tras crear códigos de recuperación nuevos el aviso dice «Listo, ya tienes códigos nuevos.» en lugar de que el segundo factor quedó activo.
- Archivos: panel/app.js, CHANGELOG.md.
- Verificación: recorrido en navegador con datos ficticios en un servidor local, 29 pasos aprobados (activar, contraseña y código equivocados, entrar con código, código de recuperación de un solo uso, códigos nuevos, cambio de teléfono y vista de teléfono). `node worker/prueba.mjs` → 119 aprobadas.

## 2026-12-15 · Segundo factor para editar desde el panel

- Agente: Claude Code (claude-opus-5-5)
- Solicitud: Emi, 15/12/2026, en su canal de Castorena, sobre llevar el segundo factor del Panel de la firma a sus otros paneles: «sí» a la propuesta para la Matriz (código solo para editar; ver sigue público). Indicó probar con datos ficticios y no activarlo en su cuenta real.
- Cambios: segundo factor con app de autenticación para editar (TOTP de 6 dígitos, 30 segundos, sin reutilizar un código). Mientras Emi no lo active todo sigue igual. Lo activa desde el botón «Segundo factor» del panel con su contraseña y un código QR, y recibe diez códigos de recuperación. Activo, la sesión dura un día, entrar pide contraseña y código y cambiar de teléfono cierra las demás sesiones. Estado en el Durable Object nuevo `SegundoFactor` (migración `v2`). Las sesiones abiertas antes de este cambio piden entrar otra vez.
- Archivos: worker/index.js, worker/qrcode.js (generador de QR sin dependencias, MIT), worker/prueba.mjs, wrangler.jsonc, panel/index.html, panel/app.js, panel/estilo.css, docs/PANEL.md, CHANGELOG.md.
- Verificación: `node worker/prueba.mjs` → 119 aprobadas (36 nuevas del segundo factor); `python3 -m unittest discover -s tools -p 'test_*.py'` y `python3 ia/test_guard.py` aprobados. Recorrido en navegador con datos ficticios en un servidor local (29 pasos aprobados: activar, código equivocado, entrar con código, código de recuperación de un solo uso, códigos nuevos y cambio de teléfono); el aviso tras crear códigos nuevos ahora dice «Listo, ya tienes códigos nuevos.».
- Pendiente: que Emi lo active escaneando el código.

## 2026-12-14 · Seguimiento: el relevo nuevo ya deja su latido

- Agente: Claude Code (seguimiento programado de la sesión de la revisión semanal)
- Solicitud: Emi, 14/12/2026: rehacer «Vigilante · relevo» y relanzar las tareas del domingo; este es el chequeo de las 20:25 que quedó programado.
- Cambios: `inventario.json` registra que el relevo nuevo corrió a las 19:50 y su latido llegó (despacho de las 19:51, `automatizaciones/rutinas.json` con 26 rutinas; el renglón «Rutinas de Claude» pasó de «Falla» a «Atención» por fallas viejas ya conocidas). Las tareas de Cloudflare, paquete de Redes y radar de video terminaron sin dejar cambios en su repositorio: sus textos dependen de add_repo, igual que el relevo viejo. El selector de modelos terminó; su repositorio es privado y no se pudo comprobar.
- Archivos: inventario.json, CHANGELOG.md.
- Verificación: corridas de «Actualizar la Matriz» posteriores a las 19:50; `automatizaciones/rutinas.json` en main; actividad de los repositorios por la llave de administración del box; `generar.validar` sin errores.
- Pendiente: rehacer las tareas de Cloudflare, paquete de Redes y radar de video como el relevo (con su repositorio entre los de la tarea); el latido nombra la versión pausada del relevo como «segunda copia activa» (sin efecto en el semáforo).

## 2026-12-14 · «Vigilante · relevo» rehecho con el box y tareas del domingo relanzadas

- Agente: Claude Code (sesión de la revisión semanal, a pedido de Emi)
- Solicitud: Emi, 14/12/2026: «Hazlo tú todo de manera perfecta con Box o Duet» (rehacer el relevo) y «Hazlo» (relanzar las tareas del domingo); los repositorios del cerebro Castorena no cambian de visibilidad («Que no»).
- Cambios: la tarea programada «Vigilante · relevo» se volvió a crear: trae MATRIZ y Cerebro-Castorena- y alcanza INDEP y dof-trabajo por la computadora virtual con la llave «Matriz administración (Claude)» (ve y lanza workflows, no lee archivos); si el latido no sale desde su sesión, lo manda por el box y comprueba que llegó. La anterior quedó pausada como «Vigilante · relevo (anterior, reemplazada el 14/12)». Se relanzaron a mano Cloudflare, selector de modelos, paquete de Redes y radar de video. `inventario.json`, `docs/VIGILANTE.md` y `revisiones/2026-12-14.md` lo registran.
- Archivos: inventario.json, docs/VIGILANTE.md, revisiones/2026-12-14.md, CHANGELOG.md.
- Verificación: la llave del box lee corridas de INDEP, dof-trabajo, MATRIZ y Cerebro-Castorena- y lanzó «Actualizar la Matriz» (prueba del 14/12); `python3 -m unittest discover -s tools -p 'test_*.py'` → aprobado. No comprobado todavía: el primer latido de la rutina nueva (turno del 14/12 a las 19:50); una corrida de prueba inmediata no se pudo lanzar desde esta sesión.
- Pendiente: confirmar el latido de las 19:50 y el resultado de las cuatro tareas relanzadas.

## 2026-12-14 · Vigilante: relevo de respaldo por API

- Agente: Claude Code (sesión con Emi en Claude Duet)
- Solicitud: Emi, 14/12/2026, en su canal: «y además hazlo tú en API», además del relevo con suscripción.
- Cambios: `tools/relevo_api.py` (nivel 2b) entra en «Actualizar la Matriz» solo cuando «Vigilante · relevo» no dejó su latido en su turno, una vez por turno. Reduce la bitácora de cada falla a etiquetas en el runner, decide con Haiku 5.5 (con una regla fija que manda sobre el modelo), relanza hasta dos flujos y le escribe a Emi en su propio Issue con textos fijos. Tope propio de USD 1 al mes. Entrada nueva `relevo_prueba` para una llamada real con asuntos ficticios. Pruebas en `tools/test_relevo_api.py`; `docs/VIGILANTE.md` explica el nivel 2b.
- Archivos: tools/relevo_api.py, tools/test_relevo_api.py, .github/workflows/actualizar-matriz.yml, docs/VIGILANTE.md, CHANGELOG.md.
- Verificación: `python3 -m unittest discover -s tools -p 'test_*.py'` → aprobado; `--seco` a varias horas → sin cambios.
- Pendiente: la prueba real con `relevo_prueba` después de subirlo. «Vigilante · relevo» ya se recreó en Claude Code con sus cuatro repositorios el 14/12 a las 17:12 (primer turno, 19:50).

## 2026-12-14 · Auditoría: la Matriz deja de copiar el texto de los repositorios del despacho

- Agente: Claude Code (sesión de la revisión semanal, a pedido de Emi)
- Solicitud: Emi, 14/12/2026, después de la revisión semanal: «Audita y arregla».
- Cambios: `tools/generar.py` admite `solo_conteos` en `matriz.config.json` (cerebros o repositorios): de esos repositorios publica nombre, fecha, actividad y skills, pero no su README ni su CHANGELOG, y la bitácora borra sus líneas viejas. Se activa para el cerebro Castorena, cuyos registros públicos nombraban empresas cliente (el filtro tapaba los expedientes, no esos nombres). `revisiones/2026-12-14.md` corrige el conteo de corridas recuperadas (cinco, no cuatro, como decía la entrada anterior) y suma la auditoría.
- Archivos: tools/generar.py, tools/test_generar.py, matriz.config.json, revisiones/2026-12-14.md, CHANGELOG.md.
- Verificación: `python3 -m unittest discover -s tools -p 'test_*.py'` (140 pruebas, una nueva de regresión) y `python3 ia/test_guard.py` → aprobado; generación completa en una copia con los clones locales: ningún nombre de cliente en la salida.
- Pendiente: lo que ya se publicó sigue en el historial de Git de la Matriz y en el repositorio de origen (decisión de Emi); recrear «Vigilante · relevo» desde una sesión con sus repositorios; reinstalar dof-castorena y matriz-castorena.

## 2026-12-14 · Revisión semanal de la Matriz

- Agente: Claude Code (ejecución programada)
- Solicitud: Emi, 11/11/2026: revisar la Matriz todas las semanas (tarea programada «Revisión semanal de la Matriz», domingo 20:13; se detuvo por el límite de uso y terminó el lunes 14/12).
- Cambios: `matriz.config.json` suma `dof-trabajo` a Castorena y a `privados`, y una lista `ignorar` con `guardian-detalle` (detalle privado del Guardián, como MATRIZ). `inventario.json` al día: 27 tareas programadas con su última corrida (10 detenidas en la semana por el límite de uso; 4 recuperadas), 20 skills instaladas (entran correo-castorena, imperio-templates, paginas-de-venta y editor-studio; sale video-vox) y `revisado` 2026-12-14. Informe en `revisiones/2026-12-14.md`.
- Archivos: matriz.config.json, inventario.json, revisiones/2026-12-14.md, CHANGELOG.md.
- Verificación: `python3 -m unittest discover -s tools -p 'test_*.py'` (139 pruebas) y `python3 ia/test_guard.py` → aprobado; `generar.validar` sin errores.
- Pendiente: Emi decide el cerebro de un repositorio privado nuevo y de la skill paginas-de-venta, el repositorio público con hallazgos de datos del Guardián, recrear «Vigilante · relevo» con sus repositorios y reinstalar dof-castorena y matriz-castorena.

## 2026-12-14 · Vigilante: semáforo en el panel de la Matriz
- Agente: Claude Code (sesión con Emi en Claude Duet)
- Cambios: `tools/generar.py` copia a `matriz.json` el semáforo del vigilante (área, nombre, estado, detalle y quién, con datos reservados tapados). `panel/app.js` lo muestra en la tarjeta «Vigilante · tus automatizaciones» de «Hoy» y sube a «Necesita tu atención» lo que falla o le toca a Emi. Prueba nueva en `tools/test_generar.py`. `docs/VIGILANTE.md` registra lo que Emi decidió el 14/12.
- Pendiente: que Emi active Watch → All activity en este repositorio; que el Panel de la firma escriba `ESTADO_PANEL.json`.

## 2026-12-14 · Núcleo jurídico: los trece métodos de Emi como skill, con sus fichas de datos

- Agente: Claude (app de Emi, tarea «Dejar tus skills jurídicas listas para cualquier trabajo o IA»)
- Solicitud: Emi, 10 de diciembre de 2026, en su chat de Claude: «jamás dejes afuera nada y construye por favor pero con datos por favor», en respuesta a la pregunta de construir el núcleo jurídico en MATRIZ.
- Cambios: nueva skill `skills/nucleo-juridico/` con los trece métodos completos sacados de sus skills jurídicas, sin el nombre de ningún despacho (cada uno con origen, pasos, frenos, formatos, verificación y los campos de ficha que usa) y las fichas de datos de MILLA ABOGADOS y Acción Tlalnepantla con lo que sus skills ya publican. En `docs/continuidad/`: se devuelven los nombres de la carpeta «GITHUB DRIVE» y del espacio de API «castorena-dof» en la ficha de cierre de Castorena; la plantilla de ficha suma datos por método, relevo y API; el README, el mapa y AGENTS.md apuntan al núcleo. La versión con datos del despacho (ficha, cierre completo y datos por método) es privada y no se sube aquí; queda fuera de GitHub hasta que exista un repositorio privado para ella.
- Archivos: skills/nucleo-juridico/SKILL.md, skills/nucleo-juridico/references/ (14 archivos), skills/nucleo-juridico/fichas/ (2 archivos), docs/continuidad/README.md, docs/continuidad/MAPA_DE_SKILLS.md, docs/continuidad/cierres/castorena.cierre.json, docs/continuidad/plantillas/ficha-trabajo.ejemplo.json, AGENTS.md, CHANGELOG.md.
- Verificación: python3 ia/check_skill.py skills/nucleo-juridico → aprobado; python3 ia/test_guard.py → aprobado; python3 -m unittest discover -s tools -p 'test_*.py' → aprobado; revisión de correos, llaves, expedientes y nombres en lo público → aprobado.
- Pendiente: repositorio privado para los datos del despacho; de qué trabajo son los cinco avisos de una sola vez; qué pide el despacho devolver o borrar al salir.

## 2026-12-13 · Revisión semanal de la IA (API)

- Agente: GitHub Actions · API de Claude (claude-sonnet-5-5)
- Solicitud: Emi, 23/11/2026: retroalimentación semanal y propuesta de clasificación con la API.
- Cambios: `revisiones/2026-12-13-ia.md` y `.json`. Solo propone; no cambia la configuración.
- Verificación: 6 puntos comprobados contra la bitácora, 10 descartados. Costo: USD 0.0394.
- Pendiente: la revisión semanal de Claude decide qué aplicar.

## 2026-12-10 · Lanzador: radar de video, algoritmo de X y entorno Cloudflare

- Agente: Claude Code (sesión con Emi en Claude Duet, tarea «Hacer que todas tus tareas por API corran bien por API»)
- Solicitud: Emi, 10/12/2026: «Arma los tres» (flujos por API del radar de video, X y Cloudflare, con la suscripción como relevo).
- Cambios: el lanzador suma tres tareas semanales, cada una antes de su tarea de la suscripción: entorno Cloudflare (domingo 10:30 a 11:50, rama `claude/adoring-gauss-sd3kbr`), radar de video (domingo 19:30 a 21:15, un solo intento porque Apify cobra) y algoritmo de X (lunes 11:00 a 12:40). Van en una lista aparte (`TAREAS_SEMANALES`) que el vigilante todavía no vigila, para que no avise de algo que espera un paso de Emi. Una tarea puede indicar su rama con `ref` (antes siempre `main`). Mientras el token del lanzador no incluya esos tres repositorios, el lanzador no ve sus corridas y no lanza nada.
- Archivos: `tools/lanzador.py`, `tools/test_lanzador.py` y este registro.
- Verificación: `python3 -m pytest tools/test_lanzador.py` (17 pruebas, 3 nuevas), `python3 -m unittest discover -s tools -p 'test_*.py'` y `python3 ia/test_guard.py` y `tools/lanzador.py --seco --ahora 2026-12-13T11:00`. Los tres workflows corrieron a mano el 11/12/2026 00:12 UTC y terminaron en verde con `no_configurado` (falta su llave). No comprobado: un lanzamiento real de estas tres.

## 2026-12-10 · Vigilante: el relevo ya existe y su latido tiene plazo

- Agente: Claude Code (sesión con Emi en Claude Duet)
- Solicitud: Emi, 10/12/2026: el vigilante de las automatizaciones; ese día respondió «Crear rutina» y la rutina de Claude «Vigilante · relevo» quedó creada (07:50 y 19:50).
- Cambios: el renglón «Rutinas de Claude (suscripción)» deja de esperar sin plazo. El vigilante espera el latido del relevo una hora después de cada turno: si el relevo se salta un turno marca «Atención» (y entra al aviso si sigue así 12 horas); si nunca ha dejado latido o el último pasa de 30 horas marca «Falla» y entra al aviso de inmediato. Antes, un relevo que nunca lograra dejar su latido se quedaba «En espera» para siempre.
- Archivos: `tools/vigilante.py`, `tools/test_vigilante.py`, `docs/VIGILANTE.md` y este registro.
- Verificación: `python3 -m unittest discover -s tools -p 'test_*.py'` (135 pruebas, 49 del vigilante). No comprobado todavía: la primera corrida real del relevo (10/12/2026 19:50).

## 2026-12-10 · Continuidad: mapa de skills jurídicas, abrir y cerrar un trabajo, cambiar de IA

- Agente: Claude (app de Emi, tarea «Dejar tus skills jurídicas listas para cualquier trabajo o IA»)
- Solicitud: Emi, 10/12/2026: leer y razonar todas sus skills jurídicas, dejarlas listas para un trabajo nuevo, proyectos propios, la política o un cambio de IA, y que dejar un trabajo se resuelva con una sola instrucción, todo documentado en GitHub. Al preguntarle dónde guardarlo contestó «en MATRIZ».
- Cambios: documentación nueva en `docs/continuidad/` y un renglón en `AGENTS.md` que apunta a ella. No se cambió ninguna skill, rutina, flujo, regla ni cuenta, y no se borró nada. Como este repositorio es público, las fichas llevan solo nombres y lugares: se omiten el tema de cinco avisos de una sola vez, los nombres de carpetas de Drive y el del espacio de API.
- Archivos: `docs/continuidad/README.md`, `MAPA_DE_SKILLS.md`, `ABRIR_UN_TRABAJO.md`, `CERRAR_UN_TRABAJO.md`, `CAMBIAR_DE_IA.md`, `plantillas/ficha-trabajo.ejemplo.json`, `plantillas/cierre.ejemplo.json`, `cierres/castorena.cierre.json`, `cierres/accion-tlalnepantla.cierre.json` (nuevos); `AGENTS.md` y este registro.
- Verificación: `python3 ia/test_guard.py` → aprobado (33 pruebas); `python3 -m unittest discover -s tools -p 'test_*.py'` → aprobado (133 pruebas); los cuatro JSON cargan sin error. Rutinas, repositorios, etiquetas de Gmail, Notion y Drive leídos el 10/12/2026, solo lectura. No comprobado: el código completo de cada repositorio, la computadora virtual, la Mac de Emi, el correo del despacho y otras IA.
- Pendiente: Emi decide a qué trabajo pertenecen cinco avisos de una sola vez y qué pide el despacho al salir; construir el núcleo jurídico; que la revisión semanal compare las fichas de cierre con la realidad; botón de cierre en el panel.

## 2026-12-10 · Vigilante: el latido de las rutinas fuera de la bitácora (registro del commit f765615)

- Agente: Claude Code (sesión con Emi en Claude Duet)
- Solicitud: Emi, 10/12/2026: el vigilante de las automatizaciones.
- Cambios (hechos en el commit `f765615`): el latido que manda la rutina de relevo se lee del evento del workflow y ya no de una variable de entorno, para que no se imprima en la bitácora pública antes del filtro de privacidad; la guía aclara de qué depende el correo del aviso.
- Corrección del registro: el commit `f765615` se publicó sin su línea «Agente:». La verificación previa había fallado y la publicación iba encadenada en el mismo comando, así que salió de todos modos; el control «Registro y reglas entre IA» lo marcó. Esta entrada lo registra. No se reescribió la historia.
- Archivos: `tools/vigilante.py`, `tools/test_vigilante.py`, `docs/VIGILANTE.md`, `.github/workflows/actualizar-matriz.yml` y este registro.
- Verificación: `python3 -m unittest discover -s tools -p 'test_*.py'` (134 pruebas, 48 del vigilante).

## 2026-12-10 · Vigilante: simulacro aprobado y Panel de la firma en la lista

- Agente: Claude Code (sesión con Emi en Claude Duet)
- Solicitud: Emi, 10/12/2026: el vigilante de las automatizaciones; esta entrada cierra su prueba.
- Cambios: chequeo nuevo «Panel de la firma (carga de datos)», que lee `ESTADO_PANEL.json` del repositorio del Panel y queda «En espera» mientras el Panel no lo escriba. `VIGILANTE_PANELES` pasa de variable a secreto, porque una variable se imprime en la bitácora pública del workflow (no existía todavía; no se creó ninguno). El latido de las rutinas se lee del evento del workflow y ya no de una variable de entorno, para que lo que manda la rutina no se imprima en la bitácora pública antes del filtro.
- Archivos: `tools/vigilante.py`, `tools/test_vigilante.py`, `docs/VIGILANTE.md`, `.github/workflows/actualizar-matriz.yml` y este registro.
- Verificación: primera vuelta real (10/12/2026 17:34): 22 piezas en orden, 2 en espera, ninguna falla. Simulacro de punta a punta (17:38, como si fueran las 09:05 del 11/12): detectó el turno de INDEP que no había corrido y lo relanzó de verdad (la corrida terminó bien), detectó el bucle detenido y el turno del TFCA sin correr, abrió y cerró el aviso de prueba (Issue 9) y no guardó nada del simulacro. 48 pruebas del vigilante, 134 en total.
- Hallazgo: los Issues de este repositorio no le llegan por correo a Emi (en 20 días no hay ninguno en su Gmail; sí llegan los de corridas fallidas). Falta activar Watch → All activity en su cuenta, o que el relevo le escriba.
- Pendiente: crear en Claude la rutina «Vigilante · relevo»; que el Panel de la firma escriba `ESTADO_PANEL.json` al cargar sus datos; mostrar el vigilante en el panel de la Matriz.

## 2026-12-10 · Vigilante de las automatizaciones

- Agente: Claude Code (sesión con Emi en Claude Duet)
- Solicitud: Emi, 10/12/2026: pidió una sesión vigilante de que todo vaya perfecto, esté actualizado y corra bien, y que si algo falla lo arregle y lo supla.
- Diagnóstico: nadie vigilaba a los vigilantes. Del 4 al 7/12/2026 las rutinas de la suscripción no corrieron y nada avisó (faltaron los cierres del Cerebro del 29/11 y del 4, 5 y 6/12). Los workflows por API terminan en verde aunque el programa no haya podido trabajar (el seguimiento INDEP estuvo del 26/11 al 2/12 en «no_configurado» y el boletín TFCA del 30/11 al 9/12 en «seco»). El Guardián revisa seguridad, no que las cosas corran.
- Cambios: `tools/vigilante.py` (nuevo) corre en cada vuelta de «Actualizar la Matriz», sin IA y sin costo. Revisa el bucle, el panel, las tareas del lanzador, la lectura de boletines, las tablas, el correo y el reporte de INDEP, el cierre del Cerebro, el Guardián, Redes, las integraciones, los paneles en línea, los vencimientos y el latido de las rutinas de Claude. Relanza una vez la tarea por API que no corrió en su ventana y la publicación del panel que falló. Avisa con un único Issue («Vigilante: algo necesita atención») que se abre, se actualiza y se cierra solo. Deja el estado en `automatizaciones/vigilante.json` y `automatizaciones/VIGILANTE.md`. De los repositorios privados solo publica estados de una lista cerrada, fechas y conteos. El workflow gana el paso «Vigilante» y dos entradas: `vigilante_simulacro` (prueba de punta a punta) y `rutinas` (latido que manda la rutina de relevo). No se tocó `tools/lanzador.py`: el vigilante solo lee su tabla.
- Archivos: `tools/vigilante.py`, `tools/test_vigilante.py`, `docs/VIGILANTE.md`, `.github/workflows/actualizar-matriz.yml` y este registro.
- Verificación: `python3 -m unittest discover -s tools -p 'test_*.py'` (132 pruebas, 46 nuevas, sin red); corrida en seco contra los datos reales del 10/12/2026: 19 piezas en orden y ninguna falla; las salidas pasan sin cambios por el filtro de privacidad de la Matriz (`generar.reservar`).
- Pendiente: crear en Claude la rutina «Vigilante · relevo» (latido diario de las rutinas y reparaciones que piden criterio); la variable `VIGILANTE_PANELES` para vigilar los paneles que no son públicos; mostrar el vigilante en el panel de la Matriz.

## 2026-12-10 · Revisión semanal de la IA (API)

- Agente: GitHub Actions · API de Claude (claude-sonnet-5-5)
- Solicitud: Emi, 23/11/2026: retroalimentación semanal y propuesta de clasificación con la API.
- Cambios: `revisiones/2026-12-10-ia.md` y `.json`. Solo propone; no cambia la configuración.
- Verificación: 1 puntos comprobados contra la bitácora, 10 descartados. Costo: USD 0.0318.
- Pendiente: la revisión semanal de Claude decide qué aplicar.

## 2026-12-10 · Las tareas por API se lanzan sin depender de la suscripción

- Agente: Claude Code (sesión con Emi en Claude Duet)
- Solicitud: Emi, 10/12/2026: «Pero todo estaba por API, arréglame todas las tareas que están por API y deben funcionar bien».
- Diagnóstico: los workflows por API funcionan, pero los lanzaban tareas programadas de la suscripción porque el reloj de GitHub no es confiable (el 10/12/2026 la corrida del lector del DOF de las 01:17 UTC llegó a las 15:24). El 09/12/2026 la suscripción llegó a su límite: el relanzamiento de las 20:17 y el «lector nocturno» fallaron y el DOF del martes no se leyó por la API esa noche. Además, «Inteligencia semanal (API)» no escribe desde el 23/11/2026: solo la lanzaba la revisión semanal (que no guardaba) y su reloj de GitHub llega en lunes, cuando ya no le toca.
- Cambios: `tools/lanzador.py` (nuevo) corre dentro de «Actualizar la Matriz», que el reloj de Cloudflare dispara cada 10 minutos sin usar la suscripción, y lanza en su ventana el lector del DOF (lunes y miércoles 19:15 a 21:20), el seguimiento INDEP (de 08:40 a 16:59, antes de cada hora de la responsable), el boletín TFCA (12:10 y 18:10) y la inteligencia semanal (domingo 19:00 a 21:50). No repite una corrida en curso o exitosa, reintenta una sola vez tras una falla y luego deja el relevo de la suscripción. Solo lanza: no lee contenido ni llama a la API de Claude. El workflow gana el permiso `actions: write` (solo para lanzar la inteligencia semanal aquí mismo) y la entrada `simular_hora` para probar el lanzador.
- Archivos: `tools/lanzador.py`, `tools/test_lanzador.py`, `.github/workflows/actualizar-matriz.yml` y este registro.
- Verificación: `python3 -m unittest discover -s tools -p 'test_*.py'` (86 pruebas, 14 nuevas); `python3 tools/lanzador.py --seco --ahora 2026-12-14T19:40`.
- Pendiente: el secreto `LANZADOR_TOKEN` en MATRIZ (token de grano fino de Emi con «Actions: Read and write» solo en `dof-trabajo` e `INDEP`); sin él, el lanzador solo cubre la inteligencia semanal y las demás tareas siguen dependiendo de la suscripción.

## 2026-12-09 · La revisión semanal ya no depende de herramientas que no existen en una tarea programada

- Agente: Claude Code (relevo del Guardián)
- Solicitud: Emi, 09/12/2026, en la sesión del relevo del Guardián: «Revisa y arregla eso de porque no guarda».
- Diagnóstico: desde el 11/11/2026 la revisión semanal no dejó ningún commit, informe (`revisiones/`), rama `claude/…` ni corrida de «Integrar tareas programadas»; `inventario.json → revisado` seguía en 2026-11-11. Sus corridas duraban cerca de un minuto. Causa: el procedimiento y la tarea empezaban por `add_repo` y `list_repos`, que no existen en una tarea programada (comprobado hoy), y la tarea se creó sin conectores (sin `list_triggers` ni Google Drive). Al no poder «adjuntar» el repositorio, terminaba sin hacer nada. Las tareas creadas después del 23/11/2026, con conectores y sin depender de `add_repo`, sí guardan.
- Cambios: `docs/REVISION_SEMANAL.md`, pasos 1 y 2: el repositorio se toma del clon de la sesión o con `git clone`, los repositorios de `lianfixx` se listan con `gh api search/repositories` y la lista de `MATRIZ.md`, y un repositorio nuevo se lee con `gh api repos/…/contents`. La tarea programada se rehízo con las conexiones que le faltaban; la anterior queda pausada, no borrada.
- Archivos: `docs/REVISION_SEMANAL.md` y este registro.
- Verificación: en esta sesión programada, `add_repo` y `list_repos` no aparecen con ToolSearch; `gh api search/repositories` devuelve 34 repositorios y `gh api repos/lianfixx/redes/contents/README.md` lee el archivo.
- Pendiente: confirmar con la primera corrida de la tarea nueva que deja su commit e informe.

## 2026-12-09 · Guardián: el triaje ya no esconde lo nuevo y el box deja de marcarse vencido

- Agente: Claude Code (relevo del Guardián)
- Solicitud: Emi, 09/12/2026, en la sesión del relevo del Guardián: «Audita y corrige».
- Cambios: (1) `tools/guardian_triaje.py` comparaba lo de hoy contra `ULTIMO.json`. Al repetir la revisión el mismo día (entrada «Repetir hoy la revisión del Guardián», la que usa el relevo para comprobar que la API ya funciona), ese archivo ya era el detalle de hoy: los hallazgos nuevos se comparaban consigo mismos, salían «sin_novedades» y el triaje del día se sobrescribía sin revisarlos. Además, tras un día con `fallo` (el 07/12/2026, crédito de la API agotado), lo aparecido ese día no pasaba nunca por la API. Ahora `elegir_previo` toma como base el detalle del último día anterior cuyo triaje sí se revisó (`ok`, `sin_novedades` o `relevo_suscripcion`); el triaje guarda la fecha de su base en `previo` y la consola la imprime (solo la fecha). (2) `inventario.json`: la «Renovación de la conexión Claude–box» seguía con fecha 07/12/2026 aunque la conexión funciona (comprobado hoy con `box_status`); el Guardián la marcaba «vencido» (alto) desde el 08/12/2026 y eso bajó el puntaje de 41 a 34. Pasa al 07/01/2027. (3) `docs/REVISION_SEMANAL.md`, paso 8: la revisión semanal mueve esa fecha cada mes si el box responde. (4) `docs/GUARDIAN.md` describe la nueva base.
- Archivos: `tools/guardian_triaje.py`, `tools/test_guardian_triaje.py`, `inventario.json`, `docs/GUARDIAN.md`, `docs/REVISION_SEMANAL.md` y este registro.
- Verificación: `python3 -m unittest discover -s tools -p 'test_*.py'` (72 pruebas, 7 nuevas que reproducen la repetición del mismo día, el día con `fallo`, el relevo y archivos ilegibles); `python3 ia/test_guard.py`; prueba en seco con el detalle real: la repetición de hoy compara contra el 08/12 y no contra sí misma, y el 08/12 contra el 06/12.
- Pendiente: ninguno en el código. El comentario del workflow («frente al último detalle») queda desactualizado; no se toca `.github/` en este cambio.

## 2026-11-26 · PRIVADO-IMPERIO en el cerebro Herramientas

- Agente: claude.ai (sesión en la nube desde Claude in Chrome, claude-opus-5-5)
- Solicitud: Emi, 25/11/2026, en chat: guardar los prompts del catálogo Imperio en GitHub como skill «que se unan a la matriz y que cualquier IA pueda leerlos»; 26/11/2026, 14:32: «No importa que sea pública la matriz, solo hazlo».
- Cambios: el repositorio privado `PRIVADO-IMPERIO` (biblioteca de templates web y prompts del catálogo Imperio, con skill `imperio-templates`, fichas, recomendaciones por proyecto y auditoría) se agrega al cerebro Herramientas y a la lista de privados. Aquí solo se publica lo que el generador publica de cualquier privado (nombre, cerebro, fecha y conteos). Los prompts no se copian a este repositorio: el material indica que se pueden usar en proyectos propios y de clientes, pero no redistribuir.
- Archivos: `matriz.config.json` y este registro.
- Verificación: `python3 -m unittest discover -s tools -p 'test_*.py'`; `python3 ia/test_guard.py`.
- Pendiente: que el secreto `MATRIZ_TOKEN` tenga acceso a `PRIVADO-IMPERIO` para leer su actividad; si no, el generador lo marcará como no leído.

## 2026-11-25 · Redes: la sincronía se comprueba contra el panel, sin registro aparte

- Agente: claude.ai (sesión en la nube desde Claude in Chrome, claude-opus-5-5)
- Solicitud: Emi, 25/11/2026, 22:53, en chat: «audita a fondo absolutamente TODO».
- Cambios: hallazgo de la auditoría: la tarea de relevo de Redes debía registrar cada sincronía con un commit en `lianfixx/redes` (`red/sync-panel.json`), y no está comprobado que una tarea programada pueda adjuntar ese repositorio; si no podía, la API marcaría sincronía pendiente para siempre y la suscripción rehacería la sincronía dos veces al día. Ahora `tools/redes_api.py` compara sin IA lo que cada skill declara publicado o programado con las piezas del panel (cada pieza venida de una skill guarda `externa.clave`; cada publicada, su enlace) y deja en `sync_pendientes` solo red e id de lo que falte. Comprobado con el panel real: nada pendiente.
- Archivos: `tools/redes_api.py`, `tools/test_redes_api.py`, `skills/api-relevo/references/analisis.md` y este registro.
- Verificación: `python3 -m unittest discover -s tools -p 'test_*.py'` aprobado (prueba nueva de la comparación con piezas, claves y enlaces); cálculo con el panel real desde la computadora virtual: 5 publicaciones y programaciones de las skills, 0 faltantes.
- Pendiente: ninguno; la tarea de relevo de Redes se actualiza para no escribir en `lianfixx/redes`.

## 2026-11-25 · INDEP por la API y llave de Redes guardada

- Agente: claude.ai (sesión en la nube desde Claude in Chrome, claude-opus-5-5)
- Solicitud: Emi, 25/11/2026, 22:53, en chat: «pasa eso de INDEP a la API por favor de manera perfecta»; «Sí, haz la llave de redes»; «De INDEP no me importa si la API ve los datos, solo hazlo como funciona hoy en día»; «audita a fondo absolutamente TODO».
- Cambios: (1) Secreto `REDES_CLAUDE_LLAVE` guardado en este repositorio desde la computadora virtual con la autorización expresa de Emi; la primera corrida dejó `automatizaciones/redes-api.json` en `sin_novedades` (0 USD). (2) INDEP pasó a la API en su propio repositorio privado (skill INDEP 1.5.0); aquí se documenta: ficha en `skills/api-relevo/references/analisis.md`, caso en `skills/api-relevo/SKILL.md`, fila en `docs/COSTOS_API.md` y en `docs/INTELIGENCIA.md` (qué datos van a la API, con la autorización de Emi).
- Archivos: `skills/api-relevo/SKILL.md`, `skills/api-relevo/references/analisis.md`, `docs/COSTOS_API.md`, `docs/INTELIGENCIA.md` y este registro.
- Verificación: corrida de «Actualizar la Matriz» con el paso de Redes en verde; en INDEP, pruebas sin costo 11/11 y descarga del boletín desde Actions con el mismo SHA-256 del acta.
- Pendiente: llave de la API en `INDEP` (necesita la autorización expresa de Emi para copiarla desde `dof-trabajo`, o que él cree una nueva).

## 2026-11-25 · Skill api-relevo y Redes por la API

- Agente: claude.ai (sesión en la nube desde Claude in Chrome, claude-opus-5-5)
- Solicitud: Emi, 25/11/2026, 22:35, en chat: «desarrolla una skill para que entienda cualquier proyecto ya hecho, corriendo y creado y mediante API se puedan correr algunas cosas, quitándole carga a la suscripción… que si falla, la suscripción entre… que sepa qué modelos usar con API, mida costos, proponga mejoras… que funcione también con otras IA, como ChatGPT, X y hasta Kimi»; «2.- Hazlo» (Redes) y «3.- Hazlo» (cierre de Castorena); «tienes mi sí expreso de TODO».
- Cambios: (1) `skills/api-relevo/`: SKILL.md (procedimiento: entender, clasificar D/A/S/R, modelo, patrón, privacidad, medir, proponer), referencias (análisis con fichas, modelos y costos verificados el 25/11/2026, patrón común, otras IA), plantillas (paso de workflow y tarea de relevo) y `scripts/costos.py`. Vive aquí porque crear un repositorio nuevo desde la sesión no fue posible. (2) `tools/redes_api.py` + paso «Redes · inspiración por API» en «Actualizar la Matriz»: revisa el panel sin IA, analiza inspiraciones (Sonnet con miniatura) y notas (Haiku) solo si hay pendientes y detecta sin IA si hay sincronía pendiente; estado en `automatizaciones/redes-api.json` (exento del registro). Sin el secreto `REDES_CLAUDE_LLAVE` queda `no_configurado` y la suscripción hace la tarea completa como antes. (3) Cierre de Castorena: analizado y no movible a la API (Drive, iCloud, Mac y juicio sobre Excel de clientes); ficha en la skill. (4) `docs/INTELIGENCIA.md`, `docs/COSTOS_API.md` y `AGENTS.md`.
- Archivos: `skills/api-relevo/**`, `tools/redes_api.py`, `tools/test_redes_api.py`, `.github/workflows/actualizar-matriz.yml`, `ia/politica.json`, `docs/INTELIGENCIA.md`, `docs/COSTOS_API.md`, `AGENTS.md` y este registro.
- Verificación: pruebas de `tools/` aprobadas; `costos.py` probado con los estados reales; workflow carga como YAML.
- Pendiente: guardar el secreto `REDES_CLAUDE_LLAVE` (copiarlo desde la computadora virtual lo frenó la plataforma: necesita confirmación expresa de Emi para esa acción).

## 2026-11-25 · Guardián: el paso «Aplicar» parte del triaje

- Agente: claude.ai (sesión en la nube desde Claude in Chrome, claude-opus-5-5)
- Solicitud: corrección de la entrada anterior (mismo encargo de Emi, 25/11/2026, 19:41).
- Cambios: `docs/GUARDIAN.md` ya no remite a `verificaciones/` (la suscripción ahora solo entra como relevo): al pedir «aplica los arreglos del Guardián», la sesión toma el triaje del día y verifica cada hallazgo con el archivo real.
- Archivos: `docs/GUARDIAN.md` y este registro.
- Verificación: documento revisado.
- Pendiente: ninguno.

## 2026-11-25 · Medición de costos de la API y relevo del Guardián

- Agente: claude.ai (sesión en la nube desde Claude in Chrome, claude-opus-5-5)
- Solicitud: Emi, 25/11/2026, 19:41: «Lo que busco es ahorrar mi suscripción y usar la api (y que la suscripción solo entre si la api falló arregle el porqué de fondo y lo haga y deje listo para que la próxima lo haga de nuevo la api)» y «debes medir ya los costos y cómo uso la api en algunas tareas ya implementadas».
- Cambios: (1) `docs/COSTOS_API.md` con la medición de cada tarea que usa la API (registros de 600 corridas de Actions, revisiones semanales y bitácora del lector del DOF). (2) La tarea programada de la suscripción del Guardián pasa a ser «Guardián · relevo si falla la API»: si el triaje de la API del día está bien, termina en una línea; si falló, repara la causa de fondo, comprueba que la API vuelva a funcionar y, si no se puede desde el código, hace el trabajo del día y dice a Emi qué hacer. `docs/GUARDIAN.md` lo explica.
- Archivos: `docs/COSTOS_API.md`, `docs/GUARDIAN.md` (también el paso «Aplicar», que ahora parte del triaje) y este registro.
- Verificación: cifras tomadas de los registros de cada corrida; tarea programada actualizada.
- Pendiente: cruzar con Claude Console (no hay llave de administración en la computadora virtual).

## 2026-11-25 · Guardián: la suscripción verifica y propone; aplicar queda a una orden de Emi

- Agente: claude.ai (sesión en la nube desde Claude in Chrome, claude-opus-5-5)
- Solicitud: la misma de la entrada anterior (Emi, 25/11/2026, 18:09).
- Cambios: la plataforma no permitió crear una tarea programada que, sin nadie mirando, haga commits en varios repositorios ni que envíe correos (dos intentos, frenados por seguridad). Quedó la tarea «Guardián · segunda verificación (suscripción)», diaria a las 12:53: verifica con los archivos reales, evalúa a la API y deja los arreglos exactos en `verificaciones/` del repositorio privado; su resumen le llega a Emi por aviso y por correo. Los arreglos se aplican cuando Emi diga «aplica los arreglos del Guardián». `docs/GUARDIAN.md` lo explica.
- Archivos: `docs/GUARDIAN.md` y este registro.
- Verificación: tarea programada creada con aprobación automática; documento revisado.
- Pendiente: su primera corrida, el 26/11/2026.

## 2026-11-25 · Guardián: reparación automática con API y segunda verificación de la suscripción

- Agente: claude.ai (sesión en la nube desde Claude in Chrome, claude-opus-5-5)
- Solicitud: Emi, 25/11/2026, 18:09, en chat: «Si algo puedes moverlo tú solo con mi autorización ya expresa (SI A TODO) bien razonado, que funcione a la API y con una segunda verificación para que entre mi suscripción, hazlo!! Todo de forma automática».
- Cambios: (1) `tools/guardian_triaje.py`: vía API; Haiku 5.5 clasifica solo los hallazgos nuevos y una regla fija les asigna su arreglo; el resultado va al repositorio privado `guardian-detalle`. Respeta las decisiones de Emi (Cerebro-Castorena- público y el historial de la Matriz no se reescribe) y no avisa por detalles menores. (2) `actualizar-matriz.yml`: el paso del Guardián corre el triaje antes de guardar el detalle; si falla, sigue igual. (3) Tarea programada nueva «Guardián · reparación y segunda verificación» (suscripción, diaria): verifica con los archivos reales, aplica los arreglos seguros y solo escribe a Emi si algo lo necesita; si la API falló, hace todo sola. (4) `docs/GUARDIAN.md` (sección «Reparación automática») y `docs/INTELIGENCIA.md` (nueva función y su excepción acotada a la regla 1).
- Archivos: `tools/guardian_triaje.py`, `tools/test_guardian_triaje.py`, `.github/workflows/actualizar-matriz.yml`, `docs/GUARDIAN.md`, `docs/INTELIGENCIA.md` y este registro.
- Verificación: pruebas de `tools/` aprobadas; corrida en seco sobre el detalle real de hoy (34 nuevos frente a vacío, 115 omitidos por decisiones de Emi, 13 con arreglo o aviso); workflow carga como YAML.
- Pendiente: primera corrida real con la API y primera corrida de la tarea de suscripción.

## 2026-11-25 · Auditoría final del día: el Guardián ignora los ejemplos inventados del filtro

- Agente: claude.ai (sesión en la nube desde Claude in Chrome, claude-opus-5-5)
- Solicitud: Emi, 25/11/2026, 17:02, en chat: «audita si es necesario».
- Cambios: auditoría de todo lo hecho hoy. Los 12 repositorios tocados tienen sus corridas recientes en verde; el Guardián corrió con su versión final (34 repositorios, 44/100) y guardó el detalle privado; lo público no nombra repositorios ni rutas; el árbol actual de la Matriz ya no contiene el nombre del cliente ni el expediente real. Los únicos hallazgos que quedaban en los archivos actuales de la Matriz eran los ejemplos inventados del filtro de privacidad («Exp. No. 45/2023», «12345/21-17-01-3»): ahora no cuentan. La prueba usa otro número inventado.
- Archivos: `tools/guardian.py`, `tools/test_guardian.py` y este registro.
- Verificación: pruebas de `tools/` aprobadas.
- Pendiente: lo que sigue en el historial de git (decisión de Emi del 25/11/2026: no reescribirlo).

## 2026-11-25 · Guardián: `.npmrc` solo cuenta si guarda una credencial

- Agente: claude.ai (sesión en la nube desde Claude in Chrome, claude-opus-5-5)
- Solicitud: revisión del detalle privado del 25/11/2026 dentro del encargo de Emi («revisa todo lo demás»).
- Cambios: el único hallazgo alto en un repositorio privado era un `.npmrc` con tres ajustes y ninguna llave (falsa alarma comprobada). `.npmrc`, `.pypirc` y `.netrc` ahora solo cuentan si contienen un token, `_auth` o una contraseña.
- Archivos: `tools/guardian.py`, `tools/test_guardian.py` y este registro.
- Verificación: pruebas de `tools/` aprobadas (con un caso con y otro sin credencial).
- Pendiente: ninguno.

## 2026-11-25 · Privacidad: se retiran de la Matriz un nombre de cliente y un número de expediente

- Agente: claude.ai (sesión en la nube desde Claude in Chrome, claude-opus-5-5)
- Solicitud: hallazgo crítico del Guardián (detalle privado del 25/11/2026), dentro del encargo de Emi del mismo día («revisa todo lo demás»).
- Cambios: una entrada anterior de este registro (la de la auditoría que creó `tools/privacidad.json`) y los ejemplos de ese archivo citaban un nombre de cliente reservado y un número de expediente que parece real. Se sustituyen por la mención genérica (marcada como retirada) y por ejemplos inventados; el mismo número que se había copiado esta tarde en `tools/test_guardian.py` y en un comentario de `tools/guardian.py` también se cambia. Es una corrección de privacidad, no de contenido: ninguna regla cambia.
- Archivos: `CHANGELOG.md` (entrada anterior corregida y esta entrada), `tools/privacidad.json`, `tools/guardian.py`, `tools/test_guardian.py`.
- Verificación: pruebas de `tools/` aprobadas; búsqueda en el árbol actual sin el nombre ni el número.
- Pendiente: siguen en el historial de git de este repositorio público y en `bitacora/` anterior; borrar historial exige reescribirlo con force-push, que está prohibido sin decisión expresa de Emi. Mientras tanto, se consideran vistos.

## 2026-11-25 · Guardián: octavo chequeo, memoria para tus IA

- Agente: claude.ai (sesión en la nube desde Claude in Chrome, claude-opus-5-5)
- Solicitud: Emi, 25/11/2026, en chat: «revisa todo lo demás» del curso Motor Agéntico (Imperio Agéntico) e implementar lo que sirva a la Matriz.
- Cambios: de las 20 piezas y las lecciones del Motor v3, la que aporta algo nuevo y verificable es «Salud de Memoria Real» (Alejandro Álvarez): el fallo silencioso de las instrucciones que se cargan a medias. Nuevo chequeo «🧠 Memoria para tus IA» en todos los repositorios: `AGENTS.md`, `CLAUDE.md` o `GEMINI.md` de más de 40 000 caracteres, enlaces locales a archivos que no existen, skills sin `name`/`description`, con description de más de 1024 caracteres o de más de 500 líneas. No se usó código del curso.
- Archivos: `tools/guardian.py`, `tools/test_guardian.py`, `tools/generar.py`, `docs/GUARDIAN.md`, `AGENTS.md` y este registro.
- Verificación: pruebas de `tools/` aprobadas; corrida sobre los 20 repositorios públicos sin hallazgos de memoria (los frenos ya validan las skills).
- Pendiente: ninguno.

## 2026-11-25 · inventario.json vuelve a su formato

- Agente: claude.ai (sesión en la nube desde Claude in Chrome, claude-opus-5-5)
- Solicitud: autocorrección de la entrada anterior.
- Cambios: al apuntar `video-vox`, `inventario.json` se guardó con otra sangría; vuelve a la de siempre (dos espacios). Contenido sin cambios.
- Archivos: `inventario.json` y este registro.
- Verificación: `git diff HEAD~2 -- inventario.json` solo muestra la línea de `video-vox`.
- Pendiente: ninguno.

## 2026-11-25 · video-vox ya vive en la cuenta de Emi (bifurcación)

- Agente: claude.ai (sesión en la nube desde Claude in Chrome, claude-opus-5-5)
- Solicitud: Emi, 25/11/2026, en chat: copiar a su cuenta la skill de terceros que marcó el Guardián («sí»).
- Cambios: se bifurcó `santmun/video-vox` en `lianfixx/video-vox` (el original no tiene licencia, así que la bifurcación de GitHub es la vía que sus términos permiten; queda pública como el original y conserva su autoría). Revisión previa del contenido: solo llama a las API de ElevenLabs, Kie y Apify, sin scripts de instalación. `inventario.json` apunta la skill a `video-vox` y `matriz.config.json` agrega el repositorio al cerebro Contenido y video.
- Archivos: `inventario.json`, `matriz.config.json` y este registro.
- Verificación: `git ls-remote https://github.com/lianfixx/video-vox` responde; pruebas de `tools/` aprobadas.
- Pendiente: la skill instalada en Claude se subió desde el original; cuando cambie, reinstalarla desde `lianfixx/video-vox`.

## 2026-11-25 · Guardián: repetir la revisión el mismo día

- Agente: claude.ai (sesión en la nube desde Claude in Chrome, claude-opus-5-5)
- Solicitud: Emi, 25/11/2026: dejar el resguardo del detalle funcionando («hazlo tú»). La primera corrida real (33 repositorios, 13/100) salió antes de registrar la llave de despliegue y su detalle no se guardó.
- Cambios: «Actualizar la Matriz» acepta, a mano, la opción «Repetir hoy la revisión del Guardián»; sin ella, el Guardián sigue corriendo una vez al día.
- Archivos: `.github/workflows/actualizar-matriz.yml`, `docs/GUARDIAN.md` y este registro.
- Verificación: workflow carga como YAML.
- Pendiente: repetir la revisión cuando Emi confirme su identidad en GitHub y la llave quede registrada.

## 2026-11-25 · Guardián: reconoce la versión ligera de los frenos; frenos instalados donde faltaban

- Agente: claude.ai (sesión en la nube desde Claude in Chrome, claude-opus-5-5)
- Solicitud: Emi, 25/11/2026, en chat: instalar los frenos donde faltan y «revisa todo lo demás».
- Cambios: (1) El chequeo de acceso contaba como «sin frenos» a X, TikTok, LinkedIn, Instagram y REDES, que sí los tienen en su versión ligera (`ia/verificar.py ci` en un workflow): ahora reconoce las dos versiones. (2) Fuera de este repositorio, con su registro en cada uno: control ligero (`ia/verificar.py` + `control-ia.yml`: registro con «Agente:» y secretos en lo agregado) en HISTORIAS-, cloudfare, mes., emilianomilla-site, sistemas-digitales y vicente-diablo; acciones fijadas a SHA en `dof-juridico-monitor/tests.yml`; `.gitignore` con `.env` en REDES, ESTUDIO-TEMAS y Cerebro-Castorena-.
- Archivos: `tools/guardian.py`, `tools/test_guardian.py` y este registro.
- Verificación: pruebas de `tools/` aprobadas; nueva prueba sobre los repositorios públicos: los 6 sin frenos quedaron identificados antes de instalarlos.
- Pendiente: ninguno en este repositorio.

## 2026-11-25 · Guardián: detalle privado con llave de despliegue y decisiones de Emi

- Agente: claude.ai (sesión en la nube desde Claude in Chrome, claude-opus-5-5)
- Solicitud: Emi, 25/11/2026, en chat: mantener la visibilidad actual de sus repositorios («no lo quiero privado, hazlo todo como está»; el Guardián lo sigue contando), que Claude cree el resguardo privado del detalle («hazlo tú»), instalar los frenos de `ia/` donde faltan, copiar a su cuenta la skill de terceros y revisar todo lo demás.
- Cambios: (1) El detalle ya no usa un token: el paso del Guardián lo sube al repositorio privado `lianfixx/guardian-detalle` (`detalle/AAAA-MM-DD.json` y `detalle/ULTIMO.json`) con la llave de despliegue del secreto `GUARDIAN_DEPLOY_KEY`, que solo escribe en ese repositorio, y antes comprueba que no sea público. La llave se generó en la computadora virtual de Emi y no pasó por la conversación. (2) La primera corrida no abre aviso (no hay contra qué comparar). (3) `.gitignore` excluye `.env` (hallazgo del Guardián).
- Archivos: `tools/guardian.py`, `tools/test_guardian.py`, `.github/workflows/actualizar-matriz.yml`, `docs/GUARDIAN.md`, `.gitignore` y este registro.
- Verificación: pruebas de `tools/` y `ia/test_guard.py` aprobadas; workflow carga como YAML.
- Pendiente: que Emi confirme su identidad en GitHub (modo sudo) para registrar la llave de despliegue en `guardian-detalle`; permiso «Administration: read» del token de lectura para revisar colaboradores y llaves de despliegue.

## 2026-11-25 · Guardián: auditoría diaria de seguridad y privacidad de todos los repositorios

- Agente: claude.ai (sesión en la nube desde Claude in Chrome, claude-opus-5-5)
- Solicitud: Emi, 25/11/2026, en chat, sobre la lección «Guardián Imperial — la neurona de seguridad» (Motor Agéntico, comunidad Imperio Agéntico): «revisa qué nos sirve de aquí e impleméntalo a la Matriz General de manera perfecta».
- Cambios: (1) `tools/guardian.py` 1.0.0: siete chequeos adaptados a la Matriz y a un despacho jurídico (llaves, historial de Git, credenciales y vencimientos, acceso y frenos de `ia/`, qué sale, datos de clientes en repositorios públicos incluidos documentos descargables, origen de skills), puntaje 0-100, veredicto (Fortaleza, Vigilante, Expuesto, En riesgo) e historial. Solo lee; reutiliza los patrones de `ia/guard.py` y `tools/privacidad.json`. Salida pública solo con conteos; detalle privado fuera del repositorio. No se usó el código del original (otra plataforma). (2) `actualizar-matriz.yml`: paso «Guardián», una vez al día antes de «Generar»; aviso en Issues (solo conteos) si el puntaje baja 5 o más o suben los críticos; detalle opcional a un repositorio privado (`GUARDIAN_REPO` + `GUARDIAN_TOKEN`). (3) `tools/generar.py`: el puntaje entra a `matriz.json` (`guardian`) y a la Matriz General (sección «Guardián»), y de ahí al conector MCP. (4) Panel: tarjeta con escudo, veredicto, evolución y los siete chequeos con «Por qué importa» y «Cómo lo arreglas»; aviso en «Necesita tu atención» si queda Expuesto o En riesgo. (5) `ia/politica.json`: `guardian/` exento del registro por ser generado (como `bitacora/`). (6) `docs/GUARDIAN.md`, `AGENTS.md` y el paso 6c de la revisión semanal.
- Archivos: `tools/guardian.py`, `tools/test_guardian.py`, `tools/generar.py`, `.github/workflows/actualizar-matriz.yml`, `panel/app.js`, `panel/estilo.css`, `ia/politica.json`, `docs/GUARDIAN.md`, `docs/REVISION_SEMANAL.md`, `AGENTS.md` y este registro.
- Verificación: `python3 -m unittest discover -s tools -p 'test_*.py'` → aprobado (49, de ellas 16 del Guardián); `python3 ia/test_guard.py` → aprobado (33); `ia/REGLAS.md` al día; workflow carga como YAML; panel armado con `tools/panel.py` y tarjeta revisada en navegador sin errores; prueba real sobre los 20 repositorios públicos (sin token) → 27/100, En riesgo. El hallazgo principal se informó a Emi en privado; aquí no se detalla.
- Pendiente: primera corrida real con `MATRIZ_TOKEN` (incluye privados); decisiones de Emi sobre el hallazgo principal, el repositorio privado del detalle y el permiso de lectura de administración del token.

## 2026-11-23 · El reloj de GitHub no es confiable: la revisión semanal lanza la inteligencia

- Agente: claude.ai (sesión en la nube, claude-fable-5-2)
- Solicitud: Emi, 23/11/2026, 21:11, en chat: «Busca y deja todo de manera perfecta sí o sí, soluciona, tienes expreso mi sí de todo».
- Hallazgo: de la programación de cada 15 minutos de «Actualizar la Matriz», GitHub disparó 39 corridas en 12 días (de unas 1,100), con huecos de 5 a 9 horas; las corridas salen a nombre de `lianfixx`, así que no es un problema de quién subió el `cron`. La Matriz no lo resintió porque la mueven los avisos y el reloj de Cloudflare del panel. Pero «Inteligencia semanal (API)» dependía solo de ese reloj (domingo 19:07) para estar lista antes de la revisión de las 20:13.
- Cambios: (1) `docs/REVISION_SEMANAL.md`, paso 1b: si la revisión de la IA de hoy no existe, la revisión semanal de Claude lanza el workflow, lo espera hasta cinco minutos y lo relanza una vez si quedó cancelado. (2) `inteligencia-semanal.yml`: trabajo previo «reloj»; una corrida programada que llegue cuando ya no es domingo, o cuando la revisión de hoy ya existe, termina sin llamar a la API. (3) Comentarios y documentos (`actualizar-matriz.yml`, `docs/INTELIGENCIA.md`, `docs/PANEL.md`) dicen lo que el reloj de GitHub hace de verdad.
- Archivos: `.github/workflows/inteligencia-semanal.yml`, `.github/workflows/actualizar-matriz.yml` (solo comentarios), `docs/REVISION_SEMANAL.md`, `docs/INTELIGENCIA.md`, `docs/PANEL.md` y este registro.
- Verificación: pruebas de `tools/` aprobadas; los dos workflows cargan como YAML; corrida en seco de «Inteligencia semanal (API)» con el trabajo «reloj» después de fusionar.
- Pendiente: primera revisión semanal con el paso nuevo, el domingo 29/11/2026.

## 2026-11-23 · Inteligencia: una sola entrada por día en la revisión semanal

- Agente: claude.ai (sesión en la nube, claude-fable-5-2)
- Solicitud: Emi, 23/11/2026: auditar y corregir cada paso.
- Cambios: si la revisión semanal corre dos veces el mismo día, sustituye su entrada de este registro en lugar de duplicarla. Se retiró la entrada duplicada que dejó la segunda corrida de prueba de hoy (misma fecha y mismo archivo; la vigente es la de arriba).
- Archivos: `tools/inteligencia.py`, `tools/test_inteligencia.py` y este registro.
- Verificación: 33 pruebas aprobadas.
- Pendiente: ninguno.

## 2026-11-23 · Revisión semanal de la IA (API)

- Agente: GitHub Actions · API de Claude (claude-sonnet-5-5)
- Solicitud: Emi, 23/11/2026: retroalimentación semanal y propuesta de clasificación con la API.
- Cambios: `revisiones/2026-11-23-ia.md` y `.json`. Solo propone; no cambia la configuración.
- Verificación: 9 puntos comprobados contra la bitácora, 2 descartados. Costo: USD 0.0403.
- Pendiente: la revisión semanal de Claude decide qué aplicar.

## 2026-11-23 · Inteligencia: prueba real semanal de la segunda red

- Agente: claude.ai (sesión en la nube, claude-fable-5-2)
- Solicitud: Emi, 23/11/2026: auditar y corregir cada paso.
- Cambios: `tools/inteligencia.py red --prueba` hace una llamada real a Haiku 5.5 con dos líneas ficticias y comprueba que marca la que trae datos inventados y no la limpia. El workflow semanal la corre cada domingo; si falla, la corrida queda en rojo. Motivo: la red solo llama cuando hay líneas nuevas y hacía falta comprobarla de punta a punta sin esperar.
- Archivos: `tools/inteligencia.py`, `.github/workflows/inteligencia-semanal.yml`, `docs/INTELIGENCIA.md` y este registro.
- Verificación: pruebas aprobadas; corrida real en Actions después de fusionar.
- Pendiente: ninguno para este punto.

## 2026-11-23 · Inteligencia: salida estructurada en vez de herramienta forzada

- Agente: claude.ai (sesión en la nube, claude-fable-5-2)
- Solicitud: Emi, 23/11/2026: auditar y corregir cada paso.
- Cambios: la API contestó «tool_choice: type "tool" and "any" are not supported for this model» con Sonnet 5.5. `tools/inteligencia.py` pide ahora el JSON con `output_config.format` (salida estructurada), toma el último bloque de texto y deja margen de tokens para el razonamiento del modelo. Documentado en `docs/INTELIGENCIA.md`.
- Archivos: `tools/inteligencia.py`, `docs/INTELIGENCIA.md` y este registro.
- Verificación: 32 pruebas aprobadas; corrida real en Actions después de fusionar.
- Pendiente: ninguno para este punto.

## 2026-11-23 · Inteligencia: mostrar el motivo cuando la API rechaza una llamada

- Agente: claude.ai (sesión en la nube, claude-fable-5-2)
- Solicitud: Emi, 23/11/2026: auditar y corregir cada paso.
- Cambios: la primera corrida real devolvió HTTP 400 sin motivo visible; `tools/inteligencia.py` ahora registra el mensaje de error de la API (no es texto del modelo).
- Archivos: `tools/inteligencia.py` y este registro.
- Verificación: pruebas aprobadas.
- Pendiente: repetir la corrida real y corregir la causa.

## 2026-11-23 · Matriz 1.5.0: inteligencia con la API de Claude

- Agente: claude.ai (sesión en la nube, claude-fable-5-2)
- Solicitud: Emi, 23/11/2026, en chat: «Respecto la matriz realiza las 3 funciones: segunda red de privacidad, retroalimentación semanal, propuesta de clasificación»; autorizó crear workflows y fusionar. Topes y llave del espacio `matriz` creados ese día en Claude Console.
- Cambios: nuevo `tools/inteligencia.py` (solo biblioteca estándar). Modo `red`: paso nuevo en «Actualizar la Matriz», entre generar y guardar; Haiku 5.5 revisa las líneas nuevas y abre un aviso sin copiar el texto; no detiene la publicación. Modo `semanal`: workflow nuevo «Inteligencia semanal (API)», domingo 19:07; Sonnet 5.5 escribe la retroalimentación y Haiku 5.5 propone el cerebro de los repositorios nuevos públicos; cada punto se comprueba contra la bitácora y lo no comprobable se descarta. La revisión semanal de Claude ahora parte de ese archivo (pasos 1b, 2, 6 y 6b). `tools/generar.py` no cambió.
- Archivos: `tools/inteligencia.py`, `tools/test_inteligencia.py`, `.github/workflows/inteligencia-semanal.yml`, `.github/workflows/actualizar-matriz.yml`, `docs/INTELIGENCIA.md`, `docs/REVISION_SEMANAL.md`, `AGENTS.md` y este registro.
- Verificación: `python3 -m unittest discover -s tools -p 'test_*.py'` → 32 pruebas aprobadas (12 nuevas, sin llamadas reales); modo seco sobre la semana real: 53 líneas, costo máximo estimado 0.035 USD.
- Pendiente: primera corrida real desde Actions; decidir en dos semanas si la segunda red pasa de aviso a freno.

## 2026-11-13 · Matriz 1.4.1: el DOF ya no aparece como falla

- Agente: Claude Code (sesión en la nube)
- Solicitud: Emi, 13/11/2026: «lo del DOF ya se arregló, confirma y arregla porque aparecía aún».
- Confirmación: en las tareas de Claude, la última corrida programada de «DOF Castorena · lector nocturno» (miércoles 11/11) y la de «cierre jueves» (12/11) fallaron por límite de uso; el paquete se recuperó a mano y el correo «Actualización DOF | 11 y 12 de noviembre de 2026» llegó a Emi el 12/11. El aviso seguía porque `inventario.json` solo se actualizaba en la revisión del domingo.
- Cambios: las dos tareas quedan como «recuperada a mano» con su fecha real. Nuevo estado «recuperada»: no cuenta como falla, no aparece en «Necesita tu atención» ni pone el cerebro en «Revisar»; en la hoja del cerebro se ve con su motivo. La revisión semanal lo usa cuando el trabajo de una corrida fallida ya se hizo.
- Archivos: `inventario.json`, `panel/app.js`, `docs/PANEL.md`, `docs/REVISION_SEMANAL.md` y este registro.
- Verificación: `python3 -m unittest discover -s tools -p 'test_*.py'` → aprobado; `node --check panel/app.js` → aprobado; al generar, Castorena queda con `tareas_falladas: 0`.
- Pendiente: la próxima corrida del lector nocturno es el lunes 17/11 a las 21:41; si el límite de uso se repite, conviene revisar el modelo o el horario de las tareas DOF (decisión de Emi).

## 2026-11-13 · Matriz 1.4.0: panel más claro y reloj de respaldo

- Agente: Claude Code (sesión en la nube)
- Solicitud: Emi, 13/11/2026: «Recuerda tenerlo SIEMPRE actualizado en todo momento. Pulso por cerebro no es nada entendible… no sé ni cómo funciona ni qué hace la página; hazlo más utilizable, minimalista, claro, sencillo».
- Cambios: columna de la izquierda reordenada por utilidad: «Necesita tu atención», «Tus pendientes», «Tus cerebros», «Esta semana», «Quién hizo los cambios» y «Llevar la Matriz a otra IA». «Pulso por cerebro» (barra sin etiqueta y «commits») se reemplazó por «Tus cerebros»: cada uno con su estado en palabras (Activo, Tranquilo, Quieto o Revisar), su último cambio («hoy», «ayer», «hace 9 días»), los cambios de la semana y sus pendientes, ordenados primero por lo que necesita atención, con leyenda. «Commits» pasa a «cambios» en todo el panel y se explica qué es un cambio. Hay una guía «Así funciona» la primera vez (se cierra con «Entendido» y vuelve con el botón «?»). Siempre al día: un reloj de Cloudflare (cron del Worker, cada 10 minutos, plan gratis) pide la actualización por si un aviso de GitHub se pierde, porque el horario de GitHub se saltó horas.
- Archivos: `panel/app.js`, `panel/index.html`, `panel/estilo.css`, `worker/index.js`, `worker/prueba.mjs`, `wrangler.jsonc`, `docs/PANEL.md` y este registro.
- Verificación: `node worker/prueba.mjs` → aprobado (89; incluye el reloj con y sin token). Navegador real con los datos actuales, en escritorio 1440×900 e iPhone 15: guía, estados y leyenda legibles; la guía se cierra y vuelve con «?»; sin desborde horizontal ni errores de consola.
- Pendiente: ninguno.

## 2026-11-13 · Matriz 1.3.0: cerebro «Sitios web»

- Agente: Claude Code (sesión en la nube)
- Solicitud: Emi, 13/11/2026: «esos van en un cerebro aparte, esos 3 son proyectos nuevos que ya tenía».
- Cambios: nuevo cerebro «Sitios web» (confirmado por Emi) con emilianomilla-site, sistemas-digitales y vicente-diablo; su descripción sale de los README de cada uno. `EMI.md` lo suma a «Dónde trabaja». Ya no quedan repositorios sin cerebro.
- Archivos: `matriz.config.json`, `EMI.md` y este registro.
- Verificación: `python3 -m unittest discover -s tools -p 'test_*.py'` → aprobado; la configuración se valida al generar.
- Pendiente: ninguno.

## 2026-11-13 · Matriz 1.2.1: avisos en tiempo real en todos los repositorios

- Agente: Claude Code (sesión en la nube)
- Solicitud: Emi, 13/11/2026: «sigue» (terminar la actualización en tiempo real).
- Cambios: la llave «Matriz administración (Claude)» suma el permiso Webhooks. GitHub pidió confirmar acceso y el código llegó al correo de Emi; lo leyó Claude, sin pedirle nada a Emi. Con `~/.config/matriz/ganchos.py` (computadora virtual; idempotente) se dio de alta el aviso «push» firmado hacia `/gancho` en los 29 repositorios de Emi, menos MATRIZ. Aparecieron 4 repositorios nuevos (Instagram, LinkedIn, TikTok y REDES): son skills de redes sociales y se agregaron al cerebro «Contenido y video». Siguen sin cerebro, para que Emi decida: emilianomilla-site, sistemas-digitales y vicente-diablo.
- Archivos: `matriz.config.json`, `docs/PANEL.md` y este registro.
- Verificación: el aviso de prueba de GitHub (ping) dio 200 en X, INDEP y TikTok. Un aviso «push» firmado igual que los de GitHub disparó «Actualizar la Matriz» en 5 segundos, y el panel quedó publicado unos 2.5 minutos después. La página en línea ya mostraba los 4 repositorios nuevos sin que nadie hiciera nada. Observación: el horario de 15 minutos de GitHub no se cumplió (entre las 04:15 y las 12:20 UTC no corrió); por eso los avisos son la vía principal.
- Pendiente: Emi decide el cerebro de emilianomilla-site, sistemas-digitales y vicente-diablo (o lo pregunta la revisión del domingo).

## 2026-11-13 · Matriz 1.2.0: casi en tiempo real

- Agente: Claude Code (sesión en la nube)
- Solicitud: Emi, 13/11/2026: «¿Ya está actualizado de manera automática? ¿Igual la página y todo? ¿Y cada cuándo? ¿La página que se actualice en tiempo real, es posible?».
- Cambios: (1) El panel revisa cada minuto, y al volver a la pestaña, si hay datos nuevos y los pinta sin recargar: tarjetas, hoja abierta y, si cambian los repositorios, el espacio 3D, que ahora se puede destruir y volver a crear sin fugas. Un punto «en vivo» late al llegar datos y no interrumpe si estás escribiendo. (2) «Actualizar la Matriz» corre cada 15 minutos en vez de una vez al día, y «Publicar panel» solo publica si la actualización guardó algo. (3) Nuevo `/gancho` en el Worker: recibe el aviso «push» de GitHub firmado con `GANCHO_SECRETO`, comprueba la firma en tiempo constante y dispara la actualización con `repository_dispatch` usando el token de escritura (que solo toca MATRIZ). Ignora otras ramas, los avisos de MATRIZ y los de firma falsa. El secreto se creó en la computadora virtual y se guardó por API, sin páginas ni códigos.
- Archivos: `panel/app.js`, `panel/espacio.js`, `panel/index.html`, `panel/estilo.css`, `worker/index.js`, `worker/prueba.mjs`, `wrangler.jsonc`, `.github/workflows/actualizar-matriz.yml`, `.github/workflows/publicar-panel.yml`, `docs/PANEL.md` y este registro.
- Verificación: `node worker/prueba.mjs` → aprobado (87; incluye firma válida y falsa, ping, otra rama y que MATRIZ no se dispara a sí misma). Navegador real (Chromium): con la hoja de Castorena abierta se cambió `matriz.json` en el servidor; en 64 s aparecieron el pendiente nuevo en «Hoy» y en la hoja, el repositorio nuevo en el 3D y el aviso «La Matriz se actualizó», sin errores.
- Pendiente: dar de alta el aviso de GitHub en cada repositorio (siguiente paso, por API).

## 2026-11-12 · Matriz 1.1.2: decisiones de Emi sobre verificaciones

- Agente: Claude Code (sesión en la nube)
- Solicitud: Emi, 12/11/2026: «no limites nada y respecto Google, no quiero que quites la verificación de 2 pasos de Google, solo de Cloudflare y GitHub si era posible».
- Cambios: en `EMI.md` se corrige la regla «sin códigos». La verificación en 2 pasos de Google se queda activa y no se instaló ningún autenticador. GitHub y Cloudflare no tenían verificación en 2 pasos (comprobado en sus páginas de seguridad): los códigos venían de sus páginas, que ya no se usan. El token «CLAUDE» de Cloudflare conserva todos sus permisos por decisión de Emi (cierra el pendiente de 1.1.1). La página de Google que quedó abierta en la computadora virtual se cerró sin cambios.
- Archivos: `EMI.md` y este registro.
- Verificación: ninguna prueba de código afectada (solo texto).
- Pendiente: ninguno nuevo.

## 2026-11-12 · Matriz 1.1.1: límite exacto de intentos y regla «sin códigos» para toda IA

- Agente: Claude Code (sesión en la nube)
- Solicitud: Emi, 12/11/2026: «para nada quiero que me pidan códigos… audita a fondo todo».
- Cambios: la prueba en producción mostró que el limitador de Cloudflare (1.1.0) no frenaba: su propia documentación dice que es aproximado y deja pasar ráfagas. Se reemplazó por un Durable Object «Intentos» (plan gratis) que cuenta exacto los intentos fallidos por IP: 5 por minuto o 20 por hora bloquean esa IP hasta que se enfríe. `EMI.md` suma la regla para cualquier IA: nunca pedirle a Emi códigos ni verificaciones; usar las API con las llaves de la computadora virtual, códigos por correo leídos en Gmail y nunca avisos al teléfono. Inventario de los 26 repositorios: solo MATRIZ guarda secretos; los otros 25 corren sin llaves propias. En Cloudflare, sin usar el panel: token «Proyectos de Emi (cf y wrangler)» en la computadora virtual (sin dominios, DNS ni facturación) y vencimiento al token «CLAUDE» del entorno APJ (registrado en lianfixx/cloudfare).
- Archivos: `worker/index.js`, `worker/prueba.mjs`, `wrangler.jsonc`, `EMI.md` y este registro.
- Verificación: `node worker/prueba.mjs` → aprobado (81, incluida la clase real del contador con almacenamiento simulado: el sexto intento fallido da 429); `wrangler deploy --dry-run` → reconoce `INTENTOS`. En producción, antes de este cambio: 14 intentos seguidos con clave falsa dieron 401 sin bloqueo; el conector rechaza otro origen (403) y versiones desconocidas (400); `matriz.json` ya no publica huellas ni el nombre del cliente.
- Pendiente: el token «CLAUDE» de Cloudflare tiene casi todos los permisos de la cuenta; reemplazarlo por uno limitado lo decide Emi.

## 2026-11-12 · Matriz 1.1.0: correcciones de la auditoría independiente

- Agente: Claude Code (sesión en la nube)
- Solicitud: Emi, 12/11/2026: «audita a fondo por favor todo, absolutamente TODO».
- Cambios (auditoría hecha por un agente aparte que revisó el código sin ver las conclusiones previas):
  - Alto: la visibilidad falla cerrada. Si GitHub no responde, un repositorio solo se publica como público si una corrida anterior lo confirmó; si no, se trata como privado (antes se publicaba completo).
  - Privacidad: los formatos que nunca se publican viven en un solo archivo, `tools/privacidad.json`, que usan igual la Matriz y el panel. Nuevos: teléfonos «(55) 1234-5678», «55 12 34 56 78» y «55.1234.5678»; «Exp. No. 45/2023» y «Expediente: 45/2023»; amparo directo, causa penal, carpeta y averiguación; IDs de Google Docs y Sheets; CURP y RFC en minúsculas; montos como «$5» y «1.5 millones de pesos». Los cuantificadores están acotados, así que el filtro ya no se vuelve lento con textos largos.
  - Privacidad: los nombres de clientes ya no se publican como huella (se podían revertir con un diccionario). Vienen solo del secreto `MATRIZ_RESERVADOS`, se comparan por palabras completas sin importar acentos ni espacios, y sin ese secreto la actualización diaria se detiene en vez de publicar.
  - Privacidad: de un repositorio privado nuevo ya no se publica el nombre, solo cuántos hay. La bitácora deja de publicar lo de repositorios que pasaron a privados. Los nombres de skills pasan por el filtro.
  - Panel: el filtro revisa el texto ya limpio (antes «Ac<>me» pasaba). Al guardar se conserva lo que el panel no edita: otras secciones, texto suelto, propiedades y subtareas. Los pendientes escritos a mano tienen un id estable. Completar y prioridad mandan el estado deseado, así que un doble toque ya no deshace el cambio. Las marcas 📅 ✅ ➕ 🔺 ^ y los saltos de línea Unicode del texto ya no se vuelven datos. Tablero grande: base64 por bloques. El tope de 200 notas avisa en vez de borrar. Las fechas inexistentes se rechazan. Un 422 de GitHub ya no se reporta como «otro cambio al mismo tiempo». «Salir» avisa si falla.
  - Sesión: hay un límite de 5 intentos de contraseña por minuto por IP (Rate Limiting de Cloudflare, además de un contador local). La firma de la cookie usa la contraseña y el token de escritura, así que una cookie filtrada ya no sirve para adivinar la contraseña.
  - Conector MCP: valida `Origin` (lo pide la especificación), rechaza versiones de protocolo desconocidas, limita los lotes a 10 y lee `matriz.json` una vez por minuto.
  - Workflows: wrangler queda fijado con lockfile (`tools/despliegue/`) y se instala sin scripts. La llave de Cloudflare y los secretos del panel van en pasos separados. Una rama `claude/…` que se integra sola solo puede tocar `inventario.json`, `matriz.config.json`, `CHANGELOG.md` y `revisiones/`, revisando el diff completo con los merges. La búsqueda de repositorios pagina (más de 100). Los proyectos se leen bien aunque su nombre lleve «---» o comillas. Las fechas ISO de semana ya no tumban la generación.
- Archivos: `tools/privacidad.json` (nuevo), `tools/generar.py`, `tools/test_generar.py`, `worker/index.js`, `worker/prueba.mjs`, `panel/app.js`, `wrangler.jsonc`, `tools/despliegue/` (nuevo), `.github/workflows/publicar-panel.yml`, `.github/workflows/integrar-tareas.yml`, `matriz.config.json`, `AGENTS.md` y este registro.
- Verificación: `python3 -m unittest discover -s tools -p 'test_*.py'` → aprobado (20, con regresiones de cada hallazgo); `node worker/prueba.mjs` → aprobado (79); `python3 ia/test_guard.py` → aprobado (33); `wrangler deploy --dry-run` con la versión fijada → aprobado, con el límite de intentos.
- Pendiente: el tablero vive en el repositorio público y `MATRIZ_ESCRITURA` puede escribir en todo MATRIZ (GitHub no limita un token por carpeta). Moverlos a un repositorio privado aparte es un cambio mayor que se propondrá a Emi. `registro-ia.yml` usa las reglas del propio commit al crear una rama nueva; es parte del protocolo común de todos los repositorios y se corregirá allí, no solo aquí. El historial de git conserva la huella publicada antes (Emi eligió no reescribir el historial).

## 2026-11-12 · Matriz 1.0.2: mantenimiento sin códigos ni verificaciones

- Agente: Claude Code (sesión en la nube)
- Solicitud: Emi, 12/11/2026: «haz algo para que no me ande pidiendo códigos ni verificaciones ni en GitHub ni en Cloudflare».
- Cambios: dos llaves limitadas en la computadora virtual de Emi (`~/.config/matriz/`, permiso 600): GitHub «Matriz administración (Claude)» (secretos, variables y workflows de sus repositorios; sin acceso a código) y Cloudflare «Matriz administración (Claude)» (solo «Tokens de API: Editar»), ambas hasta el 12/11/2027. Con ellas, renovar llaves, cambiar secretos y volver a publicar se hace por API, sin las páginas que piden confirmar identidad. Scripts `renovar-cloudflare.mjs`, `secreto.mjs` y `~/bin/matriz-gh`. Documentado en `docs/PANEL.md` («Mantenimiento sin códigos»); vencimientos en `inventario.json`.
- Archivos: `docs/PANEL.md`, `inventario.json` y este registro.
- Verificación: la llave de GitHub lista los secretos de MATRIZ (200) y no lee código de un repositorio privado (403); la de Cloudflare se verifica activa; `renovar-cloudflare.mjs` renovó la llave del panel y la guardó en GitHub sin abrir páginas; «Publicar panel» con esa llave → aprobado; `/api/sesion` → `configurado: true` (contraseña y token de escritura activos).
- Pendiente: agregar el conector en Claude y ChatGPT (Emi).

## 2026-11-12 · Matriz 1.0.1: llave de Cloudflare renovada y panel publicado

- Agente: Claude Code (sesión en la nube)
- Solicitud: Emi, 12/11/2026: «Hazlo tú ya… Puedes hacer todo?».
- Cambios: desde la computadora virtual de Emi, sin que ningún valor pasara por la conversación ni por la pantalla: se renovó la llave «MATRIZ panel (GitHub Actions)» en Cloudflare, se comprobó con la API de Cloudflare (activa) y se guardó cifrada en `CLOUDFLARE_API_TOKEN` (GitHub pidió confirmar acceso con el código que envió al correo de Emi). Se creó el token de grano fino «MATRIZ escritura» (solo `lianfixx/MATRIZ`, Contents lectura y escritura, vence el 12/11/2027), se comprobó (escribe en MATRIZ; otro repositorio responde 404) y se guardó en `MATRIZ_ESCRITURA`. Se creó `MATRIZ_RESERVADOS`. `inventario.json` suma el vencimiento del token nuevo. Causa de las fallas anteriores: el formulario de secretos de GitHub exige confirmar acceso y cifrar en el navegador; un envío sin eso no guardaba nada aunque la página no mostraba error.
- Archivos: `inventario.json` y este registro.
- Verificación: «Publicar panel» → aprobado; https://matriz.milla-abogados.workers.dev publicado (versión f75cbd6b, 17 archivos).
- Pendiente: Emi guarda su contraseña en el secreto `PANEL_CLAVE` (es la única que no debe pasar por una IA); agregar el conector en Claude y ChatGPT.

## 2026-11-12 · Matriz 1.0.0: archivo único respaldado en GitHub, Obsidian y Drive

- Agente: Claude Code (sesión en la nube)
- Solicitud: Emi, 12/11/2026: «QUE CON ESTA MATRIZ GENERAL SEA LA ÚNICA QUE DEBA ADJUNTAR A CUALQUIER IA PARA QUE ENTIENDA TODO… DEBE ESTAR RESPALDADA, DOCUMENTADA (Y TODO LO QUE NACE DE ELLA) EN GITHUB, OBSIDIAN Y DRIVE»; respaldo en Drive: «archivo único + copia».
- Cambios: `MATRIZ_GENERAL.md` queda como la puerta única (README, AGENTS, guía de conexión, panel y conector la ponen primero). Google Drive: carpeta privada «Matriz General» (solo Emi) con el documento de Google «Matriz General», `MATRIZ_GENERAL.md` y `MATRIZ-2026-11-12.zip` del repositorio; la revisión del domingo los renueva cuando su sesión tiene Google Drive (las tareas programadas de esta organización no pueden guardar conectores: si no lo tiene, lo dice en su resumen). Revisión semanal: vencimientos desde `inventario.json`, proyectos nuevos (encargo para Muse) y respaldo en Drive. Privacidad: al pasar los nombres de clientes al secreto `MATRIZ_RESERVADOS` (0.8.0), mientras el secreto no exista, un nombre volvió a publicarse en `matriz.json`, una nota de repositorio y la bitácora. Ahora `matriz.config.json` guarda los nombres como huella SHA-256 (`terminos_reservados_huella`, sin el nombre en claro); el generador las aplica a todo lo publicado, también a lo reutilizado de una lectura anterior y a la bitácora acumulada, y el panel rechaza esos nombres al escribir aunque falte el secreto. El historial de git conserva las versiones anteriores (Emi eligió no reescribirlo). Prueba del conector: el archivo único se verifica con y sin `MATRIZ_GENERAL.md` y `fetch` de la Matriz siempre devuelve texto. Documentación al día: README, AGENTS, PANEL, CONECTAR_IA, OBSIDIAN y REVISION_SEMANAL.
- Archivos: `tools/generar.py`, `tools/test_generar.py`, `matriz.config.json`, `worker/index.js`, `worker/prueba.mjs`, `README.md`, `AGENTS.md`, `docs/PANEL.md`, `docs/CONECTAR_IA.md`, `docs/OBSIDIAN.md`, `docs/REVISION_SEMANAL.md` y este registro.
- Verificación: `python3 -m unittest discover -s tools -p 'test_*.py'` → aprobado (15, con regresiones de huellas y de lectura anterior); `node worker/prueba.mjs` → aprobado (48); las 9 líneas publicadas que tenían el nombre quedan tapadas con el filtro nuevo; Drive → los tres archivos subidos, el documento convertido completo y la carpeta solo con permiso de Emi.
- Pendiente: Emi renueva la llave de Cloudflare y guarda `CLOUDFLARE_API_TOKEN`, `PANEL_CLAVE`, `MATRIZ_ESCRITURA` y `MATRIZ_RESERVADOS`; agregar el conector en Claude y ChatGPT; Obsidian en el iPhone.

## 2026-11-12 · Matriz 0.9.1: actualización tras cada edición, reintentos y grafo corregido

- Agente: Claude Code (sesión en la nube)
- Solicitud: Emi, 12/11/2026: «QUE CONECTE A CAMBIOS DIRECTOS CON OBSIDIAN» y «AUDITA A PROFUNDIDAD Y MEJORA, ARREGLA».
- Cambios: «Actualizar la Matriz» corre también al cambiar `tablero/`, `proyectos/` o `EMI.md` (lo que se edita en el panel llega a la Matriz, al panel y a Obsidian en minutos), guarda `MATRIZ_GENERAL.md` (antes se generaba y no se subía), lee los nombres reservados del secreto `MATRIZ_RESERVADOS` y reintenta la subida si `main` cambió. «Integrar tareas programadas» también reintenta. `ia/politica.json`: `MATRIZ_GENERAL.md`, `tablero/` y `proyectos/` quedan exentos del registro en CHANGELOG como los demás archivos que no se editan a mano; su registro es el commit (con `IA-Actor`) y la bitácora. Grafo de Obsidian: `-file:EMI` también ocultaba `estilo-emi` y un `-path:ia` habría ocultado cinco repositorios; ahora usa expresiones exactas y deja fuera `tablero/`, `proyectos/`, `ia/` y `MATRIZ_GENERAL.md` (el tablero ya se ve dentro de cada nota de cerebro).
- Archivos: `.github/workflows/actualizar-matriz.yml`, `.github/workflows/integrar-tareas.yml`, `ia/politica.json`, `.obsidian/graph.json` y este registro.
- Verificación: `python3 ia/test_guard.py` → aprobado (33); `python3 ia/verificar.py reglas` → aprobado; YAML de los cuatro workflows válido; Obsidian real (Linux, bóveda de prueba con un tablero y un proyecto de ejemplo) → el grafo muestra 30 nodos: MATRIZ, 7 cerebros y los 22 repositorios, sin `EMI.md`, tablero ni proyectos.
- Pendiente: si Emi movió o cambió el grafo en su Mac, Obsidian Git puede pedir resolver `graph.json` al traer este cambio (conservar la versión del repositorio).

## 2026-11-12 · Matriz 0.9.0: panel 3D que edita y conector con diez herramientas

- Agente: Claude Code (sesión en la nube)
- Solicitud: Emi, 12/11/2026: «MEJORA EL PANEL, NO ES NADA CLARO, NI SENCILLO Y NO SE PUEDEN HACER CAMBIOS DESDE ÉL, QUE SEA UNA HERRAMIENTA, QUE CONECTE A CAMBIOS DIRECTOS CON OBSIDIAN, QUE TENGA MÉTRICAS PERFECTAS A MI PERFIL… usa three js, 3D… rápido, seguro, limpio». Acceso con «contraseña propia».
- Cambios: panel rehecho. Al centro, la Matriz en 3D (three.js 0.186.1 servido por el propio panel, sin servicios externos; se arma en cada publicación con esbuild y versiones fijas en `tools/three/`, porque la copia minificada tiene constantes matemáticas que el freno de secretos confunde con números de tarjeta): cada cerebro es una esfera del tamaño de su actividad de la semana, se apaga si lleva más de 21 días sin movimiento y late con un anillo si tiene vencidos o tareas fallidas; sus repositorios giran alrededor. Se gira con el dedo o el mouse; al tocar un cerebro la cámara se acerca y se abre su hoja. Las etiquetas no se enciman ni tapan esferas. A la izquierda, «Hoy»: commits de la semana con su curva de 8 semanas, Atención (vencidos, fallas y vencimientos), Pendientes, Pulso por cerebro, quién trabajó en 60 días y «Llevar la Matriz a otra IA». Hoja del cerebro: métricas, pendientes y notas editables, repositorios, tareas y skills. Buscar con ⌘K. En el iPhone la Matriz va arriba, las tarjetas abajo y la hoja sube desde abajo. Edición con contraseña (sesión de 30 días, cookie HttpOnly, Secure y SameSite=Strict; 800 ms de espera tras un intento fallido): agregar, completar, priorizar, fechar, editar y borrar pendientes; escribir y borrar notas; crear proyectos. Cada cambio es un commit en `tablero/<id>.md` o `proyectos/<slug>.md` y llega a Obsidian con la sincronización. El Worker rechaza textos que parecen datos de cliente. Conector MCP: diez herramientas (nuevas: `matriz_general`, `pendientes`, `metricas`) y respuestas de error correctas en casos límite. Encabezados de seguridad: CSP estricta, sin marcos, sin permisos de cámara ni ubicación. Workflow de publicación: Node 24, los secretos solo existen en el paso de publicar y `PANEL_CLAVE`, `MATRIZ_ESCRITURA` y `MATRIZ_RESERVADOS` se copian como secretos del Worker si están guardados.
- Archivos: `panel/index.html`, `panel/app.js`, `panel/espacio.js`, `panel/estilo.css`, `tools/three/` (entrada, package.json y lockfile), `.github/workflows/publicar-panel.yml`, `worker/index.js`, `worker/prueba.mjs`, `wrangler.jsonc`, `tools/panel.py` y este registro.
- Verificación: `node worker/prueba.mjs` → aprobado (45 casos); `python3 -m unittest discover -s tools -p 'test_*.py'` → aprobado (14); prueba de extremo a extremo con el Worker real y GitHub simulado en un iPhone 15 emulado → contraseña mala rechazada, sesión, pendiente nuevo, dato de cliente bloqueado, completar, nota, proyecto y salir correctos, con el Markdown esperado en cada commit; capturas en escritorio 1440×900 e iPhone 15 → sin desborde horizontal ni errores de consola. Safari real no probado.
- Pendiente: la llave de Cloudflare guardada en GitHub ya no es válida (se renovó dos veces y la ventana se cerró antes de copiarla): Emi debe renovarla y guardarla; secretos `PANEL_CLAVE`, `MATRIZ_ESCRITURA` y `MATRIZ_RESERVADOS`; workflows, Drive y documentación (siguiente entrada).

## 2026-11-12 · Matriz 0.8.0: generador auditado, métricas, tablero y archivo único

- Agente: Claude Code (sesión en la nube)
- Solicitud: Emi, 12/11/2026: «AUDITA A PROFUNDIDAD Y MEJORA, ARREGLA» y «que la Matriz General sea la única que deba adjuntar a cualquier IA para que entienda todo; todo nace y sale de ahí».
- Cambios: correcciones de la revisión independiente del código. Lectura de CHANGELOG con fecha en cualquier posición, encabezados `##` y `###`, orden por fecha y campos en negritas. Bitácora acumulativa (nunca borra líneas). Si un repositorio no se puede leer se conservan sus datos anteriores en vez de vaciarlos. Fechas inválidas ya no detienen la actualización y se validan. La visibilidad se confirma con la API de GitHub: lo que no esté confirmado como público se trata como privado. No se siguen enlaces simbólicos. Se detectan notas con el mismo nombre. No se enlazan repositorios externos. El filtro de privacidad tapa más formatos (expedientes cortos, amparos, montos en pesos y MXN, IDs de Drive) y también los textos del inventario; los nombres de clientes ya no se escriben en el repositorio: vienen del secreto `MATRIZ_RESERVADOS`. Las pruebas usan datos ficticios. Nuevo: actividad por semana e IA a partir de los commits (solo conteos), métricas por cerebro (movimiento, días sin movimiento, pendientes, vencidos, tareas fallidas), vencimientos en `inventario.json`, tablero editable por cerebro (`tablero/<id>.md`) y proyectos nuevos (`proyectos/`), y el archivo único `MATRIZ_GENERAL.md`. EMI.md: Herramientas incluye Simular Box y REA.
- Archivos: `tools/generar.py`, `tools/test_generar.py`, `matriz.config.json`, `inventario.json`, `EMI.md` y este registro.
- Verificación: `python3 -m unittest discover -s tools -p 'test_*.py'` → aprobado (14 casos); generación con los repositorios locales → sin nombres de cliente, números de expediente ni IDs de Drive en ningún archivo generado.
- Pendiente: Worker con edición, panel 3D, workflows y respaldo en Drive (siguientes entradas).

## 2026-11-12 · Matriz 0.7.0: filtro de privacidad para todo lo que se publica

- Agente: Claude Code (sesión en la nube)
- Solicitud: Emi, 12/11/2026: «AUDITA A PROFUNDIDAD Y MEJORA, ARREGLA Y DAME VERSIÓN FINAL».
- Cambios: la auditoría encontró que la Matriz copiaba de los `CHANGELOG.md` de repositorios públicos un número de expediente y el nombre de un cliente, y que así llegaban al panel y al conector. `tools/generar.py` ahora pasa todo texto de un repositorio (resumen, títulos, agente y pendientes) por un filtro que tapa números de expediente, números de folio sueltos, correos, teléfonos, CURP, RFC y montos, y sustituye por «[cliente]» los nombres de `terminos_reservados` en `matriz.config.json` (hoy: [cliente; dato retirado el 25/11/2026 por privacidad]). `matriz.json` deja de publicar el campo «cambios». README explica la privacidad y el acceso del token; la guía de Obsidian ya no fija el número de repositorios. El historial de git conserva las versiones anteriores; esos datos ya eran públicos en `Cerebro-Castorena-`.
- Archivos: `tools/generar.py`, `tools/test_generar.py`, `matriz.config.json`, `README.md`, `docs/OBSIDIAN.md` y este registro.
- Verificación: `python3 -m unittest discover -s tools -p 'test_*.py'` → aprobado (incluye una prueba de reservas); generación local con los 22 repositorios → sin el nombre del cliente ni el número de expediente [dato retirado el 25/11/2026 por privacidad] en MATRIZ.md, matriz.json, cerebros/, repos/, contexto/ ni bitacora/.
- Pendiente: integrar los hallazgos de la revisión independiente del código (en curso).

## 2026-11-12 · Matriz 0.6.0: panel publicado y conector MCP para cualquier IA

- Agente: Claude Code (sesión en la nube)
- Solicitud: Emi, 12/11/2026: «haz tú lo de Cloudflare» y «configura de manera perfecta y completa todo el entorno Cloudflare con las skills, GitHub, en el entorno de Claude y que se pueda usar con Muse, ChatGPT etc. Todo auditado».
- Cambios: desde la computadora virtual de Emi (box «main», con su sesión de Google y sus verificaciones en el iPhone) se creó en Cloudflare la llave «MATRIZ panel (GitHub Actions)» (plantilla de Workers, solo su cuenta, sin caducidad, sin permisos de dominios) y se guardaron en este repositorio los secretos `CLOUDFLARE_API_TOKEN` y `CLOUDFLARE_ACCOUNT_ID`; el portapapeles de la computadora virtual se vació y se guardó su estado para conservar las sesiones. El panel quedó en https://matriz.milla-abogados.workers.dev. `worker/index.js` añade al mismo Worker un conector MCP de solo lectura en `/mcp` (Streamable HTTP, respuestas JSON) con siete herramientas: `matriz_resumen`, `cerebro`, `contexto`, `ultimos_cambios`, `reglas_de_emi`, `search` y `fetch`; lee solo lo público del panel. `tools/panel.py` publica también `EMI.md` y usa direcciones completas en `llms.txt`. `worker/prueba.mjs` prueba el conector y corre antes de cada publicación. Guía por IA en `docs/CONECTAR_IA.md`.
- Archivos: `worker/index.js`, `worker/prueba.mjs`, `wrangler.jsonc`, `tools/panel.py`, `.github/workflows/publicar-panel.yml`, `docs/CONECTAR_IA.md`, `docs/PANEL.md`, `README.md`, `AGENTS.md`, `inventario.json` y este registro.
- Verificación: `node worker/prueba.mjs` → aprobado (13 casos); `wrangler deploy --dry-run` → aprobado con el enlace ASSETS; publicación del panel en Cloudflare → aprobada (11 archivos, https://matriz.milla-abogados.workers.dev); conector en producción → ver la entrada siguiente o Actions.
- Pendiente: agregar el conector en claude.ai y en ChatGPT; Obsidian en el iPhone.

## 2026-11-11 · Matriz 0.5.0: todo se actualiza y se retroalimenta solo

- Agente: Claude Code (sesión en la nube)
- Solicitud: Emi, 11/11/2026: «RECUERDA QUE CONTIGO SE DEBE ACTUALIZAR Y RETROALIMENTAR ABSOLUTAMENTE TODO TODO!! SIN QUE HAGA NADA».
- Cambios: la actualización diaria ahora descubre los repositorios de `lianfixx` que no están en ningún cerebro y los muestra en `MATRIZ.md`, en `matriz.json` (`por_clasificar`) y en los avisos del panel; la revisión semanal los clasifica. La revisión semanal suma dos pasos: detectar skills instaladas en Claude cuya copia quedó vieja frente a su repositorio (con encargo listo para Muse) y una retroalimentación de la semana (lo repetido, lo que falló, lo que Emi hizo a mano y cómo automatizarlo, aplicando de una vez lo que toque a la Matriz). `EMI.md` guarda la regla para cualquier IA: todo se registra y se automatiza; a Emi solo se le pide lo que nadie más puede hacer.
- Archivos: `tools/generar.py`, `tools/test_generar.py`, `panel/index.html`, `docs/REVISION_SEMANAL.md`, `EMI.md` y este registro.
- Verificación: `python3 -m unittest discover -s tools -p 'test_*.py'` → aprobado; descubrimiento de repositorios → no ejecutado en esta sesión (el proxy de la sesión no permite listar la cuenta); se comprueba en la corrida de GitHub.
- Pendiente: que el token «MATRIZ lectura» tenga acceso a «All repositories» (solo lectura) para que un repositorio privado nuevo no requiera pasos de Emi; secretos de Cloudflare para publicar el panel.

## 2026-11-11 · registro de la Matriz 0.4.0 (panel web en Cloudflare y dos skills con repositorio)

- Agente: Claude Code (sesión en la nube)
- Solicitud: Emi, 11/11/2026: «1.- Sí» (crear repositorio para las skills sin respaldo) y «vamos con la fase 3» (panel en Cloudflare); dejar el iPhone para el final.
- Cambios: el commit anterior («Matriz 0.4.0…») subió sin su entrada de registro porque un script de documentación falló antes de escribirla y los hooks de git no estaban activos en esta copia; `registro-ia.yml` lo marcó en rojo. Esta entrada lo registra y activa los hooks (`sh ia/instalar.sh`). Contenido de 0.4.0: `panel/index.html` es el panel (inicio con grafo, avisos, lo último y pendientes; una vista por cerebro con repositorios, tareas y skills; buscador; botón para copiar el contexto de un cerebro a cualquier IA; claro y oscuro; adaptado al iPhone). `tools/panel.py` arma `dist/` con el panel, `matriz.json`, `contexto/`, `llms.txt`, `robots.txt` y `_headers` (no indexar). `wrangler.jsonc` y el workflow `publicar-panel.yml` lo suben a Cloudflare Workers después de cada actualización; sin secretos termina en verde sin publicar. `box-simular` y `rea-ingenieria-inversa` se agregan al cerebro Herramientas como privados (sus repositorios están listos para subirse en cuanto existan en GitHub); `video-vox` apunta a su repositorio de origen, `santmun/video-vox`, sin cambios locales que respaldar. Guía en `docs/PANEL.md`; README y AGENTS lo mencionan.
- Archivos: `panel/index.html`, `tools/panel.py`, `wrangler.jsonc`, `.github/workflows/publicar-panel.yml`, `docs/PANEL.md`, `matriz.config.json`, `inventario.json`, `.gitignore` (commit anterior); `README.md`, `AGENTS.md` y este registro (este commit).
- Verificación: `python3 -m unittest discover -s tools -p 'test_*.py'` → aprobado; `python3 tools/panel.py` → 12 archivos; `wrangler deploy --dry-run` (4.154.0) → aprobado; panel en Chromium a 1280 px (claro y oscuro) y en iPhone 15 → sin desbordes ni errores de consola, búsqueda funciona; «Publicar panel» en GitHub → verde sin publicar (faltan los secretos); `registro-ia.yml` del commit anterior → falló por falta de registro, corregido aquí.
- Pendiente: que Emi (o Muse) cree los repositorios `box-simular` y `rea-ingenieria-inversa`, los agregue al token «MATRIZ lectura» y guarde `CLOUDFLARE_API_TOKEN` y `CLOUDFLARE_ACCOUNT_ID`; luego, conector MCP, respaldo a Drive e iPhone.

## 2026-11-11 · Matriz 0.3.0: revisión semanal, tareas programadas, skills instaladas y perfil

- Agente: Claude Code (sesión en la nube)
- Solicitud: Emi, 11/11/2026: «Recuerda todas TODAS las semanas actualizarlo y que tenga toda la información mía etc. Continúa».
- Cambios: `inventario.json` registra las tareas programadas (nombre, cerebro, horario, última corrida; nunca su texto) y las skills instaladas en Claude con su repositorio. El generador las muestra en la portada (activas, las que fallaron, skills sin repositorio y skills sin instalar), en cada cerebro y en los archivos de contexto. `EMI.md` resume quién es Emi y las reglas que valen siempre. `docs/REVISION_SEMANAL.md` define la revisión de cada domingo 20:13 (repositorios nuevos, tareas, skills, salud y vencimiento del token) y la ejecuta una tarea programada de Claude creada hoy. El workflow `integrar-tareas.yml` (copiado de `Cerebro-Castorena-`) pasa a `main` las ramas `claude/…` de las ejecuciones programadas, y «Actualizar la Matriz» se regenera al terminar esa integración y cuando cambia `inventario.json`. Primer informe en `revisiones/2026-11-11.md`.
- Archivos: `inventario.json`, `EMI.md`, `docs/REVISION_SEMANAL.md`, `revisiones/2026-11-11.md`, `.github/workflows/integrar-tareas.yml`, `.github/workflows/actualizar-matriz.yml`, `.obsidian/graph.json`, `tools/generar.py`, `tools/test_generar.py`, `README.md`, `AGENTS.md` y este registro.
- Verificación: `python3 -m unittest discover -s tools -p 'test_*.py'` → aprobado; `python3 ia/test_guard.py` → aprobado; YAML de los workflows y de `Repositorios.base` → válido; corrida en GitHub → ver Actions.
- Pendiente: primera revisión automática el domingo 15/11/2026; decidir si `video-vox`, `box-simular` y `rea-ingenieria-inversa` tendrán repositorio; panel en Cloudflare, conector MCP y respaldo a Drive.

## 2026-11-11 · Matriz 0.2.0: bóveda de Obsidian lista para la Mac y el iPhone

- Agente: Claude Code (sesión en la nube)
- Solicitud: Emi, 11/11/2026: «por favor», a la propuesta de preparar la Fase 2 (abrir la Matriz como grafo en Obsidian en la Mac). Antes confirmó Obsidian también en el iPhone.
- Cambios: el repositorio queda como bóveda de Obsidian configurada. `.obsidian/` trae el grafo (filtrado a Matriz → cerebros → repositorios, Matriz en naranja y cerebros en morado), la apariencia con el fragmento `matriz.css`, las carpetas ocultas `ia/` y `tools/`, la carpeta de notas nuevas `notas/` y los ajustes del complemento Git (traer al abrir y cada 10 minutos, nunca subir). `Repositorios.base` muestra los 20 repositorios en tres vistas. El generador escribe propiedades de Obsidian en cada nota (tipo, cerebro, visibilidad, último cambio, skills, última IA, pendiente), nombra las notas de cerebro con su nombre visible, pone el aviso de «generado» como propiedad y deja de enlazar repositorios desde la portada para que el grafo conserve su jerarquía. `notas/` queda fuera de git. Guía paso a paso en `docs/OBSIDIAN.md`.
- Archivos: `tools/generar.py`, `tools/test_generar.py`, `.obsidian/app.json`, `.obsidian/appearance.json`, `.obsidian/graph.json`, `.obsidian/snippets/matriz.css`, `.obsidian/plugins/obsidian-git/data.json`, `Repositorios.base`, `notas/LEEME.md`, `docs/OBSIDIAN.md`, `.gitignore`, `README.md`, `AGENTS.md` y este registro.
- Verificación: `python3 -m unittest discover -s tools -p 'test_*.py'` → aprobado; `python3 ia/test_guard.py` → aprobado; la bóveda abierta en Obsidian 1.15.0 para Linux (sin cuenta, en la sesión) → 47 notas, sin enlaces rotos salvo los de carpetas en `README.md`, grafo con la jerarquía esperada, `Repositorios.base` sin errores con sus 20 filas, propiedades ocultas y fragmento CSS activo; Mac, iPhone y Obsidian Sync → no ejecutado (no hay acceso desde la sesión).
- Pendiente: que Emi siga `docs/OBSIDIAN.md` en su Mac y contrate Obsidian Sync para el iPhone; fases siguientes: panel en Cloudflare, conector MCP, revisión semanal (con aviso de vencimiento del token el 9/02/2027) y respaldo a Drive.

## 2026-11-11 · diagnóstico del secreto MATRIZ_TOKEN

- Agente: Claude Code (sesión en la nube)
- Solicitud: Emi, 11/11/2026: publicar la Matriz. Corrección propia: tras la entrada anterior GitHub sigue respondiendo «Authentication failed» al leer los ocho privados.
- Cambios: el generador quita espacios y saltos de línea del token y, al clonar, informa si el secreto existe, su forma y su longitud, sin mostrarlo.
- Archivos: `tools/generar.py` y este registro.
- Verificación: `python3 -m unittest discover -s tools -p 'test_*.py'` → aprobado; corrida en GitHub → ver Actions.
- Pendiente: si el secreto no es válido, volver a generarlo y guardarlo.

## 2026-11-11 · corrección: lectura de privados y dos corridas seguidas

- Agente: Claude Code (sesión en la nube)
- Solicitud: Emi, 11/11/2026: publicar la Matriz tras crear el repositorio y el secreto `MATRIZ_TOKEN` (hecho por Muse). Corrección propia al revisar las primeras corridas.
- Cambios: la primera corrida en GitHub leyó 12 de 20 repositorios aunque el secreto existía: el `git clone` se ejecutaba dentro de la copia de trabajo y heredaba la cabecera de credenciales de `actions/checkout`. Ahora clona desde la carpeta temporal, anula esa cabecera e informa el motivo si un repositorio no se puede leer. Una segunda corrida simultánea falló al subir (`fetch first`): el workflow ahora parte de lo último de `main` y hace `pull --rebase` antes de subir.
- Archivos: `tools/generar.py`, `.github/workflows/actualizar-matriz.yml` y este registro.
- Verificación: `python3 -m unittest discover -s tools -p 'test_*.py'` → aprobado; `python3 ia/test_guard.py` → aprobado; corrida del workflow en GitHub → ver la entrada siguiente o el estado en Actions.
- Pendiente: Obsidian en la Mac, panel en Cloudflare, conector MCP, revisión semanal (con aviso de vencimiento del token el 9/02/2027) y respaldo a Drive.

## 2026-11-11 · Matriz General 0.1.0: índice de cerebros, repositorios y skills

- Agente: Claude Code (sesión en la nube)
- Solicitud: Emi, 11/11/2026, en una sesión de Claude Code aparte: una Matriz General dividida en Cerebros, complementada con GitHub y Obsidian, que cualquier IA pueda leer y continuar. Confirmó: Notion fuera, repositorio público por ahora, siete cerebros y dejar los demás repositorios como están.
- Cambios: repositorio nuevo. `matriz.config.json` define siete cerebros (Castorena, MILLA ABOGADOS, Acción Tlalnepantla, Contenido y video, Estudio, Productos, Herramientas) y asigna los 20 repositorios. `tools/generar.py` lee cada repositorio y escribe `MATRIZ.md`, `matriz.json`, `cerebros/`, `repos/`, `contexto/` y `bitacora/`. De los privados solo publica nombre, cerebro y fecha. El workflow `actualizar-matriz.yml` lo corre cada día. Protocolo común 1.1.0 copiado de `lianfixx/Escritos-juridicos-CASTORENA`; la política exime del registro a los archivos generados y exige las pruebas del generador.
- Archivos: todo el repositorio (versión inicial).
- Verificación: `python3 -m unittest discover -s tools -p 'test_*.py'` → aprobado; `python3 ia/test_guard.py` → aprobado; `python3 ia/verificar.py reglas --check` → aprobado; `python3 tools/generar.py --repos-dir <clones>` → 20 repositorios, 16 leídos; workflow `actualizar-matriz.yml` → no ejecutado (el repositorio aún no existe en GitHub).
- Pendiente: que Emi cree el repositorio `lianfixx/MATRIZ` en GitHub para poder publicar; guardar el secreto `MATRIZ_TOKEN` para leer `INDEP`, `estilo-emi`, `selector-modelos` y `maestria-alta-direccion`; fases siguientes: Obsidian en la Mac, panel en Cloudflare, conector MCP, revisión semanal y respaldo a Drive.

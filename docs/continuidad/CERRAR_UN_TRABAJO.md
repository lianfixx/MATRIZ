# Cerrar un trabajo o proyecto con una sola instrucción

La instrucción es una sola, en una sesión de Claude Code con acceso a tu GitHub (ahí viven tus rutinas):

> **Cierra el trabajo «NOMBRE» siguiendo `docs/continuidad/CERRAR_UN_TRABAJO.md` de la Matriz. Primero en seco.**

Con eso la IA hace todo el recorrido. Tú solo intervienes dos veces: para decir sí a la lista y para los pocos pasos que solo tú puedes hacer.

## Cuatro destinos, sin excepción

Cada cosa del trabajo termina en uno de cuatro lugares.

| Destino | Qué va aquí | Ejemplos |
|---|---|---|
| **Conservar** | El método y lo que aprendiste, sin datos del cliente | Formas de auditar un escrito, plantillas, guías de estudio, tu voz |
| **Entregar** | Lo que es del despacho, del cliente o de la organización | Expedientes, controles, documentos de trabajo, datos de registro |
| **Archivar** | El historial que conviene guardar sin que siga vivo | Repositorios en solo lectura, entregas ya enviadas |
| **Borrar** | Lo que solo existía para operar | Rutinas, monitores, carpetas temporales, llaves, borradores |

Regla de prudencia: en la duda entre borrar y archivar, se archiva. En la duda entre archivar y entregar, se te pregunta.

## El recorrido

**1. En seco.** La IA lee la ficha de cierre del trabajo (`cierres/<trabajo>.cierre.json`) y la compara con la realidad: rutinas, repositorios, flujos, carpetas, etiquetas, monitores y skills. Te muestra la lista por grupos, con el destino propuesto de cada cosa y lo que encontró que no estaba anotado. No cambia nada.

**2. Rescate.** Antes de tocar nada, pasa al núcleo jurídico lo aprendido que todavía viva solo en el repositorio del trabajo. Sin nombres ni expedientes.

**3. Tu sí.** Apruebas por grupo. Un borrado que no se puede deshacer necesita tu sí con palabras, nombrando lo que se borra.

**4. Ejecución, en este orden.**

1. **Apagar lo que corre.** Pausar rutinas y flujos del trabajo. Se borran después, cuando compruebes que nada hizo falta.
2. **Cortar accesos.** Desconectar el correo y las cuentas del trabajo. Revocar las llaves y los topes que solo servían ahí.
3. **Entregar.** Lo que es del despacho o del cliente se entrega como el despacho indique.
4. **Proteger.** Un repositorio público con información del trabajo pasa a privado antes de cualquier otra cosa.
5. **Archivar.** Los repositorios del trabajo quedan en solo lectura. No se borran.
6. **Borrar.** Solo lo aprobado: carpetas temporales, monitores, borradores, copias.
7. **Limpiar la IA.** Desinstalar las skills del trabajo, archivar sus secciones en `estilo-emi` (con tu aprobación) y quitar de la memoria de tus IA lo que hable de ese trabajo.
8. **Matriz.** El cerebro pasa a «cerrado» en `matriz.config.json` y sus tareas salen de `inventario.json`.

**5. Acta.** La IA comprueba que nada corre ni envía, y deja el acta de cierre en el `CHANGELOG.md` con la línea `Agente:`: qué se conservó, qué se entregó, qué se archivó, qué se borró y qué quedó pendiente de ti.

## Qué puede hacer la IA y qué no

| Paso | Quién |
|---|---|
| Listar todo y proponer destinos | IA, sin pedir permiso |
| Pausar y borrar rutinas | IA en Claude Code, con tu sí. Desde la app de Claude solo se pueden leer. |
| Archivar repositorios, apagar flujos, quitar secretos | IA con tu sí |
| Mandar a la papelera correos y carpetas tuyas | IA con tu sí. De Drive solo puede mover lo que ella misma creó; lo demás lo haces tú. |
| Borrar para siempre | IA solo con tu sí en palabras, nombrando lo borrado |
| Desinstalar skills y desconectar conectores | Tú, en los ajustes de tu IA |
| Cerrar un espacio de API, cambiar pagos o llaves | Tú. La IA deja el encargo listo. |
| Cerrar la cuenta de correo del trabajo | El despacho. No es tuya. |
| Avisar a alguien de tu salida | Tú. La IA no envía nada por su cuenta. |

## Lo que una IA nunca hace en un cierre

- Borrar información del despacho o de un cliente sin que tú lo nombres. Puede ser de ellos y puede haber obligación de conservarla o devolverla; eso lo decides tú con el despacho.
- Hacer público un repositorio, forzar el historial o borrar ramas remotas.
- Cambiar la seguridad de tus cuentas.
- Dar un cierre por hecho sin haberlo comprobado.

## Para que un día sea de verdad un clic

Faltan dos piezas, ambas pequeñas:

1. Que la revisión semanal de la Matriz compare cada ficha de cierre con tus rutinas y repositorios reales, y te avise de lo que no esté anotado.
2. Un botón «Cerrar trabajo» en el panel de la Matriz que deje el encargo escrito para la IA. El botón no borra nada: solo dispara el recorrido en seco.

Ninguna de las dos se ha construido. Esperan tu decisión.

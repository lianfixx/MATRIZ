# Mapa de skills jurídicas · qué se va contigo y qué se queda en cada trabajo

Fecha de corte: 10 de diciembre de 2026. Hecho leyendo completas las diez skills (archivo por archivo) y la Matriz General del mismo día.

La idea central es una sola. Cada skill tiene dos capas mezcladas:

- **Método.** Cómo se hace el trabajo. Es tuyo y sirve en cualquier despacho, proyecto o IA.
- **Datos del trabajo.** Para quién se hace, con qué cuentas, a qué horas y sobre qué expedientes. Pertenecen a ese trabajo y se cierran con él.

Hoy las dos capas viven juntas dentro de cada skill. Este mapa las separa.

## 1. Skill por skill

| Skill | Cerebro y repositorio | Método que se va contigo | Datos que son de ese trabajo |
|---|---|---|---|
| `escritos-juridicos-castorena` | Castorena · `Escritos-juridicos-CASTORENA` (público) | Ficha de hechos antes de redactar. Auditoría en orden fijo (competencia, personalidad, plazo, hechos, normas, petitorios, anexos, estilo). Fuentes verificadas en su origen. Registro de aprendizajes. | El estilo de la firma y las correcciones de sus licenciados. |
| `dof-castorena` | Castorena · `dof-juridico-monitor` (público) y `dof-trabajo` (privado) | Monitoreo de una fuente oficial (universo, lectura íntegra, selección, verificación, compuertas). Estados ÍNTEGRO, PARCIAL, PENDIENTE, INACCESIBLE. Protocolo de desbloqueo. Guía de estudio en siete secciones. Método para leer criterios del SJF. Auditoría literal y revisor de estilo. Correo de un solo envío. Relevo entre API y suscripción. Núcleo neutral de proveedor. | Destinatario, prioridades de la firma dentro de la escala de relevancia, saludo y despedida del correo, horarios, rutinas, espacio de API, carpeta en la computadora virtual, monitor de respaldo, correos ya enviados. |
| `indep` | Castorena · `INDEP` (privado) | Protocolo de verificación documental (huella SHA-256, lectura completa, entregas que no se sobrescriben, reserva antes de escribir, estados de correo de un solo envío). Cotejo íntegro de boletines. | Todo el control de expedientes, sus folios, la carpeta de Drive, la rutina horaria y las referencias con nombres reales. |
| `matriz-castorena` | Castorena · `Cerebro-Castorena-` (público) | El patrón «cerebro» (catálogo, historial, huellas, cierre diario, adaptadores para varias IA). | Las siete familias de datos del despacho, su carpeta de Drive y el cierre diario. |
| `correo-castorena` | Castorena · sin repositorio propio | Higiene de un correo de trabajo (leer, buscar, resumir, etiquetar y dejar borradores gastando poco; nunca enviar sin tu sí). | La cuenta del despacho y su conector. La cuenta es de la firma. |
| `milla-asesoria-juridica` | MILLA ABOGADOS · `ASESORIAS-JURIDICAS-` (público) | Todo. Es tuya, con licencia propia. Asunto de cliente guiado por etapas (00 a 11, con cierre y aprendizaje), estados de cada hecho, plantillas P01 a P13, privacidad y 35 casos de evaluación. | Solo el archivo de configuración del despacho que la usa. Los expedientes nunca viven en el repositorio. |
| `accion-tlalnepantla` | Acción Tlalnepantla · `ACCION-TLALNEPANTLA-` (público) | Método con evidencia primero. Escalera de estados (propuesto, solicitado, autorizado, confirmado, publicado, realizado, cerrado con evidencia). Ficha maestra de evento. Especificación de formularios con privacidad. Reglas políticas (no atribuir respaldo ni afiliación sin evidencia). | Identidad de la organización, comisiones, sitio, historia y sus datos de registro. |
| `estilo-emi` | Herramientas · `estilo-emi` (privado) | Todo. Es tu voz por persona y canal, con instrucciones para varias IA y protocolo de cambios que solo tú apruebas. | Las reglas para tus jefes de un despacho concreto y la sección de su correo profesional. Se archivan al salir; no se borran sin tu aprobación. |
| `selector-de-modelo` | Herramientas · `selector-modelos` (privado) | Todo. Elige modelo y esfuerzo por tarea. | Nada. |
| `mes-continuidad` | Productos · `mes.` (público) | El protocolo para pasar trabajo entre IA (sesión, petición, entrega, huellas, verificación). De aquí salió la carpeta `ia/` de todos tus repositorios. | Lo propio de la aplicación Mes. |

Fuera de las diez, en la Matriz vive `api-relevo` (pasar cualquier proyecto a la API con relevo de la suscripción). También es método y también se va contigo.

No hay ninguna otra skill jurídica tuya instalada. Las de nombre `legal:` y `litigation-legal:` son paquetes genéricos de terceros, pensados para otro país; no forman parte de tu sistema.

## 2. El núcleo jurídico (lo que sirve en cualquier trabajo)

Trece métodos ya probados. Cada uno dice de dónde sale hoy. Ya están escritos completos en [`skills/nucleo-juridico/`](../../skills/nucleo-juridico/SKILL.md).

1. **Escrito auditado.** Ficha de hechos, auditoría en orden fijo y registro de aprendizajes. Origen: `escritos-juridicos-castorena`.
2. **Documento verificado.** Huella, lectura completa, entrega que no se sobrescribe. Origen: `indep`.
3. **Fuente oficial monitoreada.** Universo, lectura íntegra, selección, verificación y compuertas. Nunca presentar lo parcial como definitivo. Origen: `dof-castorena`.
4. **Escala de relevancia.** Alta, media, baja o ninguna; en la duda, el nivel más alto. Las prioridades se cargan por trabajo. Origen: `dof-castorena`.
5. **Guía de estudio en siete secciones.** De qué se trata, qué cambió, fundamento, cómo opera, por qué importa, dónde está la discusión, para dominarlo. Origen: `dof-castorena`.
6. **Lectura de criterios.** Cómo leer una tesis o jurisprudencia y qué obliga. Origen: `dof-castorena` (guía del SJF).
7. **Correo de un solo envío.** Revisión de duplicados y estado «envío incierto» antes de reintentar. Origen: `dof-castorena` e `indep`.
8. **Correo de trabajo limpio.** Leer, resumir, etiquetar y dejar borradores. Origen: `correo-castorena`.
9. **Cerebro del trabajo.** Catálogo, historial, huellas y cierre diario. Origen: `matriz-castorena`.
10. **Asunto de cliente guiado.** Etapas, estados de hecho, plantillas, honorarios y privacidad. Origen: `milla-asesoria-juridica`.
11. **Acción pública con evidencia.** Escalera de estados y ficha maestra. Origen: `accion-tlalnepantla`.
12. **Relevo entre IA.** Petición, entrega y registro con la línea `Agente:`. Origen: `mes-continuidad` y la carpeta `ia/`.
13. **API con relevo.** Lo repetitivo corre por API y la suscripción solo entra si falla. Origen: `api-relevo`.

Además viajan siempre contigo tu voz (`estilo-emi`) y el selector de modelo.

## 3. Tus tres ejemplos

**Encontrar trabajo, o el trabajo siguiente.**
- `estilo-emi` ya tiene reglas para reclutadores y postulaciones.
- El núcleo jurídico es tu forma de trabajar y se instala en el despacho nuevo con una ficha de trabajo (ver `ABRIR_UN_TRABAJO.md`).
- Lo que puedes enseñar es método, nunca expedientes. Tus repositorios públicos de método sirven de muestra solo después de confirmar que no llevan datos de un despacho.

**Proyectos propios.**
- `milla-asesoria-juridica` ya es independiente de cualquier empleador y es tuya.
- Su archivo `configuracion.ejemplo.json` es el modelo de ficha para todo lo demás.

**Política.**
- El método de `accion-tlalnepantla` sirve para cualquier organización o campaña cambiando la ficha de identidad.
- La escala de relevancia del monitor ya contempla lo político y social.

## 4. Lo que falta para que todo esto sea automático

1. ~~Un núcleo jurídico sin el nombre de ningún despacho.~~ Hecho el 11 de diciembre de 2026: `skills/nucleo-juridico/`, con una ficha de datos por trabajo (la de Castorena es privada y va en un repositorio privado).
2. Una **ficha de cierre por trabajo** que se llena desde el primer día (ver `CERRAR_UN_TRABAJO.md`). Hoy solo existe la de Castorena, hecha hacia atrás en `cierres/castorena.cierre.json`.
3. Que la revisión semanal de la Matriz compare cada ficha de cierre con la realidad, para que nunca se desactualice.

## 5. Límites de esta lectura

- Leí completas las skills instaladas, que son copia de la carpeta de skill de cada repositorio. No abrí el código completo de cada repositorio; sí la Matriz.
- De `dof-castorena` leí los encabezados de sus programas, no cada línea de código.
- Lo que cada skill dice de carpetas, monitores y cuentas lo tomé de la skill; no entré a comprobarlo a cada servicio, salvo donde la ficha de cierre lo indica.

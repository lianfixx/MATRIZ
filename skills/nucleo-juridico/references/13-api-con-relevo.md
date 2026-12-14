# Método 13 · API con relevo

Origen: skill `api-relevo`, que vive completa en esta misma Matriz, en [`skills/api-relevo/`](../../api-relevo/SKILL.md). Ese es el método vivo, con sus plantillas y programas. Este archivo lo resume para que el núcleo esté entero y dice qué datos pone cada trabajo.

Regla de Emi (25 de noviembre de 2026): lo repetitivo corre por API para ahorrar la suscripción. La suscripción solo entra si la API falló: repara la causa de fondo, hace el trabajo de ese día y deja la API lista para la siguiente vez. Toda mejora queda en las dos vías y sincronizada.

## Cuándo se usa

- Al pedir «pasa esto a la API», «ahorra suscripción», «qué puede correr por API», «mide costos» o «por qué falló la API».
- Cuando un trabajo nuevo va a automatizar algo.
- En la revisión semanal, para proponer qué tarea mover y reportar costos.
- En una tarea de relevo, para reparar una falla de la API.

## El método por pasos

### Paso 1. Entender el proyecto sin suponer

1. La Matriz primero: cerebro, repositorios, tareas programadas, skills, pendientes y reglas.
2. En el repositorio: `AGENTS.md`, las reglas, el protocolo, su skill, sus flujos automáticos y su registro.
3. Las tareas programadas, todas: horario, última corrida, qué lee, qué escribe, qué herramientas usa y qué decide cada una.
4. Se escribe la ficha de análisis del proyecto. Sin ficha no se diseña nada.

### Paso 2. Clasificar cada paso

| Clase | Cuándo | Dónde corre | Costo |
|---|---|---|---|
| **D · Determinista** | Comparar, contar, descargar, validar, sincronizar, sacar huellas. No requiere juicio. | Programa en un flujo automático | Cero |
| **A · API** | Leer, clasificar, resumir o redactar con entradas que el código puede reunir y salidas que el código puede comprobar. | Programa con la llave de la API | Créditos de API, con tope |
| **S · Suscripción** | Necesita conectores, navegador, una computadora, juicio jurídico final o algo que se envía a terceros. | Tarea programada de la IA | Suscripción |
| **R · Relevo** | Siempre que haya A: la suscripción entra solo si A falló. | Tarea programada que primero comprueba y termina en una línea | Casi cero si A cumplió |

Primero se intenta D; lo que queda, A; S solo por las razones de la tabla. Si una parte S tiene dentro una parte D o A, se separa: detectar si hay algo nuevo es D aunque procesarlo sea S.

### Paso 3. Elegir modelo y modo

El más barato para clasificar y extraer, uno medio para leer y redactar con criterio, el mejor solo para síntesis difíciles o para reparar código en el relevo. Lote cuando no corre prisa y caché cuando la instrucción se repite. El costo por corrida y por mes se estima antes de construir y se anota en la ficha. La tabla vigente de modelos y precios está en la skill de origen.

### Paso 4. Construir con el patrón común

1. **Programa de la vía API.** Reúne la entrada con código, pide salida estructurada, comprueba con código cada respuesta y escribe el estado. El modelo nunca decide qué se cubre: lo decide el código.
2. **Estado por corrida.** Fecha, estado (`ok`, `sin_novedades`, `parcial` o `fallo`), motivo, modelo, tokens de entrada y salida, costo, si fue en lote, corrida y versión. `ok` y `sin_novedades` significan que la suscripción no tiene que entrar.
3. **Flujo automático** que nunca rompe lo demás: tope de minutos, llave en secreto, solo conteos y costo en el registro, salida a un repositorio privado si hay datos.
4. **Lanzador** cuando hay hora límite, porque el reloj de GitHub dispara tarde o no dispara.
5. **Tarea de relevo.** Primero comprueba el estado del día y termina en una línea si está bien. Si no, diagnostica con datos, repara la causa de fondo, prueba, registra, relanza la API y confirma. Si la falla no es de código (llave, tope, pago), hace el trabajo del día y le dice al usuario qué hacer.
6. **Topes** por corrida en el programa y por mes en el espacio de la API.
7. **Registro y sincronía.** El programa, la tarea de relevo y la documentación cambian juntos.

### Paso 5. Privacidad antes de enviar nada a la API

- A la API solo va lo necesario para la tarea. Datos de clientes y expedientes solo con autorización expresa del usuario para ese proyecto, anotada en su registro.
- Nada de la salida va a un repositorio público si contiene datos de clientes. El material de trabajo va a un repositorio privado.
- En los registros públicos de las corridas, solo conteos y costos.

### Paso 6. Medir y sincronizar

Cada corrida deja su costo en su estado y un programa los junta por mes y por origen. Si cambia el procedimiento en una vía, cambia en la otra en el mismo trabajo. Antes de cerrar se compara el texto de la tarea de relevo con el programa y la documentación: mismos archivos, mismos estados, mismas condiciones de entrada.

### Paso 7. Proponer mejoras

Qué tarea S podría pasar a D o A y cuánto ahorraría, qué tarea A cuesta de más, qué falló y si el relevo dejó la API lista. Solo se propone; el usuario decide.

## Reglas y frenos

- No cambiar la visibilidad de repositorios, no reescribir historial, no forzar subidas ni saltarse los hooks.
- No crear ni revocar llaves, no subir topes ni comprar crédito. Guardar una llave es paso del usuario.
- No enviar correos a terceros.
- Una tarea sin nadie mirando no hace commits en varios repositorios ni envía correos: el aviso al usuario es el resumen de la propia tarea.
- Con otro proveedor de IA el contrato del estado no cambia, la llave nunca va en el código ni en el chat y la privacidad es la misma.

### Señales de mal diseño

- La suscripción entra seguido: la API falla por algo que el código podría evitar.
- El costo crece sin que crezca el trabajo: falta caché, se relee lo ya leído o el modelo es más caro de lo necesario.
- La tarea de relevo hace más que comprobar en un día normal: su primer paso no es lo bastante corto.

## Formatos y plantillas

Viven en la skill de origen: ficha de análisis (`skills/api-relevo/references/analisis.md`), patrón (`references/patron.md`), modelos y costos (`references/modelos-y-costos.md`), otras IA (`references/otras-ia.md`), y las plantillas de flujo y de tarea de relevo (`plantillas/`).

## Qué se verifica antes de entregar

- Cada paso tiene su clase y la razón.
- El programa comprueba con código lo que devuelve la API.
- Hay prueba del caso de éxito y del caso de falla.
- Topes puestos por corrida y por mes.
- La tarea de relevo y el programa dicen lo mismo.
- Ningún dato de cliente llega a un repositorio público ni a un registro público.
- El cambio quedó registrado con la línea `Agente:`.

## Lo que se apaga al cerrar un trabajo

Flujos automáticos, lanzadores, tareas de relevo, la llave guardada en el repositorio del trabajo y el espacio de la API con su tope. Todo eso va en la ficha de cierre del trabajo, no aquí.

## Campos de la ficha que usa este método

- `automatizaciones_permitidas` · qué puede correr solo en este trabajo y qué no.
- `api.espacio` · nombre del espacio de la API del trabajo y su tope mensual.
- `api.llave_en` · en qué repositorio está guardada la llave como secreto. Nunca la llave.
- `api.tareas` · por cada tarea: clase, programa, flujo, lanzador si lo hay, tarea de relevo, horario y costo estimado.
- `api.autorizacion_de_datos` · si el usuario autorizó enviar datos de clientes a la API en este trabajo, con fecha y dónde quedó anotado.
- `api.repositorio_de_salida` · repositorio privado donde cae el material de trabajo.
- `trabajo.repositorio` y `trabajo.repositorio_privado` · dónde vive lo público y lo privado.

# Pausar un trabajo, reactivarlo o pasarlo al siguiente

Pausar no es cerrar. Nada se borra, nada se entrega y nada cambia de dueño: solo deja de correr y de gastar. Las skills se quedan completas, con su historial, para seguir mejorándolas cuando vuelvan a hacer falta.

| Quieres | Dile a tu IA |
|---|---|
| Pausar | «Pausa el trabajo NOMBRE siguiendo `docs/continuidad/PAUSAR_UN_TRABAJO.md`» |
| Reactivar | «Reactiva el trabajo NOMBRE» |
| Pasar lo pausado a un trabajo nuevo | «Pasa lo pausado de NOMBRE al trabajo NUEVO» |
| Cerrarlo de verdad | `CERRAR_UN_TRABAJO.md` |

## El interruptor

La pausa vive en un solo lugar: el bloque `pausa` del cerebro en `matriz.config.json`. Lo leen el lanzador (no lanza esas tareas) y el vigilante (no las revisa, no las repara y no avisa por ellas).

```json
"pausa": {"desde": "AAAA-MM-DD", "detalle": "qué quedó en pausa", "piezas": ["id de tarea o chequeo"], "areas": ["área del vigilante"]}
```

## Pausar, en este orden

1. **Tareas programadas de Claude.** Apagarlas (`enabled: false`). Guardan su texto, su horario y su historial.
2. **Flujos de GitHub.** Desactivarlos desde Actions o por la API (`PUT …/actions/workflows/<archivo>/disable`). El archivo no se toca.
3. **Interruptor de la Matriz.** Agregar `pausa` al cerebro.
4. **Candado del repositorio.** En INDEP, `CONFIGURACION.json` → participantes en «pausado». En el Cerebro, `ESTADO.json` → `executor_current: null`. Así ninguna IA trabaja aunque alguien encienda la tarea por error.
5. **Skill.** Bloque «Estado» al inicio de su `SKILL.md`: en pausa, desde cuándo y qué no hacer.
6. **Puentes y conectores propios.** Un puente de correo o de datos que solo servía a ese trabajo se despublica sin borrarlo (en un Worker, `workers_dev = false` y volver a desplegar). Se comprueba que su dirección ya no responde y que los demás siguen bien.
7. **Ficha e inventario.** `cierres/<trabajo>.cierre.json` e `inventario.json` al día, y entrada en `CHANGELOG.md`.

Las llaves y los topes de la API no se tocan: sin corridas no gastan.

## Reactivar

Los mismos siete pasos al revés, empezando por el candado y terminando con las tareas programadas. Antes de encender, comprobar el hueco: qué boletines, tablas o fechas pasaron durante la pausa. Lo que no se vigiló se dice como tal; nunca se presenta como revisado.

## Pasarlo a un trabajo nuevo

La skill no se hace de nuevo: cambia de nombre y de datos.

1. **Etiqueta de salida.** Guardar el punto exacto del trabajo anterior con una etiqueta de git, por ejemplo `antes-de-NUEVO`.
2. **Nombre.** Cambiar `name` y `description` en el `SKILL.md`, la carpeta de la skill y sus puentes. La skill con el nombre nuevo se guarda en Claude y la anterior se quita.
3. **Datos.** Hacer la ficha del trabajo nuevo con `ABRIR_UN_TRABAJO.md` y cambiar destinatario, materias, tribunales, formatos y horarios. Los expedientes, clientes y documentos del trabajo anterior no pasan: se quedan en su repositorio.
4. **Método.** Lo aprendido que sirva en cualquier lugar ya está en `skills/nucleo-juridico/`; si falta algo, se agrega ahí sin nombres.
5. **Repositorio.** Uno nuevo y privado para el trabajo nuevo. No se reutiliza el del trabajo anterior, porque su historial conserva los datos.
6. **Encender** de una en una, con una prueba de cada una.

| Skill en pausa | En qué se convierte |
|---|---|
| `indep` | Control de expedientes con boletines y visitas |
| `matriz-castorena` | Cerebro documental del despacho nuevo |
| `panel-firma` | Panel de asuntos del despacho nuevo |
| `correo-castorena` | Correo del trabajo nuevo |
| `escritos-juridicos-castorena` | No corre sola ni gasta; sigue disponible y cambia de estilo con los modelos del lugar nuevo |
| `dof-castorena` | Sigue activa, desde el 28/12/2026 solo para Emi. Para volver a escribirle a alguien se agrega `destinatario` y se ajustan las materias |

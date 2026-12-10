# Cambiar de IA (por ejemplo, pasar a ChatGPT)

La instrucción es una sola:

> **Lee `MATRIZ_GENERAL.md` de `lianfixx/MATRIZ` y continúa el trabajo del cerebro «NOMBRE» con sus reglas.**

## Lo que ya viaja sin hacer nada

| Pieza | Dónde está | Por qué viaja |
|---|---|---|
| El mapa completo | `MATRIZ_GENERAL.md`, el panel y el conector de la Matriz | Es un solo archivo que cualquier IA puede leer. Cómo conectarlo está en `docs/CONECTAR_IA.md`. |
| Las reglas | `AGENTS.md`, `CLAUDE.md`, `GEMINI.md` e `ia/` en cada repositorio | Son texto en GitHub, no dependen de una IA. |
| Las skills | Carpeta de skill de cada repositorio | Son archivos Markdown. Otra IA las lee como instrucciones del proyecto. |
| El historial | `CHANGELOG.md` con la línea `Agente:` | Dice quién hizo qué, con qué IA. |
| El relevo de un encargo | `ia/plantillas/PETICION.md` y `ENTREGA.md` | Una IA entrega y otra recibe con huellas. |
| Tu voz | `estilo-emi` | Ya trae instrucciones para varias IA. |
| El monitor del DOF | Núcleo neutral de proveedor | Su lógica no depende de un modelo. |

## Lo que no viaja y hay que rehacer

| Pieza | Por qué no viaja | Qué hacer |
|---|---|---|
| Rutinas programadas de Claude | Viven en tu cuenta de Claude | Recrearlas en la IA nueva o dejarlas como flujos de GitHub. El monitor del DOF ya guarda sus instrucciones en `prompts/tareas`; en los demás hay que guardarlas en el repositorio antes de cambiar. |
| Skills instaladas en Claude | La instalación es de la cuenta | Cargar la carpeta de skill en la IA nueva desde el repositorio. |
| Conectores (Gmail, Drive, Notion, Matriz) | Cada IA tiene los suyos | Conectarlos de nuevo. Los inicios de sesión son tuyos. |
| Memoria de las conversaciones | Es de cada IA | No importa: tu regla es que la verdad está en GitHub. Lo que solo esté en memoria debe pasarse al repositorio antes de cambiar. |
| Flujos por API | Usan la llave de un proveedor | Cambiar el proveedor en el flujo. El método de `api-relevo` ya contempla otras IA. |

## Lista de salida de una IA

1. Pedirle a la IA actual que escriba en cada repositorio lo que solo sepa por memoria.
2. Confirmar que cada rutina tiene su instrucción guardada en el repositorio.
3. Anotar en la ficha de cierre del trabajo las rutinas que quedan en la cuenta anterior.
4. Apagar esas rutinas cuando la IA nueva ya haya corrido bien una vez. No antes.

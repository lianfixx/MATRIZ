# Abrir un trabajo o proyecto nuevo

Sirve para un empleo nuevo, un proyecto propio o un espacio político. La instrucción para cualquier IA es una sola:

> **Abre el trabajo «NOMBRE» siguiendo `docs/continuidad/ABRIR_UN_TRABAJO.md` de la Matriz.**

La IA hace todas las preguntas juntas, llena la ficha y avanza. Nada sale ni se publica sin tu confirmación.

## La regla que hace fácil el cierre

**Lo que nace se anota.** Cada rutina, repositorio, carpeta, etiqueta, monitor, llave o conector que se cree para un trabajo se escribe ese mismo día en su ficha de cierre (`cierres/<trabajo>.cierre.json`). Si no está anotado, el día que te vayas habrá que buscarlo a mano.

Y tres hábitos que evitan buscar después:

1. **Un contenedor por servicio.** Una carpeta raíz en Drive, una etiqueta en Gmail, una página en Notion y una carpeta en la computadora virtual, todas con el nombre del trabajo. Cerrar es vaciar contenedores, no rastrear archivos sueltos.
2. **Cuentas separadas.** El correo y las cuentas del trabajo nunca se mezclan con las personales. Su conector lleva el nombre del trabajo.
3. **Método afuera, datos adentro.** Lo que aprendas de cómo trabajar va al núcleo jurídico. Lo que sea del cliente o del despacho se queda en el repositorio privado del trabajo.

## Pasos

1. **Ficha del trabajo.** Copiar `plantillas/ficha-trabajo.ejemplo.json` y llenarla con tus respuestas: quién recibe, qué materias importan, qué cuentas se usan, qué se puede automatizar y qué está prohibido ahí.
2. **Cerebro en la Matriz.** Agregar el trabajo a `matriz.config.json`. Un cerebro nuevo necesita tu confirmación.
3. **Repositorio del trabajo.** Privado por defecto. Lleva la carpeta `ia/` común, `AGENTS.md`, `CLAUDE.md`, `GEMINI.md` y su `CHANGELOG.md`.
4. **Skills.** Se toman los métodos del núcleo jurídico que el trabajo necesite (ver `MAPA_DE_SKILLS.md`, sección 2) y se les carga la ficha. El método no se copia ni se reescribe; solo cambia la ficha.
5. **Voz.** `estilo-emi` gana una sección para las personas nuevas solo cuando haya mensajes reales tuyos que la sostengan, y solo si tú la apruebas.
6. **Automatizaciones.** Primero a mano, luego por API con relevo (skill `api-relevo`). Cada una se anota en la ficha de cierre al nacer.
7. **Ficha de cierre.** Se crea vacía desde el primer día con `plantillas/cierre.ejemplo.json`.
8. **Registro.** Entrada en el `CHANGELOG.md` con la línea `Agente:`.

## Qué necesita tu sí

- Crear el cerebro y el repositorio.
- Conectar cualquier cuenta del trabajo.
- Toda automatización que envíe algo a otra persona.
- Cualquier llave, tope de gasto o pago.
- Aceptar términos, abrir cuentas o firmar. Eso lo haces tú.

## Qué preguntar antes en un empleo nuevo

- Si el despacho permite usar IA con sus expedientes y con qué herramientas.
- Si sus documentos pueden estar en tus cuentas personales o solo en las suyas.
- Qué debe devolverse o borrarse cuando termines ahí.

Las tres respuestas van en la ficha. Con ellas el cierre ya está decidido desde el primer día.

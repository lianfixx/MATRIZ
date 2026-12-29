# Estándar de Emi para páginas y todo lo que se ve

Vale para cualquier sitio, app, presentación, documento o pieza visual, con cualquier IA. Lo pidió Emi el 28 de diciembre de 2026 para que quede como memoria permanente y se mejore con cada proyecto.

> «Que sea minimalista. […] Fresco, natural, humano, fluido, limpio, proporcional, pasado por Figma. Con un UX perfecto. Una experiencia de usuario excepcional con [three.js]. Animaciones, motion graphic, demás herramientas necesarias. Que es una página sorprendente, que no parezca plantilla. Que no parezca hecha con IA, que no sea genérico, que se vea natural, hecho por mí, profesional, corporativo, genial. Genera un plan perfecto y además estas instrucciones, guárdalas, por favor, en tu memoria para cualquier página o cosa que hagamos y vayamos mejorándolas.»

Si algo de aquí choca con la marca de un proyecto o con lo que Emi diga en el momento, gana lo de Emi. La ley, la seguridad y no inventar no se negocian.

## Qué significa cada palabra al trabajar

| Emi dice | Se cumple cuando |
|---|---|
| Minimalista | Cada elemento tiene un trabajo. Al quitar uno, algo se pierde |
| Fresco, natural, humano | Hay una idea propia del negocio, materiales creíbles y textos como habla la gente |
| Fluido | Responde al instante y el movimiento continúa, no salta |
| Limpio, proporcional | Una escala de tamaños y espacios, alineaciones que coinciden, aire de sobra |
| UX perfecto | En cinco segundos se sabe qué es, cuánto cuesta y qué sigue. Todo estado está resuelto |
| Sorprendente | Un momento memorable que además explica algo. Uno, no cinco |
| Que no parezca plantilla ni IA | Con el logotipo tapado, no podría ser de otro negocio |
| Hecho por mí, corporativo | Sobrio, sin errores, con datos reales y sin créditos de herramientas |

## Cómo se trabaja

1. **Entender primero.** Leer lo que ya existe, abrir el sitio publicado y mirarlo en computadora y teléfono. Decirle a Emi en qué estaba y qué sigue.
2. **Una idea que salga del negocio.** De su logotipo, su oficio o sus objetos. Se escribe en una frase. Si le sirve a otro negocio, no es la idea.
3. **`DESIGN.md` en la raíz del repositorio** antes de construir: idea, color, letra, proporción, movimiento, 3D, voz, componentes, accesibilidad y lo que se rechaza. Formato abierto de Google, revisado con `npx @google/design.md lint DESIGN.md`.
4. **Una muestra que funcione,** no solo una descripción: la primera pantalla y el momento principal. Emi la ve en su teléfono.
5. **Preguntar todo junto,** con opciones y una recomendación. Después, avanzar sin pedir permiso a cada paso.
6. **Plan por fases,** cada una con algo que se puede abrir y una condición clara de terminado.
7. **Construir, mirar y corregir.** Capturas reales, vistas una por una. Lo que se ve raro se rehace.
8. **Publicar solo con su autorización expresa.**
9. **Anotar lo aprendido** en la bitácora de abajo.

## Movimiento y 3D

- Un momento fuerte por página. Lo demás responde rápido y se calla.
- three.js cuando el objeto explica el negocio, no de adorno. Material y luz de fotografía, no plástico ni cromo.
- Si el dispositivo no puede con el 3D, queda un dibujo digno. Nunca un hueco.
- Se dibuja solo cuando algo se mueve. Se respeta la preferencia de movimiento reducido.
- El texto se lee sin esperar animaciones y nadie secuestra el desplazamiento.

## Lo que se rechaza de entrada

- Tres tarjetas iguales, cifras gigantes, etiquetas arriba de los títulos, numeración 01, 02, 03, y la misma aparición en cada sección.
- Fondo crema, degradado azul-morado, vidrio, brillos o partículas puestos por costumbre.
- Cursivas dentro de títulos, letra monoespaciada de disfraz, emojis como iconos.
- Fotos de catálogo, caras generadas, pantallas o testimonios inventados.
- Frases hechas: «potencia tu negocio», «lleva al siguiente nivel», «soluciones integrales».
- Avisos y ventanas que estorban.
- Copiar una plantilla completa. Se puede tomar una técnica, nunca la composición.

Una marca puede pedir algo de esta lista: MILLA ABOGADOS usa marfil y Vicente Diablo pidió vidrio líquido. Entonces es decisión de marca y va escrita en su `DESIGN.md`.

## Antes de decir «listo»

- [ ] Se entiende en cinco segundos, en teléfono.
- [ ] Prueba del logotipo tapado.
- [ ] Capturas miradas en 320, 390, 768, 1024, 1440 y 1920 px, sin desbordes.
- [ ] Teclado, zoom al 200 %, contraste 4.5:1 en texto y axe sin fallas.
- [ ] Sin 3D, sin JavaScript y con movimiento reducido se sigue entendiendo.
- [ ] Teléfono real y Safari, o dicho con claridad que no se probó.
- [ ] Precios, funciones, nombres y permisos confirmados.
- [ ] Un solo trato en toda la página.
- [ ] Informe honesto: qué se comprobó, qué no y qué decide Emi. Si no pasó por Figma, se dice.

## Dónde vive cada cosa

- **Este archivo:** el gusto de Emi y el método. Para todo.
- **Skill `paginas-de-venta`:** lo específico de vender, con ley mexicana, cobro, SEO y publicación.
- **`DESIGN.md` de cada repositorio:** las decisiones de esa marca. Primer ejemplo: [Sistemas Digitales](https://github.com/lianfixx/sistemas-digitales/blob/claude/rediseno-dos-trazos/DESIGN.md).

## Bitácora de mejoras

Cuando Emi corrige, aprueba o rechaza algo visual, la IA agrega un renglón aquí en ese momento. Si la corrección sirve para todo, también ajusta la regla de arriba. Las líneas viejas no se borran.

| Fecha | Proyecto | Qué dijo Emi o qué se aprendió | Qué cambia |
|---|---|---|---|
| 22/12/2026 | Vicente Diablo | «Sin parecer plantilla», minimalista y claro; quitar avisos que estorban | Avisos fuera por defecto |
| 23/12/2026 | Vicente Diablo | «Parece mucho plantilla de IA aún» | No basta con limpiar: hace falta una idea propia |
| 28/12/2026 | Sistemas Digitales | Las instrucciones de arriba | Nace este estándar |
| 29/12/2026 | Sistemas Digitales | Un tubo 3D liso se veía como globo genérico; trenzado y con fundas parece un objeto real | El material se elige por lo que significa y se compara antes de seguir |
| 29/12/2026 | Sistemas Digitales | La copia del repositorio no se parecía al sitio publicado | Antes de rediseñar se mira el sitio vivo, no solo el código |

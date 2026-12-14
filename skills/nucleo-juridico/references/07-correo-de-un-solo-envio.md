# Método 7 · Correo de un solo envío

Origen: skill `dof-castorena` (Castorena Abogados), versión 1.6.1. Aquí queda solo el método, generalizado. Saludo, cierre, firma, asuntos y destinatarios de cada despacho viven en su ficha.

## Cuándo se usa

Cuando un trabajo termina en un correo que otra persona va a leer con poco tiempo, acompañado de un reporte, y ese correo sale una sola vez.

El método separa dos correos:

- **El correo al operador.** Es el único que el sistema envía. Lleva los cuatro archivos y, dentro, el texto completo del correo para el destinatario final.
- **El correo al destinatario final.** Lo redacta el cierre, lo revisa el operador y lo envía el operador, a mano. El sistema nunca lo envía ni le crea un borrador.

## El método por pasos

1. Cerrar la investigación y el control de calidad (método 3). Sin eso no hay correo.
2. Escribir la tabla única del reporte, «Lo relevante».
3. Escribir el correo al destinatario final, que es el resumen de la tabla.
4. Escribir el comentario sugerido para el operador.
5. Pasar el revisor de estilo y la revisión antes de armar.
6. Armar: archivo editable, correo de revisión en HTML, conversión a PDF, render y revisión visual (cortes de página, tablas, pies) y conteo de palabras.
7. Calcular la huella SHA-256 de cada uno de los cuatro archivos.
8. Buscar duplicados en Enviados, por destinatario y por edición.
9. Enviar un solo correo al operador, con los cuatro adjuntos.
10. Releer la respuesta del servicio de correo y el mensaje en Enviados: destinatario, asunto y cuatro adjuntos.
11. Entregar los archivos en el chat, guardar copia en la carpeta de entregas y, si está vinculada, en la carpeta local.
12. Registrar el intento, las huellas y el estado del envío.

## Redacción: las nueve reglas

Valen para todo lo que se escriba: reporte, guía y correo.

1. Escribe como el operador le explicaría el tema al destinatario final de viva voz. Frases completas, con sujeto y verbo, una idea por frase. Ni telegrama ni acta.
2. Primero el cambio y su efecto; después, el fundamento. El fundamento va entre paréntesis (artículo, fracción, transitorio) y no como sujeto de la frase.
3. Cifras, fechas y plazos exactos, escritos de forma natural (1.38% mensual, 31 de octubre de 2027). Sin comillas angulares alrededor de cifras o frases de la norma. Las comillas se reservan para la expresión cuya redacción exacta sea el punto en discusión, una por apartado como máximo.
4. Sin dos puntos dentro de una frase, sin cadenas de punto y coma y sin paréntesis encadenados. Si hacen falta, son dos frases.
5. Cada sigla se desarrolla la primera vez. Cada término que no sea de uso diario en el despacho se explica en media línea.
6. Nada se repite. Un dato aparece una sola vez en cada documento.
7. Sin muletillas ni burocratismos (cabe señalar, es importante mencionar, en este sentido, derivado de lo anterior, a efecto de, se hace de su conocimiento, en términos de lo dispuesto), sin adjetivos de relleno (importante, relevante, significativo) y nunca «agradezco de antemano».
8. Se distingue siempre publicación, entrada en vigor y plazo. Una iniciativa no es norma, una tesis aislada no es jurisprudencia y una sentencia no es regla general. Si la fuente no lo dice, se escribe «no consta».
9. Preciso y fluido a la vez. La prueba es leerlo en voz alta: si se tropieza, se reescribe.

La exactitud no cambia por escribir con naturalidad: cada dato sigue en el archivo de evidencias con su texto literal y la auditoría literal exige 100 % (método 3).

Lo que estas reglas corrigieron: celdas que eran notas y no prosa (veinte renglones con siete reglas encadenadas con punto y coma), cada cifra entre comillas angulares como huella de la auditoría y títulos de fila que eran inventarios.

## El reporte: una sola tabla

**«Lo relevante»** es el título de la única tabla del reporte. No lleva párrafos de resumen: el resumen es el correo.

- Una sola tabla, con la fuente principal primero y los criterios después.
- Una fila por asunto, no por publicación.
- Orden por importancia para el despacho (ficha: prioridades), no por fecha.
- Lo secundario no entra: va a los avisos de la guía.
- Sin tope fijo de filas. Cada fila tiene que valer la lectura del destinatario final.
- Cada hallazgo lleva su fuente oficial en su fila, con nombre identificable y enlace comprobado. Varias fuentes van separadas dentro de la misma fila.

| Columna | Qué lleva | Medida |
|---|---|---|
| Asunto | El cambio, nombrado como lo diría un abogado. Sin dos puntos. Debajo, en gris, quién lo emite y su clave | Hasta 12 palabras |
| Qué ocurrió / efecto | Primer párrafo, la regla o el criterio, dicho en llano y con su fundamento entre paréntesis. Segundo párrafo, si hace falta, el dato que lo completa (precedente y votación, horario, excepción) | 30 a 90 palabras, dos párrafos como máximo |
| Vigencia / obligatoriedad | En la fuente principal, cuándo entra en vigor y el plazo que corre. En criterios, si es jurisprudencia o tesis aislada y desde cuándo obliga | Una frase, hasta 25 palabras |
| Por qué importa / qué revisar | Siempre lleva frase. Para qué sirve en un asunto, en una o dos frases («Sirve para…», «Permite…»). Sin consejos genéricos ni datos que no estén en la fuente | 8 a 45 palabras |

Si una celda necesita más de tres cifras, la fila se parte en dos o el detalle baja a la guía.

**Antes y después**

> Antes. *Asunto:* «Reforma a la Ley del ISR: deducciones de grandes personas morales, pérdidas y…». *Qué ocurrió:* «Personas morales con ingresos «superiores a 50 millones de pesos» que determinen utilidad fiscal: sus deducciones se limitan con los factores «0.9667» y «0.9900» (artículos 78-A a 78-E) y el excedente…».

> Después. *Asunto:* Límite a las deducciones de personas morales grandes. *Qué ocurrió:* Las personas morales con ingresos acumulables superiores a 50 millones de pesos ya no podrán deducir todo en el ejercicio. Sus deducciones se topan con un factor de 0.9667 sobre los ingresos o de 0.9900 sobre las propias deducciones, según el caso, y lo que no se deduzca se recupera en los veinte ejercicios siguientes (artículos 78-A a 78-E de la Ley del ISR). *Vigencia:* En vigor el 1 de enero de 2027. *Por qué importa:* Pega a clientes medianos y grandes con márgenes bajos, que pagarán ISR aun con poca utilidad. Sirve para proyectar su ISR de 2027 con ambos supuestos.

Las pérdidas fiscales, los intereses y los grupos de sociedades, que iban en esa misma celda, son otras filas.

**Diseño**

Minimalista editorial: fondo blanco, negro y grises neutros. Sin bloques de color, tableros, iconos, degradados ni adornos. Sin portada vacía. Sin leyendas visibles de corte, estado, alcance o cobertura en el reporte del destinatario final: eso va en el control interno (ficha: leyendas_prohibidas).

## El correo al destinatario final

Es el resumen del reporte y se escribe como si el operador lo hubiera redactado después de estudiar cada asunto. Va con lo principal primero:

1. **Apertura fija** (ficha: saludo_correo).
2. **Lo principal**, en una frase de hasta 35 palabras.
3. **Un párrafo corto por cada asunto de la tabla, en su orden.** Cada jurisprudencia con su clave, su criterio en una frase con las palabras de la tesis y para qué sirve. Lo de la fuente principal puede ir junto en un solo párrafo.
4. **La opinión del operador, ya escrita por el cierre.** Una o dos frases en primera persona, naturales y claras, sobre lo que más le sirve al despacho de lo reportado y por qué, apoyadas solo en la tabla. Puede ir dentro del párrafo del asunto que comenta. Nada de opinión de relleno ni de afirmaciones sobre expedientes concretos. No se deja un espacio en blanco para que el operador la escriba.
5. **Cierre y firma fijos** (ficha: cierre_correo, firma).

Medidas y límites:

- De 120 a 230 palabras, contadas al terminar.
- Sin dos puntos dentro del texto, sin listas y sin datos que no estén en la tabla.
- Debe poder entenderse sin abrir la guía.
- Las notas de ediciones no entregadas van en línea aparte, antes de la firma, cada nota distinta una sola vez (método 3).

**Ejemplo** (ficticio)

> [Saludo de la ficha]. Le comparto la actualización del diario oficial y del Semanario Judicial de la Federación del 1 al 3 de marzo de 2027.
>
> Lo principal son dos jurisprudencias del Pleno de la Corte, obligatorias desde el 1 de marzo.
>
> La P./J. 10/2027 resuelve que la notificación por estrados solo procede cuando el domicilio no puede localizarse después de dos visitas. Sirve para impugnar notificaciones hechas sin agotar esas visitas.
>
> La P./J. 11/2027 precisa que el plazo para ampliar la demanda de nulidad corre desde que se conoce la resolución complementaria. Permite ampliar en asuntos que el tribunal daba por extemporáneos, y a mi juicio es la de uso más inmediato.
>
> En el diario oficial, el Tribunal Federal de Justicia Administrativa publicó sus días inhábiles de Semana Santa.
>
> [Cierre de la ficha]
>
> [Firma de la ficha]

**Comentario sugerido** (para el operador, no va en el correo al destinatario final)

De 40 a 70 palabras, contadas al terminar. Una valoración jurídica concreta, su fundamento y una consecuencia o límite útil. Desarrolla la opinión para que el operador la valore. La argumentación extensa está en la guía.

## El correo al operador

Es el único correo que se envía.

**Forma.** HTML adaptable: fondo gris muy claro, contenedor blanco de unos 640 píxeles, tipografía del sistema, líneas finas y márgenes cómodos. Sin logotipos inventados ni adornos.

**Contenido, en dos secciones** (ficha: rotulos_correo_operador):

Sección para el destinatario final:

1. Entrada breve con el hallazgo central y su utilidad, sin elogios vacíos ni fórmulas burocráticas.
2. Dos o tres ideas sustantivas: qué se resolvió o cambió, por qué puede importar al despacho y qué revisar. Se precisa cuándo un criterio es aislado o de alcance limitado.
3. Nombres reales de los adjuntos del reporte (PDF y editable).
4. Texto íntegro del correo al destinatario final.

Sección solo para el operador:

5. Qué estudiar primero: orden de lectura con una razón concreta por tema.
6. Nombres reales de los adjuntos de la guía (PDF y editable).
7. Comentario sugerido.
8. Nota breve de control: fecha y hora real de la última consulta, resultado comprobado de la auditoría y la limitación relevante, si la hay.

Los rótulos de las secciones no justifican repetir el mismo análisis.

**Asunto.** Según el tipo de entrega (ficha: asunto_correo). Si la entrega es parcial, el asunto lo dice con la marca de parcial.

## Reglas y frenos

**Antes de enviar**

- Se envía solo después de superar el control de calidad y verificar los cuatro archivos.
- Un solo correo, a un solo destinatario (ficha: correo_operador), sin copia ni copia oculta.
- Nunca se envía al destinatario final ni se le crean borradores.
- Antes se buscan duplicados en Enviados, por destinatario y por edición.
- Exactamente cuatro adjuntos reales: reporte en PDF y en editable, guía en PDF y en editable. En la entrega conjunta no salen ocho archivos: los dos módulos van en los mismos cuatro.
- Cada adjunto viaja por referencia a su archivo, con su huella SHA-256 de 64 caracteres en minúsculas, su ruta absoluta, su nombre y su tipo. No se arma el adjunto a mano en base64.
- No se prometen adjuntos inexistentes.
- Si el encargo es solo actualizar documentación o el repositorio, no se envía nada, tampoco un paquete de prueba.

**Controles previos que un programa puede comprobar**

| Control | Pasa si |
|---|---|
| Puede liberarse el paquete | No hay huecos de evidencia, la auditoría está aprobada y los cuatro archivos tienen huella y render revisado |
| Puede intentarse el envío | Lo anterior, el destinatario es exactamente el configurado, los duplicados están revisados y el estado es «no enviado» |

**Estados del envío**

| Estado | Significa | Qué sigue |
|---|---|---|
| `NOT_SENT` | No se ha intentado | Se puede intentar si pasan los controles |
| `SENT` | Enviado y releído en Enviados | Se registra el identificador real del envío |
| `ENVIO_INCIERTO` | Hubo tiempo agotado o respuesta ambigua | Se busca evidencia. Una búsqueda vacía no autoriza reenviar. Bloqueo hasta una resolución inequívoca |
| `FAILED` | Falló con certeza | Plan B |

**Después de enviar**

- Se relee la respuesta del servicio y el mensaje en Enviados: destinatario, asunto y cuatro adjuntos.
- Se conservan el intento y las huellas.
- Archivos al chat, copia en la carpeta de entregas de la fecha y copia local si está vinculada.

**Si el correo falla**

- Plan B: copia en la nube y aviso al teléfono del operador.
- Plan C: archivos en el chat y aviso al teléfono.

**Si la entrega es parcial**

Sale a la misma hora, con el asunto marcado y los faltantes exactos. Nunca se presenta como final.

**Frenos automáticos**

- Un gancho bloquea cualquier correo o borrador con destinatario distinto del único o con copia.
- Las tareas de preparación interna y de lectura nocturna no envían ni crean borradores.
- Ningún lector en paralelo envía.

## Formatos y plantillas

**Plantilla del correo al destinatario final**

```
Asunto: {{asunto de la ficha}} | {{periodo}}

{{saludo de la ficha}}

{{apertura con el periodo}} {{lo principal}}

{{un párrafo corto por asunto, en el orden de la tabla}}

{{opinión del operador, una o dos frases en primera persona}}

{{nota de ediciones no entregadas, si la hay}}

{{cierre de la ficha}}

{{firma de la ficha}}
```

**Plantilla del reporte**

```
# {{nombre del reporte de la ficha}} | {{fecha}}

## Lo relevante

| Asunto | Qué ocurrió / efecto | Vigencia / obligatoriedad | Por qué importa / qué revisar |
|---|---|---|---|
{{filas}}

## En seguimiento
{{asuntos de agenda pública, si los hay}}
```

**Plantilla del correo al operador**

```
Para: {{correo del operador}}
Asunto: {{asunto de la ficha}} | {{fecha o periodo}}

{{entrada breve con el hallazgo central}}

## {{rótulo de la sección para el destinatario final}}
{{dos o tres ideas sustantivas}}
Reporte para revisión
- {{nombre real del reporte en PDF}}
- {{nombre real del reporte editable}}
Texto completo del correo al destinatario final
> {{texto íntegro, de 120 a 230 palabras}}

## {{rótulo de la sección solo para el operador}}
Qué estudiar primero
{{orden con una razón por tema}}
Guía personal
- {{nombre real de la guía en PDF}}
- {{nombre real de la guía editable}}
Comentario sugerido
{{de 40 a 70 palabras}}
Nota breve de control
{{hora real de última consulta, resultado de la auditoría, limitación}}
```

**Nombres de archivo**

Un prefijo estable por tipo de entrega más un sufijo de fecha, igual en los cuatro archivos. El correo de revisión en HTML lleva el mismo sufijo (ficha: nombres_de_archivo).

**Resumen final de la sesión**

Periodo; ediciones y páginas leídas; lo ya reportado, aparte; íntegro o parcial con faltantes; vías alternas usadas; correo enviado o no; hora de cierre.

## Qué se verifica antes de entregar

**Redacción**

- [ ] Revisor de estilo sin errores; avisos atendidos o justificados en la bitácora.
- [ ] El correo y dos filas leídos en voz alta. Si suenan a acta, se reescriben.
- [ ] Cada fila contesta qué cambió, a quién, desde cuándo y qué hacer.
- [ ] El correo resume la tabla sin agregar datos.
- [ ] Ninguna fila de la tabla copiada en la guía.
- [ ] Cada sigla desarrollada la primera vez.
- [ ] Correo al destinatario final de 120 a 230 palabras; lo principal en 35 o menos; sin dos puntos ni listas.
- [ ] Cada jurisprudencia de la tabla mencionada con su clave.
- [ ] Opinión en primera persona escrita, sin espacio en blanco.
- [ ] Comentario sugerido de 40 a 70 palabras.

**Archivos**

- [ ] Exactamente cuatro archivos, que existen y abren.
- [ ] PDF renderizado y revisado: cortes de página, tablas y pies.
- [ ] Sin leyendas visibles de control en el reporte.
- [ ] Huella SHA-256 de cada archivo calculada y registrada.
- [ ] Enlaces de cada fila abiertos y con título coincidente.

**Envío**

- [ ] Destinatario único, sin copia ni copia oculta.
- [ ] Duplicados buscados en Enviados por destinatario y edición.
- [ ] Estado previo «no enviado».
- [ ] Después de enviar: respuesta del servicio releída y mensaje en Enviados con destinatario, asunto y cuatro adjuntos.
- [ ] Ante duda: `ENVIO_INCIERTO`, sin reenvío.
- [ ] Nada enviado ni preparado como borrador para el destinatario final.

## Campos de la ficha que usa este método

- operador · quién recibe el paquete, lo revisa y reenvía
- correo_operador · la única dirección a la que el sistema envía
- destinatario_final · a quién va dirigido el correo que el operador reenvía, con nombre y cargo
- saludo_correo · apertura fija del correo al destinatario final, por tipo de entrega
- cierre_correo · frase fija de cierre
- firma · nombre con el que firma el operador
- asunto_correo · asunto por tipo de entrega y marca de parcial
- nombre_reporte · título del reporte por tipo de entrega
- rotulos_correo_operador · rótulos de las dos secciones y encabezado del correo de revisión
- nombres_de_archivo · prefijo y sufijo de los cuatro archivos y del correo de revisión
- leyendas_prohibidas · leyendas de control que no deben verse en el reporte
- preferencias_del_operador · cómo quiere el operador que suene lo que firma
- prioridades · materias que ordenan la tabla
- dias_de_entrega · qué tipo de paquete sale cada día
- hora_objetivo · a qué hora debe estar el paquete en el correo del operador
- hora_reenvio_humano · a qué hora el operador reenvía al destinatario final
- carpeta_trabajo · dónde queda la copia de cada entrega
- copia_local · carpeta en la computadora del operador
- respaldo_nube · a dónde va el paquete si el correo falla

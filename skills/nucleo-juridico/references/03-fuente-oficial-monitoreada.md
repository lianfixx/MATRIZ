# Método 3 · Fuente oficial monitoreada

Origen: skill `dof-castorena` (Castorena Abogados), versión 1.6.1. Aquí queda solo el método, generalizado. Los valores propios de cada despacho o proyecto viven en su ficha.

## Cuándo se usa

Cuando alguien debe revisar de forma periódica una fuente oficial completa (un diario o gaceta oficial, un boletín, un semanario de criterios) y entregar a otra persona lo que importa, con la garantía de que nada relevante se quedó sin leer.

Sirve para cualquier fuente que publique por ediciones fechadas y numeradas. El método responde cuatro preguntas, siempre en este orden:

1. ¿Qué se publicó exactamente? (universo)
2. ¿Se leyó todo? (lectura íntegra)
3. ¿Qué de eso le sirve al destinatario? (selección, con la escala del método 4)
4. ¿Cada dato que se va a decir es cierto y está en la fuente? (verificación y compuertas)

Vocabulario de este archivo:

- **Operador:** la persona que revisa el paquete y decide si lo reenvía. ficha: operador.
- **Destinatario final:** quien recibe el reporte, por mano del operador. ficha: destinatario_final.
- **Fuente principal:** la publicación oficial que se monitorea. ficha: fuente_principal.
- **Fuente de criterios:** la publicación oficial de tesis y jurisprudencia, cuando el encargo la incluye (método 6). ficha: fuente_de_criterios.
- **Entrega:** el paquete de un periodo. **Cierre:** la sesión que lo termina, lo audita y lo envía al operador.

## Principios que no se negocian

1. Nunca se afirma una lectura, una cobertura, una vigencia o un envío que no se haya verificado.
2. El universo oficial no se arma con «notas destacadas», fragmentos de buscador ni buscadores generales.
3. Nunca se fabrican direcciones web ni códigos de publicación. Salen del índice oficial o no se usan.
4. «Cobertura completa» exige universo cerrado y lectura íntegra. No hay cobertura completa por muestreo.
5. Si el PDF real de una edición no es accesible, se usa la segunda vía y se declaran los huecos.
6. Se distingue hecho, análisis y sugerencia.
7. Se distingue anuncio, iniciativa, dictamen, aprobación, publicación y vigencia. Una iniciativa no es norma, una sentencia no es jurisprudencia y un caso no es regla general.
8. La memoria del agente no prueba nada sobre un expediente. No se extrapolan efectos a asuntos concretos sin documentación autorizada y suficiente.
9. Un error se corrige en todos los entregables, no solo donde se detectó.
10. Nada se envía al destinatario final sin aprobación humana.
11. Primero se construye el universo y después se filtra. Se redacta solo cuando la investigación cerró o los pendientes están identificados.
12. Se separa el material para el destinatario final del material interno del operador.
13. Las fuentes secundarias solo orientan. Nunca acreditan vigencia ni exhaustividad. Tendencias y redes sociales no prueban vigencia.
14. La concisión del reporte no reduce el alcance de la investigación.

## El método por pasos

1. Resolver las fechas exactas del periodo (ficha: periodos, zona_horaria).
2. Identificar todas las ediciones de cada fecha en el calendario o índice oficial (matutina, vespertina, extraordinaria o las que la fuente tenga). No se inventa ninguna.
3. Intentar la vía A: el PDF completo real de cada edición.
4. Si falla, usar la vía B: índice más colecciones.
5. Construir el inventario antes de filtrar.
6. Leer íntegramente si se pretende cobertura completa.
7. Registrar la bitácora.
8. Filtrar por relevancia (método 4).
9. Volver a verificar cada dato decisivo en su fuente.
10. Comprobar en fuentes oficiales la agenda legislativa y las iniciativas que se mencionen.
11. Redactar solo al cerrar la investigación o con los pendientes identificados.
12. Generar el reporte y la guía (métodos 5 y 7).
13. Ejecutar el control de calidad completo.
14. Generar y verificar archivos y enlaces.
15. Preparar el correo (método 7).
16. Enviar solo al operador configurado. El envío al destinatario final requiere aprobación humana.
17. Registrar los cambios.

### Paso a paso, con detalle

**Universo: dos vías para cerrarlo**

- **Vía A, PDF completo.** Se sigue el destino real del enlace desde el sitio oficial. La dirección nunca se adivina ni se construye a mano. Se registran las páginas y los rangos y se recorre sin huecos. La primera página suele declarar el número de la edición y cuántas páginas tiene: ambos datos se comparan con el conteo real del archivo.
- **Vía B, índice más colecciones.** Índice de cada edición, cada publicación ordinaria, búsqueda oficial de avisos, convocatorias, plazas o vacantes y demás colecciones, y toda la paginación accesible. El texto recuperado así se marca «sin PDF original».
- Nunca se afirma la lectura de un PDF que no se abrió.
- Un periodo se complementa con fines de semana, publicaciones posteriores al corte, fes de erratas, correcciones y republicaciones.

**Periodo y continuidad con el corte anterior**

- Cada entrega empieza en el día del cierre anterior, para recoger las ediciones vespertinas o extraordinarias que salieron después de ese corte.
- Lo ya cubierto se descarga solo para probar que los números de edición son consecutivos. Se marca como ya reportado: no se vuelve a leer, no pasa por reconocimiento de texto y no se reporta otra vez.
- Si un cierre termina parcial, su bitácora dice qué edición no entró.
- **Ediciones no entregadas.** Se lleva un registro propio. Una edición que no entró nunca se marca como ya reportada: su fecha entra al periodo siguiente, el manifiesto la lista aparte, el correo lleva su nota tal cual está registrada (en línea aparte, antes de la firma, cada nota distinta una sola vez) y la guía lo explica en «pendientes». Después de enviar se anota en qué entrega se reportó.
- **Edición del día todavía no publicada.** Se relanza la consulta cada 15 minutos hasta la hora límite (ficha: hora_limite_edicion_del_dia). Si a esa hora no existe, la entrega se cierra parcial por esa edición, con la hora real de la última consulta.

**Lectura íntegra**

- Se lee palabra por palabra todo lo publicado en todas las ediciones y colecciones: contenido principal y secundario, artículos, resolutivos, transitorios, tablas, notas al pie y anexos.
- No se filtra por relevancia antes de terminar la lectura. La profundidad del análisis puede ser proporcional a la relevancia; la lectura que certifica cobertura no puede ser selectiva ni «proporcional».
- Se registran rangos de páginas y estados sin huecos.
- Un solo tramo sin cerrar deja la entrega en parcial. No se presenta ni se envía como final.
- **Reconocimiento de texto (OCR).** Pasan por OCR las páginas sin texto y las páginas que, aun con texto, llevan una imagen grande (de 300 por 100 píxeles o más), porque esa imagen puede tener contenido propio. Cada página con OCR se revisa también por su texto reconocido y, cuando el OCR duda, por la vista de la imagen. El proceso es reanudable.
- **Lectura por bloques.** Cada bloque cita su última línea como prueba de que se llegó al final. Las publicaciones partidas entre dos bloques se cotejan de punta a punta.

**Selección**

Con la lectura completa, cada publicación se califica con la escala del método 4. Lo alto y lo medio son candidatas a la tabla del reporte, lo bajo va a los avisos de la guía y lo que no tiene relevancia queda solo en el inventario.

**Verificación**

- Se confirma cada enlace directo y cada fundamento.
- Se separa estado de lectura (qué tanto se leyó) de estado jurídico (qué vale la publicación).
- Se revisa vigencia, transitorios y efectos con la máxima profundidad. En criterios, la distinción entre jurisprudencia, tesis aislada y votos.
- Se registra la hora real de la última consulta.

**Entregables**

- Para el destinatario final: reporte ejecutivo y correo breve, para revisión humana.
- Para el operador: versión editable, guía de estudio y control, bitácora y comentario sugerido.
- En total, exactamente cuatro archivos: reporte en PDF y en formato editable, guía en PDF y en formato editable.

## Estados

Por documento, siempre uno de cuatro:

| Estado | Significa |
|---|---|
| ÍNTEGRO | Se leyó completo, con rangos sin huecos, anexos revisados y notas propias |
| PARCIAL | Falta un tramo identificado |
| PENDIENTE | Identificado en el universo y todavía sin leer |
| INACCESIBLE | Se intentaron las vías disponibles y no se pudo abrir |

En los archivos de control el estado se escribe sin acento (`INTEGRO`, `PARCIAL`, `PENDIENTE`, `INACCESIBLE`) y la vía como `pdf_complete` o `index_plus_collections`.

Por entrega, uno de dos rótulos:

- **COBERTURA COMPLETA AL CORTE.** Solo si se identificaron todas las ediciones, una vía cerró el universo, todos los documentos y anexos están íntegros y no hay pendientes materiales.
- **REPORTE PARCIAL AL CORTE.** En cualquier otro caso, identificando el hueco concreto.

Estado de envío del correo: `NOT_SENT`, `SENT`, `ENVIO_INCIERTO` o `FAILED` (método 7).

## Las ocho compuertas

Nada sale si falla una.

1. **Universo cerrado.** Los números de edición son consecutivos desde la última edición ya reportada del corte anterior. Cada fecha del periodo fue consultada. Las páginas reales coinciden con las declaradas. La huella SHA-256 de cada PDF y de cada anexo está en el manifiesto. La compuerta de fuentes está en «listo» o cada faltante quedó resuelto o declarado.
2. **Lectura completa.** Cada bloque cita su última línea. Las publicaciones partidas entre bloques se cotejaron de punta a punta. Cada página que requiere OCR se revisó por su OCR y, en la duda, por la imagen.
3. **Doble lectura.** Cada publicación que entra en la tabla la lee un segundo lector que no vio las notas del primero. Las diferencias se concilian por escrito.
4. **Auditoría literal.** Cada dato del reporte y de la guía (plazos, montos, reglas, votaciones, registros) se encuentra textualmente en la fuente. El resultado exigido es 100 %.
5. **Auditor independiente.** Un revisor que no vio la redacción la contrasta con la fuente. Cada hallazgo se corrige o se refuta por escrito.
6. **Enlaces.** Cada nota se abre y su título coincide. Cada registro de criterio se abre.
7. **Forma.** Redacción conforme a las reglas y revisor de estilo sin errores. Comentario sugerido de 40 a 70 palabras. Correo de 120 a 230 palabras, con lo principal primero. Sin leyendas visibles de control. PDF renderizado y revisado. Exactamente cuatro archivos.
8. **Envío.** Solo al destinatario único (ficha: correo_operador), sin copia ni copia oculta. Duplicados buscados en Enviados. Confirmación del servicio de correo releída.

**Compuerta de fuentes del manifiesto.** Marca «listo» solo si no hay huecos de numeración, las páginas reales coinciden con las declaradas, no hubo errores de descarga (fuente, anexos, criterios), no queda OCR pendiente y existe una edición de referencia del corte anterior. Si no, enumera exactamente qué falta. Es la primera prueba de la compuerta 1, no la sustituye: es condición necesaria, no suficiente.

## Reparto de papeles

| Pieza | Qué hace | Qué no hace |
|---|---|---|
| Computadora virtual (ficha: computadora_virtual) | Inventario, descargas, navegador real, OCR y almacén persistente de fuentes, notas y entregas | No lee ni razona |
| Sesión del agente | Orquesta, lee íntegro con lectores en paralelo, redacta, audita, arma y envía | |
| Servicio de navegación web | Cotejo de títulos en paralelo (hasta 10 direcciones), vigilancia de ediciones tardías, navegador de reserva | No define el universo |
| Computadora del operador | Copia local y último recurso | |
| Repositorio público del método | Método, programas y registro de cambios | Nunca fuentes, notas ni entregas |
| Correo y nube del operador | Un correo con cuatro adjuntos y la copia de respaldo | |

El material de trabajo nunca va a un repositorio público.

**Lectura en paralelo**

- Primero, un inventario único.
- Después, un lector por edición o por tramo de páginas (bloques de unas 40 páginas en la lectura de la sesión y de 30 en el lector previo por API), con rangos sin huecos ni solapamientos.
- Cada lector devuelve: páginas leídas, última línea citada, notas por publicación (sujetos, plazos, vigencia, transitorios, efectos y relevancia según la escala), anexos y estado.
- Las notas se guardan por bloque en la carpeta de la entrega.
- En la fuente de criterios, un lector por tipo de documento (jurisprudencia, tesis aisladas, votos), conservando las relaciones entre ellos.
- Quien consolida concilia contra el inventario, ejecuta el control de calidad y es el único que declara cobertura y prepara el correo. Ningún lector envía, publica ni declara cobertura.
- El navegador nunca se usa para eludir accesos, verificaciones de «no soy un robot» ni restricciones.

**Trabajo en segundo plano**

- Las tareas largas se lanzan y se consultan con llamadas cortas (cada 2 o 3 minutos, nunca más de 5 minutos en una sola llamada; el tope del intérprete de órdenes es de 600 segundos por llamada).
- Un segundo lanzamiento de la misma entrega no duplica el trabajo. Todo es reanudable.
- Las descargas se reintentan a los 10, 30, 60 y 120 segundos.

## Plan A, B y C por paso

Ningún paso se detiene en un aviso. Se agotan A, B y C, la bitácora registra cuál se usó y por qué, y solo entonces la entrega queda parcial con sus faltantes exactos.

| Paso | Plan A | Plan B | Plan C |
|---|---|---|---|
| Inventario de ediciones | Computadora virtual: índice oficial por fecha y numeración consecutiva | Servicio de navegación web sobre el mismo índice | Navegador de la computadora del operador |
| PDF completo | Ruta oficial y verificación de páginas | Por notas individuales: texto sin páginas ni imágenes, marcado «sin PDF original» | Computadora del operador; si no, protocolo de desbloqueo con enlaces directos |
| Anexos aparte | Computadora virtual | Servicio de navegación web, si tienen texto | Computadora del operador |
| Fuente de criterios | Navegador sin interfaz en la computadora virtual | Automatización web | Navegador del operador |
| OCR | Motor de OCR con modelo de español | Contenedor con ese mismo modelo de idioma | OCR en el navegador del operador |
| Lectura | Lectores en paralelo por rangos exactos de página | El bloque sin última línea confirmada se repite con otro lector | Lo lee quien consolida |
| Archivos (editable y PDF) | Generación en la sesión y conversión a PDF | Conversión en la computadora virtual | Editable y HTML; el PDF se marca pendiente |
| Entrega | Archivos en el chat, correo al operador con adjuntos por referencia y copia en la carpeta de entregas | Si el correo falla: nube y aviso al teléfono | Archivos en el chat y aviso al teléfono |
| Copia local | Carpeta local del operador (ficha: copia_local) | Nube (ficha: respaldo_nube) | |

Un parcial sale a la misma hora, con el asunto marcado y los faltantes exactos. Nunca se presenta como final.

## Protocolo de desbloqueo

Ante cualquier documento, página, anexo, tomo, edición o colección que no pueda leerse íntegramente, no basta un aviso genérico:

1. Inventariar los faltantes exactos: fecha, edición, sección, nombre o registro, dirección primaria verificada, páginas o rangos y error observado.
2. Probar las vías oficiales alternativas identificadas y seguras (primero la computadora virtual, después B y C), sin inventar rutas, sin eludir accesos y sin convertir una página web en un supuesto PDF original.
3. Entregar al operador enlaces directos de descarga, ya comprobados, de cada documento pendiente. Si solo existe una página de consulta, el enlace verificado y los pasos mínimos para elegir fecha, edición o sección y descargar.
4. Pedir únicamente los archivos faltantes, con un nombre sugerido y diciendo si hace falta el PDF, la captura de una página ilegible o un anexo.
5. Al recibirlos, cotejar procedencia, identidad, páginas, huellas y anexos, y conciliar contra el inventario antes de reanudar.
6. Conservar el estado parcial hasta que la lectura real esté completa. No se llama final ni se envía.

Reglas del desbloqueo:

- No se le pide al operador una descarga que el sistema puede hacer de forma fiable.
- No se piden archivos ya recuperados. Las fuentes recuperadas se reutilizan y los intentos se registran para no repetir vías fallidas.
- Un portal de recuperación no es un enlace directo a una edición. Las direcciones concretas se obtienen del índice real y se comprueban antes de ofrecerlas (ficha: portales_de_recuperacion).

Formato de la solicitud:

| Documento faltante | Descarga o consulta oficial | Qué adjuntar | Bloqueo |
|---|---|---|---|
| Fecha, edición, sección y nombre | Enlace verificado y pasos mínimos | PDF, captura o anexo, con nombre sugerido | Error observado |

## Auditoría literal

Cada dato del reporte y de la guía debe aparecer carácter por carácter en el texto oficial de su fuente (sin contar diferencias de espacios ni de mayúsculas).

- Se arma un archivo de evidencias con dos partes: las fuentes (rutas a los textos oficiales, con comodines) y la lista de evidencias (clave de la fuente y texto literal que debe encontrarse).
- El programa busca cada evidencia e informa «Evidencias verificadas: n/N». Si falta una sola, falla.
- La cita literal vive en las evidencias. El reporte la dice con naturalidad: no se llenan las celdas de comillas para demostrar la auditoría.

Formato del archivo de evidencias:

```json
{
  "fuentes": {
    "F": ["ruta/a/los/textos/de/la/fuente/principal/*.txt"],
    "S": ["ruta/a/los/textos/de/criterios/*.txt"]
  },
  "evidencias": [
    ["F", "texto literal de la fuente principal"],
    ["S", "clave o frase literal del criterio"]
  ]
}
```

## Revisor de estilo

Un programa mide la forma del reporte, la guía y el correo. Mide, no juzga el fondo. Los errores detienen el armado; los avisos se leen y se atienden o se justifican en la bitácora.

| Qué revisa | Error | Aviso |
|---|---|---|
| Cualquier texto | Vacío; más de una cita entre comillas angulares; más de un punto y coma; dos puntos dentro del texto (salvo antes de un dígito); muletilla | Frase de más de 45 palabras |
| «Lo relevante» | Lleva párrafos; tabla sin filas | Más de 12 filas |
| Asunto de la fila | Vacío; más de 16 palabras; dos puntos | De 13 a 16 palabras |
| Qué ocurrió | Más de 110 palabras; más de dos párrafos | Fuera de 30 a 90; más de cuatro cifras |
| Vigencia | Más de 40 palabras | Más de 25 |
| Por qué importa | Más de 70 palabras | Fuera de 8 a 45; usa «conviene» |
| Fila | Sin fuente | Fila de criterios sin la clave de la tesis junto al emisor |
| Comentario sugerido | Fuera de 40 a 70 palabras | |
| Correo al destinatario final | Fuera de 120 a 230 palabras; dos puntos; espacio en blanco para la opinión; muletilla | Lo principal con más de 35 palabras; sin opinión en primera persona; falta la clave de una jurisprudencia de la tabla |
| Guía | Estado de más de 70 palabras; menos de 1 o más de 5 temas; apartados ajenos, faltantes, repetidos o fuera de orden; apartado de más de 120 palabras | Apartado fuera de 30 a 90; total fuera de rango (150 por tema como mínimo, 1,100 como máximo); aviso de más de 45 palabras |

Muletillas que cuentan como error: cabe señalar, cabe mencionar, cabe destacar, es importante mencionar, es importante señalar, en este sentido, derivado de lo anterior, a efecto de, se hace de su conocimiento, en términos de lo dispuesto, agradezco de antemano, no omito mencionar, por medio del presente, en virtud de lo anterior.

Marcas de opinión en primera persona que el revisor reconoce: a mi juicio, considero, me parece, en mi opinión, desde mi punto de vista, estimo.

## Lector previo por API y relevo

Opcional. Un lector automático puede adelantar la lectura con créditos de API, sin gastar la sesión que cierra. No cambia el método, las compuertas ni el destinatario único.

**Cómo garantiza la lectura**

1. La cobertura la arma el programa, no el modelo: cada edición y cada anexo se parten en bloques de páginas consecutivas (30 por defecto, menos si el texto es muy denso), sin huecos ni solapamientos. Cada página viaja en exactamente un bloque. Lo que quede sin nota se marca.
2. Cada respuesta copia la última línea del bloque y el programa la busca entre las ocho últimas líneas con contenido. Si no está, repite una vez; si vuelve a fallar, el bloque queda con problema y la entrega en parcial.
3. Si la respuesta se corta por longitud, el bloque se parte en dos mitades por páginas completas, hasta tres veces.
4. Un bloque con texto y sin publicaciones anotadas se repite.
5. Cada cita literal que sustenta una nota se busca en el texto del bloque. La que no aparece se quita y se cuenta.
6. Los códigos de publicación y las direcciones salen solo del índice oficial, nunca del modelo.
7. Los títulos del índice oficial que ninguna nota recogió quedan listados para leerse en el cierre.
8. A las páginas marcadas para OCR se les agrega su texto reconocido. Una página sin texto que no pasó por OCR deja la entrega en parcial.
9. Nada tumba la corrida: el estado se escribe siempre, también ante un error inesperado.

Su «íntegro» es técnico. No declara cobertura, no lee la fuente de criterios y no envía correos.

**Qué arma el programa y qué redacta el modelo**

- El programa arma el control de cobertura, la lista «Por verificar en el cierre» y el inventario por edición.
- El modelo solo redacta «Candidatas a la tabla del reporte» y «Avisos secundarios para la guía», por grupos pequeños de notas.
- Como cada grupo ve solo una parte, el redactor tiene prohibido afirmar ausencias («no hay», «no viene»). El programa descarta las que aparezcan.
- Si las notas no cambiaron, se conserva la síntesis anterior y no se paga otra.

**Costo**

- Los bloques pendientes viajan en lote, a mitad de precio, con una espera máxima. Lo que el lote no devuelva bien se lee con llamadas directas. Si no se puede saber si el lote existe o cobró, no se repite: la entrega queda parcial y lee la sesión.
- Hay tope de gasto por corrida y tope mensual (ficha: topes_gasto). Todo lo que la API cobra cuenta, también las respuestas cortadas o fallidas.
- Las tablas de pura cifra pueden ir a un modelo más barato solo si cumplen tres condiciones a la vez, decididas por el programa: al menos 90 % de dígitos en todas sus páginas, ninguna palabra normativa (artículo, transitorio, acuerdo, decreto, aviso, vigencia y similares) y ningún título del índice oficial. Doble seguro: si la nota trae más de dos trozos, algo de relevancia alta o media, o falla, el bloque lo relee el modelo lector.
- Edictos, convocatorias y avisos de particulares de relevancia baja o ninguna llevan nota mínima.
- Qué modelo hace cada papel: ficha: modelos.

**Relevo con la sesión**

- Lo decide un programa determinista, documento por documento. Un documento queda «leído por API» solo si es el mismo archivo (misma huella SHA-256), tiene las mismas páginas y el lector lo dejó íntegro. Cualquier otra cosa lo lee la sesión, con su motivo anotado.
- Veredictos: TOTAL, PARCIAL, NINGUNO o LISTA MAL COPIADA (la lista lleva una huella; si se copió con un error hay que volver a copiarla, de modo que nunca sale un relevo falso por un error de copia).
- **Muestra de control.** De lo que quede por API se revisan las dos primeras candidatas del documento con más páginas contra su nota: título, páginas, vigencia, plazos y una cita literal. Si un dato es falso, el relevo se anula y todo se lee en la sesión.
- El resultado del relevo se escribe siempre.
- La doble lectura del cierre es la evaluación continua del lector: cada diferencia se registra en la bitácora. El cierre revisa además lo que el lector dejó con relevancia baja o ninguna de las autoridades de la lista de revisión (método 4).

**Regla de sincronía.** Todo cambio de método se hace a la vez en las dos vías (lector por API y sesión), en el mismo cambio registrado, y una prueba automática vigila que no se separen.

**Reloj.** Nada con hora límite depende del reloj de un servicio de integración continua, que puede disparar con horas de retraso o no disparar. Lo lanza una tarea propia con reintento, y el reloj del servicio queda como tercera red. Una tarea programada solo alcanza los repositorios que tenía la sesión que la creó.

**Guardia del lector**

1. Revisar las corridas de la víspera y quién las disparó.
2. Clasificar cada falla:
   - Crédito, tope, llave o facturación: se avisa al operador. No se compra crédito, no se crean ni cambian llaves y no se suben topes.
   - Falla externa pasajera: se comprueba si el reintento la resolvió. No se cambia código por una falla que no es del código.
   - Defecto del programa: primero una prueba que falle por ese defecto, después la corrección, todas las pruebas en verde, documentación al día y propuesta de cambio.
3. Evaluar en real cómo leyó el lector, con las diferencias que registró el cierre.
4. Como máximo una corrida de verificación por sesión, con tope reducido.
5. Resumen final de seis líneas como máximo: corridas y quién las disparó; relevo; lo que encontró el cierre; reparación si la hubo; gasto del mes; lo que el operador debe decidir.

## Núcleo neutral de proveedor

- La lógica del método vive en texto y formatos abiertos (documentos de texto, configuración, esquemas y programas estándar). Cada plataforma o asistente solo tiene un adaptador que mapea sus capacidades.
- Si una plataforma no tiene navegación web, lectura de PDF, archivos o correo, entrega el contenido estructurado y declara la limitación. Nunca simula una capacidad ausente.
- No se depende de la memoria del asistente ni de conversaciones anteriores.
- Orden de lectura para un agente nuevo: presentación, especificación, flujo de trabajo, control de calidad, instrucción maestra, configuración, esquemas y plantillas.
- Decisiones de arquitectura registradas: doble vía de cobertura; separación entre lo del destinatario final y lo del operador; núcleo neutral; periodo que arranca en el corte anterior; lector por API con relevo.

## Registro y continuidad entre asistentes

- Cada sesión empieza por el estado vigente del repositorio remoto (bitácora y controles de la última entrega), no por la memoria.
- Todo cambio se registra en el mismo cambio que lo introduce, con: agente, solicitud, cambios, archivos, verificación (aprobado, falló, no ejecutado o bloqueado) y pendiente.
- Si no hay permiso de escritura, la sesión termina con un bloque «Registro pendiente para el repositorio».
- No se dice «guardado» si no se escribió.
- Cambio material: registro de cambios. Cambio de arquitectura: decisión registrada aparte.
- Versiones: mayor cuando cambian reglas, esquemas o la definición de cobertura; menor cuando se agrega una capacidad compatible; de corrección para arreglos. Cada cambio lleva archivos, pruebas, registro y descripción.

## Reglas y frenos

**Entrevista inicial.** Nunca en ejecuciones programadas. Solo en una entrega extraordinaria o ante un cambio de formato o alcance: una pregunta a la vez (qué quiere, para qué es, qué no puede fallar) y después el plan.

**Condición previa de cierre.** No se genera ni se envía el paquete final antes de terminar la lectura exhaustiva y la investigación jurídica razonada, crítica y verificada. Con fuentes inaccesibles se explica el bloqueo sin inventar.

**«Terminado» solo si se cumplen las cinco:**

1. Control de calidad completo, incluida la matriz del día.
2. Cobertura completa solo con lectura íntegra demostrada por inventario, rangos sin huecos y notas por documento.
3. Cuatro archivos generados, renderizados y revisados.
4. Enlaces oficiales comprobados uno por uno.
5. Correo al operador en estado terminal verificado (enviado y releído en Enviados, con destinatario y adjuntos) o bloqueo parcial explícito con los faltantes exactos.

**Frenos automáticos.** Conviene tener ganchos que:

- bloqueen un correo o borrador con destinatario distinto del único o con copia;
- corran las pruebas antes de registrar un cambio que toque programas, esquemas, configuración o plantillas;
- busquen secretos y datos personales en cada cambio;
- pregunten antes de publicar y bloqueen la publicación forzada.

Los frenos no sustituyen las reglas. Está prohibido forzar la publicación, saltarse las verificaciones o cambiar la ruta de los ganchos, y registrar un cambio con secretos o sin su registro.

**Seguridad.** No se suben llaves, contraseñas, credenciales, datos personales de clientes, expedientes confidenciales, estrategia jurídica no pública, correos privados ni adjuntos. Los secretos van en variables de entorno o en el almacén de secretos del repositorio privado. Los ejemplos se anonimizan.

**Hechos de portales que conviene comprobar en cada fuente**

- El índice por fecha puede mostrar solo la última edición del día, con enlaces a las demás.
- El PDF completo se pide por la ruta oficial que redirige al nombre real del archivo. El nombre nunca se construye a mano.
- Los anexos aparte pueden vivir en otra variante del dominio.
- Un portal puede rechazar clientes que no son un navegador. Con un navegador real responde la interfaz pública de la propia aplicación. Las listas pueden incluir semanas anteriores: se filtra por fecha de publicación.
- Una aplicación web vacía o un aviso de «navegador desactualizado» no prueban que no haya publicaciones.

Las direcciones y patrones concretos de cada portal van en la ficha (ficha: portales_oficiales).

## Formatos y plantillas

**Bitácora de cobertura (una línea por documento)**

| Campo | Contenido |
|---|---|
| fecha | Fecha de la edición |
| edición | Matutina, vespertina, extraordinaria u otra |
| vía | PDF completo o índice más colecciones |
| colección | Sección o colección de la fuente |
| emisor | Autoridad que publica |
| título | Título oficial |
| identificador | Código o registro oficial |
| dirección | Enlace oficial verificado |
| páginas o rangos | Rangos leídos |
| anexos | Lista y estado |
| estado | ÍNTEGRO, PARCIAL, PENDIENTE o INACCESIBLE |
| incluido o excluido | Si entró al reporte |
| motivo | Por qué |

**Manifiesto de evidencias (campos obligatorios)**

- Un bloque por fuente (principal y de criterios), cada uno con: universo cerrado (sí o no) y al menos un registro.
- Cada registro: estado, dirección, total de páginas, rangos leídos (pares inicio y fin), anexos verificados y notas de lectura.
- Auditoría aprobada (sí o no).
- Cuatro archivos (reporte PDF, reporte editable, guía PDF, guía editable), cada uno con su SHA-256 de 64 caracteres y la marca de que su render se revisó.
- Destinatario (debe ser exactamente el configurado: ficha: correo_operador).
- Duplicados revisados (sí o no).
- Estado de envío.

**Controles que un programa puede comprobar sobre el manifiesto**

| Control | Pasa si |
|---|---|
| Puede declararse completo | El universo está cerrado y todos los registros están íntegros |
| Huecos de evidencia | No hay: universo abierto, falta de registros, registro no íntegro, dirección inválida, rangos inválidos, hueco o solapamiento, páginas finales sin leer, anexos sin verificar ni registro sin notas |
| Puede liberarse el paquete | No hay huecos, la auditoría está aprobada y los cuatro archivos tienen huella y render revisado |
| Puede intentarse el envío | Lo anterior, el destinatario es el configurado, los duplicados están revisados y el estado es «no enviado» |

El programa solo comprueba los campos declarados. Que pase no prueba que la lectura haya ocurrido.

**Contenido del reporte (estructura de datos)**

Periodo, corte, estado de cobertura (uno de los dos rótulos), nota de cobertura, resumen y asuntos. Cada asunto: tema, efecto, estado, por qué importa, enlace a la fuente y localizador jurídico.

**Registro de ediciones no entregadas**

Por cada una: fecha, edición, número, nota para el correo, quién lo decidió y, al reportarla, en qué entrega se reportó.

**Resumen final de la sesión de cierre**

Periodo; ediciones y páginas leídas; lo ya reportado, aparte; íntegro o parcial con faltantes; vías B o C usadas; correo enviado o no; hora de cierre.

## Qué se verifica antes de entregar

**Cobertura**

- [ ] Fechas correctas.
- [ ] Todas las ediciones.
- [ ] Vía documentada.
- [ ] Universo cerrado o pendiente exacto.
- [ ] Lectura íntegra si se declara completa.
- [ ] Anexos revisados.

**Jurídico**

- [ ] Fuente oficial.
- [ ] Fecha y autoridad.
- [ ] Vigencia y transitorios.
- [ ] Sujetos, excepciones y cifras.
- [ ] «Antes y después» solo si se comparó de verdad.
- [ ] Iniciativa no es norma.
- [ ] Sentencia no es jurisprudencia.
- [ ] Caso no es regla general.

**Editorial**

- [ ] Solo contenido útil.
- [ ] Sin repetición.
- [ ] Redacción conforme a las reglas (se lee como escrita por el operador) y revisor de estilo sin errores.
- [ ] Enlaces abiertos.
- [ ] Lo del destinatario final separado del material interno.

**Archivos y acciones**

- [ ] Los archivos existen y abren.
- [ ] PDF legible y con texto seleccionable.
- [ ] Versión editable realmente editable.
- [ ] Enlaces funcionales.
- [ ] No se prometen adjuntos inexistentes.
- [ ] Nada se envía a un tercero sin aprobación.

**Control integrado, cuando hay fuente principal y fuente de criterios**

- [ ] Inventarios separados, conciliados con los índices oficiales y con paginaciones sin huecos.
- [ ] Cada documento y anexo con evidencia de lectura completa, notas específicas y fuente primaria verificable.
- [ ] Tesis aislada, sentencia, voto y jurisprudencia identificados correctamente.
- [ ] Obligatoriedad, fecha, votación, ámbito y efectos cotejados con la fuente y con el régimen temporal.
- [ ] Manifiesto conforme al esquema, con rangos contiguos y sin solapamientos.
- [ ] Cuatro archivos reales renderizados e inspeccionados, con SHA-256 calculados por fuera y cotejados.
- [ ] Correo: destinatario único, duplicados y tentativas revisados, estado inequívoco. Ante un envío incierto no se reenvía.
- [ ] Controles ejecutados en la ruta real de generación y envío, no solo en pruebas unitarias. Si no, la integración queda pendiente.

**Matriz por día de entrega** (ficha: dias_de_entrega)

- [ ] Día de entrega conjunta: se acreditan por separado ambos módulos, exactamente cuatro archivos conjuntos, sin duplicación y con la fecha original de publicación de los criterios.
- [ ] Día de entrega solo de la fuente principal: universo y contenido exclusivamente de esa fuente, cuatro archivos.
- [ ] Día de preparación interna de criterios: sin correo de rutina, preservando inventario y control recuperable.
- [ ] Un módulo secundario parcial bloquea el cierre conjunto, pero no el cierre autónomo de la fuente principal.
- [ ] Destinatario, duplicados, versión de archivos y estado de envío comprobados por día y por tipo de paquete.

## Campos de la ficha que usa este método

- operador · quién revisa el paquete y decide el reenvío
- destinatario_final · quién recibe el reporte por mano del operador, con nombre y cargo
- correo_operador · la única dirección a la que el sistema envía
- fuente_principal · la publicación oficial que se monitorea y sus tipos de edición
- fuente_de_criterios · la publicación oficial de tesis y jurisprudencia, si entra en el encargo
- portales_oficiales · direcciones y patrones comprobados de cada portal (índice por fecha, PDF completo, notas, anexos)
- portales_de_recuperacion · portales oficiales alternos para pedir o localizar ejemplares
- periodos · qué fechas cubre cada entrega
- dias_de_entrega · qué día sale cada tipo de paquete
- zona_horaria · zona con la que se resuelven fechas y cortes
- hora_objetivo · a qué hora debe estar el paquete en el correo del operador
- hora_limite_edicion_del_dia · hasta qué hora se espera la edición del día antes de cerrar parcial
- hora_reenvio_humano · a qué hora el operador reenvía al destinatario final
- prioridades · materias que sigue el despacho (las usa la escala del método 4)
- computadora_virtual · equipo en la nube que baja, reconoce texto y almacena
- carpeta_trabajo · carpeta de fuentes, notas y entregas en ese equipo
- copia_local · carpeta en la computadora del operador
- respaldo_nube · carpeta de respaldo en la nube
- repositorio_metodo · repositorio público del método y los programas
- repositorio_trabajo · repositorio privado de fuentes, notas y bitácoras
- tareas_programadas · nombre, día y hora de cada tarea automática
- flujos · flujos del servicio de integración continua
- monitor_respaldo · vigía de ediciones tardías
- espacio_api · espacio de trabajo de la API que paga el lector previo
- topes_gasto · tope por corrida, tope mensual y umbral de aviso
- modelos · qué modelo hace de lector, de síntesis, de tablas, de lanzador y de guardia
- autorizaciones_del_operador · qué puede fusionar o cambiar la guardia sin preguntar

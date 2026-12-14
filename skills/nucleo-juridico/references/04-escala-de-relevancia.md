# Método 4 · Escala de relevancia

Origen: skill `dof-castorena` (Castorena Abogados), versión 1.6.1. Aquí queda solo el método, generalizado. Las materias que sigue cada despacho viven en su ficha.

## Cuándo se usa

Después de leer íntegra una fuente oficial (método 3), para decidir qué se le propone al destinatario final. También al ordenar tesis y jurisprudencia de la fuente de criterios (método 6).

La idea central:

> La relevancia no decide qué se lee: todo se lee íntegro antes. Decide qué se propone.

## El método por pasos

1. Terminar la lectura íntegra. No se califica nada antes.
2. Calificar cada publicación con la escala: alta, media, baja o ninguna.
3. Destinar cada nivel a su lugar:

| Nivel | A dónde va |
|---|---|
| alta | Candidata a la tabla del reporte |
| media | Candidata a la tabla del reporte |
| baja | Avisos de la guía |
| ninguna | Solo queda en el inventario |

4. En la fuente de criterios, proponer con la regla propia (más abajo).
5. Hacer la revisión del cierre sobre lo que quedó en baja o ninguna.
6. Elegir las filas finales. La selección final es del cierre, no del lector.
7. Ordenar la tabla por importancia para el despacho, no por fecha.

## La escala

Es la misma para todas las vías de lectura (la sesión que cierra y el lector previo por API). Una prueba automática comprueba que las dos carguen exactamente este texto.

Instrucción de arranque: califica cada publicación pensando en un despacho que sigue sus materias prioritarias (ficha: prioridades) y en lo que su titular debe saber de la vida pública del país (política, social y de la jefatura del Ejecutivo).

Los ejemplos de cada nivel están escritos para el diario oficial federal de México. En otra jurisdicción se sustituyen por sus equivalentes, sin cambiar la definición del nivel.

**alta.** Cambia reglas que obligan a empresas o personas o que se discuten en juicio.

- Leyes y reformas constitucionales o legales.
- Reglamentos.
- Decretos y acuerdos de quien encabeza el Ejecutivo federal.
- Reglas, resoluciones y criterios de las autoridades fiscales y financieras (SAT, SHCP, UIF, CNBV y demás): miscelánea fiscal, reglas de comercio exterior, estímulos y cuotas, listas de contribuyentes con operaciones presuntamente inexistentes.
- Nuevas obligaciones, plazos, montos o sanciones de alcance general.
- Creación, fusión o extinción de dependencias y organismos.
- Declaratorias de emergencia o de desastre de alcance nacional.
- Programas sociales nacionales nuevos o sus cambios de fondo.
- Reformas electorales y en materia de seguridad, salud, educación o derechos humanos de alcance nacional.

**media.** Afecta a un sector, a una entidad o a un grupo, o es un dato que el despacho usa.

- Normas oficiales mexicanas.
- Lineamientos y acuerdos de órganos autónomos (INE, Banco de México, CNDH y demás).
- Acuerdos de la Suprema Corte y del órgano de administración judicial.
- Días inhábiles y calendarios de autoridades.
- Revocaciones, concesiones, sanciones e inhabilitaciones.
- Convenios federales con efectos para particulares.
- Reglas de operación de programas sociales.
- Nombramientos y cambios de estructura en la Presidencia y en las secretarías.
- Acuerdos electorales (topes de gasto, registros, lineamientos).
- Indicadores mensuales que se usan en cálculos (índice de precios, recargos, actualización).

**baja.** Rutina sin efecto nuevo.

- Indicadores diarios (tipo de cambio, tasas de interés de referencia, unidades de inversión, costo de captación y similares).
- Convenios de coordinación ordinarios con estados o municipios.
- Avisos de asociaciones religiosas.
- Tarifas y avisos de particulares.
- Convocatorias y licitaciones.
- Edictos ordinarios.

**ninguna.** Efemérides, avisos internos del propio diario oficial y estados financieros de particulares.

## Reglas y frenos

- **En la duda, el nivel más alto.** Si una publicación cabe en dos niveles, se elige el más alto.
- **Autoridades que no se califican a la baja por descuido.** Una publicación de la jefatura del Ejecutivo, de una secretaría de Estado o de una autoridad fiscal, financiera o jurisdiccional no se califica baja o ninguna salvo que sea claramente rutina (por ejemplo, el tipo de cambio diario).
- **Sin cuota ni relleno.** No hay número fijo de hallazgos. Un asunto entra cuando cambia una decisión práctica, aporta un argumento útil, señala un riesgo, explica un problema relevante o tiene valor formativo concreto.
- **Sin tope fijo de filas.** El número lo marca la semana, pero cada fila tiene que valer la lectura del destinatario final. El preliminar propone con criterio amplio; el cierre selecciona.
- **Una fila por asunto, no por publicación.** Lo secundario no entra en la tabla: va a los avisos de la guía.
- **Agenda pública.** Los asuntos «en seguimiento» son pocos; el máximo típico está en la ficha (ficha: agenda_publica_maximo).
- **Lo político y social también entra.** Lo que la escala califica alto por su peso en la vida pública entra aunque no sea de las materias del despacho.
- **El lector previo no afirma ausencias.** Quien redacta candidatas a partir de una parte de las notas no escribe que algo «no hay».

### Fuente de criterios

Todo se lee íntegro y después se ordena. Se proponen para la tabla:

- las jurisprudencias y tesis de las materias del despacho (ficha: prioridades y perfil_tematico), y
- las de trascendencia nacional aunque sean de otra materia: las que declaran inconstitucional una norma general, derechos humanos, laboral y seguridad social, electoral, relevancia social o política.

En la duda entre proponer o no, se propone. La selección final es del cierre.

### Revisión del cierre

Antes de cerrar, se vuelve a mirar en el inventario lo que quedó con relevancia baja o ninguna y que provenga de las autoridades de la lista de revisión (ficha: autoridades_de_revision_del_cierre). En la fuente federal mexicana esa lista es:

- Presidencia de la República.
- Secretarías de Estado, en especial Gobernación, Hacienda, Economía, Trabajo y Bienestar.
- Autoridades fiscales y financieras: SAT, UIF, CNBV, CNSF, CONSAR, Banco de México y PRODECON.
- IMSS e INFONAVIT.
- CONAMER.
- Congreso de la Unión.
- Suprema Corte, Tribunal Federal de Justicia Administrativa, tribunales federales y órgano de administración judicial.
- INE y demás órganos autónomos.
- Cualquier ley, reforma o decreto de alcance nacional.

Si alguna de esas publicaciones debió ser candidata, el cierre la lee y la registra como diferencia en la bitácora.

### Perfil temático vivo

- El perfil parte de las prioridades iniciales del despacho y se amplía con las materias que la ficha indique.
- Las prioridades se actualizan con los asuntos que el operador efectivamente compartió con el destinatario final, registrando motivo y fecha.
- En un repositorio público solo se anotan temas generales, nunca asuntos ni clientes.

## Formatos y plantillas

**Nota de lectura por publicación** (la devuelve cada lector)

| Campo | Contenido |
|---|---|
| título e identificador | Los oficiales, del índice |
| páginas | Rango leído |
| sujetos | A quién obliga o beneficia |
| plazos | Con sus fechas |
| vigencia y transitorios | Publicación, entrada en vigor y plazos, por separado |
| efectos | Qué cambia |
| relevancia | alta, media, baja o ninguna |
| cita literal | La frase que sustenta el dato decisivo |

**Diferencia registrada por el cierre**

| Campo | Contenido |
|---|---|
| publicación | Título e identificador |
| relevancia original | La que puso el lector |
| relevancia corregida | La del cierre |
| motivo | Por qué debió ser candidata |

## Qué se verifica antes de entregar

- [ ] Nada se calificó antes de terminar la lectura íntegra.
- [ ] Todas las publicaciones del inventario tienen nivel.
- [ ] Las dos vías de lectura usaron el mismo texto de la escala.
- [ ] Lo alto y lo medio se revisó como candidato; lo bajo está en los avisos de la guía; lo demás, en el inventario.
- [ ] Se hizo la revisión del cierre sobre las autoridades de la lista y sus diferencias quedaron en la bitácora.
- [ ] En criterios, se propusieron las de las materias del despacho y las de trascendencia nacional.
- [ ] La tabla está ordenada por importancia para el despacho, con una fila por asunto.
- [ ] No hay filas de relleno ni se quedó fuera algo por una cuota.

## Campos de la ficha que usa este método

- prioridades · materias que sigue el despacho, en orden de importancia
- perfil_tematico · materias adicionales que amplían el perfil, sobre todo en criterios
- autoridades_de_revision_del_cierre · autoridades cuyas publicaciones se revisan de nuevo si quedaron en baja o ninguna
- agenda_publica_maximo · máximo típico de asuntos en seguimiento
- destinatario_final · para quién se decide qué vale la lectura
- fuente_principal · la publicación oficial que se califica
- fuente_de_criterios · la publicación de tesis y jurisprudencia que se ordena con la regla propia

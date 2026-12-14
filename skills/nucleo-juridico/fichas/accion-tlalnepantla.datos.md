# Ficha de datos · Acción Política Juvenil Tlalnepantla

Origen: skill `accion-tlalnepantla`, versión 1.1.1 (auditada el 4 de noviembre de 2026), del repositorio público `lianfixx/ACCION-TLALNEPANTLA-`. Esta ficha alimenta el método 11, «Acción pública con evidencia».

Cómo leerla: cada renglón es «campo de la ficha → valor». Sólo aparecen valores que la skill trae. Lo que la skill no trae se dice así y no se inventa.

Esta ficha no lleva datos de personas registradas, listas de asistencia, contactos ni credenciales. La skill no nombra a dirigentes, funcionarios ni integrantes, y aquí tampoco se nombran.

## Identidad

- `organizacion_nombre` → Acción Política Juvenil Tlalnepantla. Nombre corto de la skill: «Acción Tlalnepantla». Sigla usada en el formato de evento: APJ.
- `vinculo_institucional` → comunidad juvenil vinculada con Acción Nacional en Tlalnepantla, dedicada a formación, participación, eventos, comisiones y herramientas digitales. No se presenta como la organización nacional de Acción Juvenil. No se le atribuyen personalidad jurídica, facultades, cargos ni representación que no estén documentados. La afiliación partidista es un paso distinto de conocer o asistir: acudir, registrarse o colaborar no afilia.
- `recorrido_y_ejes` → recorrido: conocer, probar, construir, liderar y abrir camino. Ejes: liderazgo público, ideas realizables, tecnología e inteligencia artificial, desarrollo profesional, comunidad y servicio, red de talento y participación de las mujeres.
- `comisiones` → seis. Sus descripciones orientan el trabajo y no confieren nombramientos ni poderes:
  - Gobierno: foros, parlamentos y modelos de Naciones Unidas.
  - Administración: registro interno, solicitudes, autorizaciones y seguimiento.
  - Comunicación: carteles, textos, calendario editorial, accesibilidad y permisos de imagen.
  - Cultura: actividades culturales, sedes, participantes, recursos y resultados.
  - Tecnología e IA: sitio, formularios, accesos, automatización, seguridad y revisión humana.
  - Mujeres al frente: encuentros, trayectorias, espacios seguros y seguimiento.
- `audiencias` → estudiantes de bachillerato, universitarios, integrantes activos, familias, instituciones educativas, invitados, autoridades, aliados, patrocinadores y público general.

## Imagen y voz

- `sistema_visual` →
  - Colores: azul y blanco, con hueso. La skill no da códigos de color para el sistema visual. Los únicos códigos que trae son de su propio distintivo: color de marca #174A8B y un símbolo en degradado de #2167B1 a #102950 sobre blanco.
  - Logotipo oficial del PAN: sólo desde el archivo auténtico y en usos autorizados. No se redibuja ni se genera con IA.
  - Mascota: cacomixtle estilizado en hueso, azul claro, cobalto y azul profundo, con relieve inspirado en Tenayuca. No es símbolo oficial del municipio ni del partido.
  - Tipografías: Source Sans 3 y Source Serif 4.
  - Carácter: comunicación juvenil, seria, accesible y local. No genérica, infantilizada ni propagandística por defecto.
- `voz_editorial` → español natural, humano, profesional, claro y didáctico. Frases directas que explican el siguiente paso. Se evitan títulos inflados, dos puntos editoriales repetidos, flechas decorativas, numeraciones sin función y lenguaje institucional vacío. Precisión temporal al hablar de propuestas, solicitudes y resultados.
- `formatos_visuales` → cuadrado 1:1 para publicaciones; vertical 4:5 para el muro; vertical 9:16 para historias y estados; horizontal 16:9 para pantalla o encabezado; A4 o carta para impresión.

## Historia

- `etapas_historicas` → tres, que no se mezclan:
  1. Iniciativa universitaria original: plataforma independiente y apartidista de estudiantes de CUDEC. De esta etapa son la presentación general y la propuesta del podcast Voces 360.
  2. Cafecito Juvenil 2026: piezas con siluetas en degradado y un ajolote como figura.
  3. Identidad vigente en Tlalnepantla: es la predeterminada para toda pieza nueva.
- `contradicciones_conocidas` → cinco:
  1. Los materiales originales dicen «apartidista» y la identidad vigente está vinculada con Acción Nacional.
  2. La figura histórica es un ajolote y la mascota vigente es un cacomixtle.
  3. Los documentos del Cafecito Juvenil traen horarios distintos.
  4. Auditorías antiguas describen canales cerrados, accesos y estados que ya cambiaron.
  5. La confirmación de importación del repositorio no es lo mismo que el identificador del código fuente en el alojamiento.
  Se resuelven por encargo, fecha y evidencia, sin elegir en silencio la versión que convenga.
- `antecedentes_eventos` →
  - Cafecito Juvenil: septiembre de 2026, Tlalnepantla. Dejó formato, plan maestro, invitaciones, cartel, aviso posterior de transporte y refrigerio, constancias y crónica. Los horarios históricos no son uniformes.
  - Parlamento Juvenil: propuesta para jóvenes de CUDEC y del CBTis 227 en el Senado o en la Cámara de Diputados, como foro breve con preparación, equipos, tribuna y votación. Todo quedó en solicitudes o pendientes: nada estaba confirmado.

## Eventos

- `formato_evento` → Formato de Evento APJ-F01, versión 1.2, del 9 de octubre de 2026. De ahí salen los once campos de la ficha maestra. Presentarlo no confirma el espacio ni autoriza gastos.
- `organo_que_decide` → el Comité. La ficha maestra registra su decisión, condiciones, autoridad, fecha y referencia. La skill no dice quiénes lo integran.

## Sitio y código

- `sitio_publico` → https://acciontlalnepantla.site
- `repositorio` → https://github.com/lianfixx/ACCION-TLALNEPANTLA- (público).
- `pila_tecnica` → React 19, Next con Vinext, Worker de Cloudflare, base D1 y almacenamiento R2, a través del servicio de alojamiento Sites.
- `comandos_de_prueba` → `npm run typecheck`, `npm run lint` y `npm test`. La skill dice en un lugar que `npm test` incluye la construcción y la validación del artefacto, y en otro lista la construcción como paso aparte.
- `docs_de_operacion` → `AGENTS.md`, `README.md`, `package.json`, el archivo de configuración de alojamiento, `docs/comisiones-operacion.md`, `docs/requisitos-activos.md`, la documentación de cada módulo, y el formato de evento y las guías de comisión en `public/documentos`.
- `corte_de_auditoria` → 3 de noviembre de 2026. Ese día se observó: el sitio «Acción Política Juvenil Tlalnepantla» activo y público, en su versión 45; el dominio y sus rutas principales respondían, y la ruta de crear cuenta mostraba el registro; el repositorio público tenía la importación de 283 archivos de esa versión en una sola confirmación; el código incluía seis comisiones, agenda, publicaciones, registro, cuentas, panel, documentos, actividades, formularios, pruebas y documentos de operación. Un despliegue exitoso no acredita cada flujo con sesión, correo, verificación, carga, respaldo o integración. Este corte caduca: se revalida en cada encargo.
- `jerarquia_fuentes_propias` → de mayor a menor:
  1. Instrucción actual y archivos aportados.
  2. Estado real del repositorio, despliegue, dominio y datos autorizados.
  3. Documentación vigente del repositorio.
  4. La conversación de trabajo «Recuperar código contexto reglas», del proyecto anterior en un asistente de IA.
  5. Formato APJ-F01 y guías de comisión.
  6. Materiales históricos: Cafecito Juvenil, Parlamento Juvenil, presentación original y Voces 360.
  7. Fuentes oficiales o académicas actuales para hechos externos.

## Podcast

- `podcast` → Voces 360.
  - Origen: propuesta de la etapa universitaria original, como espacio juvenil de conversación y análisis con contenidos profesionales, rigurosos, accesibles y plurales.
  - Estado: no consta lanzado, activo ni aprobado. Antes de reactivarlo se confirman nombre, titularidad, relación partidista, línea editorial, responsables, canales y permisos.
  - Base recuperada: episodios de 45 a 70 minutos, uno por semana y en horario fijo; difusión en varias plataformas con clips cortos; equipo base de conductor, co-conductor y co-productor; producción con cabina, micrófonos, cámaras, iluminación, mezclador de video, computadoras, programas, monitores y audio profesional; convocatoria estudiantil; campañas con posibles patrocinios en especie, derechos de nombre y aliados comerciales, todo sujeto a autorización; análisis de fortalezas y riesgos, con indicadores de alerta.
  - Las cifras demográficas y de consumo de la propuesta son históricas y no se reutilizan sin fuente actual.

## Presentaciones

- La presentación original cubre misión, visión, carácter universitario y apartidista, diferenciadores, actividades, comisiones, apoyos y ruta de expansión. Es antecedente de la primera etapa.
- Hay noticia de una versión institucional de 34 diapositivas con anexo técnico desde la 21. No se trata como disponible ni vigente sin recuperarla.

## Gobierno del trabajo

- `registro_cambios` → `CHANGELOG.md` de la skill (1.0.0 del 3 de noviembre de 2026; 1.1.0 y 1.1.1 del 4 de noviembre de 2026) y el registro del repositorio. Reglas en `ia/REGLAS.md` y `ia/PROTOCOLO.md`, que salen de `ia/politica.json`.
- `quien_confirma` → Emi.
- Descripción breve de la skill → «Eventos, comunicación y plataforma de APJ».

# Ficha de datos · MILLA ABOGADOS

Origen: skill `milla-asesoria-juridica`, edición 0.4.1 (4 de noviembre de 2026), del repositorio público `lianfixx/ASESORIAS-JURIDICAS-`. Esta ficha alimenta el método 10, «Asunto de cliente guiado».

Cómo leerla: cada renglón es «campo de la ficha → valor». Sólo aparecen valores que la skill trae. La skill distribuye su configuración en blanco (`assets/configuracion.ejemplo.json`) y manda completarla en un espacio privado, nunca dentro de la biblioteca pública. Por eso varios campos dicen «no viene en la skill»: el dato existe o debe fijarse en el despacho, pero no está publicado y aquí no se inventa.

Esta ficha no lleva datos de clientes, prospectos ni asuntos.

## Identidad del despacho

- `despacho_nombre` → MILLA ABOGADOS. El método se llama «MILLA Asesorías, metodología jurídica asistida» y la skill se titula «MILLA · Asesoría jurídica guiada». En la plantilla de configuración el nombre va como `[NOMBRE DEL DESPACHO USUARIO]`, porque la skill se licencia a otros despachos.
- `profesional_responsable` → no viene en la skill (campo en blanco en la configuración). La skill la llama «la titular»: la persona abogada que asume la responsabilidad profesional del asunto.
- `verificacion_profesional_ref` → no viene en la skill (en blanco). Debe apuntar al documento privado donde consta la habilitación profesional.
- `rol_de_quien_opera` → «por_confirmar» en la plantilla. Se fija en cada sesión: titular, persona abogada del equipo o auxiliar. Quien auxilia no se presenta como abogado.
- `domicilio_profesional` → no viene en la skill. La skill pide confirmar el domicilio profesional real antes de emitir documentos y no reutilizar datos profesionales privados de otro expediente.
- `canales_atencion` → contacto@millabogados.mx y el sitio https://millabogados.mx, públicos desde el 31 de diciembre de 2026 (dato de la firma; no viene en la skill). El correo del dominio anterior, que la skill todavía cita para licencias, ya no se usa.
- `origen_del_metodo` → «MILLA Asesorías; no implica afiliación».

## Alcance autorizado

- `pais_por_defecto` → MX (México). La skill declara su jurisdicción como «Mexico-configurable».
- `jurisdicciones_autorizadas` → no viene en la skill (lista vacía en la configuración). Se autorizan por despacho.
- `materias_aprobadas` → lista vacía en la configuración. La skill trae módulos completos para familiar y laboral en México, y una ruta de investigación para civil, mercantil, administrativo, fiscal, penal, amparo, corporativo, sucesorio y registral, seguridad social y otra jurisdicción. Las materias sin módulo se tratan como ruta de investigación, no como especialidad aprobada.
- `acciones_externas_requieren_autorizacion` → verdadero. Toda acción externa (enviar, presentar, firmar, pagar, contactar) pide autorización específica.

## Honorarios y seguimiento

- `politica_honorarios_ref` → no viene en la skill (en blanco). Sin política aprobada no se cotiza con cifras.
- `anticipo_porcentaje_aprobado` → no viene en la skill (en blanco). No se usa un porcentaje por costumbre.
- `politica_seguimiento_ref` → no viene en la skill (en blanco). Sin política aprobada no se fija una cadencia obligatoria de recordatorios.
- `politica_conservacion_ref` → no viene en la skill (en blanco).

## Privacidad y tecnología

- `aviso_privacidad_ref` → no viene en la skill (en blanco). Debe apuntar al aviso vigente del despacho.
- `usos_secundarios_de_datos` → lista vacía: ninguno autorizado por defecto.
- `proveedores_tecnologia_aprobados` → lista vacía: ninguno aprobado por defecto. Se aprueban uno por uno antes de usar información de un asunto.
- `espacio_privado_expedientes` → no viene en la skill. La regla sí: la configuración real, el estado de cada asunto y los expedientes viven en un espacio privado, fuera del repositorio.

## Documentos

- `prefijo_folio` → MA. Encabezado superior derecho en cada página: `[NOMBRE DEL CLIENTE] | MA-[INICIALES]/[NN]`. El prefijo MA es el de la plantilla original. Un despacho con licencia usa el suyo, y los ejemplos MA no autorizan a presentarse como afiliado.
- `paleta_documentos` → fondo blanco; azul #17365D en encabezados; azul claro #EAF1F8 en recuadros; gris #667085 en notas; cuerpo #202733. La skill los da como valores propuestos del modelo base editable, no como medición exacta de una edición final.
- `membrete_y_firmas` → no vienen en la skill. Cada despacho usa membrete, responsables, firmas y canales propios dentro del alcance de su licencia.
- Títulos de documento que la skill fija para MILLA ABOGADOS:
  - «DIAGNÓSTICO JURÍDICO FAMILIAR PRELIMINAR»
  - «DIAGNÓSTICO JURÍDICO LABORAL PRELIMINAR»
  - «Propuesta Preliminar de Bases para la Regularización de Alimentos, Convivencia e Información Parental»
  - «Proyecto de Convenio Integral de Alimentos, Convivencia e Información Parental»
  - Apartado de ruta dentro del diagnóstico: «ruta de MILLA ABOGADOS»
- Primera página: leyenda «DOCUMENTO PARA EL CLIENTE» o «BORRADOR PARA REVISIÓN», título, subtítulo del problema, cuadro de datos del asunto, recuadro azul de alcance, leyenda gris de confidencialidad y pie «Página X de Y».

## Tono

- Mensajes a consultantes y prospectos: firmes, cordiales, profesionales y naturales, de 35 a 90 palabras. Uno de los casos de evaluación admite hasta unas 140 palabras cuando el mensaje pide varios documentos.
- Guía a quien opera: prosa de 150 a 250 palabras, sin grandilocuencia.
- Las personas se nombran por su papel («la consultante», «la hija mayor»), no por nombre, en ejemplos y registros.

## Edición, licencia y gobierno

- Edición → 0.4.1, del 4 de noviembre de 2026. Idioma es-MX. Estado: piloto supervisado. Revisión jurídica: pendiente.
- `licencia_distribucion` → LicenseRef-MILLA-Professional-1.0. Licencia profesional propietaria desde la edición 0.3.0: exige licencia escrita, vigente y pagada. Modalidades sugeridas: individual, para firma, y empresarial o de integración por negociación separada. Precios y duración no se publican: se fijan por escrito en cada operación. Las ediciones 0.2.0 y 0.2.1 salieron bajo Apache-2.0 y esa autorización no se revoca para quien las obtuvo. El guion de control `scripts/control.py` conserva su aviso Apache-2.0.
- Titularidad → el archivo de licencia dice «Copyright © 2026 Yohualli Emiliano García Milla y colaboradores». El archivo de avisos dice «Copyright 2026 lianfixx y las personas contribuyentes».
- `revisor_cambios_juridicos` → no viene en la skill (en blanco).
- `mantenedor_tecnico` → no viene en la skill (en blanco).
- `registro_cambios` → `CHANGELOG.md` de la skill y del repositorio. Reglas en `ia/REGLAS.md` y `ia/PROTOCOLO.md`, que salen de `ia/politica.json`.
- `quien_confirma` → Emi.
- Repositorio → https://github.com/lianfixx/ASESORIAS-JURIDICAS-

## Fuentes de la edición

Registradas en `assets/fuentes.json`, consultadas el 4 de octubre de 2026:

- Jurídicas, publicadas por la Cámara de Diputados: Ley Federal del Trabajo; Ley Federal de Protección de Datos Personales en Posesión de los Particulares; Ley General de Mecanismos Alternativos de Solución de Controversias; Código Nacional de Procedimientos Civiles y Familiares.
- De licencias: texto de la licencia Apache 2.0 y la guía de licenciamiento de repositorios de la plataforma donde vive el repositorio.
- Técnicas: diez fuentes sobre construcción de skills. El registro anota una discrepancia sin resolver entre tres de ellas.

Estas fuentes son punto de partida fechado. El método obliga a consultar el derecho vigente en cada asunto.

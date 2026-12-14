# Método 7 (parte b) · Correo de un solo envío: estados

Origen: skill `indep` 1.2.0 (4 de noviembre de 2026), hecha para Castorena Abogados. Aquí va el método sin los datos de esa firma.

Esta parte cubre el reporte diario que se manda por correo después de un cotejo (método 2): un solo resultado por fecha, un solo remitente, y un registro de estados que impide mandarlo dos veces aunque la llamada de envío se corte a la mitad. La parte del monitor que decide cuándo corre está en la otra mitad del método 7.

En este texto, «el titular» es la persona a quien se le reporta (ficha: `personas.titular`) y «el superior» es quien recibe, si acaso, un borrador que el titular copia y envía por su cuenta (ficha: `personas.superior`).

## Cuándo se usa

- Al preparar y mandar el reporte diario de un seguimiento.
- Cuando una llamada de envío se cortó, tardó de más o respondió ambiguo, y hay que saber si el correo salió.
- Al cambiar de remitente (de una IA a otra, o de un entorno a otro).
- Al retomar el trabajo y encontrar un envío sin estado final.

No se usa para correos a terceros ni para avisos que no sean el reporte diario: esos pasan siempre por el aviso previo al titular.

## El método por pasos

### Paso A. Decidir el único resultado del día

Hay un resultado diario por fecha hábil, con la fecha en la zona horaria del trabajo (ficha: `trabajo.zona_horaria`). Los tres resultados se excluyen entre sí:

1. **Cotejado con cambios.**
2. **Cotejado sin coincidencias.**
3. **Pendiente de verificar.**

«Cotejado…» exige el PDF oficial completo de esa fecha y de todas las ediciones nuevas pendientes, todas las páginas leídas y todos los asuntos comparados. «Pendiente de verificar» solo procede en la primera ejecución a la hora de corte o después (ficha: `envio_diario.hora_corte`), si la lectura completa sigue bloqueada y no se ha enviado ningún resultado del día. Antes de esa hora, se reintenta. Si la fecha es oficialmente inhábil y no hubo edición, no se manda ni «pendiente» ni «sin coincidencias» por esa fecha.

### Paso B. Aviso previo y destinatario

- No sale ningún correo a nadie sin avisarle antes al titular: destinatario, propósito y adjuntos. Se guarda la constancia real del aviso.
- Única excepción: el reporte diario que el responsable diario verificado le manda al propio titular (ficha: `seguimiento.responsable_diario`).
- En una ejecución sin nadie presente y sin canal para avisar, se deja preparado y no se envía.
- El reporte diario va solo al titular, sin copias (ficha: `envio_diario.destinatario`). El superior solo recibe un **borrador dentro del correo al titular**; nunca se le envía de forma automática.
- Los colaboradores automáticos no envían nada.

### Paso C. Control antes y después de enviar

0. Comprobar que hay autorización y aviso previo real. Si falta, el estado es `pendiente_aviso_previo`. No equivale a `envio_incierto` ni a entrega.
1. Leer `envios_por_fecha` en el registro de operación **y** el buzón real de enviados para la fecha hábil. Los correos de entrega o de corrección no cuentan como reporte diario.
2. Si ya salió un resultado de esa fecha, no se manda otro ni el contrario. Si el registro y el buzón difieren, se investiga. Si el buzón no se puede consultar, no se envía a ciegas.
3. Adjuntar el control vigente. Si no cambió, los mismos bytes.
4. Revisar destinatario único, asunto, ediciones, páginas, fechas y nombre real del adjunto. **Antes de la llamada**, guardar en `envios_por_fecha[AAAA-MM-DD]` el estado `preparado_para_enviar` con ID de operación o de intento, destinatario, asunto exacto, hora con zona y huellas del cuerpo y del adjunto. Releer el registro remoto y el buzón justo antes de llamar.
5. Cambiar a `envio_incierto` **antes** de ejecutar la llamada. Significa que pudo haber salido y no está confirmado. Cuando la respuesta trae un ID, guardarlo y verificar el mensaje en Enviados antes de registrar `enviado_verificado`. Un borrador o una petición iniciada no prueban entrega.
6. Si hay corte, espera agotada o respuesta ambigua: se queda en `envio_incierto` y se busca en Enviados por fecha de la edición, asunto, destinatario e ID. **Una búsqueda vacía no prueba que no fue aceptado y no autoriza reintentar.** Tampoco se manda el resultado alternativo. Se resuelve con una respuesta inequívoca del proveedor de que no lo aceptó, o con prueba positiva de que existe. `rechazado_no_enviado` solo con evidencia de no aceptación; entonces puede prepararse un intento nuevo, sin borrar el anterior.
7. Guardar el recibo en el registro compartido de operación y consolidarlo en una **entrega nueva de continuidad**. Nunca se modifica una entrega completa. Si la consolidación falla, se conserva el recibo y se marca sincronización pendiente; eso jamás habilita un segundo correo. Una mejora posterior de estilo tampoco justifica otro correo.

### Paso D. Relevo de remitente

La participación de otra IA no desplaza al responsable. Para relevarlo:

1. Comprobar el buzón y la programación del entorno nuevo.
2. Resolver los envíos inciertos.
3. Pausar el envío del anterior.
4. Actualizar ambas configuraciones bajo reserva.
5. Verificar el relevo antes de habilitar al nuevo remitente.

Nunca hay dos remitentes «por respaldo».

## Reglas y frenos

- Un envío marcado `envio_incierto` no se libera porque venció una reserva, cambió la IA o pasó el tiempo.
- `envios_por_fecha` y todos los intentos se conservan al renovar, recuperar o cerrar una reserva.
- Sin llave de idempotencia del proveedor, el procedimiento limita el riesgo pero no garantiza un solo envío exacto. No se inventan ID, encabezados ni capacidades del proveedor.
- Un correo preparado no se registra como enviado.
- Si no se puede revisar el buzón o el envío quedó incierto: no reenviar a ciegas, buscar el mensaje y resolver el estado.
- Si falta la herramienta de envío con adjuntos y confirmación: preparar el correo; no mandarlo por otro canal ni afirmar que salió.
- No se manda un correo de prueba para comprobar acceso.
- Donde el entorno lo permite, hay frenos automáticos: confirmación antes de cualquier envío y bloqueo de correos o borradores a otro destinatario o con copia o copia oculta. No sustituyen estas reglas.

**Redacción.** Natural, breve y clara. Primero el resultado, luego la novedad concreta y al final solo el pendiente que importa. Sin frases burocráticas. En un texto para personas no aparecen la palabra «usuario», referencias a la IA ni detalles de herramientas. La fuente se nombra con el patrón de la ficha (ficha: `control.redaccion_fuente`); si la fuente es indirecta, se escribe la limitación concreta. Los términos originales de una visita se conservan. Los vínculos son oficiales y verificados: no se fabrican por patrón.

## Formatos y plantillas

**Estados de un envío:**

| Estado | Qué significa | Qué permite |
|---|---|---|
| `pendiente_aviso_previo` | Falta la autorización o el aviso real al titular | Dejar preparado; no enviar |
| `preparado_para_enviar` | Todo revisado y registrado antes de la llamada | Releer registro y buzón, y llamar |
| `envio_incierto` | La llamada empezó; pudo salir y no está confirmado | Buscar y resolver; nunca reintentar ni mandar el resultado alterno |
| `enviado_verificado` | Hay ID y el mensaje se vio en Enviados | Guardar recibo y consolidar |
| `rechazado_no_enviado` | Hay evidencia de que el proveedor no lo aceptó | Preparar un intento nuevo sin borrar el anterior |

**Asuntos exactos** (ficha: `envio_diario.asuntos`):

```
[Fuente] | AAAA-MM-DD | Cotejado con cambios
[Fuente] | AAAA-MM-DD | Cotejado sin coincidencias
[Fuente] | AAAA-MM-DD | Pendiente de verificar
```

**Registro de un intento** en `envios_por_fecha[AAAA-MM-DD]`: estado, ID de operación o de intento, destinatario, asunto exacto, hora con zona, huella del cuerpo, huella y tamaño del adjunto; después, ID real del mensaje y comprobación en Enviados.

**Estructura del mensaje.** HTML limpio para celular más su equivalente en texto plano (`multipart/alternative`). Tipografía del sistema, fondo blanco, texto gris oscuro, divisores discretos; sin tarjetas, iconos ni degradados. Orden:

1. título y fecha de corte;
2. estado inequívoco y conclusión de una línea;
3. número y fecha de cada edición realmente revisada, total de páginas y alcance;
4. si hubo cambios, lista compacta: identificador, expediente, acto, fecha del acto, publicación y página, vínculo oficial verificado;
5. pendiente relevante;
6. nombre del archivo adjunto;
7. cuando aplica, divisor y la etiqueta «Borrador para [destinatario] · listo para copiar»: saludo, dos o tres párrafos cortos y firma (ficha: `envio_diario.firma`).

Plantilla HTML. Los datos se escapan y nunca sale con corchetes sin reemplazar:

```html
<!doctype html>
<html lang="es">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"></head>
<body style="margin:0;background:#fff;color:#303030;font-family:system-ui,-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif;line-height:1.55">
  <main style="max-width:680px;margin:0 auto;padding:24px 18px">
    <h1 style="font-size:22px;margin:0 0 6px">[Título]</h1>
    <p style="color:#666;margin:0 0 20px">Corte: [fecha local]</p>
    <p><strong>[Estado exacto]</strong><br>[Conclusión verificada de una línea]</p>
    <p>[Ediciones, fechas, páginas y alcance efectivamente revisados]</p>
    <ul><li>[Solo las novedades verificadas, con vínculo oficial]</li></ul>
    <p>[Pendiente relevante, si corresponde]</p>
    <p><strong>Adjunto:</strong> [nombre exacto del archivo]</p>
    <hr style="border:0;border-top:1px solid #ddd;margin:24px 0">
    <h2 style="font-size:16px;margin:0 0 12px">Borrador para [destinatario] · listo para copiar</h2>
    <p>[Borrador, únicamente cuando corresponda]</p>
  </main>
</body>
</html>
```

## Qué se verifica antes de entregar

- Hay un solo resultado para la fecha, y corresponde a lo que de verdad se leyó.
- El aviso previo existe y tiene constancia, o aplica la excepción del reporte diario al titular.
- Registro y buzón se leyeron antes de llamar y coinciden.
- El estado `preparado_para_enviar` quedó guardado antes de la llamada, con huellas del cuerpo y del adjunto.
- Un solo destinatario, sin copias; asunto exacto; adjunto con el nombre real y los bytes vigentes.
- El estado final es terminal y real: `enviado_verificado` con ID y mensaje visto en Enviados, o un pendiente explícito (`pendiente_aviso_previo`, `envio_incierto`) sin reenvío.
- El recibo quedó en el registro de operación y en una entrega nueva de continuidad.
- No quedó ningún corchete de plantilla, ningún vínculo inventado ni ninguna mención de herramientas en el texto.

## Campos de la ficha que usa este método

- `trabajo.zona_horaria` · zona con la que se fecha el resultado diario.
- `personas.titular` · a quién se le reporta y se le avisa antes de cualquier correo.
- `personas.superior` · quién recibe solo un borrador dentro del correo al titular.
- `seguimiento.responsable_diario` · único remitente configurado, y dónde consta su verificación.
- `envio_diario.destinatario` · cuenta que recibe el reporte diario.
- `envio_diario.hora_corte` · hora desde la que puede salir «Pendiente de verificar».
- `envio_diario.asuntos` · los tres asuntos exactos, con el nombre de la fuente.
- `envio_diario.etiqueta_borrador` · rótulo del borrador para el superior.
- `envio_diario.saludo` · fórmula de saludo del borrador.
- `envio_diario.firma` · firma del borrador.
- `envio_diario.ejemplos` · dónde viven los correos de ejemplo corregidos por el titular, que sirven de pauta de tono.
- `control.redaccion_fuente` · cómo se nombra la fuente revisada.
- `reglas_del_lugar.instrucciones_fechadas` · instrucciones del titular sobre avisos y envíos, con su fecha.

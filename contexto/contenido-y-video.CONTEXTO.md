---
tipo: "contexto"
cerebro: "Contenido y video"
generado: "tools/generar.py · no editar a mano: se reescribe cada día"
---

# Contexto para cualquier IA · Contenido y video

Soy Emi (Yohualli Emiliano García Milla). Este es el cerebro «Contenido y video» de mi Matriz General (https://github.com/lianfixx/MATRIZ · https://matriz.milla-abogados.workers.dev). Creación de videos y contenido: Vox Studio, Pizarra Studio, MILLA Video Studio, X, Instagram, TikTok, LinkedIn, la matriz de redes (REDES) e historias de Instagram.

## Cómo trabajar

1. La fuente de verdad es GitHub (`lianfixx`), no esta conversación ni lo que recuerdes.
2. Antes de cambiar un repositorio, lee su `AGENTS.md`, `ia/REGLAS.md` e `ia/PROTOCOLO.md`.
3. Todo cambio se registra en el mismo commit, en `CHANGELOG.md`, con la línea `Agente:`.
4. Si no puedes escribir en el repositorio, termina con un bloque «Registro pendiente para el repositorio» con la entrada completa y los cambios exactos. No digas «guardado» si no escribiste.
5. No envíes correos, no publiques, no contrates ni cambies reglas sin confirmación expresa de Emi.
6. Nada de datos de clientes (nombres, expedientes, montos) en repositorios públicos ni en la Matriz.

## Repositorios de este cerebro

### VIDEOS-IA-SKILL-MILLA (público)

https://github.com/lianfixx/VIDEOS-IA-SKILL-MILLA · último cambio: 11 dic 2026

Un método portable para producir videos de MILLA ABOGADOS: investigación, guion, conexiones, voz, imágenes, música, montaje y revisión. Incluye una skill, instrucciones para otras IAs, utilidades y un compositor nuevo.

Skills: `editor-studio`, `milla-video-studio`, `pizarra-studio`, `vox-studio`

Último registro: 11 dic 2026 · Radar por API con relevo de la suscripción · Agente: Claude Code (subagente en una sesión en la nube; modelo Claude Opus 5.5)
Pendiente: Emi agrega los secretos `ANTHROPIC_API_KEY` y `APIFY_TOKEN`; activa «Allow GitHub Actions to create and approve pull requests» si quiere que el PR lo abra Actions; agrega este repositorio con escritura a las fuentes de la tarea programada (el 30/11/2026 no pudo subir `radar/2026-S49`: 403); pega el párrafo de `docs/relevo-api.md` en la tarea y, de preferencia, la mueve a una hora después de la API. Primera prueba: correr el workflow en modo seco.

### X (público)

https://github.com/lianfixx/X · último cambio: 29 dic 2026

Skill para planear, redactar, revisar, publicar con aprobación (API oficial de X) y medir las publicaciones de @emilianomilla en X, apoyada en el código público del algoritmo de X (xai-org/x-algorithm).

Skills: `x-viral`

Último registro: 28 dic 2026 · Algoritmo de X por la API: el commit de X ya está en un pull request abierto · Agente: GitHub Actions (workflow «algoritmo-api.yml», corrida [teléfono]), sin modelo
Pendiente: que Emi revise y fusione el pull request abierto.

### HISTORIAS- (público)

https://github.com/lianfixx/HISTORIAS- · último cambio: 28 dic 2026

Método, motor y memoria para hacer las historias de Instagram de Emi con cualquier IA: la IA pregunta, propone y dibuja; Emi decide.

Skills: `historias-studio`

Último registro: 27 dic 2026 · Revisión semanal del nicho (21 al 27 de diciembre) · Agente: Claude Code (sesión en la nube, tarea programada)
Pendiente: catalogar las 11 fotos de `personal/_fotos` al pedirse la primera secuencia; la box de Emi sigue sin saldo; Emi no ha respondido si la revisión semanal sigue o se pausa.

### REDES (público)

https://github.com/lianfixx/REDES · último cambio: 30 dic 2026

La capa de decisión por encima de las skills de cada red (X, LinkedIn, TikTok, Instagram) y de video (Vox Studio, Pizarra Studio, Editor Studio, MILLA Video Studio, Historias Studio). Registra las ideas, decide en qué red y formato sale cada una, arma el calendario de todas…

Skills: `matriz-redes`

Último registro: 15 dic 2026 · Revisión botón por botón y guía del panel · Agente: Claude Code (claude-opus-5-5), tarea «Llevar segundo factor y revisión completa a tus otros paneles» del canal indep-castorena
Pendiente: nada.

### Instagram (público)

https://github.com/lianfixx/Instagram · último cambio: 13 nov 2026

Skill para planear, redactar, revisar, entregar para publicar y medir los Reels, publicaciones del feed y carruseles de la cuenta personal de Emi en Instagram. Pilares: IA + Derecho en México, estilo de vida y gym y opinión política. Sirve en cualquier IA.

Skills: `instagram-studio`

Último registro: 13 nov 2026 · instagram-studio 1.0.1: correcciones de la auditoría independiente · Agente: Claude Code (sesión en la nube)
Pendiente: - Avisar a Emi y a Matriz de Redes que el Reel de Vox necesita la voz de Emi o la etiqueta.

### TikTok (público)

https://github.com/lianfixx/TikTok · último cambio: 6 dic 2026

Skill de la cuenta personal de Emi en TikTok: decide qué video hacer, para quién y cómo engancha en los primeros segundos; prepara la descripción, los hashtags, la portada y el calendario; entrega el paquete aprobado para que Emi lo publique, y mide.

Skills: `tiktok-studio`

Último registro: 6 dic 2026 · Fuentes de TikTok verificadas · Agente: GitHub Actions (workflow fuentes.yml)

### LinkedIn (público)

https://github.com/lianfixx/LinkedIn · último cambio: 30 dic 2026

Skill para planear, redactar, revisar, entregar para publicar y medir lo que Emi publica en su perfil personal de LinkedIn (linkedin.com/in/emiliano-milla). Sirve en cualquier IA.

Skills: `linkedin-pro`

Último registro: 30 dic 2026 · Revisión del perfil y diez publicaciones borradas por orden de Emi · Agente: Claude Code (sesión en la nube)
Pendiente: respuestas de Emi; anotar mapa y The Economist con `publicado`; revisión semanal de fuentes vencida; corregir los posts del 13 y 16/11, porque Hacienda publicó los sectores en el DOF del 27/11 (Acuerdo [expediente]).

### video-vox (público)

https://github.com/lianfixx/video-vox · último cambio: 14 jul 2026

Crea shorts verticales animados estilo Vox / documental educativo sobre cualquier tema, de punta a punta, con Claude Code + Remotion.

Skills: `video-vox`

## Tareas programadas

- Revisión semanal del algoritmo de X (x-viral) · Lunes 12:47 · última: 21 dic 2026, bien · repo `X`
- Revisión semanal del nicho de historias · Domingos 18:47 · última: 27 dic 2026, bien · repo `HISTORIAS-`
- Radar semanal de tendencias de video · Domingos 21:23 · última: 20 dic 2026, bien según el latido; esta revisión no alcanza su repositorio para comprobar que dejó cambios. Su turno de hoy (21:23) es posterior · repo `VIDEOS-IA-SKILL-MILLA`
- Matriz de Redes · paquete semanal (y revisión mensual el primer domingo) · Domingos 19:47 · última: 27 dic 2026, terminó, pero por tercera semana sin cambios en su repositorio (14, 20 y 27/12); revisar si su texto aún depende de add_repo · repo `REDES`
- Redes: analizar inspiración del panel · Diario 13:17 y 21:17 · última: 27 dic 2026, bien · repo `REDES`
- LinkedIn · revisión semanal de fuentes · Lunes 13:19 · última: 21 dic 2026, bien · repo `LinkedIn`

## Skills instaladas en Claude

- `vox-studio` · `VIDEOS-IA-SKILL-MILLA`
- `milla-video-studio` · `VIDEOS-IA-SKILL-MILLA`
- `editor-studio` · `VIDEOS-IA-SKILL-MILLA`
- `x-viral` · `X`
- `canal-emi` · sin repositorio

// Matriz · panel. Datos: matriz.json (público). Edición: /api con la contraseña de Emi.
// El espacio 3D (three.js, servido desde este mismo sitio) se carga después de pintar lo esencial.

const MESES = ["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sep", "oct", "nov", "dic"];
const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
const esFecha = (s) => /^\d{4}-\d{2}-\d{2}$/.test(String(s || ""));
const f = (iso) => (esFecha(String(iso).slice(0, 10)) ? (([a, m, d]) => `${+d} ${MESES[m - 1]} ${a}`)(String(iso).slice(0, 10).split("-")) : esc(iso || "sin dato"));
const hoyISO = () => new Date(Date.now() - 6 * 3600e3).toISOString().slice(0, 10);
const $ = (s) => document.querySelector(s);
const reducido = matchMedia("(prefers-reduced-motion: reduce)").matches;
const angosto = () => matchMedia("(max-width: 860px)").matches;

const S = { D: null, editor: false, configurado: false, cerebro: null, espacio: null };
// La guía «Así funciona» se muestra hasta que Emi la cierra en este equipo; el botón «?» la vuelve a abrir.
try { S.guiaVista = localStorage.getItem("matriz.guia") === "vista"; } catch { S.guiaVista = false; }

// ---------------------------------------------------------------- utilidades de interfaz

function avisar(t) {
  const a = $("#aviso");
  a.textContent = t;
  a.classList.add("ver");
  clearTimeout(avisar.t);
  avisar.t = setTimeout(() => a.classList.remove("ver"), 2600);
}
async function copiar(texto, mensaje) {
  try { await navigator.clipboard.writeText(texto); avisar(mensaje); }
  catch {
    const t = document.createElement("textarea");
    t.value = texto; t.style.position = "fixed"; t.style.opacity = "0";
    document.body.appendChild(t); t.select();
    try { document.execCommand("copy"); avisar(mensaje); } catch { avisar("No se pudo copiar"); }
    t.remove();
  }
}
async function api(ruta, cuerpo) {
  const r = await fetch(ruta, cuerpo === undefined ? { credentials: "same-origin" } : {
    method: "POST", credentials: "same-origin", headers: { "Content-Type": "application/json" }, body: JSON.stringify(cuerpo),
  });
  const j = await r.json().catch(() => ({}));
  if (!r.ok) throw Object.assign(new Error(j.error || "No se pudo completar."), { status: r.status, datos: j });
  return j;
}
function chispa(valores, alto = 44, tope = 0) {
  const n = valores.length, max = Math.max(1, tope, ...valores), w = 300;
  const x = (i) => (n === 1 ? w : (i / (n - 1)) * (w - 6) + 3);
  const y = (v) => alto - 4 - (v / max) * (alto - 10);
  const pts = valores.map((v, i) => `${x(i).toFixed(1)},${y(v).toFixed(1)}`);
  return `<svg class="chispa" viewBox="0 0 ${w} ${alto}" preserveAspectRatio="none" aria-hidden="true">
    <path class="area" d="M${pts[0]} L${pts.join(" L")} L${x(n - 1)},${alto} L${x(0)},${alto} Z"/>
    <path class="trazo" d="M${pts.join(" L")}" vector-effect="non-scaling-stroke"/>
    <circle cx="${x(n - 1)}" cy="${y(valores[n - 1])}" r="3"/></svg>`;
}
const miniBarras = (v) => { const m = Math.max(1, ...v); return `<span class="mini-barras" aria-hidden="true">${v.map((x) => `<i style="height:${Math.max(2, Math.round((x / m) * 16))}px"></i>`).join("")}</span>`; };
const COLORES = { "Claude": "#ece9e4", "ChatGPT · Codex": "#9fb7a6", "Gemini": "#8fa3c4", "Muse": "#c7a6d9", "Emi": "#ff5a1f", "GitHub Actions": "#5d5b56", "Otra": "#3d3c39" };

// ---------------------------------------------------------------- Guardián (seguridad y privacidad)
// Datos: matriz.json → guardian (lo escribe tools/guardian.py). Solo conteos: el detalle es privado.

const GRAV = { critico: "crítico", alto: "alto", medio: "medio", bajo: "bajo", info: "aviso" };
const TONO_VEREDICTO = { "Fortaleza": "bien", "Vigilante": "bien", "Expuesto": "acento", "En riesgo": "alerta" };
const TONO_ESTADO = { "Bien": "bien", "Revisar": "", "Atender": "acento", "En riesgo": "alerta" };

function escudo(puntaje, veredicto) {
  const r = 34, largo = 2 * Math.PI * r, lleno = (Math.max(0, Math.min(100, puntaje)) / 100) * largo;
  const color = { bien: "var(--bien)", acento: "var(--acento)", alerta: "var(--alerta)" }[TONO_VEREDICTO[veredicto]] || "var(--tinta)";
  return `<svg class="escudo ${reducido ? "" : "late"}" viewBox="0 0 84 84" role="img" aria-label="${puntaje} de 100, ${esc(veredicto)}">
    <circle cx="42" cy="42" r="${r}" fill="none" stroke="var(--linea-2)" stroke-width="6"/>
    <circle class="anillo" cx="42" cy="42" r="${r}" fill="none" stroke="${color}" stroke-width="6" stroke-linecap="round"
      stroke-dasharray="${lleno.toFixed(1)} ${largo.toFixed(1)}" transform="rotate(-90 42 42)" style="--largo:${largo.toFixed(1)}"/>
    <text x="42" y="47" text-anchor="middle" class="escudo-cifra">${puntaje}</text></svg>`;
}

function tarjetaGuardian(G, retraso) {
  if (!G || typeof G.puntaje !== "number") return "";
  const hist = (G.historial || []).map((h) => h.puntaje).filter((v) => typeof v === "number");
  const filas = Object.values(G.chequeos || {}).map((c) => {
    const cuenta = Object.entries(c.conteo || {}).map(([k, n]) => `${n} ${GRAV[k] || esc(k)}`).join(" · ") || "sin hallazgos";
    return `<details class="chequeo"><summary><span class="nombre">${esc(c.icono)} ${esc(c.nombre)}</span>
      <span class="pastilla ${TONO_ESTADO[c.estado] || ""}">${esc(c.estado)}</span><span class="sub">${cuenta}</span></summary>
      <p><b>Por qué importa.</b> ${esc(c.por_que)}</p><p><b>Cómo lo arreglas.</b> ${esc(c.como)}</p></details>`;
  }).join("");
  return `<section class="tarjeta guardian" style="animation-delay:${retraso}s">
    <h2>Guardián · seguridad y privacidad</h2>
    <div class="guardian-cabeza">${escudo(G.puntaje, G.veredicto)}
      <div><div class="cifra">${G.puntaje}<small>/100</small></div>
      <span class="pastilla ${TONO_VEREDICTO[G.veredicto] || ""}">${esc(G.veredicto)}</span>
      <div class="tenue" style="font-size:12.5px;margin-top:6px">Revisión del ${f(G.fecha)} · todos tus repositorios</div></div></div>
    ${hist.length > 1 ? chispa(hist, 44, 100) : ""}
    <div class="filas">${filas}</div>
    <p class="tenue" style="margin:10px 0 0;font-size:12px">Aquí solo hay conteos. Qué repositorio y qué archivo está en el detalle privado. Toca cada chequeo para ver por qué importa y cómo se arregla.</p>
  </section>`;
}

// ---------------------------------------------------------------- Vigilante (semáforo de las automatizaciones)
// Datos: matriz.json → vigilante (lo escribe tools/vigilante.py cada 10 minutos). Solo nombres, estados y detalle.

const VIG = { ok: ["En orden", "bien"], pendiente: ["En espera", ""], atencion: ["Atención", "acento"], falla: ["Falla", "alerta"] };
const VIG_QUIEN = { emi: "te toca a ti", relevo: "lo atiende el relevo de Claude", vigilante: "lo repara el vigilante" };

function tarjetaVigilante(V, retraso) {
  if (!V || !Array.isArray(V.chequeos)) return "";
  const r = V.resumen || {}, malos = V.chequeos.filter((c) => c.estado !== "ok");
  const luz = r.falla ? "falla" : r.atencion ? "atencion" : "ok";
  const cuentas = ["ok", "pendiente", "atencion", "falla"].filter((e) => r[e]).map((e) => `<span class="pastilla ${VIG[e][1]}">${r[e]} ${VIG[e][0].toLowerCase()}</span>`).join(" ");
  const filas = malos.map((c) => `<div class="fila"><span class="nombre">${esc(c.nombre)}</span><span class="pastilla ${VIG[c.estado]?.[1] || ""}">${VIG[c.estado]?.[0] || esc(c.estado)}</span>
    <span class="sub">${esc(c.area)} · ${esc(c.detalle)}${VIG_QUIEN[c.quien] ? ` · ${VIG_QUIEN[c.quien]}` : ""}</span></div>`).join("");
  return `<section class="tarjeta" style="animation-delay:${retraso}s">
    <h2>Vigilante · tus automatizaciones</h2>
    <div style="display:flex;gap:6px;flex-wrap:wrap;align-items:center"><span class="pastilla ${VIG[luz][1]}">${luz === "ok" ? "Todo corre" : VIG[luz][0]}</span>${cuentas}</div>
    ${filas ? `<div class="filas">${filas}</div>` : `<p class="tenue" style="margin:10px 0 0">Todo lo que se revisa está en orden.</p>`}
    <p class="tenue" style="margin:10px 0 0;font-size:12px">Revisión del ${f(V.revisado)} a las ${esc(String(V.revisado).slice(11, 16))}. Revisa cada 10 minutos tareas por API, boletines, rutinas de Claude y paneles.</p>
  </section>`;
}

// ---------------------------------------------------------------- vista «Hoy»

function vistaHoy() {
  const D = S.D, M = D.metricas || { cerebros: {} }, inv = D.inventario || {};
  const semanas = M.commits_por_semana || [0];
  const esta = semanas.at(-1) || 0, pasada = semanas.at(-2) || 0, dif = esta - pasada;
  const cerebros = D.cerebros.map((c) => ({ c, m: M.cerebros?.[c.id] || {} }));
  const maxSem = Math.max(1, ...cerebros.map((x) => x.m.esta_semana || 0));

  // Lo que pide atención, en orden de urgencia
  const atencion = [];
  for (const { c } of cerebros) for (const p of (c.tablero?.pendientes || [])) if (!p.hecho && p.vence && p.vence < hoyISO()) atencion.push({ t: `Vencido: ${esc(p.texto)}`, sub: `${esc(c.nombre)} · venció el ${f(p.vence)}`, ir: c.id, nivel: "alerta" });
  for (const t of (inv.tareas || [])) if (String(t.resultado || "").startsWith("falló")) atencion.push({ t: `Falló «${esc(t.nombre)}»`, sub: `${f(t.ultima_corrida)} · ${esc(t.resultado.replace(/^falló:?\s*/, ""))}`, ir: t.cerebro !== "matriz" ? t.cerebro : "", nivel: "alerta" });
  for (const v of (M.vencimientos || [])) if (v.dias <= 30) atencion.push({ t: esc(v.nombre), sub: v.dias < 0 ? "vencido" : `vence en ${v.dias} días · ${f(v.fecha)}`, nivel: v.dias <= 7 ? "alerta" : "" });
  for (const c of (D.vigilante?.chequeos || [])) if (c.estado === "falla" || (c.estado === "atencion" && c.quien === "emi")) atencion.unshift({ t: `Vigilante: ${esc(c.nombre)}`, sub: `${esc(c.detalle)} · mira la tarjeta del Vigilante`, nivel: "alerta" });
  if (D.guardian && ["Expuesto", "En riesgo"].includes(D.guardian.veredicto)) atencion.unshift({ t: `Guardián: ${D.guardian.puntaje}/100 · ${esc(D.guardian.veredicto)}`, sub: "seguridad y privacidad de tus repositorios · mira la tarjeta del Guardián", nivel: "alerta" });
  for (const r of (D.por_clasificar || [])) atencion.push({ t: `Repositorio nuevo: ${esc(r.nombre)}`, sub: "se acomodará en su cerebro", nivel: "" });
  for (const { c, m } of cerebros) if ((m.dias_sin_movimiento ?? 0) > 21) atencion.push({ t: `${esc(c.nombre)} lleva ${m.dias_sin_movimiento} días quieto`, sub: "ningún cambio en sus proyectos", ir: c.id, nivel: "" });

  // Pendientes más urgentes de todos los cerebros
  const urgentes = cerebros.flatMap(({ c }) => (c.tablero?.pendientes || []).filter((p) => !p.hecho).map((p) => ({ ...p, c })))
    .sort((a, b) => (b.alta - a.alta) || (a.vence || "9999").localeCompare(b.vence || "9999")).slice(0, 6);

  const actores = Object.entries(M.actores_60d || {});
  const totalAct = actores.reduce((s, [, n]) => s + n, 0) || 1;

  // Estado de cada cerebro en palabras: primero lo que necesita atención, luego lo más activo.
  const estado = (m) => (m.pendientes_vencidos || m.tareas_falladas) ? { k: "revisar", t: "Revisar" }
    : m.dias_sin_movimiento == null ? { k: "quieto", t: "Sin datos" }
    : m.dias_sin_movimiento <= 7 ? { k: "activo", t: "Activo" }
    : m.dias_sin_movimiento <= 21 ? { k: "tranquilo", t: "Tranquilo" } : { k: "quieto", t: "Quieto" };
  const peso = { revisar: 0, activo: 1, tranquilo: 2, quieto: 3 };
  const lista = cerebros.map((x) => ({ ...x, e: estado(x.m) }))
    .sort((a, b) => (peso[a.e.k] - peso[b.e.k]) || ((b.m.esta_semana || 0) - (a.m.esta_semana || 0)));
  const hace = (d) => d == null ? "sin datos" : d === 0 ? "hoy" : d === 1 ? "ayer" : `hace ${d} días`;
  const plural = (n, uno, varios) => `${n} ${n === 1 ? uno : varios}`;
  const totalRepos = D.cerebros.reduce((s, c) => s + c.repos.length, 0);

  $("#hoy").innerHTML = `
  ${S.guiaVista ? "" : `<section class="tarjeta guia" style="animation-delay:.02s">
    <h2>Así funciona</h2>
    <p>Cada esfera es un <b>cerebro</b>: un área de tu trabajo con sus proyectos. Entre más grande, más se movió esta semana. Toca una (o un nombre en «Tus cerebros») para ver todo lo que tiene.</p>
    <p>Para marcar pendientes o escribir notas, toca <b>Entrar</b>. La página se actualiza sola.</p>
    <button class="mini" type="button" data-cerrar-guia>Entendido</button>
  </section>`}

  ${atencion.length ? `<section class="tarjeta" style="animation-delay:.05s">
    <h2>Necesita tu atención</h2>
    <div class="filas">${atencion.slice(0, 7).map((a) => `${a.ir ? `<button class="fila" data-ir="${esc(a.ir)}">` : `<div class="fila">`}
      <span class="nombre">${a.t}</span>${a.nivel ? `<span class="pastilla alerta">revisar</span>` : `<span></span>`}<span class="sub">${a.sub}</span>${a.ir ? "</button>" : "</div>"}`).join("")}</div>
  </section>` : `<section class="tarjeta" style="animation-delay:.05s"><h2>Necesita tu atención</h2><p class="vacio">Nada. Todo en orden.</p></section>`}

  ${tarjetaVigilante(D.vigilante, .07)}
  ${tarjetaGuardian(D.guardian, .08)}

  <section class="tarjeta" style="animation-delay:.1s">
    <h2>Tus pendientes${S.editor ? "" : " · toca Entrar para marcarlos"}</h2>
    <div class="filas">${urgentes.length ? urgentes.map((p) => `<div class="pend">
      <button class="caja" role="checkbox" aria-checked="false" aria-label="Marcar como hecho" data-completar="${esc(p.c.id)}:${esc(p.id)}" ${S.editor ? "" : "disabled"}></button>
      <span class="texto">${esc(p.texto)}<span class="meta ${p.vence && p.vence < hoyISO() ? "vencido" : ""}">${esc(p.c.nombre)}${p.vence ? ` · ${p.vence < hoyISO() ? "venció" : "vence"} ${f(p.vence)}` : ""}</span></span>
      ${p.alta ? `<span class="pastilla acento">alta</span>` : "<span></span>"}</div>`).join("")
      : `<p class="vacio">Sin pendientes. ${S.editor ? "Abre un cerebro para agregar uno." : ""}</p>`}</div>
    ${S.editor ? `<div style="margin-top:12px"><button class="boton suave" id="b-proyecto" type="button">Proyecto nuevo</button></div>` : ""}
  </section>

  <section class="tarjeta" style="animation-delay:.15s">
    <h2>Tus cerebros <span class="tenue" style="font-weight:500">· toca uno para abrirlo</span></h2>
    <div class="filas">${lista.map(({ c, m, e }) => `<button class="fila cerebro-fila" data-ir="${esc(c.id)}">
      <span class="nombre"><i class="punto ${e.k}" aria-hidden="true"></i>${esc(c.nombre)}</span>
      <span class="estado ${e.k}">${e.t}</span>
      <span class="sub">Último cambio ${hace(m.dias_sin_movimiento)} · ${plural(m.esta_semana || 0, "cambio", "cambios")} esta semana${m.pendientes_abiertos ? ` · ${plural(m.pendientes_abiertos, "pendiente", "pendientes")}` : ""}${m.pendientes_vencidos ? ` (${m.pendientes_vencidos} vencido${m.pendientes_vencidos > 1 ? "s" : ""})` : ""}${m.tareas_falladas ? ` · ${plural(m.tareas_falladas, "tarea falló", "tareas fallaron")}` : ""}</span>
    </button>`).join("")}</div>
    <p class="tenue leyenda-estados"><span><i class="punto activo"></i>Activo: cambios en los últimos 7 días</span><span><i class="punto tranquilo"></i>Tranquilo: 8 a 21 días</span><span><i class="punto quieto"></i>Quieto: más de 21</span><span><i class="punto revisar"></i>Revisar: algo vencido o falló</span></p>
  </section>

  <section class="tarjeta" style="animation-delay:.2s">
    <h2>Esta semana</h2>
    <div class="cifra num">${esta}</div>
    <div class="cifra-texto">${esta === 1 ? "cambio guardado" : "cambios guardados"} en tus ${totalRepos} proyectos</div>
    <div class="delta ${dif > 0 ? "sube" : dif < 0 ? "baja" : ""} num">${dif === 0 ? "igual que la semana pasada" : `${Math.abs(dif)} ${dif > 0 ? "más" : "menos"} que la semana pasada`}</div>
    ${chispa(semanas)}
    <p class="tenue" style="margin:4px 0 0;font-size:12px">Últimas 8 semanas. Un «cambio» es cada vez que tú o una IA guarda trabajo en un proyecto.</p>
  </section>

  ${actores.length ? `<section class="tarjeta" style="animation-delay:.25s">
    <h2>Quién hizo los cambios · últimos 60 días</h2>
    <div class="reparto">${actores.map(([a, n]) => `<span style="width:${(n / totalAct) * 100}%;background:${COLORES[a] || "#55534e"}" title="${esc(a)}: ${n}"></span>`).join("")}</div>
    <div class="leyenda">${actores.map(([a, n]) => `<span><i style="background:${COLORES[a] || "#55534e"}"></i>${esc(a)} <span class="num">${n}</span></span>`).join("")}</div>
  </section>` : ""}

  <section class="tarjeta" style="animation-delay:.3s">
    <h2>Llevar la Matriz a otra IA</h2>
    <p class="tenue" style="margin:0 0 10px;font-size:13.5px">Un solo archivo con todo: quién eres, tus reglas, cada cerebro, lo último y lo pendiente. Pégalo o adjúntalo en cualquier chat.</p>
    <div style="display:flex;gap:8px;flex-wrap:wrap"><button class="boton fuerte" type="button" data-copiar-general>Copiar Matriz General</button>
    <a class="boton suave" href="MATRIZ_GENERAL.md" download="MATRIZ_GENERAL.md">Descargar</a></div>
    <p class="tenue" style="margin:10px 0 0;font-size:12.5px">Conector para Claude o ChatGPT: <span class="num" style="font-family:var(--mono)">${esc(location.origin)}/mcp</span></p>
  </section>
  <p class="tenue" style="font-size:12px;margin:2px 4px">Datos del ${f(D.actualizada)} · se actualiza sola · <a href="https://github.com/${esc(D.propietario)}/MATRIZ" target="_blank" rel="noopener">GitHub</a></p>`;
}

// ---------------------------------------------------------------- hoja del cerebro

function vistaCerebro(c) {
  const D = S.D, m = D.metricas?.cerebros?.[c.id] || {}, inv = D.inventario || {};
  const tab = c.tablero || { pendientes: [], notas: [] };
  const abiertos = tab.pendientes.filter((p) => !p.hecho), hechos = tab.pendientes.filter((p) => p.hecho).slice(0, 5);
  const orden = (a, b) => (b.alta - a.alta) || (a.vence || "9999").localeCompare(b.vence || "9999");
  const fila = (p) => `<div class="pend ${p.hecho ? "hecho" : ""}">
    <button class="caja" role="checkbox" aria-checked="${p.hecho}" aria-label="${p.hecho ? "Reabrir" : "Marcar como hecho"}" data-completar="${esc(c.id)}:${esc(p.id)}" ${S.editor ? "" : "disabled"}></button>
    <span class="texto">${esc(p.texto)}${p.vence || p.hecho_el ? `<span class="meta ${!p.hecho && p.vence && p.vence < hoyISO() ? "vencido" : ""}">${p.hecho ? `hecho el ${f(p.hecho_el)}` : `${p.vence < hoyISO() ? "venció" : "vence"} ${f(p.vence)}`}</span>` : ""}</span>
    <span>${S.editor && !p.hecho ? `<button class="mini ${p.alta ? "activa" : ""}" data-prioridad="${esc(p.id)}" title="Prioridad alta">alta</button>` : p.alta ? `<span class="pastilla acento">alta</span>` : ""}${S.editor ? `<button class="mini" data-borrar="${esc(p.id)}" title="Borrar" aria-label="Borrar">×</button>` : ""}</span></div>`;
  const ts = (inv.tareas || []).filter((t) => t.cerebro === c.id);
  const ks = (inv.skills_instaladas || []).filter((k) => k.cerebro === c.id);

  $("#hoja").innerHTML = `
  <button class="cerrar" type="button" data-cerrar-hoja aria-label="Cerrar">✕</button>
  <p class="tenue" style="margin:0;font-size:12.5px">Cerebro</p>
  <h1>${esc(c.nombre)}</h1>
  <p class="desc">${esc(c.descripcion)}</p>
  <div class="trio">
    <div><b class="num">${m.esta_semana ?? 0}</b><span>cambios esta semana</span></div>
    <div><b class="num">${m.dias_sin_movimiento ?? "—"}</b><span>días desde el último cambio</span></div>
    <div><b class="num">${abiertos.length}</b><span>pendientes${m.pendientes_vencidos ? ` · ${m.pendientes_vencidos} vencidos` : ""}</span></div>
  </div>

  <section>
    <h3>Pendientes ${S.editor ? "" : `<button class="mini" data-entrar>entrar para editar</button>`}</h3>
    <div class="filas">${abiertos.sort(orden).map(fila).join("") || `<p class="vacio">Sin pendientes abiertos.</p>`}</div>
    ${S.editor ? `<form class="nuevo" data-nuevo-pendiente>
      <input type="text" name="texto" maxlength="400" placeholder="Agregar pendiente" aria-label="Pendiente nuevo" required>
      <button class="boton fuerte">Agregar</button>
      <div class="opciones"><label><input type="checkbox" name="alta"> alta</label><label>vence <input type="date" name="vence"></label><span>Sin nombres de clientes.</span></div>
    </form>` : ""}
    ${hechos.length ? `<details style="margin-top:8px"><summary class="tenue" style="font-size:12.5px;cursor:pointer">Hechos recientes</summary><div class="filas">${hechos.map(fila).join("")}</div></details>` : ""}
  </section>

  <section>
    <h3>Notas</h3>
    <div class="filas">${tab.notas.slice().reverse().slice(0, 12).map((n) => `<div class="fila"><span>${esc(n.texto)}</span>${S.editor ? `<button class="mini" data-borrar-nota="${esc(n.id)}" aria-label="Borrar nota">×</button>` : "<span></span>"}<span class="sub">${f(n.fecha)}</span></div>`).join("") || `<p class="vacio">Sin notas.</p>`}</div>
    ${S.editor ? `<form class="nuevo" data-nueva-nota><input type="text" name="texto" maxlength="800" placeholder="Escribir una nota" aria-label="Nota nueva" required><button class="boton suave">Guardar</button></form>` : ""}
  </section>

  <section>
    <h3>Proyectos (repositorios) <span class="tenue" style="font-weight:500">· barras: cambios por semana</span></h3>
    <div class="filas">${c.repos.map((r) => { const e = r.registro?.[0]; const sem = r.actividad?.commits || []; return `<div class="repo">
      <a class="nombre" href="${esc(r.url)}" target="_blank" rel="noopener">${esc(r.nombre)}</a>
      <span style="display:flex;gap:8px;align-items:center">${sem.length ? miniBarras(sem) : ""}<span class="pastilla">${esc(r.visibilidad)}</span></span>
      <span class="sub">${e ? `${f(e.fecha)} · ${esc(e.titulo)}${e.agente ? ` · ${esc(e.agente)}` : ""}` : r.visibilidad === "privado" ? `privado · último cambio ${f(r.ultimo_cambio)}` : `último cambio ${f(r.ultimo_cambio)}`}</span>
      ${e?.pendiente ? `<span class="sub pendiente">Pendiente: ${esc(e.pendiente)}</span>` : ""}
      ${(r.skills || []).length ? `<span class="chips">${r.skills.map((s) => `<span class="chip">${esc(s.nombre)}</span>`).join("")}</span>` : ""}
    </div>`; }).join("")}</div>
  </section>

  ${ts.length ? `<section><h3>Tareas programadas</h3><div class="filas">${ts.map((t) => { const mal = String(t.resultado || "").startsWith("falló"); const rec = String(t.resultado || "").startsWith("recuperada"); return `<div class="fila"><span>${esc(t.nombre)}</span>${mal ? `<span class="pastilla alerta">falló</span>` : t.resultado === "bien" ? `<span class="pastilla bien">bien</span>` : rec ? `<span class="pastilla bien">recuperada</span>` : `<span class="pastilla">programada</span>`}<span class="sub">${esc(t.horario || "")}${t.ultima_corrida ? ` · última ${f(t.ultima_corrida)}` : ""}${mal || rec ? ` · ${esc(t.resultado)}` : ""}</span></div>`; }).join("")}</div></section>` : ""}
  ${ks.length ? `<section><h3>Skills instaladas en Claude</h3><div class="chips">${ks.map((k) => `<span class="chip">${esc(k.nombre)}${k.repo ? "" : " · sin repo"}</span>`).join("")}</div></section>` : ""}

  <section style="display:flex;gap:8px;flex-wrap:wrap">
    <button class="boton fuerte" type="button" data-copiar-contexto="${esc(c.id)}">Copiar contexto para una IA</button>
    <a class="boton suave" href="contexto/${esc(c.id)}.CONTEXTO.md" target="_blank" rel="noopener">Ver contexto</a>
  </section>`;
}

function abrirCerebro(id, desdeEspacio = false) {
  const c = S.D.cerebros.find((x) => x.id === id);
  if (!c) return cerrarCerebro();
  S.cerebro = c;
  vistaCerebro(c);
  const h = $("#hoja");
  h.hidden = false;
  h.scrollTop = 0;
  if (location.hash !== "#" + id) history.replaceState(null, "", "#" + id);
  if (!desdeEspacio) S.espacio?.enfocar(id);
  if (S.editor) refrescarTablero(c);
}
function cerrarCerebro() {
  S.cerebro = null;
  $("#hoja").hidden = true;
  if (location.hash && location.hash !== "#inicio") history.replaceState(null, "", "#inicio");
  S.espacio?.enfocar(null);
}
async function refrescarTablero(c) {
  try {
    const t = await api(`/api/tablero/${c.id}`);
    c.tablero = { ...t, pendientes: t.pendientes.map((p) => ({ ...p })) };
    if (S.cerebro === c) vistaCerebro(c);
    vistaHoy();
  } catch (e) { if (e.status === 401) { S.editor = false; pintarSesion(); } }
}
async function editar(cid, cuerpo, mensaje) {
  const c = S.D.cerebros.find((x) => x.id === cid);
  try {
    const t = await api(`/api/tablero/${cid}`, cuerpo);
    c.tablero = t;
    if (S.cerebro === c) vistaCerebro(c);
    vistaHoy();
    avisar(mensaje + " En Obsidian en unos minutos.");
  } catch (e) {
    if (e.status === 401) { S.editor = false; pintarSesion(); }
    avisar(e.message);
  }
}

// ---------------------------------------------------------------- sesión

function pintarSesion() {
  const b = $("#b-sesion");
  b.textContent = S.editor ? "Salir" : "Entrar";
  b.classList.toggle("acento", S.editor);
  b.title = S.editor ? "Estás editando. Toca para cerrar la sesión en este equipo." : "Entra con tu contraseña para editar";
  $("#b-segundo").hidden = !S.editor;
  vistaHoy();
  if (S.cerebro) vistaCerebro(S.cerebro);
}
async function sesion() {
  try { const s = await api("/api/sesion"); S.editor = !!s.editor; S.configurado = !!s.configurado; S.codigo = !!s.codigo; S.segundo = s.segundo || null; } catch { S.editor = false; }
  pintarSesion();
}

// ---------------------------------------------------------------- búsqueda

function buscar(q) {
  const k = q.trim().toLowerCase();
  const D = S.D, R = [];
  if (k) {
    for (const c of D.cerebros) {
      if (c.nombre.toLowerCase().includes(k) || c.descripcion.toLowerCase().includes(k)) R.push({ t: c.nombre, sub: "cerebro", ir: c.id });
      for (const p of (c.tablero?.pendientes || [])) if (!p.hecho && p.texto.toLowerCase().includes(k)) R.push({ t: p.texto, sub: `pendiente · ${c.nombre}`, ir: c.id });
      for (const r of c.repos) {
        const skills = (r.skills || []).map((s) => s.nombre).join(" ");
        if ((r.nombre + " " + (r.resumen || "") + " " + skills).toLowerCase().includes(k)) R.push({ t: r.nombre, sub: `repositorio · ${c.nombre}${skills ? " · " + skills : ""}`, ir: c.id });
      }
    }
    for (const t of (D.inventario?.tareas || [])) if (t.nombre.toLowerCase().includes(k)) R.push({ t: t.nombre, sub: `tarea programada · ${t.horario || ""}`, ir: t.cerebro });
  }
  $("#resultados").innerHTML = R.slice(0, 30).map((r) => `<button class="resultado" data-ir="${esc(r.ir)}"><span>${esc(r.t)}</span><span></span><span class="sub">${esc(r.sub)}</span></button>`).join("")
    || `<p class="vacio" style="padding:10px 12px">${k ? "Nada coincide." : "Escribe para buscar."}</p>`;
}

// ---------------------------------------------------------------- eventos

document.addEventListener("click", async (e) => {
  if (e.target.closest("[data-cerrar-guia]")) { S.guiaVista = true; try { localStorage.setItem("matriz.guia", "vista"); } catch {} vistaHoy(); return; }
  if (e.target.closest("#b-ayuda")) { S.guiaVista = false; try { localStorage.removeItem("matriz.guia"); } catch {} if (S.cerebro) cerrarCerebro(); vistaHoy(); $("#hoy").scrollTo?.({ top: 0, behavior: "smooth" }); window.scrollTo({ top: 0, behavior: "smooth" }); return; }
  const t = e.target;
  const ir = t.closest("[data-ir]");
  if (ir && ir.dataset.ir) { $("#d-buscar").open && $("#d-buscar").close(); abrirCerebro(ir.dataset.ir); return; }
  if (t.closest("[data-cerrar-hoja]")) return cerrarCerebro();
  if (t.closest("[data-cerrar]")) return t.closest("dialog").close();
  if (t.closest("[data-entrar]")) return abrirEntrar();
  const comp = t.closest("[data-completar]");
  if (comp && S.editor) {
    const [cid, id] = comp.dataset.completar.split(":");
    const hecho = comp.getAttribute("aria-checked") !== "true"; // se manda el estado deseado, no «alternar»
    comp.setAttribute("aria-checked", String(hecho));
    return editar(cid, { accion: "completar", id, hecho }, hecho ? "Listo." : "Reabierto.");
  }
  const pr = t.closest("[data-prioridad]");
  if (pr && S.cerebro) return editar(S.cerebro.id, { accion: "prioridad", id: pr.dataset.prioridad, alta: !pr.classList.contains("activa") }, "Prioridad cambiada.");
  const bo = t.closest("[data-borrar]");
  if (bo && S.cerebro) return editar(S.cerebro.id, { accion: "borrar_pendiente", id: bo.dataset.borrar }, "Pendiente borrado.");
  const bn = t.closest("[data-borrar-nota]");
  if (bn && S.cerebro) return editar(S.cerebro.id, { accion: "borrar_nota", id: bn.dataset.borrarNota }, "Nota borrada.");
  if (t.closest("[data-copiar-general]")) {
    const r = await fetch("MATRIZ_GENERAL.md", { cache: "no-store" });
    return copiar(await r.text(), "Matriz General copiada. Pégala en cualquier IA.");
  }
  const cc = t.closest("[data-copiar-contexto]");
  if (cc) {
    const r = await fetch(`contexto/${cc.dataset.copiarContexto}.CONTEXTO.md`, { cache: "no-store" });
    return copiar((await r.text()).replace(/^---\n[\s\S]*?\n---\n/, ""), "Contexto copiado. Pégalo en cualquier IA.");
  }
  if (t.closest("#b-proyecto")) return abrirProyecto();
});
document.addEventListener("submit", async (e) => {
  const fp = e.target.closest("[data-nuevo-pendiente]"), fn = e.target.closest("[data-nueva-nota]");
  if (!fp && !fn) return;
  e.preventDefault();
  const d = new FormData(e.target);
  if (fp) await editar(S.cerebro.id, { accion: "agregar_pendiente", texto: d.get("texto"), alta: d.get("alta") === "on", vence: d.get("vence") || "" }, "Pendiente agregado.");
  else await editar(S.cerebro.id, { accion: "agregar_nota", texto: d.get("texto") }, "Nota guardada.");
});

function abrirEntrar() {
  if (!S.configurado) return avisar("La edición se activa cuando Emi guarde su contraseña y el token de escritura.");
  $("#e-entrar").textContent = "";
  mostrarCodigo(S.codigo);
  $("#d-entrar").showModal();
  $("#clave").focus();
}
function mostrarCodigo(si) {
  $("#l-codigo").hidden = $("#codigo").hidden = !si;
  $("#codigo").required = si;
  $("#t-entrar").textContent = si
    ? "Ver la Matriz no pide nada. Para cambiar pendientes, notas o proyectos, escribe tu contraseña y el código de tu app. La sesión dura un día en este equipo."
    : "Ver la Matriz no pide nada. Para cambiar pendientes, notas o proyectos, escribe tu contraseña. La sesión dura 30 días en este equipo.";
}
$("#b-sesion").addEventListener("click", async () => {
  if (!S.editor) return abrirEntrar();
  try {
    await api("/api/salir", {});
    S.editor = false; pintarSesion(); avisar("Sesión cerrada en este equipo.");
  } catch { avisar("No se pudo cerrar la sesión; revisa tu conexión e intenta de nuevo."); }
});
$("#f-entrar").addEventListener("submit", async (e) => {
  e.preventDefault();
  try {
    const r = await api("/api/entrar", { clave: $("#clave").value, codigo: $("#codigo").value });
    $("#clave").value = $("#codigo").value = "";
    $("#d-entrar").close();
    await sesion();
    avisar(r.restantes === undefined ? "Listo, ya puedes editar." : `Entraste con un código de recuperación. Te quedan ${r.restantes}.`);
    if (S.cerebro) refrescarTablero(S.cerebro);
  } catch (err) {
    if (err.datos?.pideCodigo) { S.codigo = true; mostrarCodigo(true); $("#codigo").value = ""; $("#codigo").focus(); }
    $("#e-entrar").textContent = err.message;
  }
});

// ---------------------------------------------------------------- segundo factor

const CANCELAR = `<button type="button" class="boton suave" data-cerrar>Cerrar</button>`;
const campoCodigo = `<label for="s-codigo">Código de tu app</label><input id="s-codigo" type="text" inputmode="numeric" autocomplete="one-time-code" maxlength="40" required>`;
const campoClave = `<label for="s-clave">Contraseña</label><input id="s-clave" type="password" autocomplete="current-password" required>`;
function vistaSegundo(vista, datos = {}) {
  S.vistaSegundo = vista;
  const c = $("#s-cuerpo"), a = $("#s-acciones"), sg = S.segundo || {};
  $("#e-segundo").textContent = "";
  if (vista === "inicio") {
    c.innerHTML = `<p class="tenue">Con el segundo factor, para editar se piden tu contraseña y un código de seis dígitos de una app de autenticación (Google Authenticator, 1Password o Contraseñas del iPhone). Ver la Matriz sigue sin pedir nada. La sesión dura un día.</p>${campoClave}`;
    a.innerHTML = `${CANCELAR}<button class="boton fuerte">Empezar</button>`;
  } else if (vista === "activo") {
    c.innerHTML = `<p>Está activo desde el ${f(new Date(sg.desde).toISOString())}. Te quedan ${sg.restantes} códigos de recuperación.</p>`;
    a.innerHTML = `${CANCELAR}<button type="button" class="boton suave" data-s="renovar">Códigos nuevos</button><button type="button" class="boton suave" data-s="cambiar">Cambiar de teléfono</button>`;
  } else if (vista === "cambiar") {
    c.innerHTML = `<p class="tenue">Escribe tu contraseña y el código que hoy muestra tu app. Después escaneas el código nuevo con el otro teléfono.</p>${campoClave}${campoCodigo}`;
    a.innerHTML = `${CANCELAR}<button class="boton fuerte">Seguir</button>`;
  } else if (vista === "renovar") {
    c.innerHTML = `<p class="tenue">Los códigos de recuperación anteriores dejarán de servir.</p>${campoCodigo}`;
    a.innerHTML = `${CANCELAR}<button class="boton fuerte">Crear códigos nuevos</button>`;
  } else if (vista === "escanear") {
    c.innerHTML = `<p class="tenue">Abre tu app de autenticación, agrega una cuenta y escanea este código. Tienes ${datos.minutos} minutos.</p>
      <div class="qr">${datos.qr}</div>
      <p class="tenue">Si no puedes escanearlo, escribe esta clave en la app.</p><p class="clave-manual">${esc(datos.clave)}</p>${campoCodigo}`;
    a.innerHTML = `${CANCELAR}<button class="boton fuerte">Activar</button>`;
  } else if (vista === "codigos") {
    c.innerHTML = `<p>Guarda estos códigos de recuperación. Cada uno sirve una vez si no tienes el teléfono. No se vuelven a mostrar.</p>
      <ol class="codigos">${datos.codigos.map((x) => `<li>${esc(x)}</li>`).join("")}</ol>
      <label class="casilla"><input type="checkbox" id="s-guardados"> Ya los guardé en un lugar seguro</label>`;
    a.innerHTML = `<button type="button" class="boton suave" data-s="copiar">Copiar</button><button class="boton fuerte" id="s-listo" disabled>Listo</button>`;
    S.codigosSegundo = datos.codigos;
  }
  ($("#s-clave") || $("#s-codigo"))?.focus();
}
$("#b-segundo").addEventListener("click", () => {
  vistaSegundo(S.segundo?.activo ? "activo" : "inicio");
  $("#d-segundo").showModal();
});
$("#f-segundo").addEventListener("change", (e) => { if (e.target.id === "s-guardados") $("#s-listo").disabled = !e.target.checked; });
$("#f-segundo").addEventListener("click", (e) => {
  const b = e.target.closest("[data-s]");
  if (!b) return;
  if (b.dataset.s === "copiar") return copiar(S.codigosSegundo.join("\n"), "Códigos copiados.");
  vistaSegundo(b.dataset.s);
});
$("#f-segundo").addEventListener("submit", async (e) => {
  e.preventDefault();
  const v = S.vistaSegundo, clave = $("#s-clave")?.value, codigo = $("#s-codigo")?.value;
  try {
    if (v === "inicio" || v === "cambiar") vistaSegundo("escanear", await api("/api/segundo-factor/iniciar", { clave, codigo }));
    else if (v === "escanear") { const r = await api("/api/segundo-factor/confirmar", { codigo }); S.segundo = r.segundo; S.codigo = true; S.codigosNuevos = false; vistaSegundo("codigos", r); }
    else if (v === "renovar") { const r = await api("/api/segundo-factor/codigos", { codigo }); S.segundo = r.segundo; S.codigosNuevos = true; vistaSegundo("codigos", r); }
    else if (v === "codigos") { S.codigosSegundo = null; $("#d-segundo").close(); avisar(S.codigosNuevos ? "Listo, ya tienes códigos nuevos." : "Listo, tu segundo factor quedó activo."); }
  } catch (err) {
    if (err.status === 401 && !err.datos?.error?.match(/código|Código|Contraseña/)) { $("#d-segundo").close(); S.editor = false; pintarSesion(); }
    $("#e-segundo").textContent = err.message;
  }
});
function abrirProyecto() {
  $("#p-cerebro").innerHTML = S.D.cerebros.map((c) => `<option value="${esc(c.id)}" ${S.cerebro?.id === c.id ? "selected" : ""}>${esc(c.nombre)}</option>`).join("");
  $("#e-proyecto").textContent = "";
  $("#d-proyecto").showModal();
}
$("#f-proyecto").addEventListener("submit", async (e) => {
  e.preventDefault();
  try {
    await api("/api/proyecto", { nombre: $("#p-nombre").value, cerebro: $("#p-cerebro").value, descripcion: $("#p-desc").value });
    $("#d-proyecto").close(); $("#f-proyecto").reset();
    avisar("Proyecto creado. Aparecerá en la Matriz en unos minutos.");
  } catch (err) { $("#e-proyecto").textContent = err.message; }
});
$("#b-buscar").addEventListener("click", () => { $("#d-buscar").showModal(); $("#q").value = ""; buscar(""); $("#q").focus(); });
$("#q").addEventListener("input", (e) => buscar(e.target.value));
$("#b-copiar").addEventListener("click", async () => {
  const r = await fetch("MATRIZ_GENERAL.md", { cache: "no-store" });
  copiar(await r.text(), "Matriz General copiada. Pégala en cualquier IA.");
});
document.addEventListener("keydown", (e) => {
  if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === "k") { e.preventDefault(); $("#b-buscar").click(); }
  if (e.key === "Escape" && S.cerebro && !document.querySelector("dialog[open]")) cerrarCerebro();
});
window.addEventListener("hashchange", () => {
  const id = location.hash.slice(1);
  if (id && id !== "inicio") abrirCerebro(id); else if (S.cerebro) cerrarCerebro();
});

// ---------------------------------------------------------------- arranque

// ---------------------------------------------------------------- en vivo
// Cada minuto (y al volver a la pestaña) revisa si hay datos nuevos y los pinta sin recargar la página.
// No interrumpe: si estás escribiendo en un formulario, espera a que termines.
const CADA = 60e3;
async function revisar() {
  if (document.hidden) return;
  let texto;
  try { texto = await (await fetch("matriz.json", { cache: "no-store" })).text(); } catch { pintarVivo(false); return; }
  S.revisado = Date.now();
  if (texto === S.texto) { pintarVivo(true); return; }
  const activo = document.activeElement;
  if (activo && activo.closest && activo.closest("form, dialog[open]") && /INPUT|TEXTAREA|SELECT/.test(activo.tagName)) { S.pendiente = true; return; }
  let D;
  try { D = JSON.parse(texto); } catch { return; }
  const estructura = (x) => x.cerebros.map((c) => c.id + ":" + c.repos.map((r) => r.nombre).join(",")).join("|");
  const cambioEstructura = estructura(D) !== estructura(S.D);
  S.D = D; S.texto = texto; S.pendiente = false;
  $("#fecha").textContent = `actualizada el ${f(S.D.actualizada).replace(/&amp;/g, "&")}`;
  vistaHoy();
  if (S.cerebro) { const c = S.D.cerebros.find((x) => x.id === S.cerebro.id); if (c) { S.cerebro = c; vistaCerebro(c); } }
  if (cambioEstructura && S.espacio && S.espacio.destruir) { S.espacio.destruir(); S.espacio = null; await montarEspacio(); }
  pintarVivo(true, true);
}
function pintarVivo(ok, nuevo = false) {
  const e = $("#vivo");
  if (!e) return;
  e.classList.toggle("caido", !ok);
  e.title = ok ? "En vivo: revisa cada minuto si hay cambios" : "Sin conexión: se reintenta cada minuto";
  if (nuevo) { e.classList.remove("latido"); void e.offsetWidth; e.classList.add("latido"); avisar("La Matriz se actualizó."); }
}
document.addEventListener("visibilitychange", () => { if (!document.hidden && Date.now() - (S.revisado || 0) > 15e3) revisar(); });
document.addEventListener("focusout", () => { if (S.pendiente) setTimeout(revisar, 500); });

async function montarEspacio() {
  try {
    const { crearEspacio } = await import("./espacio.js");
    S.espacio = await crearEspacio($("#espacio"), $("#etiquetas"), S.D, { alElegir: (cid) => (cid ? abrirCerebro(cid, true) : cerrarCerebro()), reducido });
    if (S.cerebro) S.espacio.enfocar(S.cerebro.id);
  } catch (err) {
    console.warn("Sin espacio 3D:", err);
  }
}

async function arrancar() {
  try {
    S.texto = await (await fetch("matriz.json", { cache: "no-store" })).text();
    S.D = JSON.parse(S.texto);
    S.revisado = Date.now();
  } catch {
    $("#hoy").innerHTML = `<section class="tarjeta"><h2>Sin conexión</h2><p class="vacio">No se pudo cargar la Matriz. Revisa tu conexión y recarga.</p></section>`;
    return;
  }
  $("#fecha").textContent = `actualizada el ${f(S.D.actualizada).replace(/&amp;/g, "&")}`;
  vistaHoy();
  sesion();
  const id = location.hash.slice(1);
  if (id && id !== "inicio") abrirCerebro(id);
  // El espacio 3D se carga después: lo esencial ya está en pantalla.
  await montarEspacio();
  pintarVivo(true);
  setInterval(revisar, CADA);
}
arrancar();

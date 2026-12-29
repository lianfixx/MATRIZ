#!/usr/bin/env node
// Revisa cualquier página de Emi antes de publicarla. Sirve para un sitio local o ya publicado.
//   node revisar-pagina.mjs http://localhost:8787/ [otra-url ...]
// Abre la página en ocho tamaños, aprieta cada botón, prueba cada enlace, la recorre con teclado, la abre sin
// JavaScript, le quita la tarjeta gráfica y revisa seguridad, accesibilidad, textos y alineación.
// ✗ hay que arreglarlo. ! conviene mirarlo. Termina con código 1 si queda algún ✗.
// Nunca manda formularios con datos: los botones de envío se prueban vacíos.
import { createRequire } from 'node:module';
import { readFileSync } from 'node:fs';
const req = createRequire(import.meta.url);
const busca = n => { for (const r of [req, createRequire('/'), createRequire(process.cwd() + '/')]) try { return r.resolve(n); } catch { /* siguiente */ } return null; };
const pw = busca('playwright'); if (!pw) { console.error('Falta Playwright. npm i -D playwright axe-core && npx playwright install chromium'); process.exit(2); }
const { chromium } = req(pw), axe = busca('axe-core');
const urls = process.argv.slice(2).filter(a => /^https?:/.test(a)); if (!urls.length) { console.error('Dime qué página reviso.'); process.exit(2); }
const TAM = [[320, 480], [360, 740], [390, 844], [844, 390], [768, 1024], [1024, 768], [1440, 900], [1920, 1080]];
const nav = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] });
let malas = 0, dudas = 0;

for (const url of urls) {
  const L = [], ok = t => L.push(['✓', t]), mal = t => { L.push(['✗', t]); malas++; }, duda = t => { L.push(['!', t]); dudas++; };
  const di = (bien, t, falla = t, grave = true) => bien ? ok(t) : (grave ? mal : duda)(falla);
  const origen = new URL(url).origin, publicado = url.startsWith('https:');
  const abrir = async (o = {}, espera = 1500) => {
    const c = await nav.newContext({ viewport: { width: 1440, height: 900 }, ...o }), p = await c.newPage(); p.quejas = [];
    p.on('console', m => { if (m.location().url === url && /status of 404/.test(m.text())) return;   // es la propia página de error
      if (m.type() === 'error' || (m.type() === 'warning' && !/GPU stall|GL Driver|WebGL/i.test(m.text()))) p.quejas.push(m.text()); });
    p.on('pageerror', e => p.quejas.push(e.message)); p.on('requestfailed', r => { if (r.failure()?.errorText !== 'net::ERR_ABORTED') p.quejas.push(`no cargó ${r.url()}`); });
    await p.goto(url, { waitUntil: 'load' }); await p.waitForTimeout(espera); return p;
  };
  const cerrar = p => p.context().close();

  /* ---------- servidor y seguridad ---------- */
  const seguridad = async () => {
    const r = await fetch(url), h = r.headers, html = await r.text(), csp = h.get('content-security-policy') || '';
    const [noindex, meta] = [/name="robots"[^>]*noindex/i.test(html) || /noindex/.test(h.get('x-robots-tag') || ''), n => html.match(new RegExp(`<meta[^>]+(?:name|property)="${n}"[^>]+content="([^"]*)"`, 'i'))?.[1]];
    di(r.status === 200 || r.status === 404, `Responde ${r.status}`);
    const guion = (csp.match(/script-src([^;]*)/) || csp.match(/default-src([^;]*)/) || [])[1] || '';
    di(csp && !/unsafe-inline|unsafe-eval|\*|https?:(?:\s|$)/.test(guion), 'Política de contenido estricta', csp ? `La política de contenido deja pasar de más en scripts (${guion.trim()})` : 'Falta Content-Security-Policy');
    di(/frame-ancestors/.test(csp) || h.get('x-frame-options'), 'Nadie la puede meter en un marco ajeno', 'Falta frame-ancestors');
    for (const [k, n] of [['x-content-type-options', 'nosniff'], ['referrer-policy', 'política de referencia'], ['permissions-policy', 'permisos del navegador']]) di(h.get(k), `Tiene ${n}`, `Falta ${k}`);
    if (publicado) di(h.get('strict-transport-security'), 'Obliga a usar https', 'Falta Strict-Transport-Security');
    di(h.get('access-control-allow-origin') !== '*' || !h.get('access-control-allow-credentials'), 'No comparte sesión con otros sitios');
    const filtrados = []; for (const f of ['.env', '.git/config', '.dev.vars', 'wrangler.jsonc', 'wrangler.toml', 'package.json', '.DS_Store']) { const x = await fetch(`${origen}/${f}`, { redirect: 'manual' }); if (x.status === 200 && !/text\/html/.test(x.headers.get('content-type') || '')) filtrados.push(f); }
    di(!filtrados.length, 'No deja a la vista archivos internos', `Se pueden leer ${filtrados.join(', ')}`);
    const nada = await fetch(`${origen}/no-existe-${Date.now()}`); di(nada.status === 404, 'Una dirección que no existe responde 404', `Una dirección que no existe responde ${nada.status}`);
    const partes = [html]; for (const m of html.matchAll(/<script[^>]+src="([^"]+)"/g)) { const u = new URL(m[1], url); if (u.origin === origen) partes.push(await (await fetch(u)).text()); }
    const llave = partes.join('\n').match(/\b(sk|rk)_(live|test)_\w{10,}|whsec_\w{10,}|gh[pousr]_\w{20,}|AIza[\w-]{30,}|AKIA[0-9A-Z]{16}|sk-(ant|proj)-[\w-]{10,}|-----BEGIN [A-Z ]*PRIVATE KEY/); di(!llave, 'No hay llaves en el código que baja el navegador', `Hay una llave a la vista, empieza con ${llave?.[0].slice(0, 8)}`);
    const mixto = html.match(/(?:src|href)="http:\/\/(?!localhost|127\.)[^"]+"/); di(!mixto, 'Todo se pide por https', `Pide algo sin https, ${mixto?.[0]}`);
    di(/<html[^>]+lang="es/i.test(html), 'Idioma declarado', 'Falta lang="es-MX"');
    const t = html.match(/<title>([^<]*)/)?.[1] || '', d = meta('description') || ''; di(t.length >= 10 && t.length <= 65, `Título de ${t.length} letras`, `El título tiene ${t.length} letras`, false); di(d.length >= 50 && d.length <= 170, `Descripción de ${d.length} letras`, `La descripción tiene ${d.length} letras`, noindex ? false : d.length === 0);
    if (noindex) duda('Tiene noindex, los buscadores no la van a mostrar'); else { const im = meta('og:image'); di(im && /^https:/.test(im), 'Imagen para compartir', 'Falta og:image con dirección completa'); if (im && publicado) di((await fetch(im)).ok, 'La imagen para compartir carga'); di(/rel="canonical"/.test(html), 'Dirección canónica', 'Falta la dirección canónica'); }
    di(!/user-scalable\s*=\s*no|maximum-scale\s*=\s*1/.test(html), 'Se puede hacer zoom', 'La página bloquea el zoom');
  };

  /* ---------- cada tamaño ---------- */
  const tamano = async ([w, h]) => {
    const movil = w < 800, p = await abrir({ viewport: { width: w, height: h }, hasTouch: movil, isMobile: movil, reducedMotion: 'reduce' }, 700), n = `${w}×${h}`;
    await p.evaluate(async () => { for (let y = 0; y < document.body.scrollHeight; y += innerHeight) { scrollTo({ top: y, behavior: 'instant' }); await new Promise(r => setTimeout(r, 40)); } scrollTo({ top: 0, behavior: 'instant' }); document.querySelectorAll('details').forEach(d => { d.removeAttribute('name'); d.open = true; }); await new Promise(r => setTimeout(r, 150)); });
    const f = await p.evaluate(movil => {
      const ver = e => e.checkVisibility({ visibilityProperty: true, opacityProperty: true }) && e.getBoundingClientRect().width > 1 && !e.closest('[aria-hidden=true]'), q = s => [...document.querySelectorAll(s)].filter(ver), nom = e => (e.innerText || e.getAttribute('aria-label') || e.alt || e.name || e.tagName).trim().slice(0, 40);
      const r = { desborde: document.documentElement.scrollWidth - innerWidth, fuera: [], cortado: [], chicos: [], zoom: [], rotas: [], encima: [] };
      for (const e of q('h1,h2,h3,p,li,a,button,label,input,textarea,select,img,dt,dd')) { const b = e.getBoundingClientRect(), aire = e.tagName === 'IMG' ? 2 : 1; if ((b.left < -aire || b.right > innerWidth + aire) && !e.closest('[class*=salta]') && getComputedStyle(e).position !== 'fixed') r.fuera.push(nom(e)); if (e.scrollWidth > e.clientWidth + 2 && /hidden|clip/.test(getComputedStyle(e).overflowX) && e.clientWidth) r.cortado.push(nom(e)); }
      const tocar = q('a[href],button,summary,input:not([type=hidden]),textarea,select').filter(e => !/fixed/.test(getComputedStyle(e).position));
      for (const e of tocar) { const b = (e.type === 'radio' || e.type === 'checkbox' ? e.closest('label') || e : e).getBoundingClientRect(), dentro = e.matches('p a, li a, label a, span a') && getComputedStyle(e).display === 'inline'; const min = (movil ? 44 : 24); let alto = b.height; if (!dentro && alto < min - .5) { e.scrollIntoView({ block: 'center', behavior: 'instant' }); const c = e.getBoundingClientRect(); alto = 0; for (let y = c.top + c.height / 2 - min; y <= c.top + c.height / 2 + min; y++) { const t = document.elementFromPoint(c.left + c.width / 2, y); if (t && (t === e || e.contains(t))) alto++; } }
        if (!dentro && (alto < min - .5 || b.width < 24)) r.chicos.push(`${nom(e)} ${Math.round(b.width)}×${Math.round(alto)}`); if (movil && /^(INPUT|TEXTAREA|SELECT)$/.test(e.tagName) && parseFloat(getComputedStyle(e).fontSize) < 16) r.zoom.push(nom(e)); }
      const cajas = q('a.boton,button,summary,input:not([type=hidden],[type=radio],[type=checkbox]),textarea').map(e => [e, e.getBoundingClientRect()]); for (let i = 0; i < cajas.length; i++) for (let j = i + 1; j < cajas.length; j++) { const [a, x] = cajas[i], [b, y] = cajas[j]; if (!a.contains(b) && !b.contains(a) && Math.min(x.right, y.right) - Math.max(x.left, y.left) > 1 && Math.min(x.bottom, y.bottom) - Math.max(x.top, y.top) > 1) r.encima.push(`${nom(a)} con ${nom(b)}`); }
      r.rotas = [...document.images].filter(i => i.complete && !i.naturalWidth).map(i => i.src); return r;
    }, movil);
    const prob = []; if (f.desborde > 0) prob.push(`se desborda ${f.desborde}px`);
    for (const [k, t] of [['fuera', 'fuera de la pantalla'], ['cortado', 'texto cortado'], ['chicos', 'difícil de tocar'], ['zoom', 'letra menor a 16px en un campo'], ['encima', 'encimados'], ['rotas', 'imagen rota']]) if (f[k].length) prob.push(`${t} (${[...new Set(f[k])].slice(0, 4).join(', ')})`);
    if (p.quejas.length) prob.push(`errores en consola (${p.quejas[0].slice(0, 140)})`);
    di(!prob.length, `${n} sin desbordes, cortes ni encimados`, `${n} ${prob.join(' · ')}`);
    if (axe && (w === 390 || w === 1440)) { await p.evaluate(readFileSync(axe, 'utf8')); const v = await p.evaluate(() => axe.run({ runOnly: ['wcag2a', 'wcag2aa', 'wcag21aa', 'wcag22aa', 'best-practice'] }).then(r => r.violations.map(x => `${x.id} en ${x.nodes[0].target}`))); di(!v.length, `Accesibilidad en ${n} sin fallas`, `Accesibilidad en ${n}, ${v.join(' · ')}`); }
    if (w === 1440) {
      const bordes = await p.evaluate(() => { const c = {}; for (const e of document.querySelectorAll('h1,h2,h3,p,form,fieldset,summary,main img')) { if (!e.checkVisibility() || e.closest('[aria-hidden=true],dialog') || e.getBoundingClientRect().height < 2 || getComputedStyle(e).position === 'absolute' || getComputedStyle(e).textAlign === 'center') continue; const x = Math.round(e.getBoundingClientRect().left / 3) * 3; (c[x] ||= []).push((e.innerText || e.alt || e.tagName).trim().slice(0, 24)); } return c; });
      const l = Object.entries(bordes), sueltos = l.filter(([, v]) => v.length === 1); di(l.length <= 8 && sueltos.length <= 2, `Todo arranca en ${l.length} líneas verticales`, `Hay ${l.length} líneas de arranque distintas, sueltas ${sueltos.map(([x, v]) => `${v[0]} en ${x}`).join(', ')}`, false);
    }
    await cerrar(p);
  };

  /* ---------- botones y enlaces ---------- */
  const enlaces = async () => {
    const p = await abrir({}, 600); const a = await p.evaluate(() => [...document.querySelectorAll('a')].map(e => ({ h: e.getAttribute('href'), u: e.href, t: (e.innerText || e.ariaLabel || '').trim().slice(0, 30), nuevo: e.target === '_blank' && !/noopener/.test(e.rel) }))), rotos = [], raros = [];
    const unicos = new Map(a.map(x => [x.u, x]));
    await Promise.all([...unicos.values()].map(async x => {
      if (!x.h || x.h === '#' || /^javascript:/i.test(x.h)) return rotos.push(`${x.t || 'sin texto'} no lleva a nada`);
      if (/^mailto:/.test(x.h)) return /^mailto:[^@\s]+@[^@\s]+\.\w+/.test(x.h) || rotos.push(`${x.t} correo mal escrito`); if (/^tel:/.test(x.h)) return /^tel:\+?\d{10,15}$/.test(x.h) || rotos.push(`${x.t} teléfono mal escrito`);
      if (/^https:\/\/wa\.me\//.test(x.u)) return /^https:\/\/wa\.me\/\d{11,15}(\?|$)/.test(x.u) || rotos.push(`${x.t} WhatsApp sin número`);
      const u = new URL(x.u);
      try { const r = await fetch(u.href.split('#')[0], { headers: { 'user-agent': 'Mozilla/5.0' }, signal: AbortSignal.timeout(15000) }); if ([401, 403, 405, 429, 999].includes(r.status)) raros.push(`${u.host} ${r.status}`); else if (!r.ok && u.href.split('#')[0] !== url) rotos.push(`${x.t} responde ${r.status}`); else if (u.hash.length > 1 && u.origin === origen) { const c = await r.text(); if (!new RegExp(`id="${u.hash.slice(1)}"`).test(c)) rotos.push(`${x.t} apunta a ${u.hash}, que no existe`); } } catch { rotos.push(`${x.t} no responde`); }
    }));
    di(!rotos.length, `${unicos.size} enlaces distintos, todos llevan a donde dicen`, `Enlaces rotos, ${rotos.join(' · ')}`); if (raros.length) duda(`No dejaron revisar ${raros.join(', ')}, ábrelos a mano`);
    if (a.some(x => x.nuevo)) duda('Hay enlaces a otra pestaña sin rel="noopener"'); await cerrar(p);
  };
  const botones = async () => {
    const S = 'button:not([disabled]),summary,[role=button],input[type=radio],input[type=checkbox],a[href^="#"],a[href*="/#"]';
    const p = await abrir({ reducedMotion: 'reduce' }, 1200), muertos = []; let n = 0; await p.route('**/*', r => r.request().method() === 'POST' ? r.abort() : r.continue());
    const total = await p.locator(S).count();
    for (let i = 0; i < total; i++) {
      const e = p.locator(S).nth(i); if (!await e.isVisible().catch(() => false)) { const b = await e.evaluate(x => { const d = x.closest('details:not([open])'); if (d && x.tagName !== 'SUMMARY') { d.open = true; } return x.checkVisibility(); }).catch(() => false); if (!b) continue; }
      const nombre = await e.evaluate(x => (x.innerText || x.ariaLabel || x.closest('label')?.innerText || x.name || '').trim().slice(0, 34));
      await e.evaluate(x => { document.activeElement?.blur(); x.scrollIntoView({ block: 'center', behavior: 'instant' }); }); await p.waitForTimeout(60);
      await e.evaluate(x => { window.__c = 0; window.__y = scrollY; window.__h = location.href; window.__v = x.checked; window.__o?.disconnect(); (window.__o = new MutationObserver(m => { window.__c += m.length; })).observe(document.body, { subtree: true, childList: true, attributes: true, characterData: true }); });
      const oculto = await e.evaluate(x => { const b = x.getBoundingClientRect(); return getComputedStyle(x).position === 'fixed' && (b.bottom < 0 || b.right < 0); });   // enlace de saltar, solo sale con teclado
      try { if (oculto) { await e.focus(); await p.keyboard.press('Enter'); } else { const force = (await e.getAttribute('type')) === 'radio'; await e.click({ timeout: 2500, force }).catch(() => e.click({ timeout: 9000, force })); } } catch { muertos.push(`${nombre} no se deja apretar`); continue; }
      await p.waitForTimeout(120); n++;
      const vivo = await e.evaluate(x => window.__c > 0 || Math.abs(scrollY - window.__y) > 2 || location.href !== window.__h || x.checked !== window.__v || (x.checked && x.type === 'radio') || (document.activeElement !== document.body && document.activeElement !== x)).catch(() => true);
      if (!vivo) muertos.push(`${nombre} no hace nada`); if (new URL(p.url()).pathname !== new URL(url).pathname) { await p.goto(url); await p.waitForTimeout(600); }
    }
    di(!muertos.length, `${n} botones apretados uno por uno, todos hacen algo`, `Botones sin efecto, ${[...new Set(muertos)].join(' · ')}`); const q = p.quejas.filter(x => !/ERR_FAILED|no cargó/.test(x)); di(!q.length, 'Apretar los botones no causa errores', `Al apretar botones, ${q[0]}`); await cerrar(p);
  };

  /* ---------- teclado, sin JavaScript, sin 3D ---------- */
  const teclado = async () => {
    const p = await abrir({ reducedMotion: 'reduce' }, 700), vistos = new Set(), sin = []; let vueltas = 0;
    for (let i = 0; i < 160; i++) { await p.keyboard.press('Tab'); const r = await p.evaluate(() => { const e = document.activeElement; if (!e || e === document.body) return null; e.__i ||= (window.__n = (window.__n || 0) + 1); const d = e.matches('.opciones input') ? e.nextElementSibling : e, s = getComputedStyle(d), b = d.getBoundingClientRect(); return { i: e.__i, t: (e.innerText || e.ariaLabel || e.name || e.tagName).trim().slice(0, 30), foco: (s.outlineStyle !== 'none' && parseFloat(s.outlineWidth) > 0) || s.boxShadow !== 'none', ver: b.bottom > 0 && b.top < innerHeight && b.width > 0 }; }); if (!r) { if (++vueltas > 1) break; continue; } if (vistos.has(r.i)) break; vistos.add(r.i); if (!r.foco || !r.ver) sin.push(r.t); }
    di(vistos.size && !sin.length, `Con teclado se llega a ${vistos.size} elementos y siempre se ve en cuál estás`, vistos.size ? `Con teclado no se ve el foco en ${[...new Set(sin)].slice(0, 5).join(', ')}` : 'No hay nada que se alcance con teclado'); await cerrar(p);
  };
  const respaldo = async () => {
    const [a, b] = await Promise.all([abrir({ javaScriptEnabled: false }, 300), abrir({}, 1500)]), txt = p => p.locator('body').innerText().then(t => t.replace(/\s+/g, ' ').length), [x, y] = [await txt(a), await txt(b)];
    di(x > y * .7, `Sin JavaScript se lee el ${Math.min(100, Math.round(x / y * 100))} % del texto`, `Sin JavaScript solo se lee el ${Math.round(x / y * 100)} %`);
    const hay = await b.evaluate(() => [...document.querySelectorAll('canvas')].some(c => c.getContext('webgl2')));
    if (hay) { await b.evaluate(() => document.querySelectorAll('canvas').forEach(c => c.getContext('webgl2')?.getExtension('WEBGL_lose_context')?.loseContext())); let d = false; for (let i = 0; i < 12 && !d; i++) { await b.waitForTimeout(350); d = await b.evaluate(() => { const v = [...document.querySelectorAll('svg,img')].some(e => e.checkVisibility({ visibilityProperty: true }) && e.getBoundingClientRect().height > 100 && e.getBoundingClientRect().top < innerHeight); const c = [...document.querySelectorAll('canvas')].every(c => getComputedStyle(c).opacity === '0' || !c.checkVisibility() || !c.isConnected); return v && c; }); } di(d, 'Si el teléfono apaga el 3D queda el dibujo plano, nunca un cuadro negro', 'Si se pierde el 3D no hay imagen de respaldo'); }
    await Promise.all([cerrar(a), cerrar(b)]);
  };

  /* ---------- textos, estructura y peso ---------- */
  const textos = async () => {
    const p = await abrir({ viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true }, 2200);
    const d = await p.evaluate(() => { document.querySelectorAll('details').forEach(x => { x.removeAttribute('name'); x.open = true; }); const ids = [...document.querySelectorAll('[id]')].map(e => e.id), nav = performance.getEntriesByType('navigation')[0], res = performance.getEntriesByType('resource'); return { h1: document.querySelectorAll('h1').length, niveles: [...document.querySelectorAll('h1,h2,h3,h4')].filter(e => e.checkVisibility()).map(e => +e.tagName[1]), dobles: ids.filter((x, i) => ids.indexOf(x) !== i), texto: document.body.innerText, titulos: [...document.querySelectorAll('h1,h2')].map(e => e.innerText), peso: res.reduce((s, r) => s + r.transferSize, nav.transferSize), terceros: [...new Set(res.map(r => new URL(r.name).origin).filter(o => o !== location.origin))], cls: performance.getEntriesByType('layout-shift').reduce((s, e) => s + e.value, 0) }; });
    const cls = await p.evaluate(() => new Promise(r => { let s = 0; new PerformanceObserver(l => { for (const e of l.getEntries()) if (!e.hadRecentInput) s += e.value; }).observe({ type: 'layout-shift', buffered: true }); setTimeout(() => r(s), 200); }));
    di(d.h1 === 1, 'Un solo título principal', `Hay ${d.h1} títulos principales`); di(!d.dobles.length, 'Sin identificadores repetidos', `Se repite ${d.dobles[0]}`); di(!d.niveles.some((n, i) => i && n > d.niveles[i - 1] + 1), 'Los títulos van en orden', 'Los títulos se saltan niveles', false);
    di(d.peso < 1.2e6, `Pesa ${Math.round(d.peso / 1024)} KB en celular`, `Pesa ${Math.round(d.peso / 1024)} KB en celular`, false); di(cls < .05, 'Nada brinca al cargar', `Al cargar se mueve el contenido (${cls.toFixed(3)})`); if (d.terceros.length) duda(`Carga cosas de ${d.terceros.join(', ')}`);
    const t = d.texto, tics = [[/—|–/g, 'rayas largas'], [/[a-záéíóúñ)]:(?=\s)/gi, 'dos puntos'], [/\p{Extended_Pictographic}/gu, 'emojis'], [/\b(potencia(mos)?|impuls(a|amos)|transform(a|amos)|soluciones (integrales|digitales|a la medida)|de vanguardia|siguiente nivel|revolucion\w+|innovador\w*|experiencia única|sin complicaciones|todo en uno|en un mundo)\b/gi, 'frases de plantilla'], [/\bno (?:es|son|se trata de) [^.\n]{3,50}, (?:es|son|sino)\b/gi, '«no es X, es Y»'], [/lorem ipsum|undefined|\[object|\{\{|TODO\b|XXX/g, 'texto de relleno']];
    const f = tics.map(([r, n]) => [n, t.match(r)]).filter(([, m]) => m); di(!f.length, 'Los textos no tienen muletillas de plantilla', `En los textos hay ${f.map(([n, m]) => `${n} (${m.length}, «${m[0]}»)`).join(', ')}`, f.some(([n]) => /relleno/.test(n))); await cerrar(p);
  };
  const quieta = async () => { const p = await abrir({ reducedMotion: 'reduce' }, 900), a = await p.evaluate(() => document.getAnimations().filter(x => x.playState === 'running').length); di(!a, 'Respeta a quien pide menos movimiento', `Con movimiento reducido siguen ${a} animaciones`); await cerrar(p); };

  const tareas = [seguridad, enlaces, botones, teclado, respaldo, textos, quieta, ...TAM.map(t => () => tamano(t))], t0 = Date.now();
  let i = 0; await Promise.all(Array.from({ length: 4 }, async () => { while (i < tareas.length) { const f = tareas[i++]; try { await f(); } catch (e) { mal(`No se pudo terminar una revisión (${f.name || 'tamaño'}), ${e.message.split('\n')[0]}`); } } }));
  console.log(`\n${url}  ${Math.round((Date.now() - t0) / 1000)} s`); for (const s of ['✗', '!', '✓']) for (const [k, t] of L) if (k === s) console.log(` ${k} ${t}`);
}
await nav.close(); console.log(`\n${malas ? `${malas} por arreglar` : 'Nada por arreglar'}${dudas ? `, ${dudas} por mirar` : ''}.`); process.exit(malas ? 1 : 0);

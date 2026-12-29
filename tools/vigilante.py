"""Vigilante de las automatizaciones (pedido de Emi, 10/12/2026: «otra sesión ... como vigilante de que todo
vaya perfecto, esté actualizado, todo corra bien y si algo falla que lo arregle y que lo supla»).

Corre dentro de «Actualizar la Matriz» (cada 10 minutos, reloj de Cloudflare), sin IA y sin costo. En cada vuelta:
1. Revisa que cada pieza haya corrido y esté al día: el propio bucle, el panel, las tareas por API del
   lanzador (DOF, seguimiento INDEP, boletín TFCA, inteligencia semanal), el correo y las tablas de INDEP,
   el reporte de expedientes, el cierre diario del Cerebro, el Guardián, Redes, las integraciones de las
   tareas programadas, los paneles en línea, los vencimientos y las rutinas de Claude (suscripción).
2. Repara lo simple: relanza una vez la tarea por API que se quedó sin correr en su ventana y vuelve a
   publicar el panel si su publicación falló. Lo que pide criterio lo toma el relevo de Claude
   («Vigilante · relevo», docs/VIGILANTE.md).
3. Avisa a Emi solo si hace falta: un único aviso (Issue de este repositorio) que se abre, se actualiza y se
   cierra solo. Deja el estado en automatizaciones/vigilante.json y automatizaciones/VIGILANTE.md.

Reglas:
- De los repositorios privados solo lee estados, fechas y conteos. Nunca copia textos, motivos, nombres de
  asuntos ni expedientes: MATRIZ es público. Los estados que no conoce los escribe como «desconocido».
- No llama a la API de Claude, no envía correos y no toca llaves, secretos ni topes de gasto.
- No cambia el lanzador: solo lee su tabla de tareas (tools/lanzador.py).

Uso:
  python3 tools/vigilante.py                                  # revisa, repara lo simple, avisa y guarda
  python3 tools/vigilante.py --seco                           # solo dice qué ve y qué haría
  python3 tools/vigilante.py --seco --ahora 2026-12-14T21:30  # simula una hora (Ciudad de México)
  python3 tools/vigilante.py --simulacro --ahora 2026-12-11T09:05
      # prueba de punta a punta: no guarda nada, relanza de verdad (una tarea como máximo) y abre y cierra
      # un aviso de prueba
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
import urllib.error
import urllib.request
from datetime import date, datetime, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lanzador as la  # noqa: E402  (solo su tabla de tareas y su zona horaria)

CDMX = la.CDMX
RAIZ = Path(__file__).resolve().parent.parent
API = "https://api.github.com"

MATRIZ = "lianfixx/MATRIZ"
INDEP = "lianfixx/INDEP"
CEREBRO = "lianfixx/Cerebro-Castorena-"
DOF = "lianfixx/dof-trabajo"
PANEL = "lianfixx/PANEL-FIRMA-"

OK, PEND, ATEN, FALLA = "ok", "pendiente", "atencion", "falla"
ROTULO = {OK: "En orden", PEND: "En espera", ATEN: "Atención", FALLA: "Falla"}
# Quién actúa después: "" nadie, "vigilante" (reparación automática), "relevo" (rutina de Claude), "emi".
QUIEN = {"": "", "vigilante": "lo reintento yo", "relevo": "lo toma el relevo de Claude", "emi": "necesita a Emi"}

TITULO_AVISO = "Vigilante: algo necesita atención"
TITULO_DECISIONES = "Vigilante: decisiones que esperan a Emi"
# Repositorios cuyas propuestas de cambio (PR) abiertas esperan a Emi. Solo se cuentan; nunca se copia su título.
REPOS_PR = [(DOF, "DOF"), ("lianfixx/dof-juridico-monitor", "DOF · monitor"), (INDEP, "INDEP"), (PANEL, "Panel de la firma"),
            (CEREBRO, "Cerebro"), (MATRIZ, "Matriz")]
PR_DIAS = 2  # una propuesta recién abierta todavía no es un pendiente
TITULO_SIMULACRO = "Vigilante: simulacro"
SALIDA_JSON = "automatizaciones/vigilante.json"
SALIDA_MD = "automatizaciones/VIGILANTE.md"
RUTINAS_JSON = "automatizaciones/rutinas.json"
DIAS = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]

# Otros flujos de GitHub que se vigilan por el resultado de su última corrida.
FLUJOS = [
    {"id": "panel-publicar", "area": "Matriz", "nombre": "Publicación del panel de la Matriz",
     "repo": MATRIZ, "workflow": "publicar-panel.yml", "relanzar": True},
    {"id": "integrar-matriz", "area": "Matriz", "nombre": "Integración de tareas programadas (Matriz)",
     "repo": MATRIZ, "workflow": "integrar-tareas.yml"},
    {"id": "integrar-indep", "area": "INDEP", "nombre": "Integración de tareas programadas (INDEP)",
     "repo": INDEP, "workflow": "integrar-tareas.yml"},
    {"id": "precotejo", "area": "INDEP", "nombre": "Pre-cotejo de boletines", "repo": INDEP, "workflow": "precotejo.yml"},
    {"id": "integrar-cerebro", "area": "Cerebro", "nombre": "Integración de tareas programadas (Cerebro)",
     "repo": CEREBRO, "workflow": "integrar-tareas.yml"},
    {"id": "hashes-cerebro", "area": "Cerebro", "nombre": "Auditoría de hashes del Cerebro",
     "repo": CEREBRO, "workflow": "auditoria-hashes.yml"},
]

# Paneles públicos (ya nombrados en este repositorio). Los demás llegan por el secreto VIGILANTE_PANELES
# («Nombre=https://...», separados por coma): un secreto no se imprime en la bitácora pública; una variable sí.
# Un panel con candado de acceso no se vigila por su dirección (siempre responde la pantalla de entrada):
# se vigila por el archivo de estado que deja en su repositorio, como el Panel de la firma.
PANELES = [("panel-matriz", "Panel de la Matriz", "https://matriz.milla-abogados.workers.dev"),
           ("panel-redes", "Panel de Redes", "https://redes.milla-abogados.workers.dev")]

# Estados que escriben los programas por API en sus archivos de estado (repositorio privado INDEP).
ESTADOS_BUENOS = {"ok", "sin_novedades", "sin_boletin", "reserva_ocupada"}
ESTADOS_DUDA = {"dudoso", "seco", "parcial"}
ESTADOS_DE_EMI = {"no_configurado", "tope_mensual"}  # llave o tope de gasto: solo Emi
ESTADOS_MALOS = {"fallo", "fallo_descarga"}
ESTADOS_CONOCIDOS = ESTADOS_BUENOS | ESTADOS_DUDA | ESTADOS_DE_EMI | ESTADOS_MALOS
RESULTADOS_RUTINA = {"ok", "fallo", "sin_correr", "pausada", "sin_dato"}
# La rutina de Claude «Vigilante · relevo» existe desde el 10/12/2026 y deja su latido en estos turnos (Ciudad de México).
RELEVO_TURNOS = ("07:50", "19:50")
RELEVO_PRIMER_TURNO = "2026-12-10T19:50"
RELEVO_MARGEN = 60  # minutos que tiene el relevo para dejar su latido después de su turno
AREA_POR_REPO = {DOF: "DOF", INDEP: "INDEP", MATRIZ: "Matriz", CEREBRO: "Cerebro"}


# ---------- utilidades ----------

def _fecha(iso: str) -> datetime:
    return datetime.fromisoformat(iso.replace("Z", "+00:00"))


def _dia(texto) -> date | None:
    try:
        return date.fromisoformat(str(texto)[:10])
    except ValueError:
        return None


def habil(d: date) -> bool:
    return d.isoweekday() <= 5


def a_las(local: datetime, hm: str) -> datetime:
    h, m = hm.split(":")
    return local.replace(hour=0, minute=0, second=0, microsecond=0) + timedelta(hours=int(h), minutes=int(m))


def cuando(d: date, hoy: date) -> str:
    if d == hoy:
        return "hoy"
    if d == hoy - timedelta(days=1):
        return "ayer"
    return f"el {DIAS[d.isoweekday() - 1]} {d.day:02d}/{d.month:02d}"


def de_cuando(d: date | None, hoy: date) -> str:
    """«de hoy», «de ayer», «del lunes 07/12»."""
    if d is None:
        return "sin fecha"
    t = cuando(d, hoy)
    return "del " + t[3:] if t.startswith("el ") else "de " + t


def estado_limpio(valor) -> str:
    """Solo deja pasar los estados conocidos; cualquier otro texto de un repositorio privado no se publica."""
    return valor if isinstance(valor, str) and valor in ESTADOS_CONOCIDOS else "desconocido"


def res(id_: str, area: str, nombre: str, estado: str, detalle: str, quien: str = "", avisar: int | None = None) -> dict:
    """Un resultado. `avisar`: minutos que debe durar el problema antes de entrar al aviso a Emi (None: nunca)."""
    return {"id": id_, "area": area, "nombre": nombre, "estado": estado, "detalle": detalle, "quien": quien,
            "_avisar": avisar}


# ---------- acceso a GitHub y a la red (lo único que no es puro) ----------

class GitHub:
    def __init__(self, env: dict):
        self.env = env
        self.vence: dict[str, date] = {}  # vencimiento de cada token, tal como lo declara GitHub al usarlo

    def _token(self, repo: str, uso: str) -> str:
        if repo == MATRIZ:
            return self.env.get("GH_TOKEN", "")
        if uso == "acciones":  # corridas y lanzamientos: el token del lanzador solo cubre INDEP y dof-trabajo
            return self.env.get("LANZADOR_TOKEN", "") if repo in (INDEP, DOF) else self.env.get("GH_TOKEN", "")
        return self.env.get("MATRIZ_TOKEN", "") or self.env.get("GH_TOKEN", "")

    def _pide(self, metodo: str, ruta: str, token: str, cuerpo: dict | None = None):
        if not token:
            return 0, None
        datos = json.dumps(cuerpo).encode() if cuerpo is not None else None
        req = urllib.request.Request(API + ruta, data=datos, method=metodo, headers={
            "Authorization": f"Bearer {token}", "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28", "User-Agent": "matriz-vigilante"})
        try:
            with urllib.request.urlopen(req, timeout=20) as r:
                vence = _dia(r.headers.get("github-authentication-token-expiration", ""))
                if vence:
                    for nombre in ("LANZADOR_TOKEN", "MATRIZ_TOKEN"):
                        if self.env.get(nombre) == token:
                            self.vence[nombre] = vence
                texto = r.read().decode("utf-8", "replace")
                return r.status, (json.loads(texto) if texto.strip() else None)
        except urllib.error.HTTPError as e:
            return e.code, None
        except (urllib.error.URLError, TimeoutError, ValueError, OSError):
            return 0, None

    def json(self, repo: str, ruta: str):
        """Un archivo JSON de un repositorio. None si no existe o no se pudo leer."""
        st, d = self._pide("GET", f"/repos/{repo}/contents/{ruta}", self._token(repo, "leer"))
        if st != 200 or not isinstance(d, dict) or d.get("encoding") != "base64":
            return None
        import base64
        try:
            return json.loads(base64.b64decode(d.get("content", "")).decode("utf-8"))
        except ValueError:
            return None

    def existe(self, repo: str, ruta: str) -> bool | None:
        st, _ = self._pide("GET", f"/repos/{repo}/contents/{ruta}", self._token(repo, "leer"))
        return True if st == 200 else False if st == 404 else None

    def ultimo_cambio(self, repo: str, ruta: str) -> datetime | None:
        st, d = self._pide("GET", f"/repos/{repo}/commits?path={ruta}&per_page=1", self._token(repo, "leer"))
        if st != 200 or not d:
            return None
        try:
            return _fecha(d[0]["commit"]["committer"]["date"])
        except (KeyError, IndexError, TypeError, ValueError):
            return None

    def corridas(self, repo: str, workflow: str, n: int = 30) -> list[dict] | None:
        st, d = self._pide("GET", f"/repos/{repo}/actions/workflows/{workflow}/runs?per_page={n}",
                           self._token(repo, "acciones"))
        if st != 200 or not isinstance(d, dict):
            return None
        return [{"created_at": r["created_at"], "status": r.get("status"), "conclusion": r.get("conclusion")}
                for r in d.get("workflow_runs", [])]

    def propuestas(self, repo: str) -> list[dict] | None:
        """PR abiertos: solo fecha y si es borrador. None si no se pudo consultar."""
        st, d = self._pide("GET", f"/repos/{repo}/pulls?state=open&per_page=50", self._token(repo, "leer"))
        if st != 200 or not isinstance(d, list):
            return None
        return [{"created_at": x.get("created_at", ""), "draft": bool(x.get("draft"))} for x in d if isinstance(x, dict)]

    def lanzar(self, repo: str, workflow: str, inputs: dict | None = None) -> bool:
        st, _ = self._pide("POST", f"/repos/{repo}/actions/workflows/{workflow}/dispatches",
                           self._token(repo, "acciones"), {"ref": "main", "inputs": inputs or {}})
        return st == 204

    def responde(self, url: str) -> int | None:
        for _ in range(2):
            try:
                req = urllib.request.Request(url, headers={"User-Agent": "matriz-vigilante"})
                with urllib.request.urlopen(req, timeout=12) as r:
                    return r.status
            except urllib.error.HTTPError as e:
                if e.code < 500:
                    return e.code
                codigo = e.code
            except (urllib.error.URLError, TimeoutError, OSError, ValueError):
                codigo = None
        return codigo

    # Avisos (Issues de MATRIZ, con el token del propio workflow).
    def aviso_abierto(self, titulo: str) -> int | None:
        st, d = self._pide("GET", f"/repos/{MATRIZ}/issues?state=open&per_page=100", self.env.get("GH_TOKEN", ""))
        if st != 200 or not isinstance(d, list):
            return None
        for i in d:
            if i.get("title") == titulo and "pull_request" not in i:
                return i["number"]
        return 0

    def aviso_crear(self, titulo: str, cuerpo: str) -> int | None:
        st, d = self._pide("POST", f"/repos/{MATRIZ}/issues", self.env.get("GH_TOKEN", ""), {"title": titulo, "body": cuerpo})
        return d["number"] if st == 201 and isinstance(d, dict) else None

    def aviso_editar(self, numero: int, cuerpo: str | None = None, cerrar: bool = False) -> bool:
        datos: dict = {}
        if cuerpo is not None:
            datos["body"] = cuerpo
        if cerrar:
            datos["state"] = "closed"
        st, _ = self._pide("PATCH", f"/repos/{MATRIZ}/issues/{numero}", self.env.get("GH_TOKEN", ""), datos)
        return st == 200

    def aviso_comentar(self, numero: int, cuerpo: str) -> bool:
        st, _ = self._pide("POST", f"/repos/{MATRIZ}/issues/{numero}/comments", self.env.get("GH_TOKEN", ""), {"body": cuerpo})
        return st == 201


# ---------- ventanas del lanzador ----------

def ventanas_del_dia(tarea: dict, dia: datetime) -> list[tuple[datetime, datetime]]:
    if dia.isoweekday() not in tarea["dias"]:
        return []
    return [(a_las(dia, ini), a_las(dia, fin)) for ini, fin in tarea["ventanas"]]


def ultima_ventana(tarea: dict, ahora: datetime) -> tuple[datetime, datetime] | None:
    """La ventana más reciente que ya cerró (hasta ocho días atrás), o None."""
    local = ahora.astimezone(CDMX)
    for atras in range(0, 9):
        cerradas = [v for v in ventanas_del_dia(tarea, local - timedelta(days=atras)) if v[1] <= local]
        if cerradas:
            return max(cerradas)
    return None


def en_ventana(tarea: dict, ahora: datetime) -> bool:
    local = ahora.astimezone(CDMX)
    return any(a <= local < b for a, b in ventanas_del_dia(tarea, local))


# ---------- chequeos (puros: reciben los datos ya leídos) ----------

def ch_tarea(tarea: dict, corridas: list[dict] | None, ahora: datetime, hecho: bool | None = None,
             reparacion: dict | None = None) -> tuple[dict, dict | None]:
    """Una tarea del lanzador: ¿corrió bien desde su última ventana? Devuelve (resultado, relanzar o None).
    `hecho`: prueba de que el trabajo existe aunque la API no haya corrido bien (lo hizo el relevo)."""
    area = AREA_POR_REPO.get(tarea["repo"], "Otros")
    base = (tarea["id"], area, tarea["nombre"])
    local = ahora.astimezone(CDMX)
    ventana = ultima_ventana(tarea, ahora)
    if ventana is None:
        return res(*base, PEND, "Todavía no llega su primera ventana."), None
    ini, fin = ventana
    dia = de_cuando(ini.date(), local.date())
    if corridas is None:
        return res(*base, ATEN, "No pude consultar sus corridas (el token del lanzador no responde).", "emi", 180), None
    desde = [c for c in corridas if ini <= _fecha(c["created_at"]) <= ahora]
    if any(c.get("conclusion") == "success" for c in desde):
        return res(*base, OK, f"Su turno {dia} corrió bien."), None
    if hecho:
        return res(*base, OK, f"En su turno {dia} la API no corrió bien, pero el trabajo sí quedó hecho."), None
    if any(c.get("status") != "completed" for c in desde):
        return res(*base, PEND, "Hay una corrida en curso."), None
    fallas = [c for c in desde if c.get("conclusion") not in ("cancelled", "skipped", "success")]
    if fallas:
        return res(*base, FALLA, f"Falló {len(fallas)} vez/veces en su turno {dia} y no ha vuelto a correr bien.", "relevo", 180), None
    # No corrió: el lanzador no la alcanzó en su ventana.
    hora = ini.strftime("%H:%M")
    clave = ini.strftime("%Y-%m-%dT%H:%M")
    if reparacion and reparacion.get("clave") == clave:
        return res(*base, FALLA, f"No corrió en su ventana de las {hora} {dia}; ya la relancé una vez y sigue sin correr bien.",
                   "relevo", 120), None
    reciente = any(ahora - _fecha(c["created_at"]) < timedelta(minutes=30) for c in corridas if _fecha(c["created_at"]) <= ahora)
    fresca = ini.date() == local.date() and local - fin <= timedelta(hours=3)
    if fresca and not reciente and not en_ventana(tarea, ahora):
        accion = {"id": tarea["id"], "repo": tarea["repo"], "workflow": tarea["workflow"],
                  "inputs": tarea.get("inputs") or {}, "clave": clave}
        return res(*base, FALLA, f"No corrió en su ventana de las {hora} {dia}.", "vigilante", 120), accion
    return res(*base, FALLA, f"No corrió en su ventana de las {hora} {dia}.", "relevo", 180), None


def ch_flujo(flujo: dict, corridas: list[dict] | None, ahora: datetime, reparacion: dict | None = None) -> tuple[dict, dict | None]:
    """Un flujo de GitHub: resultado de su última corrida terminada (las canceladas no cuentan)."""
    base = (flujo["id"], flujo["area"], flujo["nombre"])
    if corridas is None:
        return res(*base, ATEN, "No pude consultar sus corridas.", "relevo", 720), None
    hechas = [c for c in corridas if c.get("status") == "completed" and c.get("conclusion") not in ("cancelled", "skipped")
              and _fecha(c["created_at"]) <= ahora]
    if not hechas:
        return res(*base, PEND, "Sin corridas todavía."), None
    ultima = max(hechas, key=lambda c: c["created_at"])
    dia = cuando(_fecha(ultima["created_at"]).astimezone(CDMX).date(), ahora.astimezone(CDMX).date())
    if ultima.get("conclusion") == "success":
        return res(*base, OK, "Su última corrida terminó bien."), None
    if flujo.get("relanzar"):
        clave = ultima["created_at"]
        if not (reparacion and reparacion.get("clave") == clave):
            accion = {"id": flujo["id"], "repo": flujo["repo"], "workflow": flujo["workflow"], "inputs": {}, "clave": clave}
            return res(*base, FALLA, f"Su última corrida falló {dia}.", "vigilante", 60), accion
        return res(*base, FALLA, f"Su última corrida falló {dia}; ya la relancé una vez.", "relevo", 60), None
    return res(*base, FALLA, f"Su última corrida falló {dia}.", "relevo", 180), None


def ch_bucle(corridas: list[dict] | None, ahora: datetime) -> dict:
    """El propio bucle de la Matriz: si el reloj de Cloudflare deja de disparar, solo queda el de GitHub (2 o 3 al día)."""
    base = ("bucle", "Matriz", "Bucle de la Matriz (cada 10 minutos)")
    if corridas is None:
        return res(*base, ATEN, "No pude consultar sus corridas.", "relevo", 720)
    fechas = sorted(_fecha(c["created_at"]) for c in corridas if _fecha(c["created_at"]) <= ahora)
    recientes = [f for f in fechas if ahora - f <= timedelta(hours=3)]
    if len(recientes) <= 2:
        return res(*base, FALLA, f"Solo dio {len(recientes)} vuelta(s) en las últimas 3 horas; el reloj de Cloudflare no está disparando.",
                   "emi", 0)
    doce = [f for f in fechas if ahora - f <= timedelta(hours=12)]
    hueco = max((b - a for a, b in zip(doce, doce[1:])), default=timedelta(0))
    malas = sum(1 for c in corridas[:30] if c.get("conclusion") in ("failure", "startup_failure", "timed_out"))
    if hueco > timedelta(minutes=90):
        return res(*base, ATEN, f"Corre, pero en las últimas 12 horas estuvo parado {int(hueco.total_seconds() // 60)} minutos seguidos.")
    if malas >= 3:
        return res(*base, ATEN, f"Corre, pero {malas} de sus últimas 30 vueltas fallaron.", "relevo", 360)
    return res(*base, OK, "Corre sin huecos.")


def ch_estado_api(id_: str, nombre: str, estado: dict | None, ahora: datetime, desde_hm: str) -> dict:
    """Archivo de estado de un programa por API (INDEP): ¿es de hoy y dice que salió bien? Solo días hábiles."""
    base = (id_, "INDEP", nombre)
    local = ahora.astimezone(CDMX)
    hoy = local.date()
    if estado is None:
        return res(*base, ATEN, "No pude leer su archivo de estado.", "relevo", 360)
    f = _dia(estado.get("fecha"))
    valor = estado_limpio(estado.get("estado"))
    if not habil(hoy) or local < a_las(local, desde_hm):
        return res(*base, OK if valor in ESTADOS_BUENOS else ATEN,
                   f"Hoy todavía no toca; su última lectura fue {cuando(f, hoy) if f else 'sin fecha'} («{valor}»).")
    if f != hoy:
        return res(*base, FALLA, f"Sin lectura hoy; la última fue {cuando(f, hoy) if f else 'sin fecha'}.", "relevo", 180)
    if valor in ESTADOS_BUENOS:
        return res(*base, OK, f"Leyó hoy («{valor}»).")
    if valor in ESTADOS_DE_EMI:
        return res(*base, FALLA, f"Hoy quedó en «{valor}»: falta la llave de la API o se llegó al tope de gasto.", "emi", 0)
    if valor in ESTADOS_MALOS:
        return res(*base, FALLA, f"Hoy quedó en «{valor}».", "relevo", 180)
    return res(*base, ATEN, f"Hoy quedó en «{valor}»; la lectura la completa la tarea de Claude.", "relevo", 360)


def ch_indep_boletin(estado: dict | None, ahora: datetime) -> dict | None:
    """¿Hay una edición del boletín publicada que todavía no se coteja?"""
    if not estado:
        return None
    try:
        visto, cotejado = int(estado.get("ultima_edicion_indice")), int(estado.get("ultimo_cotejado"))
    except (TypeError, ValueError):
        return None
    base = ("indep-boletin", "INDEP", "Boletín de la Junta al corriente")
    if visto > cotejado:
        return res(*base, ATEN, f"Hay {visto - cotejado} edición(es) publicada(s) sin cotejar.", "relevo", 180)
    return res(*base, OK, f"Cotejado hasta la edición {cotejado}.")


def ch_indep_entrega(actual: dict | None, operacion: dict | None, ahora: datetime) -> list[dict]:
    """Tablas y correo de INDEP: la última entrega está completa, sincronizada y su correo consta como enviado."""
    local = ahora.astimezone(CDMX)
    hoy = local.date()
    if actual is None:
        return [res("indep-tablas", "INDEP", "Tablas de INDEP", ATEN, "No pude leer el estado de la última entrega.", "relevo", 360)]
    n = actual.get("entrega")
    n = n if isinstance(n, int) else "?"
    pendientes = actual.get("ediciones_pendientes") or []
    if actual.get("estado") != "completa":
        tablas = res("indep-tablas", "INDEP", "Tablas de INDEP", ATEN, f"La entrega {n} no está completa.", "relevo", 180)
    elif actual.get("sincronizacion_pendiente"):
        tablas = res("indep-tablas", "INDEP", "Tablas de INDEP", ATEN, f"La entrega {n} está completa, pero falta sincronizarla con Drive.", "relevo", 180)
    elif pendientes:
        tablas = res("indep-tablas", "INDEP", "Tablas de INDEP", ATEN, f"Hay {len(pendientes)} edición(es) pendiente(s) de pasar a las tablas.", "relevo", 180)
    else:
        tablas = res("indep-tablas", "INDEP", "Tablas de INDEP", OK, f"Entrega {n} completa y sincronizada.")
    f = _dia(actual.get("fecha"))
    base = ("indep-correo", "INDEP", "Correo diario de INDEP")
    if f is None or operacion is None:
        return [tablas, res(*base, ATEN, "No pude leer el registro de envíos.", "relevo", 360)]
    envio = (operacion.get("envios_por_fecha") or {}).get(f.isoformat())
    enviado = isinstance(envio, dict) and envio.get("estado") == "enviado_y_verificado"
    if enviado:
        correo = res(*base, OK, f"El correo de la entrega {de_cuando(f, hoy)} consta como enviado y verificado.")
    elif f == hoy and local < a_las(local, "17:30"):
        correo = res(*base, PEND, "La entrega de hoy todavía no tiene correo; la tarea de Claude lo envía en su siguiente hora.")
    else:
        correo = res(*base, FALLA, f"El correo de la entrega {de_cuando(f, hoy)} no consta como enviado.", "relevo", 180)
    return [tablas, correo]


def ch_tfca_correo(estado: dict | None, ahora: datetime) -> dict | None:
    """Si el boletín del TFCA trajo hallazgos, el envío del correo no queda registrado en el repositorio."""
    if not estado or estado_limpio(estado.get("estado")) != "ok":
        return None
    n = estado.get("hallazgos")
    correo = estado.get("correo") if isinstance(estado.get("correo"), dict) else {}
    if isinstance(n, int) and n > 0 and str(correo.get("estado", "")).startswith("preparado"):
        return res("tfca-correo", "INDEP", "Correo del boletín TFCA", ATEN,
                   f"El boletín trajo {n} hallazgo(s) y el envío del correo no consta en el repositorio.", "relevo", 360)
    return None


def ch_reporte(estado: dict | None, ahora: datetime) -> dict:
    """Reporte de expedientes INDEP: la tarea de Claude lo regenera después de las 13:00 en días hábiles."""
    base = ("indep-reporte", "INDEP", "Reporte de expedientes INDEP")
    local = ahora.astimezone(CDMX)
    hoy = local.date()
    if estado is None:
        return res(*base, ATEN, "No encuentro el estado del reporte.", "relevo", 720)
    f = _dia(estado.get("fecha"))
    if f == hoy:
        return res(*base, OK, "Regenerado hoy.")
    limite = hoy if habil(hoy) and local >= a_las(local, "14:30") else None
    if limite is None:
        dias = (hoy - f).days if f else 99
        if dias > 4:
            return res(*base, FALLA, f"Lleva {dias} días sin regenerarse.", "relevo", 180)
        return res(*base, OK, f"Hoy todavía no toca; se regeneró {cuando(f, hoy) if f else 'sin fecha'}.")
    return res(*base, FALLA, f"Hoy no se ha regenerado; el último es {de_cuando(f, hoy)}.", "relevo", 180)


def ch_cierre(ultimo: datetime | None, ahora: datetime) -> dict:
    """Cierre diario del Cerebro (tarea de Claude, 18:43 todos los días; no tiene vía por API)."""
    base = ("cerebro-cierre", "Cerebro", "Cierre diario del Cerebro")
    local = ahora.astimezone(CDMX)
    if ultimo is None:
        return res(*base, ATEN, "No pude consultar su último cierre.", "relevo", 720)
    f = ultimo.astimezone(CDMX).date()
    esperado = local.date() if local >= a_las(local, "19:45") else local.date() - timedelta(days=1)
    if f >= esperado:
        return res(*base, OK, f"Último cierre {cuando(f, local.date())}.")
    return res(*base, FALLA, f"Falta el cierre {de_cuando(esperado, local.date())}; el último es {de_cuando(f, local.date())}.", "relevo", 600)


def ch_panel_firma(estado: dict | None, ahora: datetime) -> dict:
    """Panel de la firma: su carga de datos deja `ESTADO_PANEL.json` en su repositorio ({"fecha", "estado"})."""
    base = ("panel-firma", "Paneles", "Panel de la firma (carga de datos)")
    hoy = ahora.astimezone(CDMX).date()
    if estado is None:
        return res(*base, PEND, "Todavía no publica el estado de su carga de datos; mientras tanto no se vigila.")
    f = _dia(estado.get("fecha"))
    valor = estado_limpio(estado.get("estado"))
    if valor in ESTADOS_MALOS:
        return res(*base, FALLA, f"Su última carga quedó en «{valor}».", "relevo", 360)
    if f is None or (hoy - f).days > 3:
        return res(*base, FALLA, f"Sus datos no se cargan desde {cuando(f, hoy) if f else 'hace tiempo'}.", "relevo", 600)
    return res(*base, OK, f"Datos cargados {cuando(f, hoy)}.")


def ch_guardian(estado: dict | None, ahora: datetime) -> dict:
    base = ("guardian", "Matriz", "Guardián (revisión diaria de seguridad)")
    local = ahora.astimezone(CDMX)
    f = _dia((estado or {}).get("fecha"))
    if f == local.date():
        return res(*base, OK, "Revisó hoy.")
    if local < a_las(local, "13:30"):
        return res(*base, ATEN, f"Hoy todavía no revisa; la última fue {cuando(f, local.date()) if f else 'sin fecha'}.")
    return res(*base, FALLA, f"Hoy no revisó; la última fue {cuando(f, local.date()) if f else 'sin fecha'}.", "relevo", 600)


def ch_redes(estado: dict | None, ahora: datetime) -> dict:
    base = ("redes", "Redes", "Redes · inspiración por API")
    hoy = ahora.astimezone(CDMX).date()
    if estado is None:
        return res(*base, PEND, "Sin estado todavía.")
    f = _dia(estado.get("fecha"))
    valor = estado_limpio(estado.get("estado"))
    if f is None or (hoy - f).days > 2:
        return res(*base, FALLA, f"Su estado no se actualiza desde {cuando(f, hoy) if f else 'hace tiempo'}.", "relevo", 600)
    if valor in ESTADOS_BUENOS:
        return res(*base, OK, f"Al día («{valor}»).")
    if valor in ESTADOS_DE_EMI:
        return res(*base, ATEN, f"Quedó en «{valor}»: falta su llave o se llegó al tope de gasto.", "emi", 720)
    if valor in ESTADOS_MALOS:
        return res(*base, FALLA, f"Quedó en «{valor}».", "relevo", 360)
    return res(*base, ATEN, f"Quedó en «{valor}»; la completa la tarea de Claude.")


def ch_panel(id_: str, nombre: str, codigo: int | None, previo: dict | None) -> dict:
    base = (id_, "Paneles", nombre)
    # 404 y 410 cuentan como caído: la dirección ya no lleva a nada (Worker sin workers.dev, página borrada).
    if codigo is not None and codigo < 500 and codigo not in (404, 410):
        return res(*base, OK, "Responde.")
    if previo and previo.get("estado") in (ATEN, FALLA):
        return res(*base, FALLA, "No responde desde hace dos revisiones o más.", "emi", 30)
    return res(*base, ATEN, "No respondió en esta revisión; lo vuelvo a probar en la siguiente.")


NOMBRE_TOKEN = {"LANZADOR_TOKEN": "Token de GitHub del lanzador (secreto LANZADOR_TOKEN)",
                "MATRIZ_TOKEN": "Token de GitHub de lectura (secreto MATRIZ_TOKEN)"}


def ch_vencimientos(inventario: dict | None, ahora: datetime, dias_aviso: int = 10, tokens: dict | None = None) -> list[dict]:
    """Vencimientos anotados en inventario.json y los que GitHub declara para los tokens que usa el vigilante."""
    hoy = ahora.astimezone(CDMX).date()
    lista = [(f"vence-{i}", str(v.get("nombre", "Vencimiento"))[:90], _dia(v.get("fecha")))
             for i, v in enumerate((inventario or {}).get("vencimientos") or [])]
    anotadas = [f for _, _, f in lista if f]
    for clave, f in sorted((tokens or {}).items()):
        if not any(abs((f - a).days) <= 1 for a in anotadas):  # si ya está en el inventario, no se repite
            lista.append((f"vence-{clave.lower()}", NOMBRE_TOKEN.get(clave, "Token de GitHub"), f))
    salida = []
    for id_, nombre, f in lista:
        if f is None:
            continue
        faltan = (f - hoy).days
        base = (id_, "Vencimientos", nombre)
        if faltan < 0:
            salida.append(res(*base, FALLA, f"Venció el {f.day:02d}/{f.month:02d}/{f.year}.", "emi", 0))
        elif faltan <= dias_aviso:
            salida.append(res(*base, ATEN, f"Vence en {faltan} día(s), el {f.day:02d}/{f.month:02d}/{f.year}.", "emi", 0))
    if not salida:
        salida.append(res("vencimientos", "Vencimientos", "Llaves y conexiones", OK, f"Nada vence en los próximos {dias_aviso} días."))
    return salida


def turno_relevo(ahora: datetime) -> datetime | None:
    """El turno más reciente en que el relevo ya debió dejar su latido (turno más margen); None si aún no le toca."""
    local = ahora.astimezone(CDMX)
    primero = datetime.fromisoformat(RELEVO_PRIMER_TURNO).replace(tzinfo=CDMX)
    limite = local - timedelta(minutes=RELEVO_MARGEN)
    turnos = [a_las(local - timedelta(days=d), hm) for d in (0, 1) for hm in RELEVO_TURNOS]
    cumplidos = [t for t in turnos if primero <= t <= limite]
    return max(cumplidos) if cumplidos else None


def ch_rutinas(rutinas: dict | None, ahora: datetime) -> dict:
    """Latido de la suscripción: lo deja «Vigilante · relevo» (rutina de Claude) en cada uno de sus turnos."""
    base = ("rutinas", "Claude", "Rutinas de Claude (suscripción)")
    hoy = ahora.astimezone(CDMX).date()
    turno = turno_relevo(ahora)
    if not rutinas:
        if turno is None:
            return res(*base, PEND, "La rutina «Vigilante · relevo» ya existe y todavía no le toca su primer turno.")
        return res(*base, FALLA, f"El relevo de Claude no ha dejado ninguna señal y su turno de las {turno:%H:%M} {de_cuando(turno.date(), hoy)} ya pasó; "
                   "puede que su sesión no alcance los repositorios o la lista de rutinas.", "emi", 0)
    try:
        visto = _fecha(rutinas.get("revisado", ""))
    except ValueError:
        return res(*base, ATEN, "El latido de las rutinas no trae fecha.", "relevo", 720)
    horas = (ahora - visto).total_seconds() / 3600
    if horas > 30:
        return res(*base, FALLA, f"Las rutinas de Claude no dan señal desde hace {int(horas)} horas; puede ser el límite de uso o un corte de la suscripción.",
                   "emi", 0)
    if turno and visto < turno:
        return res(*base, ATEN, f"El relevo de Claude no dejó su señal en el turno de las {turno:%H:%M} {de_cuando(turno.date(), hoy)}; "
                   f"la última es {de_cuando(visto.astimezone(CDMX).date(), hoy)}.", "emi", 720)
    lista = [r for r in rutinas.get("rutinas") or [] if isinstance(r, dict)]
    malas = [r for r in lista if r.get("resultado") in ("fallo", "sin_correr")]
    if malas:
        nombres = ", ".join(f"«{r.get('nombre', '')}»" for r in malas[:4]) + (" y otras" if len(malas) > 4 else "")
        return res(*base, ATEN, f"{len(malas)} de {len(lista)} rutinas fallaron o no corrieron en su último turno ({nombres}).", "relevo", 1440)
    return res(*base, OK, f"{len(lista)} rutinas revisadas; todas corrieron bien en su último turno.")


# ---------- latido de las rutinas (llega como entrada del workflow) ----------

_PERMITIDO = re.compile(r"[^0-9A-Za-zÁÉÍÓÚÜÑáéíóúüñ ·.,:()/&+\-]")


def _texto(valor, largo: int) -> str:
    return _PERMITIDO.sub("", str(valor or ""))[:largo].strip()


def limpiar_rutinas(crudo: str, ahora: datetime, tapar=None) -> dict | None:
    """Valida lo que manda la rutina de Claude: solo nombre, horario, fecha y resultado de cada rutina."""
    try:
        d = json.loads(crudo)
    except ValueError:
        return None
    if not isinstance(d, dict) or not isinstance(d.get("rutinas"), list):
        return None
    lista = []
    for r in d["rutinas"][:80]:
        if not isinstance(r, dict):
            continue
        nombre = _texto(r.get("nombre"), 80)
        if tapar:
            nombre = tapar(nombre)
        if not nombre:
            continue
        f = _dia(r.get("ultima"))
        resultado = r.get("resultado") if r.get("resultado") in RESULTADOS_RUTINA else "sin_dato"
        lista.append({"nombre": nombre, "horario": _texto(r.get("horario"), 60), "ultima": f.isoformat() if f else "",
                      "resultado": resultado})
    return {"formato": "rutinas-v1", "revisado": ahora.astimezone(CDMX).strftime("%Y-%m-%dT%H:%M:%S%z"),
            "rutinas": sorted(lista, key=lambda r: r["nombre"].lower())}


# ---------- decisiones que esperan a Emi ----------
# No son fallas: el sistema corre, pero algo se queda parado hasta que Emi decide. Solo conteos y fechas:
# MATRIZ es público y aquí no se escriben expedientes, nombres ni títulos.

def dec(id_: str, area: str, texto: str, desde: date | None = None) -> dict:
    return {"id": id_, "area": area, "texto": texto, **({"desde": desde.isoformat()} if desde else {})}


def dec_agenda(agenda: dict | None, ahora: datetime) -> dict | None:
    """Renglones de la agenda del reporte INDEP cuya fecha ya pasó y nadie ha actualizado."""
    if not isinstance(agenda, dict) or agenda.get("formato") != "reporte-agenda-v1":
        return None
    hoy = ahora.astimezone(CDMX).date()
    pasadas = sorted(d for d in (_dia(x.get("fecha")) for x in agenda.get("agenda") or [] if isinstance(x, dict)) if d and d < hoy)
    if not pasadas:
        return None
    n = len(pasadas)
    return dec("agenda-vencida", "INDEP",
               f"{n} {'renglón' if n == 1 else 'renglones'} de la agenda del reporte INDEP ya {'pasó su' if n == 1 else 'pasaron su'} fecha. "
               "Falta confirmar si se hizo para actualizarlo o quitarlo.", pasadas[0])


def dec_carga_panel(estado: dict | None) -> dict | None:
    """Una carga de INDEP en espera de revisión en el Panel de la firma."""
    if isinstance(estado, dict) and estado_limpio(estado.get("estado")) == "parcial":
        return dec("panel-carga", "Paneles", "Una carga de INDEP espera tu revisión en el Panel de la firma, en Tribunales › Hoy › Revisar.",
                   _dia(estado.get("fecha")))
    return None


def dec_propuestas(nombre: str, repo_id: str, prs: list[dict] | None, ahora: datetime) -> dict | None:
    if not prs:
        return None
    hoy = ahora.astimezone(CDMX).date()
    viejas = sorted(d for d in (_dia(p.get("created_at")) for p in prs if not p.get("draft")) if d and (hoy - d).days >= PR_DIAS)
    if not viejas:
        return None
    n = len(viejas)
    return dec(f"pr-{repo_id}", nombre,
               f"{n} {'propuesta de cambio (PR) abierta espera' if n == 1 else 'propuestas de cambio (PR) abiertas esperan'} que la{'' if n == 1 else 's'} "
               f"revises, la{'' if n == 1 else 's'} unas o la{'' if n == 1 else 's'} cierres.", viejas[0])


def en_pausa(pausa: dict | None, id_: str, area: str) -> bool:
    """¿Emi tiene en pausa este chequeo? Por su id o por su área (matriz.config.json, `pausa` del cerebro)."""
    return bool(pausa) and (id_ in pausa["piezas"] or area in pausa["areas"])


def decisiones(gh, ahora: datetime, pausa: dict | None = None) -> list[dict]:
    """Junta las decisiones pendientes. Una fuente que no responde simplemente no aporta nada,
    pero se dice en la bitácora (solo el nombre del repositorio) para saber que no se pudo mirar.
    Lo que está en pausa no se le pide a Emi."""
    salida: list[dict] = []
    sin_ver: list[str] = []

    def prs(r: str, n: str):
        lista = gh.propuestas(r)
        if lista is None:
            sin_ver.append(r.split("/")[1])
        return dec_propuestas(n, r.split("/")[1].lower().strip("-"), lista, ahora)

    for fn in (lambda: dec_agenda(gh.json(INDEP, "reporte/datos/agenda.json"), ahora),
               lambda: dec_carga_panel(gh.json(PANEL, "ESTADO_PANEL.json")),
               *[(lambda r=r, n=n: prs(r, n)) for r, n in REPOS_PR]):
        try:
            d = fn()
        except Exception:  # noqa: BLE001  (nunca tumba el bucle)
            d = None
        if d and not en_pausa(pausa, d["id"], d["area"]):
            salida.append(d)
    print(f"Vigilante: {len(salida)} decisión(es) esperan a Emi."
          + (f" No pude consultar los PR de: {', '.join(sin_ver)}." if sin_ver else ""))
    return salida


def cuerpo_decisiones(lista: list[dict]) -> str:
    lineas = ["Esto no está fallando, pero se queda parado hasta que decidas.", ""]
    for d in lista:
        desde = _dia(d.get("desde"))
        lineas.append(f"- **{d['area']}.** {d['texto']}" + (f" Desde el {desde.day:02d}/{desde.month:02d}." if desde else ""))
    lineas += ["", "Este aviso se actualiza solo y se cierra cuando ya no queda nada por decidir."]
    return "\n".join(lineas)


# ---------- estado anterior, aviso y salidas ----------

def leer_local(raiz: Path, ruta: str):
    try:
        return json.loads((raiz / ruta).read_text(encoding="utf-8"))
    except (FileNotFoundError, ValueError):
        return None


def fusionar(previo: dict | None, resultados: list[dict], ahora: datetime) -> list[dict]:
    """Conserva «desde» mientras un chequeo siga en el mismo estado."""
    antes = {c["id"]: c for c in (previo or {}).get("chequeos", []) if isinstance(c, dict) and "id" in c}
    marca = ahora.astimezone(CDMX).strftime("%Y-%m-%dT%H:%M")
    for r in resultados:
        a = antes.get(r["id"])
        r["desde"] = a["desde"] if a and a.get("estado") == r["estado"] and a.get("desde") else marca
    return resultados


def minutos_desde(c: dict, ahora: datetime) -> float:
    try:
        d = datetime.fromisoformat(c["desde"]).replace(tzinfo=CDMX)
    except (KeyError, ValueError):
        return 0
    return (ahora - d).total_seconds() / 60


def para_avisar(resultados: list[dict], ahora: datetime) -> list[dict]:
    return [c for c in resultados if c["estado"] in (ATEN, FALLA) and c.get("_avisar") is not None
            and minutos_desde(c, ahora) >= c["_avisar"]]


def cuerpo_aviso(alertas: list[dict], reparaciones: dict, ahora: datetime) -> str:
    local = ahora.astimezone(CDMX)
    lineas = ["El vigilante de las automatizaciones encontró esto y no pudo resolverlo solo.", ""]
    for quien, titulo in (("emi", "Necesita que tú hagas algo"), ("relevo", "Lo está viendo el relevo de Claude"),
                          ("vigilante", "Lo estoy reintentando"), ("", "Para que lo sepas")):
        grupo = [c for c in alertas if c["quien"] == quien]
        if grupo:
            lineas.append(f"**{titulo}**")
            lineas += [f"- {c['nombre']}. {c['detalle']} Desde {_fecha_corta(c['desde'])}." for c in grupo]
            lineas.append("")
    hechas = [f"- {k}: relanzada el {_fecha_corta(v.get('cuando', ''))}" for k, v in sorted(reparaciones.items())
              if (_dia(v.get("cuando")) or date.min) >= local.date() - timedelta(days=1)]
    if hechas:
        lineas += ["**Lo que ya intenté**"] + hechas + [""]
    lineas.append("El detalle al día está en `automatizaciones/VIGILANTE.md`. Este aviso se actualiza y se cierra solo cuando todo vuelve a estar en orden.")
    return "\n".join(lineas)


def _fecha_corta(iso: str) -> str:
    try:
        d = datetime.fromisoformat(iso)
    except ValueError:
        return "fecha desconocida"
    return f"{d.day:02d}/{d.month:02d} a las {d.strftime('%H:%M')}"


def plan_aviso(alertas: list[dict], previo_aviso: dict | None, cuerpo: str) -> dict:
    """Qué hacer con el aviso único: abrir, comentar (hay algo nuevo), editar en silencio, cerrar o nada."""
    antes = previo_aviso or {}
    ids = sorted(c["id"] for c in alertas)
    huella = hashlib.sha256(cuerpo.encode()).hexdigest()[:16] if ids else ""
    if not ids:
        return {"accion": "cerrar" if antes.get("ids") or antes.get("numero") else "nada", "ids": [], "huella": ""}
    nuevos = [i for i in ids if i not in (antes.get("ids") or [])]
    if not antes.get("numero"):
        return {"accion": "abrir", "ids": ids, "nuevos": nuevos, "huella": huella}
    if nuevos:
        return {"accion": "comentar", "ids": ids, "nuevos": nuevos, "huella": huella}
    if huella != antes.get("huella"):
        return {"accion": "editar", "ids": ids, "nuevos": [], "huella": huella}
    return {"accion": "nada", "ids": ids, "nuevos": [], "huella": huella}


def aplicar_aviso(gh, plan: dict, previo_aviso: dict | None, alertas: list[dict], cuerpo: str, titulo: str = TITULO_AVISO) -> dict:
    """Ejecuta el plan contra GitHub y devuelve el registro del aviso para el archivo de estado."""
    antes = dict(previo_aviso or {})
    numero = antes.get("numero") or 0
    if plan["accion"] == "nada":
        return {"numero": numero, "ids": plan["ids"], "huella": plan["huella"] or antes.get("huella", "")} if numero else {"numero": 0, "ids": [], "huella": ""}
    if plan["accion"] == "cerrar":
        numero = numero or gh.aviso_abierto(titulo) or 0
        if numero:
            gh.aviso_comentar(numero, "Todo lo de este aviso volvió a estar en orden. Lo cierro.")
            if not gh.aviso_editar(numero, cerrar=True):
                return antes  # se reintenta en la siguiente vuelta
        return {"numero": 0, "ids": [], "huella": ""}
    if plan["accion"] == "abrir":
        existente = gh.aviso_abierto(titulo)
        if existente is None:
            return antes  # no se pudo consultar: se reintenta en la siguiente vuelta
        if existente:
            gh.aviso_editar(existente, cuerpo=cuerpo)
            numero = existente
        else:
            numero = gh.aviso_crear(titulo, cuerpo) or 0
        return {"numero": numero, "ids": plan["ids"] if numero else [], "huella": plan["huella"] if numero else ""}
    # comentar o editar
    if not gh.aviso_editar(numero, cuerpo=cuerpo):
        existente = gh.aviso_abierto(titulo)  # quizá Emi lo cerró a mano
        if existente is None:
            return antes
        numero = existente or gh.aviso_crear(titulo, cuerpo) or 0
        return {"numero": numero, "ids": plan["ids"] if numero else [], "huella": plan["huella"] if numero else ""}
    if plan["accion"] == "comentar":
        nuevos = [c for c in alertas if c["id"] in plan["nuevos"]]
        gh.aviso_comentar(numero, "Se sumó esto:\n" + "\n".join(f"- {c.get('nombre') or c.get('area')}. {c.get('detalle') or c.get('texto')}" for c in nuevos))
    return {"numero": numero, "ids": plan["ids"], "huella": plan["huella"]}


def armar_estado(resultados: list[dict], reparaciones: dict, aviso: dict, ahora: datetime,
                 decs: list[dict] | None = None, aviso_dec: dict | None = None) -> dict:
    limpio = [{k: v for k, v in c.items() if not k.startswith("_")} for c in resultados]
    cuenta = {e: sum(1 for c in limpio if c["estado"] == e) for e in (OK, PEND, ATEN, FALLA)}
    return {"formato": "vigilante-v1", "revisado": ahora.astimezone(CDMX).strftime("%Y-%m-%dT%H:%M:%S%z"),
            "resumen": cuenta, "chequeos": limpio, "reparaciones": reparaciones, "aviso": aviso,
            "decisiones": decs or [], "aviso_decisiones": aviso_dec or {}}


def igual_sin_hora(a: dict | None, b: dict) -> bool:
    """¿Cambió algo además de la hora de la revisión? Si no, el archivo no se reescribe (una vez al día sí)."""
    if not a or str(a.get("revisado", ""))[:10] != b["revisado"][:10]:
        return False
    quitar = lambda d: {k: v for k, v in d.items() if k != "revisado"}  # noqa: E731
    return quitar(a) == quitar(b)


def armar_md(estado: dict) -> str:
    r = estado["resumen"]
    rev = datetime.fromisoformat(estado["revisado"])
    lineas = ["# Vigilante de las automatizaciones", "",
              f"Última novedad registrada el {rev.day:02d}/{rev.month:02d}/{rev.year} a las {rev.strftime('%H:%M')} (hora de México). "
              f"{r[OK]} en orden, {r[PEND]} en espera, {r[ATEN]} con atención y {r[FALLA]} con falla.", "",
              "Lo escribe `tools/vigilante.py` en cada vuelta de «Actualizar la Matriz». Cómo funciona: `docs/VIGILANTE.md`.", ""]
    malos = [c for c in estado["chequeos"] if c["estado"] in (FALLA, ATEN)]
    if malos:
        lineas += ["## Qué necesita atención", ""]
        for c in sorted(malos, key=lambda c: (c["estado"] != FALLA, c["area"], c["nombre"])):
            quien = f" ({QUIEN[c['quien']]})" if c.get("quien") else ""
            lineas.append(f"- **{c['nombre']}** · {ROTULO[c['estado']]}{quien}. {c['detalle']} Desde {_fecha_corta(c['desde'])}.")
        lineas.append("")
    decs = estado.get("decisiones") or []
    if decs:
        lineas += ["## Decisiones que esperan a Emi", ""]
        for d in decs:
            desde = _dia(d.get("desde"))
            lineas.append(f"- **{d['area']}.** {d['texto']}" + (f" Desde el {desde.day:02d}/{desde.month:02d}." if desde else ""))
        lineas.append("")
    pausados = estado.get("en_pausa") or []
    if pausados:
        lineas += ["## En pausa", ""]
        for p in pausados:
            d = _dia(p.get("desde"))
            lineas.append(f"- **{p.get('nombre', '')}**" + (f", desde el {d.day:02d}/{d.month:02d}/{d.year}" if d else "")
                          + f". {p.get('detalle', '')}".rstrip())
        lineas += ["", "No se vigila ni se relanza. Cómo reactivarlo: `docs/continuidad/PAUSAR_UN_TRABAJO.md`.", ""]
    lineas += ["## Todo lo que se vigila", "", "| Área | Qué | Estado | Detalle |", "| --- | --- | --- | --- |"]
    for c in sorted(estado["chequeos"], key=lambda c: (c["area"], c["nombre"])):
        lineas.append(f"| {c['area']} | {c['nombre']} | {ROTULO[c['estado']]} | {c['detalle'].replace('|', '/')} |")
    hechas = estado.get("reparaciones") or {}
    if hechas:
        lineas += ["", "## Reparaciones automáticas", ""]
        lineas += [f"- {k}: relanzada el {_fecha_corta(v.get('cuando', ''))} ({'salió el lanzamiento' if v.get('ok') else 'no se pudo lanzar'})."
                   for k, v in sorted(hechas.items())]
    return "\n".join(lineas) + "\n"


# ---------- una vuelta completa ----------

def revisar(gh, ahora: datetime, raiz: Path, previo: dict | None, env: dict) -> tuple[list[dict], list[dict]]:
    """Corre todos los chequeos. Devuelve (resultados, reparaciones propuestas). Un chequeo que truene no tumba a los demás."""
    resultados: list[dict] = []
    acciones: list[dict] = []
    reps = (previo or {}).get("reparaciones") or {}
    antes = {c["id"]: c for c in (previo or {}).get("chequeos", []) if isinstance(c, dict) and "id" in c}
    pausa = la.pausas(raiz)

    def intento(id_: str, area: str, nombre: str, fn):
        if en_pausa(pausa, id_, area):  # lo que Emi pausó no se consulta, no se repara y no avisa
            return
        try:
            salida = fn()
        except Exception as e:  # noqa: BLE001  (el vigilante nunca debe tumbar el bucle)
            resultados.append(res(id_, area, nombre, ATEN, f"El vigilante no pudo evaluar esto ({type(e).__name__}).", "relevo", 720))
            return
        for s in salida if isinstance(salida, list) else [salida]:
            if isinstance(s, tuple):
                s, accion = s
                if accion:
                    acciones.append(accion)
            if s:
                resultados.append(s)

    intento("bucle", "Matriz", "Bucle de la Matriz (cada 10 minutos)",
            lambda: ch_bucle(gh.corridas(MATRIZ, "actualizar-matriz.yml", 100), ahora))

    def tarea_fn(t):
        def fn():
            corridas = gh.corridas(t["repo"], t["workflow"])
            hecho = None
            v = ultima_ventana(t, ahora)
            if v and t["id"] == "dof-lector":  # la lectura de la noche deja la carpeta de la entrega del día siguiente
                hecho = gh.existe(DOF, f"fuentes/{(v[0].date() + timedelta(days=1)).isoformat()}")
            if v and t.get("falta_archivo"):
                hecho = (raiz / t["falta_archivo"].format(fecha=v[0].strftime("%Y-%m-%d"))).exists()
            return ch_tarea(t, corridas, ahora, hecho, reps.get(t["id"]))
        return fn

    for t in la.TAREAS:
        intento(str(t.get("id", "tarea")), AREA_POR_REPO.get(t.get("repo"), "Otros"), str(t.get("nombre", "Tarea por API")), tarea_fn(t))

    for f in FLUJOS:
        intento(f["id"], f["area"], f["nombre"], lambda f=f: ch_flujo(f, gh.corridas(f["repo"], f["workflow"]), ahora, reps.get(f["id"])))

    def indep():
        api = gh.json(INDEP, "ESTADO_API.json")
        tfca = gh.json(INDEP, "tfca/ESTADO_TFCA.json")
        return [ch_estado_api("indep-estado", "Lectura del boletín de la Junta (INDEP)", api, ahora, "09:10"),
                ch_indep_boletin(api, ahora),
                ch_estado_api("tfca-estado", "Lectura del boletín del TFCA", tfca, ahora, "13:15"),
                ch_tfca_correo(tfca, ahora)]

    intento("indep-estado", "INDEP", "Lectura de boletines (INDEP y TFCA)", indep)
    intento("indep-tablas", "INDEP", "Tablas y correo de INDEP",
            lambda: ch_indep_entrega(gh.json(INDEP, "ACTUAL.json"), gh.json(INDEP, "OPERACION.json"), ahora))
    intento("indep-reporte", "INDEP", "Reporte de expedientes INDEP", lambda: ch_reporte(gh.json(INDEP, "reporte/ESTADO_REPORTE.json"), ahora))
    intento("cerebro-cierre", "Cerebro", "Cierre diario del Cerebro", lambda: ch_cierre(gh.ultimo_cambio(CEREBRO, "cerebro/cierres"), ahora))
    intento("guardian", "Matriz", "Guardián (revisión diaria de seguridad)", lambda: ch_guardian(leer_local(raiz, "guardian/estado.json"), ahora))
    intento("redes", "Redes", "Redes · inspiración por API", lambda: ch_redes(leer_local(raiz, "automatizaciones/redes-api.json"), ahora))

    paneles = list(PANELES)
    for i, par in enumerate(p for p in (env.get("VIGILANTE_PANELES") or "").split(",") if "=" in p):
        nombre, url = par.split("=", 1)
        if url.strip().startswith("https://"):
            paneles.append((f"panel-extra-{i}", _texto(nombre, 60) or "Panel", url.strip()))
    for id_, nombre, url in paneles:
        intento(id_, "Paneles", nombre, lambda id_=id_, nombre=nombre, url=url: ch_panel(id_, nombre, gh.responde(url), antes.get(id_)))

    intento("panel-firma", "Paneles", "Panel de la firma (carga de datos)", lambda: ch_panel_firma(gh.json(PANEL, "ESTADO_PANEL.json"), ahora))

    intento("vencimientos", "Vencimientos", "Llaves y conexiones",
            lambda: ch_vencimientos(leer_local(raiz, "inventario.json"), ahora, tokens=getattr(gh, "vence", None)))
    intento("rutinas", "Claude", "Rutinas de Claude (suscripción)", lambda: ch_rutinas(leer_local(raiz, RUTINAS_JSON), ahora))
    return resultados, acciones


def correr(ahora: datetime, modo: str, env: dict, raiz: Path, gh=None) -> dict:
    """modo: "real", "seco" (no cambia nada) o "simulacro" (no guarda; relanza una tarea y abre y cierra un aviso de prueba)."""
    gh = gh or GitHub(env)
    previo = leer_local(raiz, SALIDA_JSON)

    # 1. Latido de las rutinas, si llegó en esta corrida.
    # Se lee del evento y no de una variable de entorno: así el texto que manda la rutina no se imprime
    # en la bitácora pública del workflow antes de pasar por el filtro.
    crudo = (env.get("RUTINAS") or "").strip()
    if not crudo and env.get("GITHUB_EVENT_PATH"):
        try:
            evento = json.loads(Path(env["GITHUB_EVENT_PATH"]).read_text(encoding="utf-8"))
            crudo = str((evento.get("inputs") or {}).get("rutinas") or "").strip()
        except (OSError, ValueError, AttributeError):
            crudo = ""
    if crudo and modo == "real":
        try:  # el mismo filtro de privacidad de la Matriz (expedientes, clientes reservados, correos, montos)
            import generar as g
            g.configurar_reservas(g.terminos_del_entorno())
            limpio = limpiar_rutinas(crudo, ahora, g.reservar)
        except Exception:  # noqa: BLE001  (sin filtro no se publica ningún nombre)
            limpio = None
        if limpio:
            (raiz / RUTINAS_JSON).parent.mkdir(exist_ok=True)
            (raiz / RUTINAS_JSON).write_text(json.dumps(limpio, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
            print(f"Vigilante: recibí el latido de {len(limpio['rutinas'])} rutinas de Claude.")
        else:
            print("Vigilante: el latido de las rutinas llegó mal formado y no se guardó.")

    # 2. Chequeos.
    resultados, acciones = revisar(gh, ahora, raiz, previo, env)
    resultados = fusionar(previo, resultados, ahora)

    # 3. Reparaciones simples (una por tarea y ventana; en simulacro, una sola en total).
    reparaciones = dict((previo or {}).get("reparaciones") or {})
    marca = ahora.astimezone(CDMX).strftime("%Y-%m-%dT%H:%M")
    for accion in acciones[: 1 if modo == "simulacro" else 4]:
        if modo == "seco":
            print(f"Vigilante (seco): relanzaría «{accion['id']}».")
            continue
        ok = gh.lanzar(accion["repo"], accion["workflow"], accion["inputs"])
        reparaciones[accion["id"]] = {"clave": accion["clave"], "cuando": marca, "ok": bool(ok)}
        for c in resultados:
            if c["id"] == accion["id"]:
                c["detalle"] += " La relancé ahora." if ok else " Intenté relanzarla y GitHub no lo aceptó."
                if not ok:
                    c["quien"] = "relevo"
        print(f"Vigilante: relancé «{accion['id']}»: {'hecho' if ok else 'GitHub no lo aceptó'}.")

    # 4. Aviso único a Emi.
    alertas = para_avisar(resultados, ahora)
    cuerpo = cuerpo_aviso(alertas, reparaciones, ahora) if alertas else ""
    previo_aviso = (previo or {}).get("aviso") or {}
    plan = plan_aviso(alertas, previo_aviso, cuerpo)
    if modo == "real":
        aviso = aplicar_aviso(gh, plan, previo_aviso, alertas, cuerpo)
    elif modo == "simulacro":
        texto = "Esto es una prueba del vigilante. Así se vería el aviso:\n\n" + (cuerpo or "Sin nada que avisar.")
        numero = gh.aviso_crear(TITULO_SIMULACRO, texto)
        cerrado = bool(numero) and gh.aviso_comentar(numero, "Fin del simulacro.") and gh.aviso_editar(numero, cerrar=True)
        print(f"Vigilante (simulacro): aviso de prueba {'abierto y cerrado' if cerrado else 'NO se pudo abrir o cerrar'}.")
        aviso = previo_aviso
    else:
        print(f"Vigilante (seco): con el aviso haría «{plan['accion']}» ({len(alertas)} asunto(s)).")
        aviso = previo_aviso

    # 5. Decisiones que esperan a Emi: su propio aviso, que solo comenta (y notifica) cuando se suma algo.
    pausa = la.pausas(raiz)
    decs = decisiones(gh, ahora, pausa) if hasattr(gh, "propuestas") else []
    previo_dec = (previo or {}).get("aviso_decisiones") or {}
    cuerpo_dec = cuerpo_decisiones(decs) if decs else ""
    plan_dec = plan_aviso(decs, previo_dec, cuerpo_dec)
    if modo == "real":
        aviso_dec = aplicar_aviso(gh, plan_dec, previo_dec, decs, cuerpo_dec, TITULO_DECISIONES)
    else:
        if modo == "seco":
            print(f"Vigilante (seco): decisiones pendientes {len(decs)}; con su aviso haría «{plan_dec['accion']}».")
        aviso_dec = previo_dec

    # 6. Salidas.
    estado = armar_estado(resultados, reparaciones, aviso, ahora, decs, aviso_dec)
    if pausa["trabajos"]:
        estado["en_pausa"] = pausa["trabajos"]
    if modo == "real" and not igual_sin_hora(previo, estado):
        (raiz / SALIDA_JSON).parent.mkdir(exist_ok=True)
        (raiz / SALIDA_JSON).write_text(json.dumps(estado, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        (raiz / SALIDA_MD).write_text(armar_md(estado), encoding="utf-8")
    r = estado["resumen"]
    print(f"Vigilante: {r[OK]} en orden, {r[PEND]} en espera, {r[ATEN]} con atención, {r[FALLA]} con falla. Aviso: {plan['accion']}.")
    for c in estado["chequeos"]:
        if c["estado"] in (ATEN, FALLA) or modo != "real":
            print(f"- {ROTULO[c['estado']]} · {c['nombre']}: {c['detalle']}")
    return estado


def main() -> int:
    p = argparse.ArgumentParser(description="Vigilante de las automatizaciones.")
    p.add_argument("--seco", action="store_true", help="solo dice qué ve y qué haría")
    p.add_argument("--simulacro", action="store_true", help="prueba de punta a punta sin guardar nada")
    p.add_argument("--ahora", help="AAAA-MM-DDTHH:MM, hora de Ciudad de México (para pruebas)")
    p.add_argument("--raiz", default=str(RAIZ))
    a = p.parse_args()
    ahora = datetime.fromisoformat(a.ahora).replace(tzinfo=CDMX) if a.ahora else datetime.now(CDMX)
    modo = "seco" if a.seco else "simulacro" if a.simulacro else "real"
    correr(ahora, modo, dict(os.environ), Path(a.raiz))
    return 0


if __name__ == "__main__":
    sys.exit(main())

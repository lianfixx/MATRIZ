"""Lanzador de las tareas por API (pedido de Emi, 10/12/2026: «todo estaba por API ... deben funcionar bien»).

Por qué existe: el reloj de GitHub no es confiable (medido el 23/11/2026 y otra vez el 10/12/2026: la corrida
del lector del DOF de las 01:17 UTC llegó a las 15:24, 14 horas tarde), así que los workflows por API los
lanzaban tareas programadas de la suscripción de Claude. Cuando la suscripción llega a su límite de uso,
esas tareas no corren y la API tampoco arranca (pasó el 09/12/2026 con el lector del DOF). Este lanzador
corre dentro de «Actualizar la Matriz», que el reloj de Cloudflare dispara cada 10 minutos sin usar la
suscripción, y lanza cada workflow por API en su ventana si todavía no corrió.

Reglas:
- Solo lanza (workflow_dispatch). No lee ni escribe el contenido de ningún repositorio y no llama a la API
  de Claude. Lo que cada workflow cobra es lo de siempre: cada uno trae su tope y su «reloj».
- Por ventana: si ya hay una corrida en curso o terminada con éxito, no hace nada; si ya falló
  `max_fallas` veces, tampoco (entra el relevo de la suscripción, como siempre). Las canceladas no cuentan.
- Los workflows de otros repositorios necesitan el secreto LANZADOR_TOKEN (token de grano fino de Emi con
  «Actions: Read and write» solo en esos repositorios). Sin él, esas tareas se saltan y lo dice.
- Lo que Emi tiene en pausa (`pausa` en matriz.config.json) no se lanza.
- MATRIZ es público: aquí solo van nombres de repositorios, workflows y horarios.

Uso:
  python3 tools/lanzador.py            # decide y lanza
  python3 tools/lanzador.py --seco     # solo dice qué haría
  python3 tools/lanzador.py --seco --ahora 2026-12-14T19:20   # simula una hora (Ciudad de México)
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

CDMX = ZoneInfo("America/Mexico_City")
RAIZ = Path(__file__).resolve().parent.parent
API = "https://api.github.com"

# dias: 1 = lunes ... 7 = domingo (hora de Ciudad de México). ventanas: (inicio, fin) "HH:MM", fin exclusivo.
TAREAS = [
    {
        "id": "dof-lector",
        "nombre": "Lector del DOF por API",
        "repo": "lianfixx/dof-trabajo",
        "workflow": "lector-api.yml",
        "token": "LANZADOR_TOKEN",
        "dias": [1, 3],
        # Antes del «lector nocturno» de la suscripción (21:41), que releva si la API falla.
        "ventanas": [("19:15", "21:20")],
        "inputs": {"modo": "noche"},
        "max_fallas": 2,
    },
    {
        "id": "indep-seguimiento",
        "nombre": "Seguimiento INDEP por API",
        "repo": "lianfixx/INDEP",
        "workflow": "seguimiento-api.yml",
        "token": "LANZADOR_TOKEN",
        "dias": [1, 2, 3, 4, 5],
        # Unos 20 minutos antes de cada hora de la responsable diaria (09:04 a 17:04), para que la encuentre lista.
        "ventanas": [(f"{h:02d}:40", f"{h + 1:02d}:00") for h in range(8, 17)],
        "inputs": {},
        "max_fallas": 1,
    },
    {
        "id": "tfca",
        "nombre": "Boletín TFCA por API",
        "repo": "lianfixx/INDEP",
        "workflow": "boletin-tfca.yml",
        "token": "LANZADOR_TOKEN",
        "dias": [1, 2, 3, 4, 5],
        # Antes de las dos corridas de la tarea que envía el correo (12:47 y 18:47).
        "ventanas": [("12:10", "12:45"), ("18:10", "18:45")],
        "inputs": {},
        "max_fallas": 2,
    },
    {
        "id": "inteligencia-semanal",
        "nombre": "Inteligencia semanal (API)",
        "repo": "lianfixx/MATRIZ",
        "workflow": "inteligencia-semanal.yml",
        "token": "GH_TOKEN",  # el token del propio workflow basta dentro de MATRIZ
        "dias": [7],
        # Antes de la revisión semanal de Claude (domingo 20:13).
        "ventanas": [("19:00", "21:50")],
        "inputs": {},
        "max_fallas": 2,
        "falta_archivo": "revisiones/{fecha}-ia.md",  # si ya existe, no hay nada que lanzar
    },
]

# Semanales con relevo de la suscripción (10/12/2026). Van aparte porque el vigilante (tools/vigilante.py)
# solo vigila TAREAS: estas dependen de que Emi agregue sus repositorios al token del lanzador y guarde la
# llave de la API en cada uno; mientras tanto el lanzador no ve sus corridas y no lanza nada.
TAREAS_SEMANALES = [
    {
        "id": "cloudflare-entorno",
        "nombre": "Entorno Cloudflare por API",
        "repo": "lianfixx/cloudfare",
        "workflow": "entorno-api.yml",
        "ref": "claude/adoring-gauss-sd3kbr",  # rama principal de ese repositorio
        "token": "LANZADOR_TOKEN",
        "dias": [7],
        # Antes de la tarea de la suscripción «Actualizar entorno Cloudflare» (domingo 11:58), que releva.
        "ventanas": [("10:30", "11:50")],
        "inputs": {},
        "max_fallas": 1,
    },
    {
        "id": "radar-video",
        "nombre": "Radar de video por API",
        "repo": "lianfixx/VIDEOS-IA-SKILL-MILLA",
        "workflow": "radar-api.yml",
        "token": "LANZADOR_TOKEN",
        "dias": [7],
        # Antes del «Radar semanal de tendencias de video» (domingo 21:23). Un solo intento: Apify cobra.
        "ventanas": [("19:30", "21:15")],
        "inputs": {},
        "max_fallas": 1,
    },
    {
        "id": "x-algoritmo",
        "nombre": "Algoritmo de X por API",
        "repo": "lianfixx/X",
        "workflow": "algoritmo-api.yml",
        "token": "LANZADOR_TOKEN",
        "dias": [1],
        # Antes de la «Revisión semanal del algoritmo de X» (lunes 12:47).
        "ventanas": [("11:00", "12:40")],
        "inputs": {},
        "max_fallas": 1,
    },
]


def pausas(raiz: Path = RAIZ) -> dict:
    """Lo que Emi tiene en pausa: `pausa` de cada cerebro en matriz.config.json (28/12/2026).

    Devuelve {"piezas": ids de tareas o chequeos, "areas": áreas del vigilante, "trabajos": [{nombre, desde, detalle}]}.
    Un solo interruptor para el lanzador y el vigilante: para reactivar, se quita `pausa` de ese cerebro
    (docs/continuidad/PAUSAR_UN_TRABAJO.md). Si el archivo no se puede leer, no hay nada en pausa."""
    salida = {"piezas": set(), "areas": set(), "trabajos": []}
    try:
        cerebros = json.loads((raiz / "matriz.config.json").read_text(encoding="utf-8")).get("cerebros") or []
    except (OSError, ValueError, AttributeError):
        return salida
    for c in cerebros:
        p = c.get("pausa") if isinstance(c, dict) else None
        if not isinstance(p, dict):
            continue
        salida["piezas"] |= {str(x) for x in p.get("piezas") or []}
        salida["areas"] |= {str(x) for x in p.get("areas") or []}
        salida["trabajos"].append({"nombre": str(c.get("nombre", "")), "desde": str(p.get("desde", "")),
                                   "detalle": str(p.get("detalle", ""))})
    return salida


def _hm(texto: str) -> tuple[int, int]:
    h, m = texto.split(":")
    return int(h), int(m)


def ventana_actual(tarea: dict, ahora: datetime) -> datetime | None:
    """Inicio (hora de México) de la ventana que contiene `ahora`, o None si no toca."""
    local = ahora.astimezone(CDMX)
    if local.isoweekday() not in tarea["dias"]:
        return None
    for ini, fin in tarea["ventanas"]:
        hi, mi = _hm(ini)
        hf, mf = _hm(fin)
        a = local.replace(hour=hi, minute=mi, second=0, microsecond=0)
        b = local.replace(hour=0, minute=0, second=0, microsecond=0) + timedelta(hours=hf, minutes=mf)
        if a <= local < b:
            return a
    return None


def _fecha(iso: str) -> datetime:
    return datetime.fromisoformat(iso.replace("Z", "+00:00"))


def decidir(tarea: dict, ahora: datetime, corridas: list[dict] | None, existe=None) -> tuple[str, str]:
    """Devuelve (accion, motivo); accion es «lanzar» o «nada». `corridas`: runs del workflow (API de GitHub)."""
    inicio = ventana_actual(tarea, ahora)
    if inicio is None:
        return "nada", "fuera de su ventana"
    if tarea.get("falta_archivo") and existe is not None:
        ruta = tarea["falta_archivo"].format(fecha=ahora.astimezone(CDMX).strftime("%Y-%m-%d"))
        if existe(ruta):
            return "nada", "ya está hecha hoy"
    if corridas is None:
        return "nada", "no se pudo consultar sus corridas"
    en_ventana = [c for c in corridas if _fecha(c["created_at"]) >= inicio]
    if any(c.get("status") != "completed" for c in en_ventana):
        return "nada", "ya hay una corrida en curso"
    if any(c.get("conclusion") == "success" for c in en_ventana):
        return "nada", "ya corrió bien en esta ventana"
    fallas = [c for c in en_ventana if c.get("conclusion") not in ("cancelled", "skipped", "success")]
    if len(fallas) >= tarea["max_fallas"]:
        return "nada", f"ya falló {len(fallas)} vez/veces en esta ventana; queda el relevo de la suscripción"
    if len(en_ventana) >= 6:
        return "nada", "demasiados intentos en esta ventana"
    return "lanzar", "no ha corrido en esta ventana" if not fallas else "la corrida anterior falló; se reintenta"


def _gh(metodo: str, ruta: str, token: str, cuerpo: dict | None = None):
    req = urllib.request.Request(
        API + ruta,
        method=metodo,
        data=json.dumps(cuerpo).encode() if cuerpo is not None else None,
        headers={
            "Authorization": f"Bearer {token}",
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
            "User-Agent": "matriz-lanzador",
        },
    )
    with urllib.request.urlopen(req, timeout=20) as r:
        datos = r.read()
        return r.status, (json.loads(datos) if datos else None)


def corridas(tarea: dict, token: str) -> list[dict] | None:
    try:
        _, j = _gh("GET", f"/repos/{tarea['repo']}/actions/workflows/{tarea['workflow']}/runs?per_page=20", token)
        return [{"created_at": c["created_at"], "status": c["status"], "conclusion": c.get("conclusion")}
                for c in j.get("workflow_runs", [])]
    except (urllib.error.URLError, OSError, ValueError, KeyError):
        return None


def lanzar(tarea: dict, token: str) -> bool:
    cuerpo = {"ref": tarea.get("ref", "main")}
    if tarea["inputs"]:
        cuerpo["inputs"] = tarea["inputs"]
    try:
        status, _ = _gh("POST", f"/repos/{tarea['repo']}/actions/workflows/{tarea['workflow']}/dispatches", token, cuerpo)
        return status == 204
    except (urllib.error.URLError, OSError):
        return False


def correr(ahora: datetime, seco: bool, env=os.environ, raiz: Path = RAIZ) -> list[dict]:
    resultado = []
    en_pausa = pausas(raiz)["piezas"]
    for t in TAREAS + TAREAS_SEMANALES:
        fila = {"id": t["id"], "nombre": t["nombre"]}
        if t["id"] in en_pausa:
            fila.update(accion="nada", motivo="en pausa por decisión de Emi")
            resultado.append(fila)
            continue
        if ventana_actual(t, ahora) is None:
            fila.update(accion="nada", motivo="fuera de su ventana")
            resultado.append(fila)
            continue
        token = env.get(t["token"], "").strip()
        if not token:
            fila.update(accion="nada", motivo=f"falta el secreto {t['token']}")
            resultado.append(fila)
            continue
        accion, motivo = decidir(t, ahora, corridas(t, token), existe=lambda r: (raiz / r).exists())
        if accion == "lanzar" and not seco:
            ok = lanzar(t, token)
            accion, motivo = ("lanzada", motivo) if ok else ("error", "GitHub no aceptó el lanzamiento")
        elif accion == "lanzar":
            accion = "lanzaría"
        fila.update(accion=accion, motivo=motivo)
        resultado.append(fila)
    return resultado


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--seco", action="store_true", help="no lanza nada, solo dice qué haría")
    p.add_argument("--ahora", help="AAAA-MM-DDTHH:MM en hora de Ciudad de México (para probar)")
    a = p.parse_args(argv)
    ahora = datetime.fromisoformat(a.ahora).replace(tzinfo=CDMX) if a.ahora else datetime.now(timezone.utc)
    filas = correr(ahora, a.seco)
    print(f"Lanzador de tareas por API · {ahora.astimezone(CDMX):%Y-%m-%d %H:%M} (Ciudad de México)")
    for f in filas:
        print(f"- {f['nombre']}: {f['accion']} ({f['motivo']})")
    return 1 if any(f["accion"] == "error" for f in filas) else 0


if __name__ == "__main__":
    sys.exit(main())

"""Relevo de respaldo por API (pedido de Emi, 14/12/2026: «y además hazlo tú en API»).

El relevo de criterio es la rutina de Claude «Vigilante · relevo» (suscripción, 07:50 y 19:50). Si esa rutina
no deja su latido a tiempo (por ejemplo, porque se agotó el límite semanal de la suscripción), este respaldo
entra una sola vez por turno, desde GitHub y con créditos de la API (Haiku 5.5, el modelo más económico):

1. Toma del vigilante (automatizaciones/vigilante.json, recién escrito en la misma vuelta) lo que quedó para
   el relevo o para Emi.
2. De lo que tiene un flujo de GitHub que se pueda relanzar (tareas del lanzador y flujos del vigilante),
   lee la bitácora de su última corrida fallida AQUÍ, en el runner, y la reduce a etiquetas fijas (red,
   límite, permiso, llave, crédito, código, conflicto). Ni una línea de la bitácora sale del runner.
3. Le pregunta a Haiku 5.5, con solo esas etiquetas, qué hacer con cada asunto: relanzar, avisarle a Emi o
   esperar. Una regla fija manda sobre el modelo: nunca relanza si el problema es de llave, permiso, crédito
   o código, ni más de dos flujos por turno, ni el mismo flujo dos veces en un turno.
4. Le escribe a Emi en un aviso propio de este repositorio («Relevo por API: ...»), que le llega por correo
   gracias a su Watch, con textos fijos (nunca texto del modelo). El aviso se cierra solo cuando el relevo de
   la suscripción vuelve a dar señal.

Reglas:
- MATRIZ es público: a la API y al aviso solo van identificadores, nombres de tareas y etiquetas que ya se
  publican en automatizaciones/VIGILANTE.md. En consola solo se imprimen conteos, tokens y costo.
- Tope de gasto propio: USD 1 al mes. Si se alcanza, o si falta la llave o la API falla, decide la regla fija
  y lo dice en el aviso. No crea ni cambia llaves, secretos ni topes de la cuenta.
- No ve las rutinas de Claude ni el correo: eso solo lo puede revisar el relevo de la suscripción.
- No cambia el lanzador: solo lee su tabla de tareas.

Uso:
  python3 tools/relevo_api.py                                  # lo que corre el workflow cada 10 minutos
  python3 tools/relevo_api.py --seco [--ahora 2026-12-15T09:00] # dice qué haría; no llama a nadie ni escribe
  python3 tools/relevo_api.py --prueba                         # una llamada real a la API con asuntos ficticios
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import urllib.error
import urllib.request
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lanzador as la  # noqa: E402  (solo su tabla de tareas)
import vigilante as v  # noqa: E402

CDMX = v.CDMX
RAIZ = v.RAIZ
SALIDA = "automatizaciones/relevo-api.json"
TITULO = "Relevo por API: el relevo de Claude no corrió"
DESDE = "2026-12-14T19:50"  # primer turno que cubre (el respaldo se activó el 14/12/2026)
TOPE_MES_USD = 1.00
MAX_RELANZAR = 2
MAX_ASUNTOS = 12
MAX_TOKENS = 2000  # Haiku 5.5 piensa antes de responder; la respuesta en sí son unas decenas de tokens

ACCIONES = ["relanzar", "avisar_a_emi", "esperar"]
MOTIVOS = ["falla_pasajera", "credencial_o_permiso", "credito_o_tope", "error_de_codigo", "conflicto_al_guardar", "sin_datos"]
NO_RELANZAR = {"permiso", "llave", "credito", "codigo"}

# Etiquetas que se sacan de la bitácora en el runner. Solo la etiqueta sale de aquí.
PATRONES = {
    "credito": r"credit balance|billing|tope_mensual|spend limit|insufficient (funds|credit)",
    "llave": r"ANTHROPIC_API_KEY|invalid x-api-key|authentication_error|api key|no_configurado",
    "permiso": r"\b40[13]\b|Bad credentials|Resource not accessible|Permission denied|permission_error|Requires authentication",
    "limite": r"rate.?limit|\b429\b|\b529\b|overloaded|secondary rate",
    "red": r"timed? ?out|Timeout|Connection (reset|refused|aborted)|URLError|Temporary failure|\b50[234]\b|ECONNRESET|Could not resolve",
    "conflicto": r"non-fast-forward|fetch first|\[rejected\]|merge conflict|CONFLICT",
    "codigo": r"Traceback|SyntaxError|NameError|KeyError|TypeError|AttributeError|AssertionError|ModuleNotFoundError",
}

TEXTO_MOTIVO = {
    "falla_pasajera": "parece una falla pasajera (red o límite de uso)",
    "credencial_o_permiso": "una llave o un permiso no funcionó; eso solo lo puedes arreglar tú",
    "credito_o_tope": "se acabó el crédito o el tope de gasto de la API; eso solo lo puedes arreglar tú",
    "error_de_codigo": "el programa tiene un error; relanzarlo no sirve, hay que corregirlo",
    "conflicto_al_guardar": "chocó con otro cambio al guardar; suele resolverse al relanzar",
    "sin_datos": "no pude ver por qué falló",
}

SISTEMA = """Eres el relevo de respaldo de las automatizaciones de Emi, un abogado mexicano que no es programador. \
Recibes una lista de asuntos que fallaron. Cada uno trae etiquetas sacadas de la bitácora de su última corrida \
(red, limite, permiso, llave, credito, codigo, conflicto, sin_etiqueta), cuántas veces falló en sus últimas corridas \
y si ya se relanzó en su ventana. Decide para cada asunto una acción y un motivo:
- relanzar: solo si la falla parece pasajera (red, limite, conflicto) y no falló tres veces o más seguidas.
- avisar_a_emi: si hace falta una persona (permiso, llave, credito) o si ya falló muchas veces.
- esperar: si no hay datos suficientes o si ya se relanzó y conviene ver la siguiente corrida.
Responde solo con el JSON pedido, un elemento por asunto, usando exactamente los identificadores recibidos."""


def esquema(ids: list[str]) -> dict:
    return {"name": "decisiones", "input_schema": {
        "type": "object", "additionalProperties": False, "required": ["decisiones"],
        "properties": {"decisiones": {"type": "array", "items": {
            "type": "object", "additionalProperties": False, "required": ["id", "accion", "motivo"],
            "properties": {"id": {"type": "string", "enum": ids}, "accion": {"type": "string", "enum": ACCIONES},
                           "motivo": {"type": "string", "enum": MOTIVOS}}}}}}}


# ---------- qué asuntos y con qué flujo ----------

def flujo_de(id_: str) -> dict | None:
    """Repositorio, workflow y entradas de un asunto que se puede relanzar; None si no tiene flujo."""
    for t in la.TAREAS:
        if t.get("id") == id_:
            return {"repo": t["repo"], "workflow": t["workflow"], "inputs": t.get("inputs") or {}}
    for f in v.FLUJOS:
        if f["id"] == id_:
            return {"repo": f["repo"], "workflow": f["workflow"], "inputs": {}}
    return None


def asuntos(vig: dict | None) -> list[dict]:
    """Lo que el vigilante dejó para el relevo o para Emi (sin el latido de las rutinas, que es este mismo hueco)."""
    salida = []
    for c in (vig or {}).get("chequeos") or []:
        if not isinstance(c, dict) or c.get("id") == "rutinas":
            continue
        if c.get("estado") in (v.ATEN, v.FALLA) and c.get("quien") in ("relevo", "emi"):
            salida.append({"id": str(c["id"]), "nombre": str(c.get("nombre", "")), "quien": c["quien"], "flujo": flujo_de(str(c["id"]))})
    return salida[:MAX_ASUNTOS]


def etiquetas(texto: str) -> list[str]:
    return [k for k, p in PATRONES.items() if re.search(p, texto, re.IGNORECASE)] or ["sin_etiqueta"]


def falta_latido(rutinas: dict | None, turno: datetime) -> bool:
    try:
        return v._fecha((rutinas or {}).get("revisado", "")) < turno
    except ValueError:
        return True


# ---------- GitHub: bitácora de la última falla (solo se lee aquí) ----------

class _SinRedireccion(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


def bitacora_falla(gh, flujo: dict) -> tuple[list[str], int]:
    """(etiquetas de la última corrida fallida, fallas entre las 5 últimas). La bitácora no sale de esta función."""
    cred = gh._token(flujo["repo"], "acciones")
    st, d = gh._pide("GET", f"/repos/{flujo['repo']}/actions/workflows/{flujo['workflow']}/runs?per_page=5", cred)
    if st != 200 or not isinstance(d, dict):
        return ["sin_etiqueta"], 0
    corridas = [r for r in d.get("workflow_runs", []) if r.get("status") == "completed" and r.get("conclusion") not in ("cancelled", "skipped")]
    fallas = sum(1 for r in corridas if r.get("conclusion") != "success")
    ultima = next((r for r in corridas if r.get("conclusion") != "success"), None)
    if not ultima:
        return ["sin_etiqueta"], fallas
    st, d = gh._pide("GET", f"/repos/{flujo['repo']}/actions/runs/{ultima['id']}/jobs", cred)
    texto = ""
    for job in (d or {}).get("jobs", []) if st == 200 and isinstance(d, dict) else []:
        if job.get("conclusion") not in ("failure", "timed_out"):
            continue
        texto += " ".join(s.get("name", "") for s in job.get("steps", []) if s.get("conclusion") == "failure") + "\n"
        texto += _log(cred, f"{v.API}/repos/{flujo['repo']}/actions/jobs/{job['id']}/logs")
    return etiquetas(texto) if texto.strip() else ["sin_etiqueta"], fallas


def _log(cred: str, url: str) -> str:
    """Últimas 200 líneas de la bitácora de un job. GitHub responde con una redirección firmada: se sigue sin el token."""
    abrir = urllib.request.build_opener(_SinRedireccion)
    req = urllib.request.Request(url, headers={"Authorization": f"Bearer {cred}", "User-Agent": "matriz-relevo"})
    try:
        with abrir.open(req, timeout=20) as r:
            crudo = r.read()
    except urllib.error.HTTPError as e:
        destino = e.headers.get("Location", "") if e.code in (301, 302, 303, 307) else ""
        if not destino.startswith("https://"):
            return ""
        try:
            with urllib.request.urlopen(urllib.request.Request(destino, headers={"User-Agent": "matriz-relevo"}), timeout=20) as r:
                crudo = r.read(2_000_000)
        except (urllib.error.URLError, TimeoutError, OSError, ValueError):
            return ""
    except (urllib.error.URLError, TimeoutError, OSError, ValueError):
        return ""
    return "\n".join(crudo.decode("utf-8", "replace").splitlines()[-200:])


# ---------- decidir ----------

def regla_fija(a: dict) -> tuple[str, str]:
    """Lo que se hace sin modelo (sin llave, sin crédito, API caída) y el límite que el modelo no puede cruzar."""
    tags = set(a.get("etiquetas") or [])
    if "credito" in tags:
        return "avisar_a_emi", "credito_o_tope"
    if tags & {"permiso", "llave"}:
        return "avisar_a_emi", "credencial_o_permiso"
    if "codigo" in tags:
        return "avisar_a_emi", "error_de_codigo"
    if a.get("fallas", 0) >= 3:
        return "avisar_a_emi", "sin_datos" if tags == {"sin_etiqueta"} else "falla_pasajera"
    if tags & {"red", "limite"}:
        return "relanzar", "falla_pasajera"
    if "conflicto" in tags:
        return "relanzar", "conflicto_al_guardar"
    return "esperar", "sin_datos"


def decidir(candidatos: list[dict], llamar, puede_api: bool) -> tuple[dict, dict | None]:
    """{id: (accion, motivo)} y el uso de la API (None si no se llamó)."""
    decision = {a["id"]: regla_fija(a) for a in candidatos}
    if not candidatos or not puede_api:
        return decision, None
    ids = [a["id"] for a in candidatos]
    entrada = json.dumps([{"id": a["id"], "nombre": a["nombre"], "etiquetas": a["etiquetas"], "fallas_en_5": a["fallas"],
                           "ya_relanzada_en_su_ventana": a["ya_relanzada"]} for a in candidatos], ensure_ascii=False)
    try:
        datos, uso = llamar(SISTEMA, entrada, esquema(ids))
    except Exception as e:  # noqa: BLE001  (sin API decide la regla fija)
        return decision, {"error": type(e).__name__}
    for d in datos.get("decisiones") or []:
        if isinstance(d, dict) and d.get("id") in decision and d.get("accion") in ACCIONES and d.get("motivo") in MOTIVOS:
            decision[d["id"]] = (d["accion"], d["motivo"])
    return decision, uso


def llamar_haiku(sistema: str, usuario: str, herramienta: dict) -> tuple[dict, dict]:
    import inteligencia as ia
    return ia.llamar(ia.HAIKU, sistema, usuario, herramienta, MAX_TOKENS)


# ---------- aviso (textos fijos) ----------

def cuerpo(turno: datetime, hechos: list[tuple[dict, bool, str]], para_emi: list[tuple[dict, str]],
           esperan: list[tuple[dict, str]], costo: float | None, sin_api: str) -> str:
    l = [f"El relevo de Claude por suscripción no dejó su señal en el turno de las {turno:%H:%M} del {turno:%d/%m}. "
         "Entré yo, el respaldo por API, a revisar lo que quedó pendiente.", ""]
    if hechos:
        l.append("**Lo que hice**")
        l += [f"- Relancé «{a['nombre']}»: {TEXTO_MOTIVO[m]}." if ok else f"- Intenté relanzar «{a['nombre']}» y GitHub no lo aceptó."
              for a, ok, m in hechos]
        l.append("")
    if para_emi:
        l.append("**Necesita que tú hagas algo**")
        l += [f"- «{a['nombre']}»: {TEXTO_MOTIVO.get(m, m)}." for a, m in para_emi]
        l.append("")
    if esperan:
        l.append("**Lo dejé esperando la siguiente corrida**")
        l += [f"- «{a['nombre']}»: {m}." for a, m in esperan]
        l.append("")
    if not (hechos or para_emi or esperan):
        l += ["No encontré nada más pendiente en las automatizaciones de GitHub.", ""]
    l.append("Desde aquí no puedo revisar las rutinas de Claude ni tu correo; eso lo retoma el relevo de la suscripción "
             "en su siguiente turno. Este aviso se cierra solo cuando vuelva a dar señal.")
    if sin_api:
        l.append(f"\nDecidí con reglas fijas, sin el modelo ({sin_api}).")
    elif costo is not None:
        l.append(f"\nCosto de esta revisión en la API: USD {costo:.5f}.")
    return "\n".join(l)


# ---------- vuelta ----------

def correr(ahora: datetime, modo: str, env: dict, raiz: Path, gh=None, llamar=None) -> dict:
    """modo: "real" o "seco" (no llama a la API, no relanza, no avisa, no guarda)."""
    gh = gh or v.GitHub(env)
    llamar = llamar or llamar_haiku
    previo = v.leer_local(raiz, SALIDA) or {}
    estado = dict(previo)
    turno = v.turno_relevo(ahora)
    desde = datetime.fromisoformat(DESDE).replace(tzinfo=CDMX)
    rutinas = v.leer_local(raiz, v.RUTINAS_JSON)

    if turno is None or turno < desde:
        print("Relevo por API: todavía no le toca ningún turno.")
        return estado
    if not falta_latido(rutinas, turno):
        if previo.get("issue") and modo == "real":
            gh.aviso_comentar(previo["issue"], "El relevo de Claude por suscripción volvió a dar señal. Cierro este aviso.")
            if gh.aviso_editar(previo["issue"], cerrar=True):
                estado["issue"] = 0
                _guardar(raiz, estado)
        print("Relevo por API: el relevo de la suscripción dio señal; no hace falta.")
        return estado
    marca = turno.strftime("%Y-%m-%dT%H:%M")
    if previo.get("turno") == marca:
        print("Relevo por API: ya cubrí este turno.")
        return estado

    # Un turno sin latido: revisar.
    vig = v.leer_local(raiz, v.SALIDA_JSON) or {}
    reps = vig.get("reparaciones") or {}
    lista = asuntos(vig)
    candidatos = []
    for a in lista:
        if not a["flujo"]:
            continue
        tags, fallas = bitacora_falla(gh, a["flujo"])
        a.update(etiquetas=tags, fallas=fallas, ya_relanzada=bool((reps.get(a["id"]) or {}).get("ok")))
        candidatos.append(a)

    mes = ahora.astimezone(CDMX).strftime("%Y-%m")
    gastado = float(previo.get("costo_mes_usd", 0)) if previo.get("mes") == mes else 0.0
    sin_api = ""
    if modo == "seco":
        sin_api = "modo seco"
    elif not env.get("ANTHROPIC_API_KEY", "").strip():
        sin_api = "falta la llave de la API en este repositorio"
    elif gastado >= TOPE_MES_USD:
        sin_api = f"ya se usó el tope propio de USD {TOPE_MES_USD:.2f} de este mes"
    decision, uso = decidir(candidatos, llamar, not sin_api)
    if uso and "error" in uso:
        sin_api, uso = f"la API no respondió: {uso['error']}", None

    hechos, para_emi, esperan = [], [], []
    relanzados = 0
    for a in candidatos:
        accion, motivo = decision[a["id"]]
        fija = regla_fija(a)
        if accion == "relanzar" and (set(a["etiquetas"]) & NO_RELANZAR or relanzados >= MAX_RELANZAR):
            accion, motivo = fija if fija[0] != "relanzar" else ("esperar", motivo)
        if accion == "relanzar":
            relanzados += 1
            ok = True if modo == "seco" else gh.lanzar(a["flujo"]["repo"], a["flujo"]["workflow"], a["flujo"]["inputs"])
            hechos.append((a, ok, motivo))
        elif accion == "avisar_a_emi":
            para_emi.append((a, motivo))
        else:
            esperan.append((a, "ya se relanzó una vez; conviene ver cómo sale" if a["ya_relanzada"] else TEXTO_MOTIVO[motivo]))
    for a in lista:
        if not a["flujo"]:
            (para_emi.append((a, "no tiene un flujo que yo pueda relanzar; revísalo tú o espera al relevo de la suscripción"))
             if a["quien"] == "emi" else esperan.append((a, "no tiene un flujo que yo pueda relanzar; lo retoma el relevo de la suscripción")))

    costo = uso["costo_usd"] if uso else None
    texto = cuerpo(turno, hechos, para_emi, esperan, costo, sin_api)
    if modo == "seco":
        print(f"Relevo por API (seco): turno {marca} sin latido; {len(lista)} asunto(s), {len(candidatos)} con flujo; "
              f"relanzaría {len(hechos)}, avisaría {len(para_emi)}, esperaría {len(esperan)}.")
        return estado

    numero = previo.get("issue") or 0
    if numero and not gh.aviso_comentar(numero, texto):
        numero = 0
    if not numero:
        numero = gh.aviso_crear(TITULO, texto) or 0
    estado.update({"formato": "relevo-api-v1", "turno": marca, "corrio": ahora.astimezone(CDMX).strftime("%Y-%m-%dT%H:%M"),
                   "issue": numero, "mes": mes, "costo_mes_usd": round(gastado + (costo or 0), 6),
                   "llamadas_mes": (previo.get("llamadas_mes", 0) if previo.get("mes") == mes else 0) + (1 if uso else 0),
                   "ultima": {"asuntos": len(lista), "relanzados": sorted(a["id"] for a, ok, _ in hechos if ok),
                              "para_emi": sorted(a["id"] for a, _ in para_emi), "modelo": (uso or {}).get("modelo", ""),
                              "tokens": [(uso or {}).get("entrada", 0), (uso or {}).get("salida", 0)], "costo_usd": costo or 0}})
    _guardar(raiz, estado)
    print(f"Relevo por API: turno {marca} sin latido; {len(lista)} asunto(s); relancé {sum(1 for _, ok, _ in hechos if ok)}, "
          f"para Emi {len(para_emi)}, en espera {len(esperan)}. Aviso #{numero or 'no se pudo abrir'}. "
          + (f"API: {uso['entrada']}+{uso['salida']} tokens, USD {costo:.5f}." if uso else f"Sin modelo: {sin_api}."))
    return estado


def _guardar(raiz: Path, estado: dict) -> None:
    (raiz / SALIDA).parent.mkdir(exist_ok=True)
    (raiz / SALIDA).write_text(json.dumps(estado, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def prueba() -> int:
    """Una llamada real con asuntos ficticios: comprueba llave, modelo y formato. Imprime solo conteos y costo."""
    ficticios = [{"id": "tarea-a", "nombre": "Tarea de prueba A", "etiquetas": ["red"], "fallas": 1, "ya_relanzada": False},
                 {"id": "tarea-b", "nombre": "Tarea de prueba B", "etiquetas": ["llave"], "fallas": 2, "ya_relanzada": False},
                 {"id": "tarea-c", "nombre": "Tarea de prueba C", "etiquetas": ["sin_etiqueta"], "fallas": 1, "ya_relanzada": True}]
    decision, uso = decidir(ficticios, llamar_haiku, True)
    if not uso or "error" in uso:
        print(f"Prueba: la API no respondió ({(uso or {}).get('error', 'sin llave')}).")
        return 1
    print(f"Prueba: {len(decision)} decisiones con {uso['modelo']}; {uso['entrada']}+{uso['salida']} tokens; USD {uso['costo_usd']:.5f}. "
          f"Acciones: {', '.join(f'{k}={a}' for k, (a, _) in sorted(decision.items()))}.")
    return 0


def main() -> int:
    p = argparse.ArgumentParser(description="Relevo de respaldo por API.")
    p.add_argument("--seco", action="store_true")
    p.add_argument("--prueba", action="store_true")
    p.add_argument("--ahora", help="AAAA-MM-DDTHH:MM, hora de Ciudad de México (para pruebas)")
    p.add_argument("--raiz", default=str(RAIZ))
    a = p.parse_args()
    if a.prueba:
        return prueba()
    ahora = datetime.fromisoformat(a.ahora).replace(tzinfo=CDMX) if a.ahora else datetime.now(CDMX)
    try:
        correr(ahora, "seco" if a.seco else "real", dict(os.environ), Path(a.raiz))
    except Exception as e:  # noqa: BLE001  (el respaldo nunca tumba la vuelta)
        print(f"Relevo por API: no pude completar la revisión ({type(e).__name__}).")
    return 0


if __name__ == "__main__":
    sys.exit(main())

"""Pruebas de tools/relevo_api.py sin red, sin tokens y sin API."""
import contextlib
import io
import json
import sys
import tempfile
import unittest
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import relevo_api as r  # noqa: E402
import vigilante as v  # noqa: E402


def mx(texto):
    return datetime.fromisoformat(texto).replace(tzinfo=v.CDMX)


class GHFalso:
    def __init__(self, log="", conclusion="failure", lanza=True):
        self.log, self.conclusion, self.lanza = log, conclusion, lanza
        self.lanzados, self.creados, self.comentarios, self.cerrados = [], [], [], []

    def _token(self, repo, uso):
        return "x"

    def _pide(self, metodo, ruta, token, cuerpo=None):
        if "/runs?" in ruta:
            return 200, {"workflow_runs": [{"id": 7, "status": "completed", "conclusion": self.conclusion}]}
        if ruta.endswith("/jobs"):
            return 200, {"jobs": [{"id": 9, "conclusion": "failure", "steps": [{"name": "Paso", "conclusion": "failure"}]}]}
        return 404, None

    def lanzar(self, repo, workflow, inputs=None):
        self.lanzados.append(workflow)
        return self.lanza

    def aviso_crear(self, titulo, cuerpo):
        self.creados.append((titulo, cuerpo))
        return 41

    def aviso_comentar(self, numero, cuerpo):
        self.comentarios.append((numero, cuerpo))
        return True

    def aviso_editar(self, numero, cuerpo=None, cerrar=False):
        self.cerrados.append(numero)
        return True


def preparar(raiz, latido=None, chequeos=None, previo=None):
    (raiz / "automatizaciones").mkdir()
    if latido:
        (raiz / v.RUTINAS_JSON).write_text(json.dumps({"revisado": latido, "rutinas": []}))
    (raiz / v.SALIDA_JSON).write_text(json.dumps({"chequeos": chequeos or [], "reparaciones": {}}))
    if previo:
        (raiz / r.SALIDA).write_text(json.dumps(previo))


def chequeo(id_, estado=v.FALLA, quien="relevo", nombre="Algo"):
    return {"id": id_, "estado": estado, "quien": quien, "nombre": nombre, "detalle": "x"}


def correr(raiz, gh, ahora="2026-12-15T09:00", env=None, llamar=None, modo="real"):
    with contextlib.redirect_stdout(io.StringIO()):
        return r.correr(mx(ahora), modo, env if env is not None else {"ANTHROPIC_API_KEY": "k"}, raiz, gh, llamar)


def sin_api(*a, **k):
    raise AssertionError("no debía llamar a la API")


class Respaldo(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.raiz = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def test_con_latido_no_hace_nada(self):
        preparar(self.raiz, latido="2026-12-15T07:55:00-0600", chequeos=[chequeo("tfca")])
        gh = GHFalso()
        correr(self.raiz, gh, llamar=sin_api)
        self.assertEqual((gh.lanzados, gh.creados), ([], []))

    def test_antes_de_activarse_no_hace_nada(self):
        preparar(self.raiz, chequeos=[chequeo("tfca")])
        gh = GHFalso()
        correr(self.raiz, gh, ahora="2026-12-14T18:00", llamar=sin_api)
        self.assertEqual(gh.creados, [])

    def test_sin_latido_relanza_lo_pasajero_y_avisa(self):
        preparar(self.raiz, chequeos=[chequeo("tfca"), chequeo("indep-reporte", quien="emi", nombre="Reporte")])
        gh = GHFalso(log="")
        llamadas = []

        def llamar(sistema, usuario, herr):
            llamadas.append(json.loads(usuario))
            return {"decisiones": [{"id": "tfca", "accion": "relanzar", "motivo": "falla_pasajera"}]}, \
                {"modelo": "m", "entrada": 900, "salida": 120, "costo_usd": 0.00015}
        estado = correr(self.raiz, gh, llamar=llamar)
        self.assertEqual(gh.lanzados, ["boletin-tfca.yml"])
        self.assertEqual(len(gh.creados), 1)
        texto = gh.creados[0][1]
        self.assertIn("Relancé «Algo»", texto)
        self.assertIn("«Reporte»", texto)
        self.assertIn("USD 0.00015", texto)
        self.assertEqual(estado["issue"], 41)
        # A la API solo van identificadores, nombres públicos y etiquetas.
        self.assertEqual(set(llamadas[0][0]), {"id", "nombre", "etiquetas", "fallas_en_5", "ya_relanzada_en_su_ventana"})
        # Una sola vez por turno.
        gh2 = GHFalso()
        correr(self.raiz, gh2, ahora="2026-12-15T09:10", llamar=sin_api)
        self.assertEqual((gh2.lanzados, gh2.creados, gh2.comentarios), ([], [], []))

    def test_la_regla_manda_sobre_el_modelo(self):
        preparar(self.raiz, chequeos=[chequeo("tfca")])
        gh = GHFalso()
        r.bitacora_falla = lambda gh, f: (["llave"], 1)
        try:
            correr(self.raiz, gh, llamar=lambda *a: ({"decisiones": [{"id": "tfca", "accion": "relanzar", "motivo": "falla_pasajera"}]},
                                                     {"modelo": "m", "entrada": 1, "salida": 1, "costo_usd": 0}))
        finally:
            import importlib
            importlib.reload(r)
        self.assertEqual(gh.lanzados, [])
        self.assertIn("una llave o un permiso", gh.creados[0][1])

    def test_sin_llave_decide_la_regla_fija(self):
        preparar(self.raiz, chequeos=[chequeo("tfca")])
        gh = GHFalso()
        correr(self.raiz, gh, env={}, llamar=sin_api)
        self.assertIn("sin el modelo", gh.creados[0][1])

    def test_tope_del_mes(self):
        preparar(self.raiz, chequeos=[chequeo("tfca")], previo={"mes": "2026-12", "costo_mes_usd": 1.0})
        gh = GHFalso()
        correr(self.raiz, gh, llamar=sin_api)
        self.assertIn("tope propio", gh.creados[0][1])

    def test_cierra_el_aviso_cuando_vuelve_el_latido(self):
        preparar(self.raiz, latido="2026-12-15T07:58:00-0600", previo={"issue": 41, "turno": "2026-12-14T19:50"})
        gh = GHFalso()
        estado = correr(self.raiz, gh, llamar=sin_api)
        self.assertEqual((gh.cerrados, estado["issue"]), ([41], 0))

    def test_seco_no_toca_nada(self):
        preparar(self.raiz, chequeos=[chequeo("tfca")])
        gh = GHFalso()
        correr(self.raiz, gh, llamar=sin_api, modo="seco")
        self.assertEqual((gh.lanzados, gh.creados), ([], []))
        self.assertFalse((self.raiz / r.SALIDA).exists())


class Etiquetas(unittest.TestCase):
    def test_etiquetas(self):
        self.assertEqual(r.etiquetas("urllib.error.URLError: timed out"), ["red"])
        self.assertIn("credito", r.etiquetas("Your credit balance is too low"))
        self.assertEqual(r.etiquetas("todo normal"), ["sin_etiqueta"])

    def test_regla_fija(self):
        self.assertEqual(r.regla_fija({"etiquetas": ["red"], "fallas": 1}), ("relanzar", "falla_pasajera"))
        self.assertEqual(r.regla_fija({"etiquetas": ["red"], "fallas": 3})[0], "avisar_a_emi")
        self.assertEqual(r.regla_fija({"etiquetas": ["codigo", "red"], "fallas": 1}), ("avisar_a_emi", "error_de_codigo"))

    def test_todos_los_motivos_tienen_texto(self):
        self.assertEqual(set(r.MOTIVOS), set(r.TEXTO_MOTIVO))


if __name__ == "__main__":
    unittest.main()

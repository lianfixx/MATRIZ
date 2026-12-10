"""Pruebas del triaje del Guardián (tools/guardian_triaje.py). Sin red: sin llave, la API «falla» y se prueba ese camino."""
import contextlib
import io
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
import guardian_triaje as gt  # noqa: E402


def h(chequeo, repo, tipo, ruta="", gravedad="medio", huella=""):
    return {"chequeo": chequeo, "gravedad": gravedad, "repo": repo, "tipo": tipo, "ruta": ruta, "linea": 0, "huella": huella}


class Triaje(unittest.TestCase):
    def setUp(self):
        self._llave = os.environ.pop("ANTHROPIC_API_KEY", None)

    def tearDown(self):
        if self._llave is not None:
            os.environ["ANTHROPIC_API_KEY"] = self._llave

    def test_solo_nuevos_y_sin_aceptados(self):
        viejo = h("acceso", "X", "sin los frenos de ia/ (registro y secretos)")
        hoy = {"fecha": "2026-11-26", "hallazgos": [viejo, h("datos", "Cerebro-Castorena-", "número de expediente", gravedad="alto"),
                                                    h("credenciales", "Y", ".gitignore no excluye .env", ".gitignore", "bajo"),
                                                    h("salida", "", "aviso", gravedad="info")]}
        t = gt.triaje(hoy, {"hallazgos": [viejo]}, {"Y"}, seco=True)
        self.assertEqual(t["nuevos"], 1)
        self.assertEqual(t["aceptados_omitidos"], 1)
        self.assertEqual(t["hallazgos"][0]["accion_regla"], "auto_gitignore_env")

    def test_ruta_de_privado_no_se_envia(self):
        d = gt.para_api(h("datos", "INDEP", "x", "carpeta/Cliente Fulano.xlsx"), set())
        self.assertNotIn("Fulano", d["ruta"])
        self.assertIn(".xlsx", d["ruta"])
        self.assertEqual(gt.para_api(h("datos", "P", "x", "docs/a.md"), {"P"})["ruta"], "docs/a.md")

    def test_sin_llave_queda_en_fallo_para_la_suscripcion(self):
        t = gt.triaje({"hallazgos": [h("llaves", "P", "token de GitHub", "a.js", "critico", "ghp_…(40)")]}, {}, {"P"}, seco=False)
        self.assertEqual(t["api"]["estado"], "fallo")
        self.assertEqual(t["hallazgos"][0]["accion_regla"], "avisar_emi_revocar")

    def test_sin_novedades_no_llama(self):
        t = gt.triaje({"hallazgos": []}, {}, set(), seco=False)
        self.assertEqual(t["api"]["estado"], "sin_novedades")

    def test_bajos_e_historial_de_la_matriz_no_avisan(self):
        self.assertEqual(gt.accion_regla(h("datos", "P", "correo", "README.md", "bajo")), "ninguna")
        self.assertTrue(gt.aceptado(h("datos", "MATRIZ", "número de expediente (en el historial)")))
        self.assertEqual(gt.accion_regla(h("credenciales", "", "vence en 12 días: Renovación de la conexión Claude–box")), "ninguna")

    def test_acciones_por_tipo(self):
        self.assertEqual(gt.accion_regla(h("salida", "R", "acción sin fijar a SHA (actions)")), "auto_fijar_accion")
        self.assertEqual(gt.accion_regla(h("credenciales", "R", "archivo de credenciales versionado")), "auto_quitar_credencial_y_avisar")
        self.assertEqual(gt.accion_regla(h("memoria", "R", "2 enlace(s) a archivos que no existen")), "revisar_memoria")


class Previo(unittest.TestCase):
    """La base del triaje: una carpeta detalle/ falsa como la del repositorio privado (AAAA-MM-DD.json y .triaje.json)."""

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name)
        self.carpeta = self.tmp / "detalle"
        self.carpeta.mkdir()
        self.ultimo = self.carpeta / "ULTIMO.json"
        self.viejo = h("acceso", "X", "sin los frenos de ia/ (registro y secretos)")
        self.de_ayer = h("credenciales", "Y", ".gitignore no excluye .env", ".gitignore", "bajo")
        self.de_hoy = h("salida", "Repo-Zeta", "acción sin fijar a SHA (actions)", ".github/workflows/zeta.yml")

    def escribe(self, nombre, datos):
        (self.carpeta / nombre).write_text(json.dumps(datos, ensure_ascii=False), encoding="utf-8")

    def dia(self, fecha, hallazgos, estado=None, ultimo=False):
        detalle = {"fecha": fecha, "hallazgos": hallazgos}
        self.escribe(f"{fecha}.json", detalle)
        if estado:
            self.escribe(f"{fecha}.triaje.json", {"formato": "guardian-triaje-v1", "fecha": fecha, "api": {"estado": estado}})
        if ultimo:
            self.escribe("ULTIMO.json", detalle)
        return detalle

    def corre(self, detalle):
        """Pasa por main() con --seco, como lo llama el workflow. Devuelve el triaje escrito y lo impreso."""
        entrada, salida = self.tmp / "hoy.json", self.tmp / "triaje.json"
        entrada.write_text(json.dumps(detalle, ensure_ascii=False), encoding="utf-8")
        consola = io.StringIO()
        argv = ["guardian_triaje.py", "--detalle", str(entrada), "--previo", str(self.ultimo), "--salida", str(salida), "--seco"]
        with mock.patch.object(sys, "argv", argv), contextlib.redirect_stdout(consola):
            self.assertEqual(gt.main(), 0)
        return json.loads(salida.read_text(encoding="utf-8")), consola.getvalue()

    def test_repetido_el_mismo_dia_no_se_compara_consigo_mismo(self):
        self.dia("2026-12-08", [self.viejo], "ok")
        hoy = self.dia("2026-12-09", [self.viejo, self.de_hoy], "fallo", ultimo=True)  # la primera corrida de hoy
        t, consola = self.corre(hoy)
        self.assertEqual(t["previo"], "2026-12-08")
        self.assertEqual(t["nuevos"], 1)
        self.assertEqual(t["hallazgos"][0]["tipo"], self.de_hoy["tipo"])
        self.assertEqual(t["api"]["estado"], "seco")  # y no «sin_novedades»
        self.assertIn("base 2026-12-08", consola)
        for privado in (str(self.tmp), "ULTIMO", "Repo-Zeta", "zeta.yml"):  # en consola, ni rutas ni repositorios
            self.assertNotIn(privado, consola)

    def test_dia_con_fallo_no_sirve_de_base(self):
        self.dia("2026-12-06", [self.viejo], "ok")
        self.dia("2026-12-07", [self.viejo, self.de_ayer], "fallo", ultimo=True)
        previo, fecha = gt.elegir_previo(self.ultimo, "2026-12-08")
        self.assertEqual(fecha, "2026-12-06")
        self.assertEqual(previo["hallazgos"], [self.viejo])
        t, _ = self.corre({"fecha": "2026-12-08", "hallazgos": [self.viejo, self.de_ayer, self.de_hoy]})
        self.assertEqual(t["previo"], "2026-12-06")
        self.assertEqual(t["nuevos"], 2)  # lo de ayer, que la API no vio, y lo de hoy

    def test_relevo_de_la_suscripcion_cuenta_como_revisado(self):
        self.dia("2026-12-06", [self.viejo], "ok")
        self.dia("2026-12-07", [self.viejo, self.de_ayer], "relevo_suscripcion", ultimo=True)
        previo, fecha = gt.elegir_previo(self.ultimo, "2026-12-08")
        self.assertEqual(fecha, "2026-12-07")
        self.assertEqual(len(previo["hallazgos"]), 2)

    def test_sin_fechas_y_previo_del_mismo_dia_queda_vacio(self):
        hoy = {"fecha": "2026-12-09", "hallazgos": [self.viejo, self.de_hoy]}
        self.escribe("ULTIMO.json", hoy)
        self.assertEqual(gt.elegir_previo(self.ultimo, "2026-12-09"), ({}, ""))
        t, consola = self.corre(hoy)
        self.assertEqual(t["previo"], "")
        self.assertEqual(t["nuevos"], 2)
        self.assertIn("base ninguna", consola)

    def test_sin_fechas_y_previo_anterior_se_usa_tal_cual(self):
        self.escribe("ULTIMO.json", {"fecha": "2026-12-08", "hallazgos": [self.viejo]})
        self.assertEqual(gt.elegir_previo(self.ultimo, "2026-12-09")[1], "2026-12-08")
        self.escribe("ULTIMO.json", {"hallazgos": [self.viejo]})  # sin fecha: también vale
        self.assertEqual(gt.elegir_previo(self.ultimo, "2026-12-09"), ({"hallazgos": [self.viejo]}, ""))

    def test_ninguno_revisado_usa_el_mas_reciente_anterior(self):
        self.dia("2026-12-06", [self.viejo], "fallo")
        self.dia("2026-12-07", [self.viejo, self.de_ayer])  # sin triaje
        self.dia("2026-12-09", [self.viejo, self.de_ayer, self.de_hoy], "ok", ultimo=True)  # el mismo día no cuenta
        self.assertEqual(gt.elegir_previo(self.ultimo, "2026-12-09")[1], "2026-12-07")

    def test_archivos_ilegibles_se_saltan(self):
        self.dia("2026-12-06", [self.viejo], "ok")
        self.dia("2026-12-07", [self.viejo], "ok")
        (self.carpeta / "2026-12-07.json").write_text("{roto", encoding="utf-8")
        self.dia("2026-12-08", [self.viejo, self.de_ayer])
        (self.carpeta / "2026-12-08.triaje.json").write_text("no es JSON", encoding="utf-8")
        self.escribe("2026-12-05.copia.json", {"fecha": "2026-12-05", "hallazgos": []})  # el nombre no es una fecha exacta
        self.assertEqual(gt.elegir_previo(self.ultimo, "2026-12-09")[1], "2026-12-06")
        self.assertEqual(gt.elegir_previo(None, "2026-12-09"), ({}, ""))
        self.assertEqual(gt.elegir_previo(self.tmp / "no-existe" / "ULTIMO.json", "2026-12-09"), ({}, ""))


if __name__ == "__main__":
    unittest.main()

"""Pruebas de tools/lanzador.py sin red ni tokens."""
import json
import sys
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lanzador as la  # noqa: E402

T = {t["id"]: t for t in la.TAREAS}


def mx(texto):
    return datetime.fromisoformat(texto).replace(tzinfo=la.CDMX)


def run(utc, status="completed", conclusion="success"):
    return {"created_at": utc, "status": status, "conclusion": conclusion}


class Ventanas(unittest.TestCase):
    def test_dof_lunes_y_miercoles_por_la_noche(self):
        self.assertIsNotNone(la.ventana_actual(T["dof-lector"], mx("2026-12-14T19:20")))  # lunes
        self.assertIsNotNone(la.ventana_actual(T["dof-lector"], mx("2026-12-16T21:10")))  # miércoles
        self.assertIsNone(la.ventana_actual(T["dof-lector"], mx("2026-12-15T19:20")))  # martes
        self.assertIsNone(la.ventana_actual(T["dof-lector"], mx("2026-12-14T21:30")))  # después de la ventana

    def test_indep_cada_hora_antes_de_la_responsable(self):
        self.assertIsNotNone(la.ventana_actual(T["indep-seguimiento"], mx("2026-12-14T08:45")))
        self.assertIsNotNone(la.ventana_actual(T["indep-seguimiento"], mx("2026-12-14T16:50")))
        self.assertIsNone(la.ventana_actual(T["indep-seguimiento"], mx("2026-12-14T17:05")))
        self.assertIsNone(la.ventana_actual(T["indep-seguimiento"], mx("2026-12-14T10:10")))
        self.assertIsNone(la.ventana_actual(T["indep-seguimiento"], mx("2026-12-13T09:45")))  # domingo

    def test_inteligencia_domingo_antes_de_la_revision(self):
        self.assertIsNotNone(la.ventana_actual(T["inteligencia-semanal"], mx("2026-12-13T19:10")))
        self.assertIsNone(la.ventana_actual(T["inteligencia-semanal"], mx("2026-12-14T19:10")))


class Decidir(unittest.TestCase):
    ahora = mx("2026-12-14T19:40")  # lunes; la ventana del DOF empezó a las 19:15 = 01:15 UTC del martes

    def test_sin_corridas_lanza(self):
        self.assertEqual(la.decidir(T["dof-lector"], self.ahora, [])[0], "lanzar")

    def test_corridas_de_otro_dia_no_cuentan(self):
        r = [run("2026-12-11T15:24:00Z")]
        self.assertEqual(la.decidir(T["dof-lector"], self.ahora, r)[0], "lanzar")

    def test_en_curso_no_lanza_otra(self):
        r = [run("2026-12-15T01:18:00Z", status="in_progress", conclusion=None)]
        self.assertEqual(la.decidir(T["dof-lector"], self.ahora, r), ("nada", "ya hay una corrida en curso"))

    def test_exito_no_repite(self):
        self.assertEqual(la.decidir(T["dof-lector"], self.ahora, [run("2026-12-15T01:18:00Z")])[0], "nada")

    def test_una_falla_reintenta_dos_no(self):
        una = [run("2026-12-15T01:18:00Z", conclusion="failure")]
        self.assertEqual(la.decidir(T["dof-lector"], self.ahora, una)[0], "lanzar")
        dos = una + [run("2026-12-15T01:28:00Z", conclusion="failure")]
        accion, motivo = la.decidir(T["dof-lector"], self.ahora, dos)
        self.assertEqual(accion, "nada")
        self.assertIn("relevo", motivo)

    def test_canceladas_no_cuentan(self):
        r = [run("2026-12-15T01:18:00Z", conclusion="cancelled")] * 3
        self.assertEqual(la.decidir(T["dof-lector"], self.ahora, r)[0], "lanzar")

    def test_sin_consulta_no_lanza(self):
        self.assertEqual(la.decidir(T["dof-lector"], self.ahora, None)[0], "nada")

    def test_inteligencia_no_lanza_si_ya_existe_la_de_hoy(self):
        dom = mx("2026-12-13T19:10")
        vistos = []
        def existe(ruta):
            vistos.append(ruta)
            return True
        self.assertEqual(la.decidir(T["inteligencia-semanal"], dom, [], existe=existe)[0], "nada")
        self.assertEqual(vistos, ["revisiones/2026-12-13-ia.md"])
        self.assertEqual(la.decidir(T["inteligencia-semanal"], dom, [], existe=lambda r: False)[0], "lanzar")


class Correr(unittest.TestCase):
    def test_sin_token_no_llama_a_github(self):
        with mock.patch.object(la, "_gh", side_effect=AssertionError("no debía llamar")):
            filas = la.correr(mx("2026-12-14T19:40"), seco=False, env={})
        dof = next(f for f in filas if f["id"] == "dof-lector")
        self.assertEqual(dof["accion"], "nada")
        self.assertIn("LANZADOR_TOKEN", dof["motivo"])

    def test_seco_no_lanza(self):
        with mock.patch.object(la, "corridas", return_value=[]), \
             mock.patch.object(la, "lanzar", side_effect=AssertionError("no debía lanzar")):
            filas = la.correr(mx("2026-12-14T19:40"), seco=True, env={"LANZADOR_TOKEN": "x"})
        self.assertEqual(next(f for f in filas if f["id"] == "dof-lector")["accion"], "lanzaría")

    def test_lo_que_emi_pauso_no_se_consulta_ni_se_lanza(self):
        with tempfile.TemporaryDirectory() as tmp:
            raiz = Path(tmp)
            (raiz / "matriz.config.json").write_text(json.dumps({"cerebros": [
                {"id": "x", "nombre": "X", "pausa": {"desde": "2026-12-28", "piezas": ["tfca"]}}, {"id": "y"}]}), encoding="utf-8")
            vistos = []
            with mock.patch.object(la, "corridas", side_effect=lambda t, _: vistos.append(t["id"]) or []), \
                 mock.patch.object(la, "lanzar", return_value=True):
                filas = la.correr(mx("2026-12-14T12:20"), seco=False, env={"LANZADOR_TOKEN": "x"}, raiz=raiz)
        tfca = next(f for f in filas if f["id"] == "tfca")
        self.assertEqual(tfca["accion"], "nada")
        self.assertIn("en pausa", tfca["motivo"])
        self.assertNotIn("tfca", vistos)

    def test_sin_configuracion_no_hay_pausa(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(la.pausas(Path(tmp)), {"piezas": set(), "areas": set(), "trabajos": []})

    def test_la_pausa_vigente_nombra_piezas_que_existen_y_no_toca_el_dof(self):
        p = la.pausas()
        conocidas = {t["id"] for t in la.TAREAS + la.TAREAS_SEMANALES} | {"panel-firma", "panel-carga"}
        self.assertLessEqual(p["piezas"], conocidas)
        self.assertNotIn("dof-lector", p["piezas"])
        self.assertNotIn("DOF", p["areas"])

    def test_lanza_con_sus_entradas(self):
        llamadas = []
        def gh(metodo, ruta, token, cuerpo=None):
            llamadas.append((metodo, ruta, cuerpo))
            return (204, None) if metodo == "POST" else (200, {"workflow_runs": []})
        with mock.patch.object(la, "_gh", side_effect=gh):
            filas = la.correr(mx("2026-12-14T19:40"), seco=False, env={"LANZADOR_TOKEN": "x"})
        self.assertEqual(next(f for f in filas if f["id"] == "dof-lector")["accion"], "lanzada")
        post = [c for c in llamadas if c[0] == "POST"]
        self.assertEqual(post, [("POST", "/repos/lianfixx/dof-trabajo/actions/workflows/lector-api.yml/dispatches",
                                 {"ref": "main", "inputs": {"modo": "noche"}})])


if __name__ == "__main__":
    unittest.main()


class TareasSemanales(unittest.TestCase):
    def _tarea(self, tid):
        return next(t for t in la.TAREAS + la.TAREAS_SEMANALES if t["id"] == tid)

    def test_cloudflare_usa_su_rama_y_domingo(self):
        t = self._tarea("cloudflare-entorno")
        self.assertEqual(t["ref"], "claude/adoring-gauss-sd3kbr")
        domingo = datetime(2026, 12, 13, 17, 0, tzinfo=timezone.utc)  # 11:00 CDMX
        self.assertEqual(la.decidir(t, domingo, [])[0], "lanzar")
        lunes = datetime(2026, 12, 14, 17, 0, tzinfo=timezone.utc)
        self.assertEqual(la.decidir(t, lunes, [])[0], "nada")

    def test_radar_y_x_antes_de_su_rutina(self):
        radar = self._tarea("radar-video")
        self.assertEqual(la.decidir(radar, datetime(2026, 12, 14, 2, 0, tzinfo=timezone.utc), [])[0], "lanzar")  # dom 20:00
        self.assertEqual(la.decidir(radar, datetime(2026, 12, 14, 3, 20, tzinfo=timezone.utc), [])[0], "nada")  # dom 21:20
        x = self._tarea("x-algoritmo")
        self.assertEqual(la.decidir(x, datetime(2026, 12, 14, 18, 0, tzinfo=timezone.utc), [])[0], "lanzar")  # lun 12:00
        self.assertEqual(la.decidir(x, datetime(2026, 12, 14, 18, 45, tzinfo=timezone.utc), [])[0], "nada")  # lun 12:45

    def test_un_solo_intento_si_falla(self):
        radar = self._tarea("radar-video")
        ahora = datetime(2026, 12, 14, 2, 30, tzinfo=timezone.utc)
        corridas = [{"created_at": "2026-12-14T02:00:00Z", "status": "completed", "conclusion": "failure"}]
        self.assertEqual(la.decidir(radar, ahora, corridas)[0], "nada")

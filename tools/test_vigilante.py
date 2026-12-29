"""Pruebas de tools/vigilante.py sin red ni tokens."""
import contextlib
import io
import json
import sys
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import generar as g  # noqa: E402
import lanzador as la  # noqa: E402
import vigilante as v  # noqa: E402

T = {t["id"]: t for t in la.TAREAS}


def mx(texto):
    return datetime.fromisoformat(texto).replace(tzinfo=v.CDMX)


def utc(texto_mx):
    """Hora de México a la marca UTC que devuelve GitHub."""
    return mx(texto_mx).astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def run(texto_mx, conclusion="success", status="completed"):
    return {"created_at": utc(texto_mx), "status": status, "conclusion": conclusion}


class ContratoConElLanzador(unittest.TestCase):
    def test_la_tabla_trae_lo_que_el_vigilante_lee(self):
        for t in la.TAREAS:
            for campo in ("id", "nombre", "repo", "workflow", "dias", "ventanas"):
                self.assertIn(campo, t, f"{t.get('id')}: falta {campo}")
            for ini, fin in t["ventanas"]:
                self.assertRegex(ini, r"^\d\d:\d\d$")
                self.assertRegex(fin, r"^\d\d:\d\d$")


class Ventanas(unittest.TestCase):
    def test_la_ultima_ventana_cerrada_es_la_de_hoy_o_la_del_ultimo_dia_que_toco(self):
        ini, fin = v.ultima_ventana(T["indep-seguimiento"], mx("2026-12-14T10:05"))  # lunes
        self.assertEqual((ini.strftime("%d %H:%M"), fin.strftime("%H:%M")), ("14 09:40", "10:00"))
        ini, _ = v.ultima_ventana(T["indep-seguimiento"], mx("2026-12-14T08:00"))  # lunes temprano: la del viernes
        self.assertEqual(ini.strftime("%d %H:%M"), "11 16:40")
        ini, _ = v.ultima_ventana(T["dof-lector"], mx("2026-12-15T10:00"))  # martes: la del lunes por la noche
        self.assertEqual(ini.strftime("%d %H:%M"), "14 19:15")

    def test_dentro_de_una_ventana(self):
        self.assertTrue(v.en_ventana(T["tfca"], mx("2026-12-14T12:20")))
        self.assertFalse(v.en_ventana(T["tfca"], mx("2026-12-14T12:50")))


class Tareas(unittest.TestCase):
    def test_corrio_bien(self):
        r, accion = v.ch_tarea(T["tfca"], [run("2026-12-14T12:12")], mx("2026-12-14T12:50"))
        self.assertEqual((r["estado"], accion), (v.OK, None))

    def test_un_exito_tardio_cubre_la_ventana(self):
        corridas = [run("2026-12-10T09:24"), run("2026-12-09T19:18", "failure")]
        r, _ = v.ch_tarea(T["dof-lector"], corridas, mx("2026-12-10T17:00"))
        self.assertEqual(r["estado"], v.OK)

    def test_fallo_y_no_se_repuso_lo_toma_el_relevo(self):
        r, accion = v.ch_tarea(T["tfca"], [run("2026-12-14T12:12", "failure"), run("2026-12-14T12:22", "failure")], mx("2026-12-14T12:50"))
        self.assertEqual((r["estado"], r["quien"], accion), (v.FALLA, "relevo", None))
        self.assertIn("2 vez/veces", r["detalle"])

    def test_no_corrio_se_relanza_una_sola_vez(self):
        ahora = mx("2026-12-14T12:50")
        r, accion = v.ch_tarea(T["tfca"], [run("2026-12-11T18:12")], ahora)
        self.assertEqual((r["estado"], r["quien"]), (v.FALLA, "vigilante"))
        self.assertEqual((accion["workflow"], accion["clave"]), ("boletin-tfca.yml", "2026-12-14T12:10"))
        r, accion = v.ch_tarea(T["tfca"], [run("2026-12-11T18:12")], mx("2026-12-14T13:30"), reparacion={"clave": "2026-12-14T12:10"})
        self.assertEqual((r["quien"], accion), ("relevo", None))

    def test_no_relanza_dentro_de_una_ventana_ni_si_algo_acaba_de_correr_ni_al_dia_siguiente(self):
        # 10:45 del lunes: la ventana de las 09:40 no corrió, pero la de las 10:40 está abierta (lo hace el lanzador).
        _, accion = v.ch_tarea(T["indep-seguimiento"], [], mx("2026-12-14T10:45"))
        self.assertIsNone(accion)
        _, accion = v.ch_tarea(T["tfca"], [run("2026-12-14T12:05", "cancelled")], mx("2026-12-14T12:30"))
        self.assertIsNone(accion)
        r, accion = v.ch_tarea(T["tfca"], [], mx("2026-12-15T09:00"))  # la de ayer 18:10 ya no se relanza
        self.assertEqual((r["estado"], accion), (v.FALLA, None))

    def test_en_curso_espera(self):
        r, accion = v.ch_tarea(T["tfca"], [run("2026-12-14T12:40", None, "in_progress")], mx("2026-12-14T12:50"))
        self.assertEqual((r["estado"], accion), (v.PEND, None))

    def test_el_trabajo_hecho_por_el_relevo_cuenta(self):
        r, accion = v.ch_tarea(T["dof-lector"], [run("2026-12-14T19:18", "failure")], mx("2026-12-14T23:00"), hecho=True)
        self.assertEqual((r["estado"], accion), (v.OK, None))

    def test_sin_poder_consultar_avisa_a_emi(self):
        r, _ = v.ch_tarea(T["tfca"], None, mx("2026-12-14T12:50"))
        self.assertEqual((r["estado"], r["quien"]), (v.ATEN, "emi"))


class Flujos(unittest.TestCase):
    PANEL = next(f for f in v.FLUJOS if f["id"] == "panel-publicar")
    OTRO = next(f for f in v.FLUJOS if f["id"] == "precotejo")

    def test_las_canceladas_no_cuentan(self):
        r, _ = v.ch_flujo(self.PANEL, [run("2026-12-14T10:10", "cancelled"), run("2026-12-14T10:00")], mx("2026-12-14T10:20"))
        self.assertEqual(r["estado"], v.OK)

    def test_el_panel_se_vuelve_a_publicar_una_vez(self):
        corridas = [run("2026-12-14T10:10", "failure")]
        r, accion = v.ch_flujo(self.PANEL, corridas, mx("2026-12-14T10:20"))
        self.assertEqual((r["estado"], r["quien"], accion["workflow"]), (v.FALLA, "vigilante", "publicar-panel.yml"))
        r, accion = v.ch_flujo(self.PANEL, corridas, mx("2026-12-14T10:30"), reparacion={"clave": corridas[0]["created_at"]})
        self.assertEqual((r["quien"], accion), ("relevo", None))

    def test_un_flujo_que_falla_sin_reparacion_automatica(self):
        r, accion = v.ch_flujo(self.OTRO, [run("2026-12-14T10:10", "failure")], mx("2026-12-14T10:20"))
        self.assertEqual((r["estado"], r["quien"], accion), (v.FALLA, "relevo", None))


class Bucle(unittest.TestCase):
    def test_sano(self):
        corridas = [run(f"2026-12-14T{h:02d}:{m:02d}") for h in range(4, 10) for m in (5, 15, 25, 35, 45, 55)]
        self.assertEqual(v.ch_bucle(corridas, mx("2026-12-14T10:00"))["estado"], v.OK)

    def test_solo_queda_el_reloj_de_github(self):
        r = v.ch_bucle([run("2026-12-14T09:52"), run("2026-12-14T03:07")], mx("2026-12-14T09:53"))
        self.assertEqual((r["estado"], r["quien"], r["_avisar"]), (v.FALLA, "emi", 0))

    def test_un_hueco_largo_queda_anotado(self):
        corridas = [run(f"2026-12-14T09:{m:02d}") for m in (5, 15, 25, 35, 45)] + [run("2026-12-14T06:00"), run("2026-12-14T05:50")]
        r = v.ch_bucle(corridas, mx("2026-12-14T09:50"))
        self.assertEqual(r["estado"], v.ATEN)
        self.assertIn("185 minutos", r["detalle"])


class EstadosIndep(unittest.TestCase):
    def test_leyo_hoy(self):
        r = v.ch_estado_api("x", "X", {"fecha": "2026-12-14", "estado": "sin_novedades"}, mx("2026-12-14T11:00"), "09:10")
        self.assertEqual(r["estado"], v.OK)

    def test_sin_lectura_hoy_en_dia_habil(self):
        r = v.ch_estado_api("x", "X", {"fecha": "2026-12-11", "estado": "ok"}, mx("2026-12-14T11:00"), "09:10")
        self.assertEqual((r["estado"], r["quien"]), (v.FALLA, "relevo"))

    def test_fin_de_semana_y_antes_de_hora_no_toca(self):
        e = {"fecha": "2026-12-11", "estado": "ok"}
        self.assertEqual(v.ch_estado_api("x", "X", e, mx("2026-12-12T11:00"), "09:10")["estado"], v.OK)  # sábado
        self.assertEqual(v.ch_estado_api("x", "X", e, mx("2026-12-14T08:00"), "09:10")["estado"], v.OK)

    def test_llave_o_tope_es_de_emi_y_avisa_de_inmediato(self):
        for malo in ("no_configurado", "tope_mensual"):
            r = v.ch_estado_api("x", "X", {"fecha": "2026-12-14", "estado": malo}, mx("2026-12-14T11:00"), "09:10")
            self.assertEqual((r["estado"], r["quien"], r["_avisar"]), (v.FALLA, "emi", 0))

    def test_un_estado_desconocido_nunca_se_publica_tal_cual(self):
        e = {"fecha": "2026-12-14", "estado": "revisar expediente 123/2020 de Fulano", "motivo": "expediente 456/2021"}
        r = v.ch_estado_api("x", "X", e, mx("2026-12-14T11:00"), "09:10")
        self.assertIn("desconocido", r["detalle"])
        self.assertNotIn("Fulano", json.dumps(r))
        self.assertNotIn("456", json.dumps(r))

    def test_boletin_publicado_sin_cotejar(self):
        r = v.ch_indep_boletin({"ultima_edicion_indice": 218, "ultimo_cotejado": 216}, mx("2026-12-14T11:00"))
        self.assertEqual(r["estado"], v.ATEN)
        self.assertIn("2 edición(es)", r["detalle"])
        self.assertEqual(v.ch_indep_boletin({"ultima_edicion_indice": 216, "ultimo_cotejado": 216}, mx("2026-12-14T11:00"))["estado"], v.OK)

    def test_tablas_y_correo(self):
        actual = {"entrega": 80, "fecha": "2026-12-14", "estado": "completa", "sincronizacion_pendiente": False, "ediciones_pendientes": []}
        enviado = {"envios_por_fecha": {"2026-12-14": {"estado": "enviado_y_verificado"}}}
        tablas, correo = v.ch_indep_entrega(actual, enviado, mx("2026-12-14T15:00"))
        self.assertEqual((tablas["estado"], correo["estado"]), (v.OK, v.OK))
        _, correo = v.ch_indep_entrega(actual, {"envios_por_fecha": {}}, mx("2026-12-14T15:00"))
        self.assertEqual(correo["estado"], v.PEND)
        _, correo = v.ch_indep_entrega(actual, {"envios_por_fecha": {}}, mx("2026-12-14T18:00"))
        self.assertEqual((correo["estado"], correo["quien"]), (v.FALLA, "relevo"))
        _, correo = v.ch_indep_entrega(actual, {"envios_por_fecha": {}}, mx("2026-12-15T08:00"))  # ayer nunca salió
        self.assertEqual(correo["estado"], v.FALLA)
        tablas, _ = v.ch_indep_entrega({**actual, "sincronizacion_pendiente": True}, enviado, mx("2026-12-14T15:00"))
        self.assertEqual(tablas["estado"], v.ATEN)

    def test_correo_del_tfca_solo_si_hubo_hallazgos(self):
        base = {"fecha": "2026-12-14", "estado": "ok", "correo": {"estado": "preparado_para_la_suscripcion"}}
        self.assertIsNone(v.ch_tfca_correo({**base, "hallazgos": 0}, mx("2026-12-14T13:30")))
        self.assertEqual(v.ch_tfca_correo({**base, "hallazgos": 2}, mx("2026-12-14T13:30"))["estado"], v.ATEN)

    def test_reporte(self):
        self.assertEqual(v.ch_reporte({"fecha": "2026-12-14"}, mx("2026-12-14T15:00"))["estado"], v.OK)
        self.assertEqual(v.ch_reporte({"fecha": "2026-12-11"}, mx("2026-12-14T10:00"))["estado"], v.OK)  # aún no toca
        self.assertEqual(v.ch_reporte({"fecha": "2026-12-11"}, mx("2026-12-14T15:00"))["estado"], v.FALLA)
        self.assertEqual(v.ch_reporte({"fecha": "2026-12-04"}, mx("2026-12-12T10:00"))["estado"], v.FALLA)  # 8 días
        self.assertEqual(v.ch_reporte(None, mx("2026-12-14T15:00"))["estado"], v.ATEN)


class OtrasPiezas(unittest.TestCase):
    def test_panel_de_la_firma(self):
        ahora = mx("2026-12-14T10:00")  # lunes
        self.assertEqual(v.ch_panel_firma(None, ahora)["estado"], v.PEND)  # aún no publica su estado
        self.assertEqual(v.ch_panel_firma({"fecha": "2026-12-11", "estado": "ok"}, ahora)["estado"], v.OK)  # viernes
        self.assertEqual(v.ch_panel_firma({"fecha": "2026-12-09", "estado": "ok"}, ahora)["estado"], v.FALLA)
        self.assertEqual(v.ch_panel_firma({"fecha": "2026-12-14", "estado": "fallo"}, ahora)["estado"], v.FALLA)

    def test_cierre_del_cerebro(self):
        hoy = mx("2026-12-14T18:50").astimezone(timezone.utc)
        self.assertEqual(v.ch_cierre(hoy, mx("2026-12-14T20:00"))["estado"], v.OK)
        ayer = mx("2026-12-13T18:50").astimezone(timezone.utc)
        self.assertEqual(v.ch_cierre(ayer, mx("2026-12-14T12:00"))["estado"], v.OK)  # el de hoy aún no toca
        r = v.ch_cierre(ayer, mx("2026-12-14T20:00"))
        self.assertEqual((r["estado"], r["quien"]), (v.FALLA, "relevo"))
        self.assertIn("Falta el cierre de hoy; el último es de ayer", r["detalle"])

    def test_guardian(self):
        self.assertEqual(v.ch_guardian({"fecha": "2026-12-14"}, mx("2026-12-14T09:00"))["estado"], v.OK)
        self.assertEqual(v.ch_guardian({"fecha": "2026-12-13"}, mx("2026-12-14T09:00"))["estado"], v.ATEN)
        self.assertEqual(v.ch_guardian({"fecha": "2026-12-13"}, mx("2026-12-14T14:00"))["estado"], v.FALLA)

    def test_redes(self):
        self.assertEqual(v.ch_redes({"fecha": "2026-12-14", "estado": "sin_novedades"}, mx("2026-12-14T09:00"))["estado"], v.OK)
        self.assertEqual(v.ch_redes({"fecha": "2026-12-10", "estado": "ok"}, mx("2026-12-14T09:00"))["estado"], v.FALLA)
        self.assertEqual(v.ch_redes({"fecha": "2026-12-14", "estado": "fallo"}, mx("2026-12-14T09:00"))["estado"], v.FALLA)

    def test_un_panel_caido_necesita_dos_revisiones_seguidas(self):
        self.assertEqual(v.ch_panel("p", "Panel", 200, None)["estado"], v.OK)
        self.assertEqual(v.ch_panel("p", "Panel", 401, None)["estado"], v.OK)  # pide contraseña: está vivo
        primera = v.ch_panel("p", "Panel", None, None)
        self.assertEqual(primera["estado"], v.ATEN)
        segunda = v.ch_panel("p", "Panel", 503, primera)
        self.assertEqual((segunda["estado"], segunda["quien"]), (v.FALLA, "emi"))
        self.assertEqual(v.ch_panel("p", "Panel", 404, None)["estado"], v.ATEN)  # dirección que ya no lleva a nada
        self.assertEqual(v.ch_panel("p", "Panel", 410, primera)["estado"], v.FALLA)

    def test_vencimientos(self):
        inv = {"vencimientos": [{"nombre": "Token A", "fecha": "2026-12-20"}, {"nombre": "Token B", "fecha": "2027-03-01"},
                                {"nombre": "Token C", "fecha": "2026-12-01"}]}
        r = v.ch_vencimientos(inv, mx("2026-12-14T09:00"))
        self.assertEqual([(x["nombre"], x["estado"]) for x in r], [("Token A", v.ATEN), ("Token C", v.FALLA)])
        self.assertEqual(v.ch_vencimientos({"vencimientos": [{"nombre": "B", "fecha": "2027-03-01"}]}, mx("2026-12-14T09:00"))[0]["estado"], v.OK)

    def test_vencimiento_de_un_token_segun_github(self):
        from datetime import date
        inv = {"vencimientos": [{"nombre": "Token de lectura", "fecha": "2026-12-20"}]}
        tokens = {"MATRIZ_TOKEN": date(2026, 12, 19), "LANZADOR_TOKEN": date(2026, 12, 18)}  # el primero ya está anotado
        r = v.ch_vencimientos(inv, mx("2026-12-14T09:00"), tokens=tokens)
        self.assertEqual([x["id"] for x in r], ["vence-0", "vence-lanzador_token"])
        self.assertIn("Vence en 4 día(s)", r[1]["detalle"])

    def test_rutinas_de_claude(self):
        ahora = mx("2026-12-14T20:00")
        # Sin latido: en espera hasta una hora después del primer turno del relevo (10/12/2026 19:50); después es falla.
        self.assertEqual(v.ch_rutinas(None, mx("2026-12-10T19:00"))["estado"], v.PEND)
        self.assertEqual(v.ch_rutinas(None, mx("2026-12-10T20:40"))["estado"], v.PEND)
        r = v.ch_rutinas(None, mx("2026-12-10T20:55"))
        self.assertEqual((r["estado"], r["quien"], r["_avisar"]), (v.FALLA, "emi", 0))
        self.assertIn("19:50 de hoy", r["detalle"])
        self.assertEqual(v.ch_rutinas(None, ahora)["estado"], v.FALLA)
        sano = {"revisado": "2026-12-14T19:52:00-0600", "rutinas": [{"nombre": "A", "resultado": "ok"}]}
        self.assertEqual(v.ch_rutinas(sano, ahora)["estado"], v.OK)
        viejo = {"revisado": "2026-12-12T19:52:00-0600", "rutinas": []}
        r = v.ch_rutinas(viejo, ahora)
        self.assertEqual((r["estado"], r["quien"], r["_avisar"]), (v.FALLA, "emi", 0))
        malas = {"revisado": "2026-12-14T19:52:00-0600", "rutinas": [{"nombre": "A", "resultado": "fallo"}, {"nombre": "B", "resultado": "ok"}]}
        r = v.ch_rutinas(malas, ahora)
        self.assertEqual(r["estado"], v.ATEN)
        self.assertIn("1 de 2", r["detalle"])
        # El relevo se saltó su turno más reciente: atención, y aviso a Emi si sigue así 12 horas.
        manana = {"revisado": "2026-12-14T07:55:00-0600", "rutinas": [{"nombre": "A", "resultado": "ok"}]}
        self.assertEqual(v.ch_rutinas(manana, mx("2026-12-14T20:45"))["estado"], v.OK)  # aún dentro del margen
        r = v.ch_rutinas(manana, mx("2026-12-14T21:00"))
        self.assertEqual((r["estado"], r["quien"], r["_avisar"]), (v.ATEN, "emi", 720))
        self.assertIn("19:50 de hoy", r["detalle"])

    def test_turno_del_relevo(self):
        self.assertIsNone(v.turno_relevo(mx("2026-12-10T20:49")))
        self.assertEqual(v.turno_relevo(mx("2026-12-10T20:50")), mx("2026-12-10T19:50"))
        self.assertEqual(v.turno_relevo(mx("2026-12-11T08:49")), mx("2026-12-10T19:50"))
        self.assertEqual(v.turno_relevo(mx("2026-12-11T08:50")), mx("2026-12-11T07:50"))
        self.assertEqual(v.turno_relevo(mx("2026-12-12T03:00")), mx("2026-12-11T19:50"))


class LatidoDeLasRutinas(unittest.TestCase):
    def test_solo_pasan_nombre_horario_fecha_y_resultado(self):
        crudo = json.dumps({"rutinas": [
            {"nombre": "INDEP seguimiento diario", "horario": "L-V 09:04 a 17:04", "ultima": "2026-12-14", "resultado": "ok",
             "prompt": "texto privado", "motivo": "expediente 123/2020"},
            {"nombre": "<script>x</script>", "resultado": "cualquier cosa", "ultima": "no es fecha"},
            "basura", {"resultado": "ok"}]})
        d = v.limpiar_rutinas(crudo, mx("2026-12-14T19:52"), g.reservar)
        self.assertEqual(len(d["rutinas"]), 2)
        self.assertEqual(set(d["rutinas"][0]), {"nombre", "horario", "ultima", "resultado"})
        texto = json.dumps(d)
        for prohibido in ("privado", "123/2020", "<", ">"):
            self.assertNotIn(prohibido, texto)
        self.assertEqual([r["resultado"] for r in d["rutinas"]], ["ok", "sin_dato"])

    def test_el_nombre_pasa_por_el_filtro_de_privacidad(self):
        crudo = json.dumps({"rutinas": [{"nombre": "Asunto 1234/2020 semanal", "resultado": "ok"}]})
        d = v.limpiar_rutinas(crudo, mx("2026-12-14T19:52"), g.reservar)
        self.assertNotIn("1234/2020", json.dumps(d))

    def test_mal_formado_no_se_guarda(self):
        self.assertIsNone(v.limpiar_rutinas("no es json", mx("2026-12-14T19:52")))
        self.assertIsNone(v.limpiar_rutinas('{"rutinas": "x"}', mx("2026-12-14T19:52")))


class Aviso(unittest.TestCase):
    def _c(self, id_, estado=v.FALLA, quien="relevo", avisar=180, desde="2026-12-14T10:00"):
        return {**v.res(id_, "INDEP", f"Pieza {id_}", estado, "Detalle.", quien, avisar), "desde": desde}

    def test_desde_se_conserva_mientras_no_cambie_el_estado(self):
        previo = {"chequeos": [{"id": "a", "estado": v.FALLA, "desde": "2026-12-14T08:00"}, {"id": "b", "estado": v.OK, "desde": "2026-12-14T08:00"}]}
        r = v.fusionar(previo, [v.res("a", "X", "A", v.FALLA, "d"), v.res("b", "X", "B", v.FALLA, "d")], mx("2026-12-14T10:00"))
        self.assertEqual([c["desde"] for c in r], ["2026-12-14T08:00", "2026-12-14T10:00"])

    def test_solo_avisa_cuando_el_problema_duro_lo_suficiente(self):
        c = self._c("a", avisar=180)
        self.assertEqual(v.para_avisar([c], mx("2026-12-14T12:00")), [])
        self.assertEqual(len(v.para_avisar([c], mx("2026-12-14T13:01"))), 1)
        self.assertEqual(v.para_avisar([self._c("b", avisar=None)], mx("2026-12-15T13:01")), [])
        self.assertEqual(len(v.para_avisar([self._c("c", quien="emi", avisar=0)], mx("2026-12-14T10:00"))), 1)

    def test_plan_abrir_comentar_editar_cerrar(self):
        a, b = self._c("a"), self._c("b")
        p = v.plan_aviso([a], {}, "cuerpo 1")
        self.assertEqual(p["accion"], "abrir")
        antes = {"numero": 7, "ids": ["a"], "huella": p["huella"]}
        self.assertEqual(v.plan_aviso([a], antes, "cuerpo 1")["accion"], "nada")
        self.assertEqual(v.plan_aviso([a], antes, "cuerpo 2")["accion"], "editar")
        self.assertEqual(v.plan_aviso([a, b], antes, "cuerpo 3")["accion"], "comentar")
        self.assertEqual(v.plan_aviso([], antes, "")["accion"], "cerrar")
        self.assertEqual(v.plan_aviso([], {}, "")["accion"], "nada")

    def test_el_cuerpo_separa_lo_que_necesita_a_emi(self):
        texto = v.cuerpo_aviso([self._c("a", quien="emi"), self._c("b")], {}, mx("2026-12-14T13:00"))
        self.assertLess(texto.index("Necesita que tú hagas algo"), texto.index("Lo está viendo el relevo"))
        self.assertEqual(g.reservar(texto), texto)


class Falso:
    """GitHub de mentira para la vuelta completa."""

    def __init__(self, corridas=None, archivos=None, cierre=None):
        self.c, self.a, self.cierre = corridas or {}, archivos or {}, cierre
        self.lanzadas, self.avisos, self.eventos = [], {}, []
        self.prs = {}

    def propuestas(self, repo):
        return self.prs.get(repo, [])

    def corridas(self, repo, workflow, n=30):
        return self.c.get((repo, workflow), [])

    def json(self, repo, ruta):
        return self.a.get((repo, ruta))

    def existe(self, repo, ruta):
        return False

    def ultimo_cambio(self, repo, ruta):
        return self.cierre

    def lanzar(self, repo, workflow, inputs=None):
        self.lanzadas.append((repo, workflow))
        return True

    def responde(self, url):
        return 200

    def aviso_abierto(self, titulo):
        return next((n for n, a in self.avisos.items() if a["titulo"] == titulo and a["abierto"]), 0)

    def aviso_crear(self, titulo, cuerpo):
        n = len(self.avisos) + 1
        self.avisos[n] = {"titulo": titulo, "cuerpo": cuerpo, "abierto": True}
        self.eventos.append(("crear", titulo))
        return n

    def aviso_editar(self, numero, cuerpo=None, cerrar=False):
        if cuerpo is not None:
            self.avisos[numero]["cuerpo"] = cuerpo
        if cerrar:
            self.avisos[numero]["abierto"] = False
            self.eventos.append(("cerrar", numero))
        return True

    def aviso_comentar(self, numero, cuerpo):
        self.eventos.append(("comentar", numero))
        return True


def mundo_sano(dia="2026-12-14", hora_cierre="18:50"):
    """Un lunes en el que todo corrió."""
    bucle = [run(f"{dia}T{h:02d}:{m:02d}") for h in range(8, 21) for m in (5, 15, 25, 35, 45, 55)]
    corridas = {(v.MATRIZ, "actualizar-matriz.yml"): bucle,
                (v.MATRIZ, "publicar-panel.yml"): [run(f"{dia}T20:00")],
                (v.MATRIZ, "inteligencia-semanal.yml"): [run("2026-12-13T19:05")],
                (v.DOF, "lector-api.yml"): [run(f"{dia}T19:20")],
                (v.INDEP, "seguimiento-api.yml"): [run(f"{dia}T16:41")],
                (v.INDEP, "boletin-tfca.yml"): [run(f"{dia}T18:12")],
                (v.INDEP, "integrar-tareas.yml"): [run(f"{dia}T17:10")],
                (v.INDEP, "precotejo.yml"): [run(f"{dia}T09:00")],
                (v.CEREBRO, "integrar-tareas.yml"): [run(f"{dia}T18:55")],
                (v.CEREBRO, "auditoria-hashes.yml"): [run(f"{dia}T06:00")]}
    archivos = {(v.INDEP, "ESTADO_API.json"): {"fecha": dia, "estado": "sin_novedades", "ultima_edicion_indice": 218, "ultimo_cotejado": 218,
                                              "motivo": "expediente 999/2019 de Zutano"},
                (v.INDEP, "tfca/ESTADO_TFCA.json"): {"fecha": dia, "estado": "ok", "hallazgos": 0, "correo": {"estado": "preparado_para_la_suscripcion"}},
                (v.INDEP, "ACTUAL.json"): {"entrega": 82, "fecha": dia, "estado": "completa", "sincronizacion_pendiente": False, "ediciones_pendientes": []},
                (v.INDEP, "OPERACION.json"): {"envios_por_fecha": {dia: {"estado": "enviado_y_verificado"}}},
                (v.INDEP, "reporte/ESTADO_REPORTE.json"): {"fecha": dia}}
    return Falso(corridas, archivos, mx(f"{dia}T{hora_cierre}").astimezone(timezone.utc))


def raiz_de_prueba(tmp, dia="2026-12-14"):
    raiz = Path(tmp)
    (raiz / "guardian").mkdir()
    (raiz / "automatizaciones").mkdir()
    (raiz / "guardian/estado.json").write_text(json.dumps({"fecha": dia}), encoding="utf-8")
    (raiz / "automatizaciones/redes-api.json").write_text(json.dumps({"fecha": dia, "estado": "sin_novedades"}), encoding="utf-8")
    (raiz / "inventario.json").write_text(json.dumps({"vencimientos": [{"nombre": "Token", "fecha": "2027-06-01"}]}), encoding="utf-8")
    latido = {"formato": "rutinas-v1", "revisado": f"{dia}T19:52:00-0600", "rutinas": [{"nombre": "Cierre diario", "resultado": "ok"}]}
    (raiz / "automatizaciones/rutinas.json").write_text(json.dumps(latido), encoding="utf-8")
    return raiz


class VueltaCompleta(unittest.TestCase):
    def setUp(self):  # la vuelta completa imprime su resumen; en las pruebas no hace falta verlo
        self._salida = contextlib.redirect_stdout(io.StringIO())
        self._salida.__enter__()
        self.addCleanup(self._salida.__exit__, None, None, None)

    def test_lo_que_esta_en_pausa_no_se_revisa_ni_avisa(self):
        with tempfile.TemporaryDirectory() as tmp:
            raiz, gh = raiz_de_prueba(tmp), mundo_sano()
            (raiz / "matriz.config.json").write_text(json.dumps({"cerebros": [{"id": "c", "nombre": "Castorena", "pausa": {
                "desde": "2026-12-28", "detalle": "INDEP y Cerebro.", "piezas": ["indep-seguimiento", "tfca", "panel-firma"],
                "areas": ["INDEP", "Cerebro"]}}]}), encoding="utf-8")
            for clave in [k for k in gh.c if k[0] in (v.INDEP, v.CEREBRO)]:  # nada corre: tampoco debe quejarse
                gh.c[clave] = []
            e = v.correr(mx("2026-12-21T20:30"), "real", {}, raiz, gh=gh)
            self.assertEqual([c["id"] for c in e["chequeos"] if c["area"] in ("INDEP", "Cerebro") or c["id"] == "panel-firma"], [])
            self.assertIn("dof-lector", [c["id"] for c in e["chequeos"]])
            self.assertFalse([l for l in gh.lanzadas if v.INDEP in str(l)])
            md = (raiz / v.SALIDA_MD).read_text(encoding="utf-8")
            self.assertIn("## En pausa", md)
            self.assertIn("desde el 28/12/2026", md)

    def test_todo_en_orden_no_avisa_y_no_reescribe_sin_cambios(self):
        with tempfile.TemporaryDirectory() as tmp:
            raiz, gh = raiz_de_prueba(tmp), mundo_sano()
            e = v.correr(mx("2026-12-14T20:30"), "real", {}, raiz, gh=gh)
            self.assertEqual((e["resumen"][v.FALLA], e["resumen"][v.ATEN]), (0, 0), [c for c in e["chequeos"] if c["estado"] != v.OK])
            self.assertEqual((gh.eventos, gh.lanzadas), ([], []))
            archivo = raiz / v.SALIDA_JSON
            primera = archivo.read_text(encoding="utf-8")
            v.correr(mx("2026-12-14T20:40"), "real", {}, raiz, gh=gh)
            self.assertEqual(archivo.read_text(encoding="utf-8"), primera)  # misma cosa: no se reescribe
            for texto in (primera, (raiz / v.SALIDA_MD).read_text(encoding="utf-8")):
                self.assertEqual(g.reservar(texto), texto)  # pasa el filtro de privacidad de la Matriz
                self.assertNotIn("Zutano", texto)
                self.assertNotIn("999/2019", texto)

    def test_una_falla_se_relanza_luego_avisa_y_al_reponerse_cierra_el_aviso(self):
        with tempfile.TemporaryDirectory() as tmp:
            raiz, gh = raiz_de_prueba(tmp), mundo_sano()
            gh.c[(v.INDEP, "boletin-tfca.yml")] = [run("2026-12-11T18:12")]  # hoy no corrió ninguna de las dos
            gh.a[(v.INDEP, "tfca/ESTADO_TFCA.json")]["fecha"] = "2026-12-11"
            e = v.correr(mx("2026-12-14T18:50"), "real", {}, raiz, gh=gh)
            self.assertEqual(gh.lanzadas, [(v.INDEP, "boletin-tfca.yml")])
            self.assertEqual(e["reparaciones"]["tfca"]["clave"], "2026-12-14T18:10")
            self.assertEqual(gh.eventos, [])  # todavía no avisa: primero reintenta
            v.correr(mx("2026-12-14T19:00"), "real", {}, raiz, gh=gh)
            self.assertEqual(len(gh.lanzadas), 1)  # una sola vez por ventana
            e = v.correr(mx("2026-12-14T22:10"), "real", {}, raiz, gh=gh)  # tres horas después sigue igual
            self.assertEqual(gh.eventos, [("crear", v.TITULO_AVISO)])
            self.assertEqual(e["aviso"]["numero"], 1)
            self.assertIn("Boletín TFCA por API", gh.avisos[1]["cuerpo"])
            self.assertIn("Lo que ya intenté", gh.avisos[1]["cuerpo"])
            v.correr(mx("2026-12-14T22:20"), "real", {}, raiz, gh=gh)
            self.assertEqual(len(gh.eventos), 1)  # no repite el aviso
            gh.c[(v.INDEP, "boletin-tfca.yml")].insert(0, run("2026-12-14T22:25"))  # el relevo la corrió
            gh.a[(v.INDEP, "tfca/ESTADO_TFCA.json")]["fecha"] = "2026-12-14"
            e = v.correr(mx("2026-12-14T22:40"), "real", {}, raiz, gh=gh)
            self.assertEqual(gh.eventos[-2:], [("comentar", 1), ("cerrar", 1)])
            self.assertEqual(e["aviso"], {"numero": 0, "ids": [], "huella": ""})

    def test_en_seco_no_cambia_nada(self):
        with tempfile.TemporaryDirectory() as tmp:
            raiz, gh = raiz_de_prueba(tmp), mundo_sano()
            gh.c[(v.INDEP, "boletin-tfca.yml")] = []
            v.correr(mx("2026-12-14T18:50"), "seco", {}, raiz, gh=gh)
            self.assertEqual((gh.lanzadas, gh.eventos), ([], []))
            self.assertFalse((raiz / v.SALIDA_JSON).exists())

    def test_simulacro_relanza_una_y_abre_y_cierra_un_aviso_de_prueba_sin_guardar(self):
        with tempfile.TemporaryDirectory() as tmp:
            raiz, gh = raiz_de_prueba(tmp), mundo_sano()
            v.correr(mx("2026-12-15T09:05"), "simulacro", {}, raiz, gh=gh)  # martes 09:05: la ventana de las 08:40 «no corrió»
            self.assertEqual(gh.lanzadas, [(v.INDEP, "seguimiento-api.yml")])
            self.assertEqual(gh.eventos, [("crear", v.TITULO_SIMULACRO), ("comentar", 1), ("cerrar", 1)])
            self.assertFalse((raiz / v.SALIDA_JSON).exists())

    def test_el_latido_de_las_rutinas_se_guarda_y_se_lee_en_la_misma_vuelta(self):
        with tempfile.TemporaryDirectory() as tmp:
            raiz, gh = raiz_de_prueba(tmp), mundo_sano()
            latido = json.dumps({"rutinas": [{"nombre": "Cierre diario", "horario": "Diario 18:43", "ultima": "2026-12-14", "resultado": "fallo"}]})
            e = v.correr(mx("2026-12-14T20:30"), "real", {"RUTINAS": latido}, raiz, gh=gh)
            guardado = json.loads((raiz / v.RUTINAS_JSON).read_text(encoding="utf-8"))
            self.assertEqual(guardado["rutinas"][0]["resultado"], "fallo")
            rutinas = next(c for c in e["chequeos"] if c["id"] == "rutinas")
            self.assertEqual(rutinas["estado"], v.ATEN)

    def test_el_latido_tambien_llega_por_el_evento_del_workflow(self):
        with tempfile.TemporaryDirectory() as tmp:
            raiz, gh = raiz_de_prueba(tmp), mundo_sano()
            evento = Path(tmp) / "evento.json"
            latido = json.dumps({"rutinas": [{"nombre": "Cierre diario", "horario": "Diario 18:43", "ultima": "2026-12-14", "resultado": "ok"}]})
            evento.write_text(json.dumps({"inputs": {"rutinas": latido}}), encoding="utf-8")
            v.correr(mx("2026-12-14T20:30"), "real", {"GITHUB_EVENT_PATH": str(evento)}, raiz, gh=gh)
            guardado = json.loads((raiz / v.RUTINAS_JSON).read_text(encoding="utf-8"))
            self.assertEqual(guardado["rutinas"][0]["nombre"], "Cierre diario")

    def test_un_chequeo_que_truena_no_tumba_a_los_demas(self):
        with tempfile.TemporaryDirectory() as tmp:
            raiz, gh = raiz_de_prueba(tmp), mundo_sano()
            gh.json = lambda repo, ruta: (_ for _ in ()).throw(RuntimeError("x"))
            e = v.correr(mx("2026-12-14T20:30"), "seco", {}, raiz, gh=gh)
            self.assertGreater(e["resumen"][v.OK], 5)
            self.assertTrue(any("no pudo evaluar" in c["detalle"] for c in e["chequeos"]))


class Decisiones(unittest.TestCase):
    def setUp(self):
        self._salida = contextlib.redirect_stdout(io.StringIO())
        self._salida.__enter__()
        self.addCleanup(self._salida.__exit__, None, None, None)

    def agenda(self, *fechas):
        return {"formato": "reporte-agenda-v1", "agenda": [{"id": f"a{i}", "fecha": f, "expediente": "999/2019 (DT 1/2099)", "corto": "Zutano"}
                                                             for i, f in enumerate(fechas)]}

    def test_agenda_con_fechas_pasadas_solo_cuenta(self):
        d = v.dec_agenda(self.agenda("2026-12-10", "2026-12-12", "2027-01-19", None), mx("2026-12-14T10:00"))
        self.assertEqual((d["id"], d["desde"]), ("agenda-vencida", "2026-12-10"))
        self.assertIn("2 renglones", d["texto"])
        self.assertNotIn("999", d["texto"])
        self.assertIsNone(v.dec_agenda(self.agenda("2027-01-19"), mx("2026-12-14T10:00")))
        self.assertIsNone(v.dec_agenda({"formato": "otro"}, mx("2026-12-14T10:00")))

    def test_carga_del_panel_en_espera(self):
        self.assertEqual(v.dec_carga_panel({"fecha": "2026-12-13", "estado": "parcial"})["id"], "panel-carga")
        self.assertIsNone(v.dec_carga_panel({"fecha": "2026-12-13", "estado": "ok"}))

    def test_propuestas_viejas_sin_borradores(self):
        prs = [{"created_at": utc("2026-12-03T10:00"), "draft": False}, {"created_at": utc("2026-12-14T09:00"), "draft": False},
               {"created_at": utc("2026-12-01T10:00"), "draft": True}]
        d = v.dec_propuestas("DOF", "dof-trabajo", prs, mx("2026-12-14T10:00"))
        self.assertEqual((d["id"], d["desde"]), ("pr-dof-trabajo", "2026-12-03"))
        self.assertIn("1 propuesta", d["texto"])
        self.assertIsNone(v.dec_propuestas("DOF", "x", prs[1:], mx("2026-12-14T10:00")))

    def test_aviso_propio_que_solo_notifica_lo_nuevo_y_se_cierra(self):
        with tempfile.TemporaryDirectory() as tmp:
            raiz, gh = raiz_de_prueba(tmp), mundo_sano()
            gh.a[(v.INDEP, "reporte/datos/agenda.json")] = self.agenda("2026-12-12")
            e = v.correr(mx("2026-12-14T20:30"), "real", {}, raiz, gh=gh)
            self.assertEqual(gh.eventos, [("crear", v.TITULO_DECISIONES)])
            self.assertEqual([d["id"] for d in e["decisiones"]], ["agenda-vencida"])
            md = (raiz / v.SALIDA_MD).read_text(encoding="utf-8")
            self.assertIn("## Decisiones que esperan a Emi", md)
            for texto in (md, (raiz / v.SALIDA_JSON).read_text(encoding="utf-8"), gh.avisos[1]["cuerpo"]):
                self.assertNotIn("999/2019", texto)
                self.assertNotIn("Zutano", texto)
            v.correr(mx("2026-12-14T20:40"), "real", {}, raiz, gh=gh)
            self.assertEqual(len(gh.eventos), 1)  # sin novedades no vuelve a notificar
            gh.prs[v.DOF] = [{"created_at": utc("2026-12-03T10:00"), "draft": False}]
            v.correr(mx("2026-12-14T20:50"), "real", {}, raiz, gh=gh)
            self.assertEqual(gh.eventos[-1], ("comentar", 1))  # se sumó una: comenta y notifica
            gh.a[(v.INDEP, "reporte/datos/agenda.json")] = self.agenda("2027-01-19")
            gh.prs[v.DOF] = []
            e = v.correr(mx("2026-12-14T21:00"), "real", {}, raiz, gh=gh)
            self.assertEqual(gh.eventos[-1], ("cerrar", 1))
            self.assertEqual(e["decisiones"], [])
            self.assertFalse(gh.avisos[1]["abierto"])


if __name__ == "__main__":
    unittest.main()

"""Compatibilidad histórica y ampliación de un estudio sin consultas externas."""
from copy import deepcopy
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

import comparar
import estudio
import evaluar
import exportar_panel
import regresion


class Estudio(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.v2 = evaluar.leer(Path(__file__).with_name("ejemplo-vueltas.json"))
        cls.archivo = estudio.unir(*(estudio.historico(k) for k in estudio.MODULOS))

    def test_v1_mixto_con_ausencias_y_nulos(self):
        manual = dict(modelo="Modelo local", esfuerzo="Medio", proveedor="Prueba",
                      fecha="2026-12-17", canal="Chat", entregas=['{"X01":null}'])
        v1 = dict(formato=comparar.FORMATO, version=self.v2["version"],
                  series=[{"archivo": "6_luna_bajo"}, manual])
        original = deepcopy(v1)
        nuevo = estudio.abrir(v1)
        self.assertEqual(v1, original)
        self.assertEqual(nuevo["general"]["formato"], comparar.ACTUAL)
        self.assertEqual(estudio.revisar(nuevo)["general"], comparar.comparar(v1))
        with self.assertRaises(ValueError):
            estudio.abrir(dict(v1, version="otra"))

    def test_v2_sin_archivo_de_origen(self):
        with patch("exportar_panel.reto", side_effect=AssertionError("Lectura histórica")):
            doc = estudio.abrir(self.v2)
            self.assertEqual(doc["general"], self.v2)
            self.assertIsNone(doc["pedidos"])
            self.assertIsNone(doc["sql"])
            r = estudio.revisar(doc)["general"]
            self.assertEqual(r["sin_evaluar"], 12)
            self.assertEqual(r["diferencias"], ["X01"])
            doc["general"]["series"].clear()
            self.assertEqual(len(self.v2["series"]), 3)

    def test_equivalencia_general(self):
        archivo = exportar_panel.reto()
        ids = [{"archivo": d["carpeta"]} for grupo in archivo["modelos"].values()
               for d in grupo.values()]
        v1 = dict(formato=comparar.FORMATO, version=archivo["version"], series=ids)
        resultado = estudio.revisar(self.archivo)["general"]
        self.assertEqual(resultado, comparar.comparar(v1, archivo))
        self.assertEqual(sum(f["evaluadas"] for f in resultado["series"]), 648)
        self.assertEqual(resultado["omisiones"], 204)
        self.assertNotIn("diferencias", self.archivo)

    def test_ejemplo_unificado_y_archivos_compactos_del_navegador(self):
        doc = estudio.abrir(evaluar.leer(Path(__file__).with_name("ejemplo-estudio.json")))
        informe = estudio.revisar(doc)
        general = informe["general"]
        self.assertEqual([s["aciertos"] for s in general["series"]], [20, 22])
        self.assertEqual(len(general["diferencias"]), 6)
        self.assertEqual((len(informe["pedidos"]), len(informe["sql"])), (2, 2))
        self.assertEqual(estudio.unir(self.archivo, doc), self.archivo)
        copia = deepcopy(doc["general"]["series"])
        for s in copia:
            s["entregas"] = [json.dumps(json.loads(t), separators=(",", ":")) for t in s["entregas"]]
        self.assertEqual(estudio.unir(doc, comparar.crear(copia)), doc)
        copia[0]["entregas"] = ["{}"]
        with self.assertRaisesRegex(ValueError, "misma ejecución"):
            estudio.unir(doc, comparar.crear(copia))

    def test_pedidos_sin_controles_derivados(self):
        sistemas = exportar_panel.pedidos()["sistemas"]
        filas = estudio.revisar(self.archivo)["pedidos"]
        self.assertEqual(len(filas), 2)
        for k, fila in zip(("A", "B"), filas, strict=True):
            self.assertEqual(fila["resultado"], sistemas[k]["resumen"])
            self.assertEqual(fila["evaluadas"], 18)

    def test_los_dos_ejercicios_sql_y_sus_repeticiones(self):
        esperado = dict(regresion.resumen(regresion.BASE, regresion.construir()))
        filas = estudio.revisar(self.archivo)["sql"]
        self.assertEqual(len(filas), 9)
        for s, fila in zip(self.archivo["sql"]["series"], filas, strict=True):
            casos = esperado[s["archivo"]]["casos"]
            self.assertEqual(fila["resultado"], {k: casos[k] for k in ("P02", "Q04")})
        self.assertEqual(sum(s["vuelta"] == 2 for s in self.archivo["sql"]["series"]), 2)

    def test_ampliacion_idempotente_y_sin_dependencia_de_los_runs(self):
        antes = deepcopy(self.archivo)
        p = estudio.crear(pedidos=antes["pedidos"])
        sql = estudio.crear(sql=antes["sql"])
        with patch("exportar_panel.pedidos", side_effect=AssertionError), \
                patch("regresion.resumen", side_effect=AssertionError):
            unido = estudio.unir(self.v2, p, sql, p, self.v2)
            self.assertEqual(unido["general"], self.v2)
            self.assertEqual(unido["pedidos"], p["pedidos"])
            self.assertEqual(unido["sql"], sql["sql"])
            self.assertEqual(estudio.unir(unido, unido), unido)
        self.assertEqual(antes, self.archivo)

    def test_general_agrega_solo_la_ejecucion_nueva(self):
        a,b,c = self.v2["series"]
        doc = estudio.unir(comparar.crear([a,b]), comparar.crear([b,c]))
        self.assertEqual(doc["general"], self.v2)

    def test_conflicto_de_origen_o_respuestas(self):
        otro = deepcopy(self.v2["series"])
        otro[0]["entregas"] = ["{}"]
        with self.assertRaisesRegex(ValueError, "misma ejecución"):
            estudio.unir(self.v2, comparar.crear(otro))
        p = deepcopy(self.archivo["pedidos"])
        p["series"][0]["medidas"]["duracion_ms"] = 0
        with self.assertRaisesRegex(ValueError, "misma ejecución"):
            estudio.unir(self.archivo, estudio.crear(pedidos=p))

    def test_distinguir_sin_evaluar_y_sin_responder(self):
        p = deepcopy(self.archivo["pedidos"])
        a,b = p["series"]
        a.update(formularios={"O":"tiempo"}, entregas=[])
        b["entregas"] = ['{"O01":null}']
        sin, nulos = estudio.revisar(estudio.crear(pedidos=p))["pedidos"]
        self.assertEqual((sin["evaluadas"], sin["sin_evaluar"], sin["resultado"]), (0,18,None))
        self.assertEqual(nulos["evaluadas"], 18)
        self.assertEqual(len(nulos["ausentes"]), 17)
        self.assertNotIn("O01", nulos["ausentes"])
        self.assertEqual(nulos["resultado"]["invalidas"], 18)

    def test_sql_parcial_no_asigna_un_cero_al_fallo_de_conexion(self):
        sql = deepcopy(self.archivo["sql"])
        sql["series"] = sql["series"][:1]
        s = sql["series"][0]
        s["formularios"]["Q"] = "proveedor"
        with self.assertRaises(ValueError):  # quedan respuestas de un bloque fallido
            estudio.crear(sql=sql)
        s["entregas"] = s["entregas"][:1]
        r = estudio.revisar(estudio.crear(sql=sql))["sql"][0]
        self.assertEqual((r["evaluadas"], r["sin_evaluar"]), (1,1))
        self.assertEqual(set(r["resultado"]), {"P02"})

    def test_no_se_aceptan_puntuaciones_ni_cambios_de_protocolo(self):
        for campo in ("version", "corrector", "protocolo", "resultado"):
            with self.subTest(campo=campo), self.assertRaises(ValueError):
                estudio.crear(sql=dict(self.archivo["sql"], **{campo: "ajeno"}))
        for cambio in ({"vuelta":True}, {"aciertos":18}, {"entregas":['{"O01":1,"O01":2}']},
                       {"entregas":['{"O01":1.1}']}, {"entregas":['{"X01":1}']},
                       {"entregas":['{"O01":NaN}']}, {"entregas":['{"O01":true}']}):
            p = deepcopy(self.archivo["pedidos"])
            p["series"][0].update(cambio)
            with self.subTest(cambio=cambio), self.assertRaises(ValueError):
                estudio.crear(pedidos=p)
        with self.assertRaises(ValueError):
            estudio.crear()
        with self.assertRaises(ValueError):
            estudio.crear(pedidos=dict(p, series=[]))
        with self.assertRaises(ValueError):
            estudio.crear(pedidos=dict(p, series=[p["series"][1]] * 2))

    def test_comprueba_las_dos_huellas(self):
        doc = estudio.abrir(self.v2)
        doc["general"]["series"][0]["modelo"] = "alterado"
        with self.assertRaisesRegex(ValueError, "unificado"):
            estudio.abrir(doc)
        with self.assertRaisesRegex(ValueError, "huella"):
            estudio.crear(general=doc["general"])

    def test_guardar_reabrir_y_extraer_sin_sobrescribir(self):
        with TemporaryDirectory() as carpeta:
            destino = Path(carpeta) / "todo.json"
            general = Path(carpeta) / "general.json"
            estudio.guardar(destino, self.archivo)
            with self.assertRaises(FileExistsError):
                estudio.guardar(destino, self.v2)
            copia = estudio.abrir(evaluar.leer(destino))
            self.assertEqual(copia, self.archivo)
            estudio.guardar(general, copia["general"])
            self.assertEqual(comparar.comparar(evaluar.leer(general)),
                             estudio.revisar(copia)["general"])

    def test_sql_dos_consultas_un_mensaje(self):
        banco = regresion.construir()
        texto = regresion.cuestionario_sql(banco)
        cabecera, grupos = exportar_panel.banco_aplicado("sql", "sql-2")
        self.assertIn("dos identificadores", texto)
        for letra, bloque in banco.items():
            for codigo, caso in bloque.items():
                self.assertEqual(caso["texto"] in texto, codigo in grupos[letra])
        s = deepcopy(self.archivo["sql"]["series"][0])
        pruebas = dict(P02=[[2, 9], [4, 9], [6, 5]], Q04=[[1, 1], [6, 1], [8, 1]])
        s.update(archivo=None, modelo="Prueba", canal="Chat", entregas=[json.dumps(pruebas)])
        nuevo = estudio.crear(sql=dict(**cabecera, series=[s]))
        resultados = estudio.revisar(nuevo)["sql"][0]["resultado"]
        self.assertEqual(resultados["P02"]["pendientes"], "BF")
        self.assertEqual(resultados["P02"]["resultados_erroneos"], [6])
        self.assertTrue(resultados["Q04"]["optima"])
        with self.assertRaisesRegex(ValueError, "cuestionarios diferentes"):
            estudio.unir(nuevo, self.archivo)
        for cambios in (dict(formularios={"P":"tiempo", "Q":"recibido"}),
                        dict(entregas=['{"P02":null}', '{"Q04":null}'])):
            with self.assertRaisesRegex(ValueError, "único envío"):
                estudio.crear(sql=dict(**cabecera, series=[dict(s, **cambios)]))

    def test_sql_sin_envio_y_respuesta_omitida(self):
        cabecera, _ = exportar_panel.banco_aplicado("sql", "sql-2")
        s = deepcopy(self.archivo["sql"]["series"][0])
        s.update(archivo=None, canal="Chat", entregas=[], formularios={"P":"tiempo", "Q":"tiempo"})
        sin = dict(s, vuelta=2, entregas=['{"Q04":null}'], formularios={"P":"recibido", "Q":"recibido"})
        doc = estudio.crear(sql=dict(**cabecera, series=[s, sin]))
        fallo, recibida = estudio.revisar(doc)["sql"]
        self.assertEqual((fallo["sin_evaluar"], fallo["resultado"]), (2, None))
        self.assertEqual(recibida["ausentes"], ["P02"])
        self.assertEqual(recibida["resultado"]["Q04"]["detectados"], 0)

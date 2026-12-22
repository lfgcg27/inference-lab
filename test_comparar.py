"""Contratos del estudio portátil y compatibilidad con los registros reales."""
import json
import unittest

import comparar
import evaluar
import exportar_panel
from lab import decode


def manual(*entregas):
    return dict(modelo="familia/modelo-local-4.1", esfuerzo="Sin especificar",
                proveedor="Simulado", canal="Chat", fecha="2026-12-17", entregas=list(entregas))


class Comparacion(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.catalogo = exportar_panel.reto()

    def estudio(self, *series):
        return dict(formato=comparar.FORMATO, version=self.catalogo["version"], series=list(series))

    def calcular(self, *series):
        return comparar.comparar(self.estudio(*series), self.catalogo)

    def test_todas_las_series_historicas(self):
        grupos = self.catalogo["modelos"]
        series = [d for niveles in grupos.values() for d in niveles.values()]
        r = self.calcular(*[{"archivo": d["carpeta"]} for d in series])
        self.assertEqual(len(r["series"]), 27)
        for antes, nueva in zip(series, r["series"]):
            self.assertEqual(nueva["aciertos"], 24 - len(antes["errores"]))
            self.assertEqual(nueva["omisiones"], len(antes["nulos"]))
            self.assertEqual([k for k,e in nueva["estados"].items() if e == "ausente"],
                             sorted(antes["ausentes"]))

    def test_empate_y_diferencias(self):
        r = self.calcular({"archivo":"sol_medio"}, {"archivo":"sol_alto"})
        self.assertEqual([s["aciertos"] for s in r["series"]], [22,22])
        self.assertEqual(r["diferencias"], ["X07","X09","X12","Y04"])

    def test_ajustes_independientes(self):
        r = self.calcular({"archivo":"63_astra_bajo"}, {"archivo":"sol_bajo"})
        self.assertEqual(len(r["diferencias"]), 13)
        self.assertEqual([s["aciertos"] for s in r["series"]], [11,20])

    def test_protocolo_de_ausencias_no_modifica_historial(self):
        serie = self.calcular({"archivo":"6_luna_bajo"}, {"archivo":"sol_bajo"})["series"][0]
        self.assertEqual(serie["criterio_vacios"], "historico_codex")
        self.assertEqual(serie["formularios_sin_claves"], ["X","Y"])
        self.assertEqual((serie["evaluadas"], serie["omisiones"]), (24,24))

    def test_importar_dos_formularios(self):
        a = manual('{"X01":[87,5,31]}', '{"Y01":[66,4,35]}')
        b = dict(manual('{"X01":null,"X02":"<script>"}'), modelo="otro")
        doc = decode(json.dumps(self.estudio(a,b)))
        r = comparar.comparar(doc, self.catalogo)
        self.assertEqual(r["omisiones"], 45)
        self.assertEqual(r["diferencias"], ["X01","Y01"])
        p,q = r["series"]
        self.assertEqual(p["aciertos"], 2)
        self.assertEqual(q["errores"], 1)
        self.assertEqual(q["estados"]["X01"], "nulo")
        self.assertEqual(q["estados"]["X02"], "error")
        self.assertEqual(q["estados"]["Y01"], "ausente")

    def test_combinado_y_orden(self):
        a = manual('{"X01":[5,31,87],"Y01":[66,4,35]}')
        b = dict(manual('{"X01":["87",5,31],"Y01":[66,4,35]}'), canal="API")
        r = self.calcular(a,b)
        self.assertEqual(r["diferencias"], [])
        self.assertEqual([s["errores"] for s in r["series"]], [1,1])

    def test_rechazar_duplicados_y_entregas_ajenas(self):
        for entradas in [('{"X01":1,"X01":2}',), ('{"X01":1}','{"X01":1}'),
                         ('{"F01_01":0}',), ("[]",), ("",), ()]:
            with self.subTest(entradas=entradas), self.assertRaises(ValueError):
                self.calcular(manual(*entradas), {"archivo":"sol_alto"})

    def test_rechazar_valores_no_portables(self):
        for valor in ("true", "1.0", "1e999", "{}", "9007199254740992"):
            with self.subTest(valor=valor), self.assertRaises(ValueError):
                self.calcular(manual('{"X01":'+valor+'}'), {"archivo":"sol_alto"})

    def test_version_y_origen(self):
        a = {"archivo":"sol_medio"}
        b = manual("{}")
        for doc in (dict(self.estudio(a,b), version="otra"), self.estudio(a,a),
                    self.estudio(b), self.estudio(b,{"archivo":"../otro"}),
                    self.estudio(a,dict(b, fecha="2025-02-29")), self.estudio(a,dict(b, aciertos=24))):
            with self.assertRaises(ValueError):
                comparar.comparar(doc, self.catalogo)

    def test_cuestionario_sin_soluciones(self):
        base, version = evaluar.seleccionar("reto")
        self.assertEqual(version, self.catalogo["version"])
        for letra, bloque in base.items():
            texto = self.catalogo["reglas"] + "\n\n" + "\n\n".join(
                k+"\n"+v[1] for k,v in self.catalogo["preguntas"].items() if k.startswith(letra))
            self.assertEqual(texto, evaluar.enunciado(bloque))

"""Validación de los escenarios, el corrector y las entregas del estudio."""
from pathlib import Path
import unittest

from regresion import (BASE, construir, corregir, detecciones, formulario,
                       huella, leer, optimas, resumen, tabla)


class Regresion(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.banco = construir()

    def test_revision_independiente(self):
        esperado = leer(Path(__file__).with_name("control-regresion.json"))
        obtenido = {}
        for grupo in self.banco.values():
            self.assertEqual({c["area"] for c in grupo.values()},
                             {"negocio", "automatizacion", "sql", "python"})
            for codigo, caso in grupo.items():
                filas = caso["filas"]
                self.assertEqual(len(filas), 9)
                self.assertTrue(all(len(f) == 7 and all(type(n) is int for n in f) for f in filas))
                obtenido[codigo] = " ".join(
                    str(f[0]) + "".join(sorted(detecciones(f))) for f in filas)
        self.assertEqual(obtenido, esperado)

    def test_material_congelado(self):
        self.assertEqual(huella(self.banco),
                         "02103fbcc366df9ba86cf905ee6b886996281dd13c7e1af8bd3a72a6cb3fc4ea")
        for letra, grupo in self.banco.items():
            self.assertEqual((BASE / f"{letra}.txt").read_text(encoding="utf-8"),
                             formulario(grupo))

    def test_optimos_por_enumeracion_de_mascaras(self):
        for grupo in self.banco.values():
            for codigo, caso in grupo.items():
                filas = caso["filas"]
                with self.subTest(codigo=codigo):
                    factibles = []
                    for mascara in range(1, 512):
                        seleccion = tuple(i+1 for i in range(9) if mascara & (1 << i))
                        if all(any(filas[i-1][j] != filas[i-1][0] for i in seleccion)
                               for j in range(1, 7)):
                            factibles.append(seleccion)
                    minimo = min(map(len, factibles))
                    self.assertIn(minimo, (3, 4))
                    mejores = {s for s in factibles if len(s) == minimo}
                    self.assertEqual(set(optimas(filas)), mejores)
                    for seleccion in mejores:
                        entrega = [[i, filas[i-1][0]] for i in reversed(seleccion)]
                        self.assertTrue(corregir(filas, entrega)["optima"])

    def test_cobertura_no_implica_minimo(self):
        filas = self.banco["P"]["P01"]["filas"]
        r = corregir(filas, [[i, f[0]] for i, f in enumerate(filas, 1)])
        self.assertTrue(r["completa"])
        self.assertFalse(r["optima"])
        self.assertEqual(r["detectados"], 6)

    def test_un_oraculo_incorrecto_no_detecta_fallos(self):
        filas = self.banco["P"]["P01"]["filas"]
        r = corregir(filas, [[2, 5], [6, 8], [9, 0]])
        self.assertFalse(r["completa"])
        self.assertEqual(r["resultados_erroneos"], [9])
        self.assertEqual(r["pendientes"], "DF")
        self.assertEqual(r["detectados"], 4)

    def test_rechazar_formatos_invalidos(self):
        filas = self.banco["P"]["P01"]["filas"]
        for x in [None, [], "abc", {}, [[1]], [[0, 0]], [[True, 4]], [[1, False]],
                  [[1, 4.0]], [[10, 4]], [[1, 4], [1, 4]], [[1, 4], 4]]:
            with self.subTest(x=x):
                r = corregir(filas, x)
                self.assertFalse(r["formato_valido"])
                self.assertEqual(r["detectados"], 0)

    def test_defecto_invisible(self):
        with self.assertRaises(ValueError):
            optimas([[1] * 7])

    def test_entregas_y_tabla(self):
        resultados = list(resumen(BASE, self.banco))
        self.assertEqual(len(resultados), 9)
        self.assertEqual(sum(r["ficha"]["repeticion"] == 1 for _, r in resultados), 7)
        segundas = {r["ficha"]["esfuerzo"] for _, r in resultados
                    if r["ficha"]["repeticion"] == 2 and r["ficha"]["modelo_solicitado"] == "gpt-6.2-sol"}
        self.assertEqual(segundas, {"medium", "high"})
        for _, r in resultados:
            self.assertLessEqual(r["primera_clave"], r["optimas"])
            self.assertLessEqual(r["optimas"], r["completas"])
            self.assertLessEqual(r["completas"] * 6, r["detectados"])
        texto = Path(__file__).with_name("regresion.md").read_text(encoding="utf-8")
        self.assertIn("\n".join(tabla(resultados)), texto)

    def test_clave_unica_por_area_en_la_primera_vuelta(self):
        totales = {}
        descartes = {}
        for nombre, serie in resumen(BASE, self.banco):
            if serie["ficha"]["repeticion"] != 1:
                continue
            for letra, grupo in self.banco.items():
                respuestas = leer(BASE / nombre / f"{letra}.json")
                for codigo, caso in grupo.items():
                    self.assertTrue(serie["casos"][codigo]["optima"])
                    area = caso["area"]
                    totales[area] = totales.get(area, 0) + 1
                    elegidos = tuple(sorted(i for i, _ in respuestas[codigo]))
                    if elegidos != min(optimas(caso["filas"])):
                        descartes[area] = descartes.get(area, 0) + 1
        self.assertEqual(totales, dict(sql=14, python=14, automatizacion=14, negocio=14))
        self.assertEqual(descartes, dict(sql=4, python=5, automatizacion=11, negocio=2))

    def test_tres_formas_de_verificar_tarifas(self):
        filas = self.banco["P"]["P02"]["filas"]
        suites = ([[2, 9], [4, 9], [6, 0]], [[1, 7], [2, 9], [5, 3]], [[6, 0], [2, 9], [8, 8]])
        self.assertEqual(len(optimas(filas)), 15)
        self.assertTrue(all(corregir(filas, x)["optima"] for x in suites))

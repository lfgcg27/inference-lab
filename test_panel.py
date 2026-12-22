"""Coherencia de la demostración local con los datos que la originan."""
import unittest

import exportar_panel as panel
import regresion


class Panel(unittest.TestCase):
    def test_exportacion_reproducible(self):
        self.assertEqual(panel.DESTINO.read_text(encoding="utf-8"), panel.generar())

    def test_archivo_aplicado(self):
        import json
        import estudio
        datos = json.loads(panel.generar().removeprefix("const estudio = ").strip().removesuffix(";"))
        catalogo = datos["reto"]["modelos"]
        for nombre, cantidad in [("pedidos", 2), ("sql", 7)]:
            filas = datos["historicos"][nombre]
            self.assertEqual(len(filas), cantidad)
            self.assertEqual(len({(f["modelo"], f["esfuerzo"]) for f in filas}), cantidad)
            for fila in filas:
                self.assertEqual(fila["vuelta"], 1)
                self.assertIn(fila["esfuerzo"], catalogo[fila["modelo"]])
            cabecera, _ = panel.banco_aplicado(nombre)
            resultados = estudio.evaluar_modulo(nombre, dict(**cabecera, series=filas))
            if nombre == "sql":
                self.assertTrue(all(c["detectados"] == 6 for r in resultados for c in r["resultado"].values()))
            else:
                self.assertEqual([r["resultado"]["correctas"] for r in resultados], [10, 10])

    def test_reto(self):
        datos = panel.reto()
        ids = set(datos["preguntas"])
        self.assertEqual(len(ids), 24)
        self.assertEqual(len(datos["modelos"]), 9)
        for modelo, serie in datos["modelos"].items():
            self.assertEqual(list(serie), ["Bajo", "Medio", "Alto"])
            for nivel, s in serie.items():
                with self.subTest(modelo=modelo, nivel=nivel):
                    self.assertEqual(s["respuestas"].keys(), ids)
                    self.assertLessEqual(set(s["ausentes"]), set(s["nulos"]))
                    self.assertLessEqual(set(s["nulos"]), set(s["errores"]))
                    self.assertLessEqual(set(s["errores"]), ids)

    def test_caso_interactivo(self):
        datos = panel.laboratorio()
        self.assertEqual((datos["minimo"], datos["opciones"]), (3, 15))
        self.assertEqual((datos["validas"], datos["unica"]), (56, 34))
        self.assertEqual(len(datos["ejemplos"]), 3)
        for seleccion in datos["ejemplos"].values():
            self.assertTrue(regresion.corregir(datos["filas"], seleccion)["optima"])
        cambio = [[2,9],[4,9],[6,5]]
        resultado = regresion.corregir(datos["filas"], cambio)
        self.assertEqual((resultado["detectados"], resultado["pendientes"]), (4, "BF"))

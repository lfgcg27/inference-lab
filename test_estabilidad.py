"""Comparaciones emparejadas sobre estudios ya guardados."""
import json
import unittest

import comparar
import estabilidad
import evaluar
from test_ejecuciones import intento


def par(vuelta, errores_a=(), errores_b=(), **cambios):
    preguntas = comparar.banco_local()["preguntas"]

    def serie(modelo, fallos):
        respuestas = {k: "fallo" if k in fallos else p[2] for k, p in preguntas.items()}
        return intento(vuelta, modelo=modelo, entregas=[json.dumps(respuestas)], **cambios)

    series = [serie("A", errores_a), serie("B", errores_b)]
    return comparar.crear(series if vuelta == 1 else series[::-1])


class Estabilidad(unittest.TestCase):
    def test_textos_inertes_en_html(self):
        serie = intento(modelo="</script><script>prueba()</script>")
        html = estabilidad.html_local(comparar.crear([serie, intento(2)]))
        self.assertNotIn("<script>prueba()", html)
        self.assertIn(r"\u003c/script>", html)
        self.assertNotIn('src="panel/', html)
        self.assertNotIn('href="panel/', html)
        for nombre in ("index.html", "explorar.html", "parse-or-pause.html"):
            self.assertNotIn(f'href="{nombre}', html)

    def test_saldo_distinto_de_estabilidad(self):
        r = estabilidad.analizar(par(1, ["X01", "Y02"], ["X01"]),
                                 par(2, ["X03", "Y02"], ["X03"]))
        a, b = r["estabilidad"]
        self.assertEqual(a["gana"], ["X01"])
        self.assertEqual(a["pierde"], ["X03"])
        self.assertEqual(a["errores_repetidos"], ["Y02"])
        self.assertEqual(b["gana"], ["X01"])
        self.assertEqual([v["saldo"] for v in r["comparaciones"]], [1, 1])
        self.assertIsNone(r["ventaja"])  # El formulario X está empatado.
        self.assertIn("22 de 24", estabilidad.informe(r))

    def test_orden_declarado_y_fechas(self):
        def con_fechas(vuelta, fechas):
            filas = par(vuelta, ["X01", "Y02"])["series"]
            return comparar.crear([dict(f, fecha="2026-12-" + dia) for f, dia in zip(filas, fechas)])

        for dias, contradiccion in [
            (["16","16","16","16"], False),
            (["16","17","18","19"], False),
            (["18","17","16","16"], True),
            (["16","18","17","19"], True),
            (["16","17","19","18"], True),
        ]:
            with self.subTest(dias=dias):
                r = estabilidad.analizar(con_fechas(1, dias[:2]), con_fechas(2, dias[2:]))
                texto = estabilidad.informe(r)
                self.assertIn("Orden declarado en los archivos", texto)
                self.assertIn("No se verificó la secuencia", texto)
                self.assertEqual("Las fechas contradicen" in texto, contradiccion)
                self.assertEqual([v["saldo"] for v in r["comparaciones"]], [2, 2])

    def test_una_familia_no_basta(self):
        fallos = ["X01", "Y01"]
        r = estabilidad.analizar(par(1, fallos), par(2, fallos))
        self.assertIsNone(r["ventaja"])
        self.assertEqual(r["comparaciones"][0]["sin_familia"]["01"], 0)

    def test_ventaja_en_ambos_sentidos(self):
        fallos = ["X01", "Y02"]
        for a, b, esperado in [(fallos, [], "B"), ([], fallos, "A")]:
            r = estabilidad.analizar(par(1, a, b), par(2, a, b))
            self.assertEqual(r["ventaja"], esperado)
            self.assertEqual(r["comparaciones"][1]["solo_a"], b)
            self.assertEqual(r["comparaciones"][1]["solo_b"], a)
        r = estabilidad.analizar(par(1, fallos), par(2, [], fallos))
        self.assertIsNone(r["ventaja"])

    def test_sin_formulario_no_hay_conclusion(self):
        doc = par(2, ["X01", "Y02"])
        doc["series"][1].update(formularios=dict(X="recibido", Y="tiempo"), entregas=["{}"])
        r = estabilidad.analizar(par(1, ["X01", "Y02"]), comparar.crear(doc["series"]))
        self.assertFalse(r["completos"])
        self.assertIsNone(r["ventaja"])
        self.assertEqual(r["comparaciones"][1]["pares"], 12)
        self.assertEqual(r["estabilidad"][0]["pares"], 12)
        self.assertFalse(r["estabilidad"][0]["errores_repetidos"])
        self.assertIn("Comparación incompleta", estabilidad.informe(r))

    def test_rechazar_mezcla_reordenacion_y_cambios(self):
        primero, segundo = par(1), par(2)
        mal = dict(segundo, sha256="modificado")
        for doc in (primero, mal, par(2, canal="Otro"), par(2, esfuerzo="Otro"),
                    comparar.crear(segundo["series"][::-1]), par(2, captura="chatgpt")):
            with self.assertRaises(ValueError):
                estabilidad.analizar(primero, doc)

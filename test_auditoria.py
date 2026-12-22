"""Incidencias reproducidas sobre datos locales o copias temporales."""
from collections import Counter
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

import evaluar
import matriz
import regresion
from casos.pruebas_sql import _tarifas
from lab import decode

RAIZ = Path(__file__).parent
RETO = RAIZ / "ensayos" / "reto"


class Auditoria(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.reto = evaluar.seleccionar("reto")
        cls.reg = regresion.construir()

    def copia(self, fuente):
        temporal = tempfile.TemporaryDirectory()
        self.addCleanup(temporal.cleanup)
        return shutil.copytree(fuente, Path(temporal.name) / fuente.name)

    def test_normalizacion_contradictoria(self):
        ruta = self.copia(RETO / "56_luna_alto")
        archivo = ruta / "X.json"
        datos = evaluar.leer(archivo)
        datos["X02"] = self.reto[0]["X"]["X02"]["respuesta"]
        archivo.write_text(json.dumps(datos), encoding="utf-8")
        for funcion, argumento in (
            (evaluar.puntuar, ruta),
            (evaluar.comparar, [ruta, RETO / "sol_alto"]),
            (evaluar.resumir, ruta.parent),
        ):
            with self.subTest(funcion=funcion.__name__), self.assertRaisesRegex(ValueError, "altera"):
                funcion(argumento, *self.reto)
        with self.assertRaisesRegex(ValueError, "altera"):
            matriz.cargar(ruta.parent)

    def test_original_ausente_o_alterado(self):
        ruta = self.copia(RETO / "56_luna_alto")
        r = evaluar.puntuar(ruta, *self.reto)
        self.assertEqual((r["aciertos"], r["estricto"]), (8, 5))
        original = ruta / "X.original.json"
        original.rename(ruta / "apartado.json")
        with self.assertRaisesRegex(ValueError, "registro de originales"):
            evaluar.puntuar(ruta, *self.reto)
        original.write_text("{}", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "huella"):
            evaluar.puntuar(ruta, *self.reto)

    def test_ausencia_no_puntua_como_null_correcto(self):
        carpeta = self.copia(RETO / "sol_alto")
        b = {"X": {"ID": {"respuesta": None, "pregunta": "Ejemplo", "area": "a", "nivel": "n"}}}
        (carpeta / "X.txt").write_text(evaluar.enunciado(b["X"]) + "\n", encoding="utf-8")
        (carpeta / "X.json").write_text('{"ID":null}', encoding="utf-8")
        version = evaluar.leer(carpeta / "ficha.json")["version"]
        self.assertEqual(evaluar.puntuar(carpeta, b, version)["aciertos"], 1)
        (carpeta / "X.original.json").write_text("{}", encoding="utf-8")
        self.assertEqual(evaluar.puntuar(carpeta, b, version)["aciertos"], 0)

    def test_no_comparar_una_carpeta_consigo_misma(self):
        with self.assertRaisesRegex(ValueError, "distintas"):
            evaluar.comparar([RETO / "sol_alto"] * 2, *self.reto)

    def test_claves_ausentes_en_regresion(self):
        ruta = self.copia(regresion.BASE / "sol_alto_01")
        (ruta / "P.json").write_text('{"P01":null}', encoding="utf-8")
        r = regresion.puntuar(ruta, self.reg)
        self.assertEqual(r["ausentes"], ["P02", "P03", "P04"])
        self.assertEqual(r["optimas"], 4)

    def test_orden_canonico(self):
        for funcion, bloque in ((regresion.formulario, self.reg["P"]),
                                (evaluar.enunciado, self.reto[0]["X"])):
            self.assertEqual(funcion(bloque), funcion(dict(reversed(bloque.items()))))

    def test_salida_redirigida(self):
        for script, opciones, referencia in (
            ("regresion.py", [], regresion.BASE / "P.txt"),
            ("evaluar.py", ["reto"], RETO / "sol_alto" / "X.txt"),
        ):
            with self.subTest(script=script):
                r = subprocess.run(
                    [sys.executable, "-B", "-S", str(RAIZ / script), *opciones,
                     "--formulario", referencia.stem],
                    capture_output=True, check=True, encoding="utf-8",
                    env=dict(os.environ, PYTHONIOENCODING="cp1252"),
                )
                self.assertEqual(r.stdout, referencia.read_text(encoding="utf-8"))

    def test_cuota_negativa(self):
        _, filas = _tarifas([[(1, 1, None, 1, -2)]])
        self.assertEqual(filas[0][-1], -2)

    def test_desbordamiento_json(self):
        with self.assertRaises(ValueError):
            decode('{"tiempo": 1e500}')

    def test_sensibilidad_a_la_clave_unica(self):
        rutas = [p for p in regresion.BASE.iterdir() if p.is_dir()
                 and evaluar.leer(p / "ficha.json")["repeticion"] == 1]
        inferior = superior = primera = 0
        for letra, grupo in self.reg.items():
            respuestas = [evaluar.leer(p / f"{letra}.json") for p in rutas]
            for k, caso in grupo.items():
                votos = Counter(tuple(sorted(i for i, _ in r[k])) for r in respuestas
                                if regresion.corregir(caso["filas"], r[k])["optima"])
                frecuencias = [votos[s] for s in regresion.optimas(caso["filas"])]
                inferior += min(frecuencias)
                superior += max(frecuencias)
                primera += frecuencias[0]
        self.assertEqual((inferior, primera, superior), (10, 34, 40))

    def test_sensibilidad_a_interrupciones(self):
        datos = matriz.cargar(RETO)
        r = matriz.contraste(datos)
        reintento = datos["gpt-6-sol"]["high"]["aciertos"]
        self.assertEqual((r["final"], r["final"] - reintento, r["inicial"]), (148, 134, 119))
        astra = datos["gpt-6.3-astra"]
        for area, par in [("planificacion", (4, 4)), ("razonamiento", (1, 3)),
                          ("extraccion", (2, 4)), ("instrucciones", (4, 3))]:
            self.assertEqual(tuple(astra[e]["areas"][area]["aciertos"]
                                   for e in ("medium", "high")), par)

    def test_estabilidad_sol(self):
        totales = Counter()
        for modo in ("reto", "decisiones"):
            filas = evaluar.resumir(RAIZ / "ensayos" / modo, *evaluar.seleccionar(modo))
            for r in filas:
                if r["modelo_solicitado"] == "gpt-6.2-sol" and r["esfuerzo"] in ("medium", "high"):
                    self.assertEqual(r["repeticiones"], [1, 2])
                    self.assertFalse(r["fallos_en_todos"])
                    for vuelta in (0, 1):
                        totales[r["esfuerzo"], vuelta] += sum(
                            aciertos[vuelta] for aciertos in r["por_formulario"].values())
        self.assertEqual(totales, {("medium", 0): 45, ("high", 0): 45,
                                   ("medium", 1): 43, ("high", 1): 48})

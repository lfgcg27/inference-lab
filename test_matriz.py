"""Integridad del estudio común de 27 configuraciones."""
import json
import shutil
import tempfile
import unittest
from pathlib import Path

from matriz import AREAS, ESFUERZOS, contraste, cargar, desglose, matriz

RAIZ = Path(__file__).parent
BASE = RAIZ / "ensayos" / "reto"


class Matriz(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.series = cargar(BASE)

    def test_comparacion_comun(self):
        self.assertEqual(len(self.series), 9)
        for modelo, serie in self.series.items():
            with self.subTest(modelo=modelo):
                self.assertEqual(set(serie), set(ESFUERZOS))
                for r in serie.values():
                    self.assertEqual(r["ficha"]["repeticion"], 1)
                    self.assertEqual(r["total"], 24)
                    self.assertEqual(sum(r["por_formulario"].values()), r["aciertos"])
                    self.assertEqual(set(r["areas"]), set(AREAS))
                    self.assertEqual(sum(a["aciertos"] for a in r["areas"].values()), r["aciertos"])
                    self.assertLessEqual(len(r["nulos_incorrectos"]), 24-r["aciertos"])

    def test_no_mezclar_repeticiones(self):
        primero = self.series["gpt-6.2-sol"]["high"]
        segundo = cargar(BASE, 2)["gpt-6.2-sol"]["high"]
        self.assertEqual((primero["aciertos"], segundo["aciertos"]), (22, 24))

    def test_rechazar_incompletos_y_duplicados(self):
        with tempfile.TemporaryDirectory() as carpeta:
            destino = Path(carpeta)
            shutil.copytree(BASE / "sol_medio", destino / "ejemplo")
            with self.assertRaisesRegex(ValueError, "tres esfuerzos"):
                list(matriz(cargar(destino)))
            shutil.copytree(BASE / "sol_medio", destino / "duplicado")
            with self.assertRaisesRegex(ValueError, "dos registros"):
                cargar(destino)

    def test_tablas_del_informe(self):
        texto = (RAIZ / "ronda.md").read_text(encoding="utf-8")
        for tabla in (matriz, desglose):
            self.assertIn("\n".join(tabla(self.series)), texto)

    def test_omision_de_claves(self):
        r = self.series["gpt-5.6-luna"]["high"]
        self.assertEqual(r["ausentes"], ["X01", "X06", "X07"])
        self.assertEqual(r["estricto"], r["por_formulario"]["Y"])
        self.assertEqual(r["aciertos"], 8)
        self.assertEqual(len(r["nulos_incorrectos"]), 5)

    def test_contraste_en_pares_contestados(self):
        r = contraste(self.series)
        self.assertEqual((r["inicial"], r["final"]), (119, 148))
        self.assertEqual((r["pares_contestados"], r["inicial_comun"], r["final_comun"]),
                         (149, 119, 132))
        self.assertEqual((r["diferencia_comun"], r["diferencia_cobertura"]), (13, 16))

    def test_panel(self):
        """Contrasta las 648 posiciones de la vista actual con la primera vuelta."""
        js = (RAIZ / "panel" / "datos.js").read_text(encoding="utf-8")
        datos = json.loads(js.removeprefix("const estudio = ").strip().removesuffix(";"))
        modelos = datos["reto"]["modelos"]
        self.assertEqual(len(modelos), len(self.series))
        niveles = {"low": "Bajo", "medium": "Medio", "high": "Alto"}
        for modelo, serie in self.series.items():
            _, numero, nombre = modelo.split("-")
            vista = modelos[f"GPT-{numero} {nombre.title()}"]
            self.assertEqual(set(vista), set(niveles.values()))
            for esfuerzo, nivel in niveles.items():
                with self.subTest(modelo=modelo, nivel=nivel):
                    origen, panel = serie[esfuerzo], vista[nivel]
                    self.assertEqual(panel["carpeta"], Path(origen["carpeta"]).name)
                    self.assertEqual(panel["errores"], origen["errores"])
                    self.assertEqual(panel["ausentes"], origen["ausentes"])
                    self.assertEqual(panel["nulos"], origen["nulos_incorrectos"])
                    self.assertEqual(panel["respuestas"].keys(), datos["reto"]["preguntas"].keys())

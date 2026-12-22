"""Rutas de la demostración y procedencia de las dos vueltas del ejemplo."""
import unittest
from html.parser import HTMLParser

import exportar_panel as panel


class Pagina(HTMLParser):
    def __init__(self, nombre):
        super().__init__()
        self.enlaces = set()
        self.vistas = set()
        self.menus = 0
        self.puntos = set()
        self.feed((panel.RAIZ / nombre).read_text(encoding="utf-8"))
        self.close()

    def handle_starttag(self, tag, attrs):
        campos = dict(attrs)
        if "menuLink" in campos.get("class", "").split():
            self.menus += 1
        if "data-vista" in campos:
            self.vistas.add(campos["data-vista"])
        if "place" in campos.get("class", "").split():
            self.puntos.add(campos["href"])
        for campo in ("href", "src"):
            if campo in campos:
                self.enlaces.add(campos[campo])


class Portada(unittest.TestCase):
    def test_recorrido_sin_servidor(self):
        portada = Pagina("index.html")
        self.assertEqual(portada.vistas, {"bienvenida", "servicios", "inicio", "ejemplo", "reserva", "factura"})
        self.assertTrue({"#ejemplo", "#reserva", "#factura", "#servicios", "#menu"} <= portada.enlaces)
        self.assertEqual(portada.puntos, {
            "explorar.html#empate", "comparar.html",
            "parse-or-pause.html", "explorar.html#laboratorio",
        })
        for nombre in ("explorar.html", "comparar.html", "parse-or-pause.html"):
            pagina = Pagina(nombre)
            self.assertIn("index.html", pagina.enlaces)
            self.assertGreaterEqual(pagina.menus, max(1, len(pagina.vistas)))
            for enlace in portada.enlaces | pagina.enlaces:
                ruta, _, vista = enlace.partition("#")
                if ruta:
                    with self.subTest(enlace=enlace):
                        self.assertTrue((panel.RAIZ / ruta).is_file())
                        if vista:
                            self.assertIn(vista, Pagina(ruta).vistas)

    def test_ejemplo_de_sol(self):
        datos = panel.reto()
        primera = datos["modelos"]["GPT-6.2 Sol"]
        segunda = datos["repeticion_sol"]
        for serie, nivel, origen, errores in (
            (primera, "Medio", "sol_medio", {"X07", "X12"}),
            (primera, "Alto", "sol_alto", {"X09", "Y04"}),
            (segunda, "Medio", "sol_medio_02", {"X01", "X03", "Y01", "Y08"}),
            (segunda, "Alto", "sol_alto_02", set()),
        ):
            with self.subTest(origen=origen):
                caso = serie[nivel]
                self.assertEqual(caso["carpeta"], origen)
                self.assertEqual(caso["respuestas"].keys(), datos["preguntas"].keys())
                self.assertEqual(set(caso["errores"]), errores)
                self.assertFalse(caso["ausentes"])

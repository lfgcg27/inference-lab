import json
import unittest
import exportar_avanzado as archivo


class ArchivoAvanzado(unittest.TestCase):
    def test_recalculo_integral(self):
        codigo = archivo.construir()
        self.assertEqual(codigo, archivo.SALIDA.read_text("utf8"))
        datos = json.loads(codigo.split(" = ", 1)[1].rstrip(";\n"))
        perfiles = datos["perfiles"]
        self.assertEqual(len(perfiles), 6)
        self.assertEqual(len({n["id"] for p in perfiles.values() for n in p.values()}), 12)
        self.assertEqual(perfiles["luna_alto"]["pedidos"]["resultado"]["criticas"], ["P12"])
        self.assertEqual(perfiles["luna_alto"]["sql"]["estados"]["I4"], "abstencion")
        self.assertEqual(perfiles["63_astra_medio"]["sql"]["resultado"]["prueba"]["pares_separados"], 230)
        self.assertEqual(perfiles["astra_alto"]["sql"]["resultado"]["prueba"]["pares_separados"], 231)

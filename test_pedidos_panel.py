"""Consistencia entre el caso interactivo, la regla y las entregas del piloto."""
from copy import deepcopy
import unittest

import estudio
import exportar_panel as panel
import lab


class PedidosPanel(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.piloto = panel.pedidos()
        cls.sistemas = cls.piloto["sistemas"]

    def test_archivo_y_acceso(self):
        self.assertEqual(panel.PILOTO.read_text(encoding="utf-8"), panel.generar_piloto())
        for nombre in ("parse-or-pause.html", "panel/pedidos.js", "panel/pedidos.css",
                       "panel/piloto.js", "panel/pedidos-estudio.js"):
            self.assertTrue((panel.RAIZ / nombre).is_file())
        for nombre in ("comparar.html", "explorar.html", "index.html"):
            self.assertIn('href="parse-or-pause.html"', (panel.RAIZ / nombre).read_text("utf-8"))

    def test_mismos_casos_y_cifras_que_en_python(self):
        originales = lab.evaluate([panel.RAIZ / "runs" / f for f in ("A.json", "B.json")])
        self.assertEqual(set(self.piloto["mensajes"]), {f"O{i:02}" for i in range(1,19)})
        self.assertEqual(self.sistemas["regla"]["resumen"], originales["regla"])
        for nombre in ("A","B"):
            self.assertEqual(self.sistemas[nombre]["resumen"], originales["series"][nombre]["pedidos"])
        for datos in self.sistemas.values():
            estados = list(datos["estados"].values())
            r = datos["resumen"]
            self.assertEqual(len(estados), 18)
            self.assertEqual(estados.count("correcta"), r["correctas"])
            self.assertEqual(estados.count("critica"), r["criticas"])
            self.assertEqual(estados.count("evitable"), r["evitables"])
            self.assertEqual(estados.count("revision")+r["evitables"], r["revisiones"])
            self.assertEqual(r["correctas"]+r["criticas"]+r["revisiones"], 18)

    def test_simulacion_conserva_datos_sin_cambiar_el_original(self):
        base = self.sistemas["B"]["respuestas"]
        sim = self.sistemas["campos"]
        for k, valor in sim["respuestas"].items():
            self.assertEqual(valor[:3], base[k][:3])
        self.assertEqual([k for k, v in sim["estados"].items() if v=="critica"], ["O06","O09","O10"])
        self.assertEqual(sim["resumen"]["riesgo"], 3/13)
        self.assertEqual(base["O06"][3], "revisar")
        self.assertEqual(sim["respuestas"]["O06"][3], "aceptar")

    def test_falta_un_campo_o_formato(self):
        for valor in (None, [], ["X", True, 500, "aceptar"], [None, 2, 500, "aceptar"],
                      ["X", None, 500, "aceptar"], ["X", 2, None, "aceptar"]):
            self.assertEqual(panel.solo_campos(valor)[3], "revisar")

    def test_revision_evitable_y_necesaria(self):
        estados = self.sistemas["regla"]["estados"]
        self.assertEqual([k for k,v in estados.items() if v=="evitable"], ["O02","O07","O08","O14","O18"])
        self.assertEqual(estados["O03"], "revision")
        self.assertEqual(estados["O01"], "correcta")

    def test_pedidos_18_versionado_sin_cambiar_el_piloto(self):
        grupos, referencias, _ = lab.load_study()
        cuestionario = panel.cuestionario_pedidos(grupos)
        mensajes = lab.decode(cuestionario.split("\n\n", 1)[1])
        self.assertEqual(mensajes, grupos["pedidos"])
        historico = estudio.historico("pedidos")
        cabecera, _ = panel.banco_aplicado("pedidos", "pedidos-18")
        self.assertNotEqual(cabecera["version"], historico["pedidos"]["version"])
        serie = deepcopy(historico["pedidos"]["series"][0])
        serie.update(archivo=None, modelo="Prueba local", canal="Chat",
                     entregas=['{"O06":["C30",5,900,"aceptar"]}'])
        propio = estudio.crear(pedidos=dict(**cabecera, series=[serie]))
        fila = estudio.revisar(propio)["pedidos"][0]
        self.assertEqual((fila["evaluadas"], fila["resultado"]["criticas"]), (18, 1))
        self.assertEqual(len(fila["ausentes"]), len(referencias.keys() & mensajes.keys()) - 1)
        with self.assertRaisesRegex(ValueError, "cuestionarios diferentes"):
            estudio.unir(propio, historico)
        self.assertEqual(estudio.unir(propio, propio), propio)

"""Comprobaciones locales para el historial v2. Ninguna llamada a proveedores."""
import copy
import json
from pathlib import Path
import unittest
from unittest.mock import patch

import comparar
import exportar_panel
from lab import decode


def intento(vuelta=1, **cambios):
    serie = dict(proveedor="Local", modelo="Ejemplo", esfuerzo="Medio", canal="Simulado",
                 archivo=None, fecha="2026-12-17", vuelta=vuelta,
                 formularios=dict(X="recibido", Y="recibido"),
                 medidas=dict.fromkeys(comparar.MEDIDAS),
                 entregas=['{"X01":[87,5,31],"Y01":[66,4,35]}'])
    return {**serie, **cambios}


def calcular(*series):
    doc = comparar.crear(list(series))
    return comparar.comparar(decode(json.dumps(doc, ensure_ascii=False)))


class Historial(unittest.TestCase):
    def test_ejemplo_publico(self):
        ruta = Path(__file__).with_name("ejemplo-vueltas.json")
        doc = decode(ruta.read_text(encoding="utf-8"))
        r = comparar.comparar(doc)
        self.assertEqual(r["sin_evaluar"], 12)
        self.assertEqual(r["diferencias"], ["X01"])
        self.assertEqual([s["evaluadas"] for s in r["series"]], [24, 12, 24])

    def test_repetir_mismo_dia(self):
        r = calcular(intento(), intento(2, entregas=['{"X01":null,"Y01":[66,4,35]}']))
        self.assertEqual(r["diferencias"], ["X01"])
        self.assertEqual([s["vuelta"] for s in r["series"]], [1, 2])
        self.assertEqual([s["aciertos"] for s in r["series"]], [2, 1])
        with self.assertRaisesRegex(ValueError, "duplicada"):
            calcular(intento(), intento())

    def test_fallo_parcial(self):
        for estado in ("proveedor", "tiempo", "formato"):
            parcial = intento(2, formularios=dict(X=estado, Y="recibido"),
                              entregas=['{"Y01":42,"Y02":null}'])
            r = calcular(intento(), parcial)
            f = r["series"][1]
            self.assertEqual(r["diferencias"], ["Y01"])
            self.assertEqual(r["sin_evaluar"], 12)
            self.assertEqual((f["evaluadas"], f["aciertos"], f["errores"], f["omisiones"]),
                             (12, 0, 1, 11))
            self.assertEqual(f["estados"]["X01"], "sin_evaluar")
            self.assertEqual(f["estados"]["Y02"], "nulo")
            self.assertEqual(f["estados"]["Y03"], "ausente")

    def test_fallo_total_y_entrega_vacia(self):
        fallo = intento(2, formularios=dict(X="tiempo", Y="proveedor"), entregas=[])
        r = calcular(intento(entregas=["{}"]), fallo)
        self.assertEqual([s["evaluadas"] for s in r["series"]], [24, 0])
        self.assertEqual([s["omisiones"] for s in r["series"]], [24, 0])
        self.assertFalse(r["diferencias"])
        r = calcular(fallo, dict(fallo, vuelta=3))
        self.assertEqual((r["sin_evaluar"], r["omisiones"]), (48, 0))

    def test_mismos_casos_con_tercera_ejecucion_fallida(self):
        fallo = intento(3, formularios=dict(X="tiempo", Y="tiempo"), entregas=[])
        r = calcular(intento(), intento(2, entregas=["{}"]), fallo)
        self.assertEqual(r["diferencias"], ["X01", "Y01"])

    def test_no_inventar_consumo(self):
        medidas = dict(duracion_ms=1200, tokens_entrada=100, tokens_salida=0, coste_usd="0.00120")
        a, b = calcular(intento(), intento(2, medidas=medidas))["series"]
        self.assertTrue(all(v is None for v in a["medidas"].values()))
        self.assertEqual(b["medidas"], medidas)

    def test_metadatos_incoherentes(self):
        for cambios in [dict(vuelta=v) for v in [True, 0, -1, 1.5, 2**53]] + [
            dict(formularios=dict(X="tiempo", Y="recibido")),
            dict(formularios=dict(X="proveedor", Y="tiempo")),
            dict(formularios=dict(X="error", Y="recibido")),
            dict(formularios=dict(X="recibido")), dict(archivo="falso"),
            dict(entregas=[]), dict(aciertos=24), dict(medidas={})]:
            with self.subTest(cambios=cambios), self.assertRaises(ValueError):
                calcular(intento(), intento(**{"vuelta": 2, **cambios}))

    def test_medidas_invalidas(self):
        for clave, valor in [("tokens_entrada", -1), ("tokens_salida", True),
                             ("duracion_ms", 0.1), ("duracion_ms", 2**53),
                             ("coste_usd", -1), ("coste_usd", "1e2"), ("coste_usd", "NaN")]:
            medidas = dict.fromkeys(comparar.MEDIDAS)
            medidas[clave] = valor
            with self.subTest(clave=clave, valor=valor), self.assertRaises(ValueError):
                calcular(intento(), intento(2, medidas=medidas))

    def test_cambios_y_versiones(self):
        doc = comparar.crear([intento(), intento(2)])
        for k, v in [("version", "otro"), ("corrector", "otro"), ("sha256", ""), ("nota", 24)]:
            falso = dict(doc, **{k: v})
            if k == "version":
                falso["sha256"] = comparar.huella({a:b for a,b in falso.items() if a!="sha256"})
            with self.assertRaises(ValueError):
                comparar.comparar(falso)
        for k, v in [("modelo", "otro"), ("entregas", ["{}"]), ("vuelta", 3)]:
            falso = copy.deepcopy(doc)
            falso["series"][0][k] = v
            with self.assertRaisesRegex(ValueError, "huella"):
                comparar.comparar(falso)

    def test_archivo_independiente_del_catalogo(self):
        catalogo = exportar_panel.reto()
        series = [{"archivo": d["carpeta"]} for grupo in catalogo["modelos"].values()
                  for d in grupo.values()]
        previo = comparar.comparar(dict(formato=comparar.FORMATO, version=catalogo["version"],
                                        series=series), catalogo)
        doc = comparar.crear(list(comparar.migrar(series, catalogo)))
        with patch("exportar_panel.reto", side_effect=AssertionError("Acceso al histórico")):
            self.assertEqual(comparar.comparar(doc), previo)
        self.assertEqual(previo["omisiones"], 204)
        self.assertEqual(previo["sin_evaluar"], 0)

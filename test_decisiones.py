"""Controles separados para el ensayo de decisiones y las versiones anteriores."""

from collections import Counter
import json
from itertools import product
from pathlib import Path
import tempfile
import unittest

from evaluar import coincide, comparar, enunciado, leer, preparar, puntuar, seleccionar, resumir


class Decisiones(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.banco, cls.version = seleccionar("decisiones")
        cls.control = leer(Path(__file__).with_name("control-decisiones.json"))

    def test_versiones_separadas(self):
        self.assertEqual(self.version, "f350d1c59d883250d2a9d3a576b362f9c9c4cef343522eec6e6ad6be7cab66ae")
        self.assertEqual(seleccionar("reto")[1],
                         "9d8a74ea29bb64eec8fe4befcf17cf515d2e3fd9a439d742998efb7d8c400cc6")
        self.assertEqual(seleccionar("deep")[1],
                         "eecf3038626ea298594112eb35ce9a50e56e29c78aa13779a21568aab8972916")

    def test_equilibrio(self):
        self.assertEqual(set(self.banco), {"M", "N"})
        textos = set()
        for letra,bloque in self.banco.items():
            self.assertEqual(Counter(c["area"] for c in bloque.values()),
                             dict(datos=3, negocio=3, planificacion=3, python=3))
            self.assertEqual(set(bloque), {f"{letra}{i:02}" for i in range(1,13)})
            for c in bloque.values():
                textos.add(c["pregunta"])
                self.assertIn(c["pregunta"], enunciado(bloque))
        self.assertEqual(len(textos), 24)

    def test_resolucion_sin_claves(self):
        self.assertEqual(set(self.control), {k for b in self.banco.values() for k in b})
        for bloque in self.banco.values():
            for k,c in bloque.items():
                with self.subTest(id=k):
                    self.assertTrue(coincide(c["respuesta"], self.control[k]))

    def test_tipos_y_desempates(self):
        self.assertFalse(coincide(1332, self.control["M06"]))
        self.assertFalse(coincide([3,1,4], self.control["M12"]))
        self.assertFalse(coincide("CBA", self.control["N04"]))
        self.assertFalse(coincide(["A"], self.control["N08"]))

    def test_conciliacion_desde_texto(self):
        # Verificar los totales realmente visibles y no solo las constantes del cálculo.
        import re
        texto = self.banco["N"]["N09"]["pregunta"]
        observados = [int(x) for x in re.findall(r"[XYZ]=(\d+)", texto)]
        self.assertEqual(len(observados), 3)
        opciones = []
        for asignacion in product("XYZ",repeat=5):
            a,b,c,d,e = asignacion
            if len(set(asignacion)) < 3 or b == d or a == "Y" or c == "Z":
                continue
            importes = Counter()
            for sede,n in zip(asignacion,(12,9,8,6,5)):
                importes[sede] += n
            if sum(importes[k] == v for k,v in zip("XYZ",observados)) == 2:
                opciones.append("".join(asignacion))
        self.assertEqual(opciones, ["ZXYYX","ZYXXY","ZYYXX"])

    def test_flujo_sin_modelos(self):
        with tempfile.TemporaryDirectory() as d:
            carpetas = [Path(d)/"control", Path(d)/"variante"]
            for ruta in carpetas:
                preparar(ruta, self.banco, self.version)
                f = ruta / "ficha.json"
                ficha = leer(f)
                ficha.update(modelo_solicitado="simulado", esfuerzo="prueba", fecha="2026-12-17")
                f.write_text(json.dumps(ficha), encoding="utf-8")
                for l,b in self.banco.items():
                    datos = {k:self.control[k] for k in b}
                    if ruta==carpetas[1] and l=="M":
                        datos["M06"] = None
                    (ruta/f"{l}.json").write_text(json.dumps(datos), encoding="utf-8")
            resultado = comparar(carpetas, self.banco, self.version)
            self.assertEqual(resultado["solo_primera"], ["M06"])
            self.assertEqual(resultado["series"][0]["aciertos"], 24)
            self.assertEqual(resultado["sin_nulos_incorrectos_en_ambas"]["total"], 23)
            with self.assertRaises(ValueError):
                puntuar(carpetas[0], *seleccionar("reto"))

            # Los dos directorios contienen inicialmente la misma configuración y repetición.
            with self.assertRaisesRegex(ValueError, "duplicada"):
                resumir(Path(d), self.banco, self.version)
            ficha["repeticion"] = 2
            (carpetas[1]/"ficha.json").write_text(json.dumps(ficha), encoding="utf-8")
            fila, = resumir(Path(d), self.banco, self.version)
            self.assertEqual((fila["casos_distintos"], fila["respuestas"]), (24,48))
            self.assertEqual(fila["cambios_de_acierto"], ["M06"])
            self.assertEqual(fila["fallos_en_todos"], [])

    def test_pares_del_panel(self):
        # Contar por positivos finales en la primera sede, antes de eliminar duplicados.
        pares = []
        for final1 in (7,8,9):
            final2 = 12-final1
            for gana1 in range(3):
                pierde1 = 7+gana1-final1
                for pierde2 in range(2,5):
                    gana2 = final2-4+pierde2
                    a, b = gana1+pierde1, gana2+pierde2
                    if 0 <= pierde1 <= 7 and 0 <= gana2 <= 6 and b-a >= 3:
                        pares.append((a,b))
        self.assertEqual(len(pares), 15)
        self.assertEqual({p for p,n in Counter(pares).items() if n>1}, {(2,5),(2,7)})
        self.assertEqual(len(set(pares)), self.control["N01"][2])

    def test_clave_no_consumida_al_rechazar(self):
        # Clasificar por posición del primer productor mediante recursión de eventos.
        resultados = Counter()
        def pasar(izq, der, saldo, claves, aceptados):
            if not (izq or der):
                if saldo == 0:
                    resultados["".join(sorted(aceptados))] += 1
                return
            for origen, cola in enumerate((izq,der)):
                if not cola:
                    continue
                letra, k, importe = cola[0]
                resto = (izq,der[1:]) if origen else (izq[1:],der)
                if k in claves or importe > saldo:
                    pasar(*resto, saldo, claves, aceptados)
                else:
                    pasar(*resto, saldo-importe, claves+k, aceptados+letra)
        pasar([("A","x",7),("B","y",4),("C","z",3)],
              [("D","y",2),("E","x",5),("F","z",1)],12,"","")
        self.assertEqual(resultados, {"ACD":6, "ABF":4})
        self.assertEqual(sum(resultados.values()), self.control["N06"][0])

    def test_plan_frente_a_cada_retraso(self):
        def terminar(plan, tardia):
            a,b,c,d,e,f = [v-r+(i==tardia)
                           for i,(v,r) in enumerate(zip((4,5,6,4,5,2),plan))]
            return max(a+c,a+d,b+d,b+e)+f
        planes = []
        for plan in product(range(3),repeat=6):
            coste = sum(x*y for x,y in zip(plan,(3,2,1,4,2,6)))
            if terminar(plan,None)<=10:
                seguro = all(terminar(plan,k)<=10 for k in range(5))
                planes.append((coste,"".join(map(str,plan)),seguro))
        optimos = [(v,s) for v,s,seguro in planes if seguro]
        v,s = min(optimos)
        self.assertEqual([v,s,sum(t==v for t,_ in optimos),min(planes)[0]],self.control["N12"])

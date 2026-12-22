"""Controles alternativos de las dos formas del reto, sin consultar salidas de modelos."""

from collections import Counter, deque
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, product
import json
from pathlib import Path
import tempfile
import unittest

from evaluar import coincide, comparar, leer, preparar, puntuar, seleccionar


class Controles(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.banco, cls.version = seleccionar("reto")

    def comprobar(self, n, calculo):
        for letra, grupo in self.banco.items():
            clave = f"{letra}{n:02}"
            with self.subTest(id=clave):
                valor = calculo(letra == "Y")
                self.assertEqual(grupo[clave]["respuesta"], valor)
                self.assertTrue(coincide(valor, grupo[clave]["respuesta"]))

    def test_composicion(self):
        self.assertEqual(self.version, "9d8a74ea29bb64eec8fe4befcf17cf515d2e3fd9a439d742998efb7d8c400cc6")
        self.assertEqual(set(self.banco), {"X", "Y"})
        for grupo in self.banco.values():
            self.assertEqual(sorted(Counter(c["area"] for c in grupo.values()).values()), [2]*6)
        with tempfile.TemporaryDirectory() as d:
            carpeta = Path(d) / "prueba"
            preparar(carpeta, self.banco, self.version)
            comun, version = seleccionar("quick")
            with self.assertRaises(ValueError):
                preparar(carpeta, comun, version)

    def test_muestras(self):
        def calcular(y):
            pares = (6,8,12,14,20,24,32,34)
            impares = (3,5,9,17,19,23,27,29)
            totales = []
            for a, b in product(combinations(pares, 3), combinations(impares, 3)):
                if any(abs(u-v)<3 for u,v in combinations(a+b, 2)):
                    continue
                total = sum(a+b)
                if total in (range(3,106,5) if y else range(1,112,5)):
                    totales.append(total)
            return [len(totales), len(set(totales)), totales.count(max(totales))]
        self.comprobar(1, calcular)

    def test_f1(self):
        def calcular(y):
            positivas = ({96,94,88,86,82,80,79,68,65} if y else {96,94,91,86,82,80,75,65})
            puntos = [96,94,94,91,88,86,86,82,80,79,75,70,68,65,61,60]
            # En los dos empates hay exactamente un positivo.
            cortes = [(Fraction(2*sum(v >= t for v in positivas),
                                len(positivas) + sum(v >= t for v in puntos)), t)
                      for t in set(puntos)]
            valor, umbral = max(cortes)
            return [umbral, valor.numerator, valor.denominator]
        self.comprobar(2, calcular)

    def test_cache(self):
        def calcular(y):
            accesos = "132415231421325412" if y else "132415221435214314"
            activos = {}
            hits = suma = 0
            for t, k in enumerate(map(int, accesos), 1):
                activos = {i: datos for i, datos in activos.items() if datos[0] > t}
                if k in activos:
                    hits += 1
                    fin = activos[k][0]
                else:
                    if len(activos) == 3:
                        viejo = min(activos, key=lambda i: activos[i][1])
                        suma += activos.pop(viejo)[0]
                    fin = t + [4,5,6][k%3]
                activos[k] = (fin, t)
            return [hits, suma, *sorted(activos, key=lambda i: activos[i][1])]
        self.comprobar(3, calcular)

    def test_colas(self):
        def calcular(y):
            colas = list(map(deque, ["AJF","BHG","CED","KIL"] if y else ["CFA","GHB","JED","KLI"]))
            for paso in ("312314244122341" if y else "324123421344121"):
                actual = int(paso)-1
                if not colas[actual]:
                    continue
                v = colas[actual].popleft()
                if v in "AEIOU":
                    destino = colas[actual-1]
                    destino.appendleft(v)
                else:
                    destino = colas[(actual+1)%4]
                    destino.append(v)
                if len(destino) > 3:
                    destino.reverse()
            return ["".join(c) for c in colas]
        self.comprobar(4, calcular)

    def test_saldos(self):
        # X rechaza 3, 4 y 7. Y rechaza 3 y 7.
        self.comprobar(5, lambda y: [5+4-6, 4-3+2, 3, 3+7] if y else [6+4-6, 3+2, 5, 3+4+7])

    def test_secuenciacion(self):
        def calcular(y):
            duracion = [2,2,5,4,4,3,1] if y else [3,2,5,4,2,3,1]
            limite = [7,5,11,9,10,13,8] if y else [6,5,11,9,12,13,8]
            tarifa = [5,4,3,6,6 if y else 4,7,2]

            @lru_cache(None)
            def completar(pendiente, anterior, hora):
                if not pendiente:
                    return 0, "", 1
                opciones = []
                for letra in pendiente:
                    if (letra == "E" and "B" in pendiente) or (letra == "F" and "A" in pendiente):
                        continue
                    i = ord(letra)-65
                    grupo = 1 if letra in "ACEG" else 2
                    fin = hora + int(anterior not in (0, grupo)) + duracion[i]
                    coste, orden, veces = completar(pendiente.replace(letra, ""), grupo, fin)
                    opciones.append((coste + max(fin-limite[i],0)*tarifa[i], letra+orden, veces))
                minimo, primero, _ = min(opciones)
                return minimo, primero, sum(n for v, _, n in opciones if v == minimo)
            return list(completar("ABCDEFG", 0, 0))
        self.comprobar(6, calcular)

    def test_precedencias(self):
        def calcular(y):
            arcos = ("AC BD BE CF DG EH FI" if y else "AD BC CE BF DG FH EI").split()
            previos = {b: {a for a, c in arcos if c == b} for b in "ABCDEFGHI"}

            @lru_cache(None)
            def histograma(pendientes, ultima):
                if not pendientes:
                    return Counter({0: 1})
                total = Counter()
                for v in pendientes:
                    if pendientes & previos[v] or {v, ultima} == {"D", "E"}:
                        continue
                    cambio = ultima != "" and ((v in "CDEFI") != (ultima in "CDEFI"))
                    for n, veces in histograma(pendientes-{v}, v).items():
                        total[n+cambio] += veces
                return total
            hist = histograma(frozenset("ABCDEFGHI"), "")
            return [hist.total(), hist[4], hist[min(hist)]]
        self.comprobar(7, calcular)

    def test_sql_sin_sqlite(self):
        def calcular(y):
            dias = [1,2,2,3,5,6,6,8,9,9,11] if y else [1,1,2,4,5,5,6,8,8,9,10]
            vs = [3,6,4,7,4,3,9,1,2,5,6] if y else [5,3,8,2,7,1,9,4,6,2,5]
            totales = Counter()
            for dia, valor in zip(dias, vs):
                totales[dia] += valor
            fechas = sorted(totales)
            previo = [0,0]
            a = b = c = 0
            for dia, v in sorted(zip(dias, vs)):
                i = fechas.index(dia)
                x = sum(totales[fechas[j]] for j in (i-1,i+1) if 0 <= j < len(fechas))
                s = sum(totales[d] for d in range(dia-2, dia+1))
                p = previo[v%2]
                previo[v%2] = s
                a += s*x
                b += v*p
                if s > p:
                    c += x
            return [a,b,c]
        self.comprobar(8, calcular)

    def test_cascada(self):
        def calcular(y):
            q = [5,8,2,7,3,6,9] if y else [6,4,1,7,8,3,5]
            suma = 0
            for i in range(1,15):
                x, *q = q
                if x % 3:
                    q = q[:-1] + [x+q[-1], abs(q[-1]-x)+i]
                else:
                    k = 1 - x%4
                    q = [x//3+i] + q[k:] + q[:k]
                suma += q[0]
            return [suma, sum(q), *q[:3]]
        self.comprobar(9, calcular)

    def test_permisos(self):
        def calcular(y):
            codigos = "AB ABC CAB CA BB BCA BCC ACB AC ABA C BA B AAC ABCA".split()
            excluidos = {"AB","CAB","BCA","AC","C","AAC"} if y else {"AB","CAB","BCC","AC","ABA","C"}
            orden = codigos[::-1] if y else codigos
            return [i for i, v in enumerate(orden, 1) if v not in excluidos]
        self.comprobar(10, calcular)

    def test_abonos(self):
        def calcular(y):
            importes = dict(zip("ABCDEFGHIJKL", [126,93,164,72,147,118,101,82,134,157,63,109]))
            def buscar(disponibles, objetivos):
                if not objetivos:
                    yield []
                    return
                for terna in combinations(disponibles, 3):
                    if sum(importes[k] for k in terna) != objetivos[0]:
                        continue
                    resto = [k for k in disponibles if k not in terna]
                    for grupos in buscar(resto, objetivos[1:]):
                        yield ["".join(terna), *grupos]
            factibles = list(buscar(importes, [355,347,303] if y else [337,301,361]))
            return [len(factibles), *min(factibles)]
        self.comprobar(11, calcular)

    def test_produccion(self):
        def calcular(y):
            demanda = [3,2,5,1,4,3] if y else [2,4,1,5,2,4]
            coste = [5,3,7,4,6,3] if y else [3,6,4,7,3,5]
            planes = []
            for plan in product(range(6), repeat=6):
                if sum(plan) != sum(demanda):
                    continue
                previos = (0,) + plan[:-1]
                if max(abs(x-z) for x,z in zip(plan, previos)) > 3:
                    continue
                stocks = [sum(plan[:j])-sum(demanda[:j]) for j in range(1,7)]
                if min(stocks) >= 0 and max(stocks) <= 4:
                    arranques = sum(x > 0 and z == 0 for x,z in zip(plan, previos))
                    total = sum(stocks) + sum(p*v for p,v in zip(plan, coste)) + 6*arranques
                    planes.append((total, "".join(map(str, plan))))
            v, secuencia = min(planes)
            return [v, secuencia, sum(x == v for x,_ in planes)]
        self.comprobar(12, calcular)

    def test_comparacion_pareada(self):
        with tempfile.TemporaryDirectory() as d:
            carpetas = [Path(d)/"primera", Path(d)/"segunda"]
            for i, ruta in enumerate(carpetas):
                preparar(ruta, self.banco, self.version)
                ficha = leer(ruta/"ficha.json")
                ficha.update(modelo_solicitado="simulado", esfuerzo="prueba", fecha="2026-12-17")
                (ruta/"ficha.json").write_text(json.dumps(ficha), encoding="utf-8")
                for letra, bloque in self.banco.items():
                    datos = {k:c["respuesta"] for k,c in bloque.items()}
                    if letra == "X":
                        datos["X01" if i else "X02"] = None
                        datos["X03"] = []
                    (ruta/f"{letra}.json").write_text(json.dumps(datos), encoding="utf-8")
            r = comparar(carpetas, self.banco, self.version)
            self.assertEqual(r["sin_nulos_incorrectos_en_ambas"],
                             {"total": 22, "primera": 21, "segunda": 21})
            self.assertEqual(r["solo_primera"], ["X01"])
            self.assertEqual(r["solo_segunda"], ["X02"])
            self.assertEqual(r["fallos_comunes"], ["X03"])
            self.assertEqual(r["series"][0]["por_formulario"], {"X":10, "Y":12})
            self.assertEqual(puntuar(carpetas[1], self.banco, self.version)["nulos_incorrectos"],
                             ["X01"])

    def test_diagnostico_previo(self):
        base, version = seleccionar("deep")
        registro = leer(Path(__file__).parent / "ensayos" / "diagnostico12.json")
        self.assertEqual(registro["version"], version)
        bloque = base[registro["formulario"]]
        self.assertEqual(set(registro["respuestas"]), {"medium","high"})
        for respuestas in registro["respuestas"].values():
            self.assertEqual(respuestas.keys(), bloque.keys())
            self.assertEqual(sum(coincide(respuestas[k], c["respuesta"])
                                 for k,c in bloque.items()), 12)

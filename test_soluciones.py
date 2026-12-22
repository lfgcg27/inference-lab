"""Recalcula las 36 referencias sin ejecutar texto procedente del banco."""

from collections import Counter, deque
from itertools import combinations, groupby, permutations, product
import sqlite3
import unittest

from banco import load_bank


class Soluciones(unittest.TestCase):
    def comprobar(self, area, calculadas):
        grupos, referencias, _ = load_bank()
        self.assertEqual(calculadas, {k: referencias[k] for k in grupos[area]})

    def test_razonamiento(self):
        r = {}
        filas = [s for s in combinations(range(1, 12), 4)
                 if all(b - a > 1 for a, b in zip(s, s[1:]))]
        r["R11"] = len(filas)
        r["R19"] = sum(not (1 in s and 11 in s) for s in filas)

        lotes = [(2, 8), (3, 12), (4, 15), (5, 23), (6, 26), (7, 32)]
        opciones = []
        for seleccion in product((False, True), repeat=6):
            a, b, c, d, e, f = seleccion
            if (d and not a) or (b and f):
                continue
            elegidos = [lote for lote, usar in zip(lotes, seleccion) if usar]
            opciones.append((sum(p for p, v in elegidos), sum(v for p, v in elegidos)))
        for clave, limite in (("R12", 12), ("R22", 13)):
            r[clave] = max(v for p, v in opciones if p <= limite)

        # Los residuos se repiten cada 7 × 9 × 5 enteros.
        r["R13"], r["R18"] = [n for n in range(1, 631)
                              if n % 7 == 3 and n % 9 == 4 and n % 5 == 2]
        palabras = {"".join(s) for s in permutations("AABBCCD")}
        validas = [s for s in palabras if s.rindex("A") - s.index("A") == 3]
        r["R14"] = sum("BB" not in s for s in validas)
        r["R21"] = sum("BB" in s for s in validas)

        repartos = [s for s in product(range(1, 7), repeat=4) if sum(s) == 14]
        r["R15"] = sum(s[0] > s[1] for s in repartos)
        r["R17"] = sum(s[0] >= s[1] for s in repartos)
        # combinations distingue posiciones incluso si el color coincide.
        bolas = [s for s in combinations("RRRRRAAAAVVV", 4) if len(set(s)) == 3]
        r["R16"] = sum(s.count("R") == 2 for s in bolas)
        r["R20"] = sum(s.count("A") == 2 for s in bolas)
        self.comprobar("razonamiento", r)

    def test_datos(self):
        r = {}
        db = sqlite3.connect(":memory:")
        self.addCleanup(db.close)

        def escalar(sql):
            return db.execute(sql).fetchone()[0]

        for clave, marco in (("D11", "RANGE"), ("D21", "ROWS")):
            r[clave] = escalar(f"""
                WITH t(k,v) AS (VALUES (1,5),(2,8),(2,8),(4,10),(4,10))
                SELECT SUM(x) FROM (
                    SELECT SUM(v) OVER (ORDER BY k {marco} BETWEEN
                        UNBOUNDED PRECEDING AND CURRENT ROW) AS x FROM t)
            """)
        for clave, filtro in (("D12", "AND"), ("D18", "WHERE")):
            r[clave] = escalar(f"""
                WITH clientes(id) AS (VALUES (1),(2),(3),(4),(5)),
                pagos(id,estado) AS (VALUES (1,'ok'),(1,'ok'),(2,'error'),(4,'ok'),(4,'error'))
                SELECT COUNT(*) FROM clientes c LEFT JOIN pagos p
                ON c.id=p.id {filtro} p.estado='ok'
            """)

        marcas = [0, 10, 40, 41, 71, 105, 129, 159, 190]
        pausas = [b - a for a, b in zip(marcas, marcas[1:])]
        r["D13"] = 1 + sum(p > 30 for p in pausas)
        r["D22"] = 1 + sum(p >= 30 for p in pausas)
        campanas = [(20, 8), (80, 20), (100, 10)]
        r["D14"] = sum(c for v, c in campanas) * 10000 // sum(v for v, c in campanas)
        r["D17"] = sum(c * 10000 // v for v, c in campanas) // len(campanas)

        for clave, dia in (("D15", 4), ("D20", 5)):
            r[clave] = escalar(f"""
                WITH t(k,d,v) AS (VALUES ('A',1,6),('A',3,8),('A',5,1),
                                         ('B',2,15),('B',3,12),('B',6,9))
                SELECT SUM(v) FROM t a
                WHERE d=(SELECT MAX(d) FROM t WHERE k=a.k AND d<={dia})
            """)
        for clave, funcion in (("D16", "RANK"), ("D19", "DENSE_RANK")):
            r[clave] = escalar(f"""
                WITH t(g,v) AS (VALUES ('A',7),('A',7),('A',6),('A',5),
                                       ('B',9),('B',8),('B',8),('B',6))
                SELECT SUM(v) FROM (
                    SELECT v, {funcion}() OVER (PARTITION BY g ORDER BY v DESC) AS pos FROM t
                ) WHERE pos<=2
            """)
        self.comprobar("datos", r)

    def test_python(self):
        r = {}
        for segunda in (False, True):
            grupos = groupby("aaabbcaaa")
            _, primero = next(grupos)
            if not segunda:
                next(grupos)
            r["P18" if segunda else "P11"] = len(list(primero))

            a = Counter(x=4, y=2, z=1)
            b = Counter(x=1, y=5, w=2)
            if segunda:
                a -= b
            else:
                a.subtract(b)
            r["P21" if segunda else "P12"] = sum(a.values())

            listas = {}
            base = []
            for i in range(5):
                listas.setdefault(i % 2, base.copy() if segunda else base).append(i)
            r["P17" if segunda else "P13"] = sum(sum(v) for v in listas.values())

            s = list(range(10))
            s[2:6] = s[7:4:-1] if segunda else s[7:3:-1]
            r["P22" if segunda else "P14"] = sum(i * v for i, v in enumerate(s))

            numeros = [2, 3, 5]
            cuadrados = [x**2 for x in numeros] if segunda else (x**2 for x in numeros)
            numeros[1] = 7
            numeros.append(4)
            r["P19" if segunda else "P15"] = sum(cuadrados)

            cola = deque([1, 2, 3], maxlen=4)
            if segunda:
                cola.extend([4, 5])
            else:
                cola.extendleft([4, 5])
            cola.rotate(1)
            r["P20" if segunda else "P16"] = sum(i * v for i, v in enumerate(cola, 1))
        self.comprobar("python", r)

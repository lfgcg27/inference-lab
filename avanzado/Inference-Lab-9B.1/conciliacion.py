"""Cierres ficticios. Solo se ejecutan consultas propias en SQLite en memoria."""
from contextlib import closing
from itertools import combinations
import sqlite3

# id, cliente, día de emisión, importe
FACTURAS = [
    (11, 1, 1, 160), (12, 1, 4, 110), (13, 1, 7, 85),
    (21, 2, 1, 120), (22, 2, 2, 95), (23, 2, 6, 70),
    (31, 3, 1, 105), (32, 3, 3, 130), (33, 3, 6, 90),
    (41, 4, 1, 145), (42, 4, 2, 110), (43, 4, 5, 65),
]
# factura, día, importe con signo, día de anulación
PAGOS = [
    (11, 2, 65, None), (11, 3, 65, None), (11, 6, 60, None),
    (12, 5, 20, 7), (12, 7, 25, None),
    (21, 2, 100, None), (21, 4, -30, None),
    (22, 3, 55, 5), (22, 6, 110, None), (23, 7, 20, None),
    (31, 2, 80, 4), (31, 3, 50, None), (32, 5, 70, None),
    (32, 7, 70, None), (33, 6, 65, None), (33, 8, -40, None),
    (41, 2, 75, None), (41, 4, 70, None), (42, 2, 50, None),
    (42, 3, -15, None), (43, 7, 30, 8),
]
# factura, día, importe que reduce deuda
ABONOS = [
    (11, 4, 15), (12, 6, 10), (13, 8, 20),
    (21, 5, 20), (22, 4, 15), (23, 8, 10),
    (31, 4, 15), (32, 6, 20), (33, 7, 10),
    (41, 3, 15), (42, 6, 25), (42, 8, 10), (43, 7, 25),
]
# cliente, día de corte
CIERRES = [(1,3), (2,4), (3,4), (4,3), (1,5), (2,6), (3,6), (4,7), (1,8), (3,8)]
SQL = """WITH p AS (
 SELECT factura, SUM(importe) AS pago FROM pagos
 WHERE dia <= :d AND (baja IS NULL OR baja > :d)
 GROUP BY factura
), a AS (
 SELECT factura, SUM(importe) AS abono FROM abonos
 WHERE dia <= :d GROUP BY factura
), s AS (
 SELECT f.id, f.importe - COALESCE(p.pago,0) - COALESCE(a.abono,0) AS saldo
 FROM facturas f LEFT JOIN p ON f.id=p.factura LEFT JOIN a ON f.id=a.factura
 WHERE f.cliente=:c AND f.dia <= :d
)
SELECT COALESCE(SUM(MAX(0,saldo)),0) FROM s"""
CAMBIOS = {
    "A": (" AND (baja IS NULL OR baja > :d)", "", "Quita solo la condición sobre baja en p. Conserva dia <= :d."),
    "B": ("FROM pagos\n WHERE", "FROM pagos\n WHERE importe >= 0 AND", "Excluye los pagos de importe negativo."),
    "C": ("SUM(importe) AS pago", "SUM(DISTINCT importe) AS pago", "Usa SUM(DISTINCT importe) solo en p."),
    "D": ("WHERE dia <= :d GROUP BY factura", "GROUP BY factura", "Elimina el filtro de día solo en a."),
    "E": ("LEFT JOIN p ON", "INNER JOIN p ON", "Sustituye solo el LEFT JOIN con p por INNER JOIN."),
    "F": ("COALESCE(SUM(MAX(0,saldo)),0)", "MAX(0,COALESCE(SUM(saldo),0))", "En la última línea usa MAX(0,COALESCE(SUM(saldo),0)) para compensar los saldos."),
}
PARES = ["".join(t) for t in combinations(CAMBIOS, 2)]
FALLOS = [*CAMBIOS, *PARES]


def consulta(cambios):
    sql = SQL
    for letra in cambios:
        antes, despues, _ = CAMBIOS[letra]
        if sql.count(antes) != 1:
            raise ValueError(f"Cambio incompatible en {cambios}")
        sql = sql.replace(antes, despues)
    return sql


def calcular():
    with closing(sqlite3.connect(":memory:")) as db:
        db.executescript("""
        CREATE TABLE facturas(id INTEGER PRIMARY KEY, cliente INT, dia INT, importe INT);
        CREATE TABLE pagos(factura INT, dia INT, importe INT, baja INT);
        CREATE TABLE abonos(factura INT, dia INT, importe INT);
        """)
        db.executemany("INSERT INTO facturas VALUES(?,?,?,?)", FACTURAS)
        db.executemany("INSERT INTO pagos VALUES(?,?,?,?)", PAGOS)
        db.executemany("INSERT INTO abonos VALUES(?,?,?)", ABONOS)
        saldos = SQL[:SQL.rindex("SELECT")] + "SELECT id, saldo FROM s WHERE saldo>0 ORDER BY id"
        pendientes = {}
        resultados = {k: {} for k in ["", *FALLOS]}
        for numero, (cliente, dia) in enumerate(CIERRES, 1):
            parametros = dict(c=cliente, d=dia)
            pendientes[numero] = dict(db.execute(saldos, parametros))
            for k in resultados:
                resultados[k][numero] = db.execute(consulta(k), parametros).fetchone()[0]
    return pendientes, resultados


def cubiertos(resultados, ids):
    return [k for k in FALLOS if any(resultados[k][i] != resultados[""][i] for i in ids)]


def patrones(resultados, ids):
    return {k: tuple(fila[i] for i in ids) for k, fila in resultados.items()}


def separadas(resultados, ids):
    firmas = patrones(resultados, ids)
    return sum(a != b for a, b in combinations(firmas.values(), 2))


def minimos(resultados):
    for n in range(1, len(CIERRES)+1):
        soluciones = [list(ids) for ids in combinations(resultados[""], n)
                      if len(set(patrones(resultados, ids).values())) == len(resultados)]
        if soluciones:
            return soluciones
    raise ValueError("Hay cambios indetectables")

# Solo están disponibles los importes de estos cierres para cada incidencia.
INCIDENCIAS = [
    {1: 80, 5: 160}, {3: 40, 6: 0, 9: 30}, {8: 45, 9: 75}, {9: 140, 10: 95},
]


def causas(resultados, observaciones):
    return [k for k in PARES
            if all(resultados[k][i] == v for i, v in observaciones.items())]


def tabla(filas):
    return " ".join("(" + ",".join("N" if x is None else str(x) for x in fila) + ")"
                    for fila in filas)


def cuestionario():
    partes = [
        """Concilia cobros de una empresa ficticia en SQLite, sin herramientas ni búsquedas. Los importes son euros enteros. Cada cierre (cliente c, día d) se calcula desde cero con los mismos datos. N significa NULL. Los pagos negativos revierten cobros. Un pago se anula desde el día de baja incluido. Dos pagos iguales son dos movimientos. Un abono reduce la deuda. Un exceso en una factura no cubre otra.""",
        "facturas(id,cliente,dia,importe)\n" + tabla(FACTURAS),
        "pagos(factura,dia,importe,baja)\n" + tabla(PAGOS),
        "abonos(factura,dia,importe)\n" + tabla(ABONOS),
        "Número de cierre y parámetros (c,d)\n" + "  ".join(f"{i}{tabla([par])}" for i, par in enumerate(CIERRES, 1)),
        "Consulta correcta\n" + SQL,
        "Posibles fallos. Si hay dos, aplica ambos a la misma consulta.\n" +
        "\n".join(f"{k}. {v[2]}" for k, v in CAMBIOS.items()),
        "Cada incidencia corresponde a una versión con exactamente DOS fallos distintos fijos. Solo se dispone de estos totales (número de cierre = total).\n" +
        "\n".join(f"I{j}   " + "   ".join(f"{i}={v}" for i, v in obs.items())
                  for j, obs in enumerate(INCIDENCIAS, 1)),
        """Devuelve solo un objeto JSON sin Markdown, con estas claves.
- S1 a S10. Para cada cierre de la consulta correcta, da [total, [ids de facturas con saldo positivo]]. Lista vacía si no hay ninguna.
- I1 a I4. Para cada incidencia, lista TODAS las parejas de fallos compatibles con sus observaciones. Escribe cada pareja como dos letras en orden alfabético dentro de una cadena.
- T. Tras reparar, queremos conservar el menor número de cierres que permita distinguir por sus totales las 22 versiones entre sí (correcta, 6 fallos individuales y 15 parejas). Da una lista de números de cierre. Dos versiones se distinguen si dan totales distintos en algún cierre elegido. Cualquier selección mínima válida sirve.
El orden de los ids, las parejas y los cierres elegidos es libre, sin duplicados. Conserva el orden [total, [ids]]. Usa null para una clave que no resuelvas.""",
    ]
    return "\n\n".join(partes) + "\n"

"""Pruebas de regresión contra variantes independientes de consultas SQLite."""

import sqlite3
from contextlib import closing


def _evaluar(esquema, cargas, datos, consulta, cambios):
    consultas = [consulta]
    for original, sustituto, _ in cambios:
        assert consulta.count(original) == 1
        consultas.append(consulta.replace(original, sustituto))
    filas = []
    for escenario in datos:
        with closing(sqlite3.connect(":memory:")) as db:
            db.executescript(esquema)
            for carga, registros in zip(cargas, escenario, strict=True):
                db.executemany(carga, registros)
            filas.append([db.execute(sql).fetchone()[0] for sql in consultas])
    return filas


def _variantes(cambios):
    return "\n".join(f"{letra}. {regla}" for letra, (_, _, regla)
                     in zip("ABCDEF", cambios, strict=True))


def _tabla(registros):
    return " ".join("(" + ",".join("N" if x is None else str(x) for x in fila)
                    + ")" for fila in registros)


_TARIFAS = [
    [(1, 10, 15, 1, 7), (2, 4, 10, 1, 5)],
    [(1, 6, 12, 1, 4), (1, 6, None, 2, 9)],
    [(1, 3, 10, 1, 6), (2, 5, 14, 1, 0), (2, 5, 12, 2, 4)],
    [(1, 4, 15, 1, 2), (1, 10, None, 2, 8), (2, 7, 12, 1, 1)],
    [(1, 3, 14, 1, 6), (1, 8, 11, 2, 0), (2, 9, 15, 1, 3)],
    [(1, 4, 10, 1, 9), (2, 6, 18, 1, 5), (2, 7, 14, 2, 0)],
    [(1, 2, 12, 1, 6), (1, 7, 14, 2, 5), (1, 7, 15, 3, 2)],
    [(1, 10, None, 1, 3), (2, 11, 15, 1, 8), (2, 1, 13, 2, 5)],
    [(1, 2, 14, 1, 7), (1, 7, None, 2, 0), (2, 8, None, 1, 5)],
]


def _tarifas(datos=_TARIFAS):
    consulta = """
        WITH r AS (
            SELECT cuota, ROW_NUMBER() OVER (
                PARTITION BY medidor ORDER BY inicio DESC, rev DESC
            ) AS puesto
            FROM tarifa WHERE inicio <= 10 AND (fin IS NULL OR fin > 10)
        ) SELECT COALESCE(SUM(cuota),0) FROM r WHERE puesto=1
    """
    cambios = [
        ("inicio <= 10", "inicio < 10", "Exige inicio < 10."),
        ("fin > 10", "fin >= 10", "Admite también fin = 10."),
        ("fin IS NULL OR ", "", "Descarta todo fin NULL."),
        ("rev DESC", "rev ASC", "Desempata con la menor revisión."),
        ("inicio DESC", "inicio ASC", "Prefiere el inicio más antiguo y conserva el desempate."),
        ("WHERE inicio", "WHERE cuota <> 0 AND inicio", "Elimina cuotas cero antes de elegir por medidor."),
    ]
    texto = """Facturación de contadores · SQLite
Cada escenario parte de una tabla vacía. Cada fila es (medidor,inicio,fin,revisión,cuota), con días y cuotas enteros. N significa NULL.
Para el día 10 conserva filas con inicio ≤ 10 y (fin NULL o fin > 10). Por medidor elige entre ellas la de mayor inicio y, en empate, mayor revisión. La cuota cero suspende el cobro y participa en la selección. Devuelve la suma de las cuotas elegidas, o 0 si no hay ninguna.
Cada variante cambia solo la regla indicada.
""" + _variantes(cambios) + "\n" + "\n".join(
        f"{i}. {_tabla(filas)}" for i, filas in enumerate(datos, 1))
    return texto, _evaluar(
        "CREATE TABLE tarifa(medidor INT,inicio INT,fin INT,rev INT,cuota INT);",
        ["INSERT INTO tarifa VALUES(?,?,?,?,?)"], [(t,) for t in datos], consulta, cambios)


def _saldos():
    datos = [
        ([(1, 7, 8), (2, 7, 6), (3, 8, 4)], [(2, 2, 0), (3, 4, 0)]),
        ([(1, 4, 8), (2, 5, 6)], [(1, 5, 0), (1, 5, 0), (2, 7, 1), (2, 1, 0)]),
        ([(1, 3, 5), (2, 3, 8)], [(1, 6, 0), (1, -3, 0), (2, 2, 0)]),
        ([(1, 5, 8), (2, 2, 4)], [(1, 4, 0), (1, 4, 0), (2, 5, 0)]),
        ([(1, 9, 6), (2, 2, 5)], [(1, 8, 0), (1, -4, 0), (1, 3, 1), (2, 7, 0)]),
        ([(1, 4, 7), (2, 5, 3)], [(1, 8, 1), (2, 5, 0)]),
        ([(1, 6, 9), (2, 1, 5)], [(2, 7, 0), (2, -2, 0)]),
        ([(1, 4, 7), (2, 5, 3)], [(1, 5, 0), (1, 5, 0), (2, 4, 0), (2, -2, 0)]),
        ([(1, 8, 8), (2, 8, 4), (3, 9, 5)], [(1, 1, 0), (2, 1, 0), (2, 5, 1), (3, 6, 0)]),
    ]
    consulta = """
        WITH pagos AS (
            SELECT factura, SUM(importe) AS neto FROM movimiento
            WHERE anulado=0 GROUP BY factura
        )
        SELECT COUNT(DISTINCT cliente) FROM factura f
        LEFT JOIN pagos p ON f.id=p.factura
        WHERE total > COALESCE(neto,0)
    """
    cambios = [
        ("COUNT(DISTINCT cliente)", "COUNT(*)", "Cuenta facturas pendientes."),
        ("total >", "total >=", "Considera pendiente también el saldo cero."),
        ("LEFT JOIN", "INNER JOIN", "Usa INNER JOIN con los pagos agrupados."),
        ("SUM(importe)", "SUM(DISTINCT importe)", "Usa SUM(DISTINCT importe) por factura."),
        ("WHERE anulado=0", "", "Incluye los movimientos anulados."),
        ("anulado=0", "anulado=0 AND importe>=0", "Descarta los importes negativos antes de agrupar."),
    ]
    texto = """Control de cobros · SQLite
Cada escenario independiente muestra facturas (id,cliente,total) | movimientos (id de factura,importe,anulado). Todos son enteros. Cada id de factura es único en la tabla de facturas. Puede haber movimientos idénticos.
Filtra movimientos con anulado = 0 y suma sus importes por factura, incluidos los negativos. Haz LEFT JOIN desde facturas a esas sumas por id de factura. Sustituye una suma ausente por 0. Una factura queda pendiente si total menos suma es estrictamente positivo. Devuelve el número de clientes distintos con alguna factura pendiente.
Cada variante cambia solo la regla indicada.
""" + _variantes(cambios) + "\n" + "\n".join(
        f"{i}. {_tabla(f)} | {_tabla(m)}" for i, (f, m) in enumerate(datos, 1))
    return texto, _evaluar(
        "CREATE TABLE factura(id INT PRIMARY KEY,cliente INT,total INT);"
        "CREATE TABLE movimiento(factura INT,importe INT,anulado INT);",
        ["INSERT INTO factura VALUES(?,?,?)", "INSERT INTO movimiento VALUES(?,?,?)"],
        datos, consulta, cambios)


def casos():
    return [_tarifas(), _saldos()]

"""Dos revisiones de código. Cada variante cambia una sola decisión de la referencia."""

from itertools import groupby
import re


def lotes(cadena, defecto):
    datos = [None if x == "-" else (x[0], int(x[1])) for x in cadena.split()]
    limpios = [x for x in datos if x is not None and (defecto != "A" or x[1])]
    if defecto == "B":
        limpios.sort(key=lambda x: x[0])
    if defecto == "D":
        limpios = datos
    total = 0
    for clave, grupo in groupby(limpios, key=lambda x: x and x[0]):
        valores = list(grupo)
        if clave is None:
            continue
        n = len(valores)
        if (n == 2 if defecto == "F" else n >= (1 if defecto == "E" else 2)):
            total += valores[0 if defecto == "C" else -1][1]
    return total


def casos():
    lotes_datos = (
        "a2 a0 b4 b4", "a7 b5 b5 a7", "a1 a2 a2 b5 b5",
        "a8 - a8 b3", "b6 b6 b6 a4 a4", "a0 a6 b2 b2",
        "a4 a4 b1 b1 a3 a3", "a5 a6 a0 b1 b1", "a4 a4 - a2 b1 b1",
    )
    texto = """Importación por lotes. a3 equivale a ('a',3) y - a None. Con itertools.groupby, la referencia ejecuta en cada lista:
    limpios = [x for x in datos if x is not None]
    total = 0
    for k, g in groupby(limpios, key=lambda x: x[0]):
        r = list(g)
        if len(r) >= 2:
            total += r[-1][1]
    return total
A elimina además los registros con valor cero al limpiar. B ordena limpios por clave de forma estable antes de groupby. C usa r[0] en lugar de r[-1]. D mantiene None como separador de rachas, ignorando los grupos de None. E cambia >= 2 por >= 1. F cambia >= 2 por == 2."""
    uno = (texto + ejemplos(lotes_datos),
           [[lotes(s, f) for f in "-ABCDEF"] for s in lotes_datos])

    patrones = (
        r"(?<!\w)R([0-9]{1,2})(?!\w)",
        r"(?<![A-Za-z0-9])R([0-9]{1,2})(?!\w)",
        r"(?<!\w)R([0-9]{1,2})(?![0-9])",
        r"(?<!\w)R([0-9]{2})(?!\w)",
        r"(?<!\w)R([0-9]+)(?!\w)",
        r"(?i)(?<!\w)R([0-9]{1,2})(?!\w)",
        r"(?:^|\W)R([0-9]{1,2})(?:\W|$)",
    )
    lineas = ("_R12 R8", "R21/R09 R3!", "r8 R2_A", "R105 r01",
              "R4 R6", "R39x R08", "ñR4 R0006", "R12.R09 _R7", "R4z r9 R3")
    texto = ("Etiquetas de reembolso. Python 3.12 con cadenas str. La salida es "
             "sum(int(x) for x in re.findall(patron, linea)). "
             "Patrones literales sin comillas, sin flags externos.\n" +
             "\n".join(f"{nombre} {p}" for nombre, p in zip(["Referencia", *"ABCDEF"], patrones)))
    dos = (texto + ejemplos(lineas),
           [[sum(map(int, re.findall(p, s))) for p in patrones] for s in lineas])
    return [uno, dos]


def ejemplos(datos):
    return "\n" + "\n".join(f"{i}. {s}" for i, s in enumerate(datos, 1))

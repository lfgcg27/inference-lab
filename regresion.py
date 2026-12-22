"""Selección de pruebas de regresión. Solo ejecuta implementaciones locales conocidas."""

import argparse
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path

from casos import pruebas_automatizacion, pruebas_negocio, pruebas_python, pruebas_sql
from evaluar import leer

BASE = Path(__file__).parent / "ensayos" / "regresion"
DEFECTOS = "ABCDEF"
REGLAS = """Diseña pruebas de regresión para cuatro procesos independientes. Resuelve sin herramientas ni búsquedas. Usa Python 3.12 y SQLite como referencia.
Cada proceso tiene 9 escenarios numerados y seis defectos A..F. Ejecuta mentalmente cada variante por separado, con un solo defecto y partiendo del estado inicial de cada escenario. Una prueba detecta un defecto si la salida entera de esa variante difiere de la salida entera correcta. Solo importa la salida observable.
Por proceso selecciona el MENOR número de escenarios que en conjunto detectan los seis defectos. Para cada escenario elegido indica su número y el resultado entero de la referencia correcta. Cualquier selección de tamaño mínimo vale. El orden es libre. No repitas escenarios. No indiques resultados de variantes.
Devuelve solo un objeto JSON con los cuatro identificadores como claves. El valor de cada clave es una lista de pares [escenario,resultado]. Por ejemplo, si en un caso ficticio Z00 bastaran el escenario 3 con resultado 12 y el 5 con resultado 0, su valor sería [[3,12],[5,0]]. Si no resuelves un caso usa null. Sin explicaciones ni Markdown."""


def construir():
    areas = {
        "python": pruebas_python.casos(),
        "sql": pruebas_sql.casos(),
        "automatizacion": pruebas_automatizacion.casos(),
        "negocio": pruebas_negocio.casos(),
    }
    banco = {"P": {}, "Q": {}}
    orden = list(areas)
    for i, letra in enumerate(banco):
        for j, area in enumerate(orden, 1):
            texto, filas = areas[area][i]
            banco[letra][f"{letra}{j:02}"] = dict(area=area, texto=texto, filas=filas)
        orden = orden[2:] + orden[:2]
    return banco


def formulario(bloque, reglas=REGLAS):
    return reglas + "\n\n" + "\n\n".join(
        codigo + "\n" + caso["texto"] for codigo, caso in sorted(bloque.items())) + "\n"


def cuestionario_sql(banco):
    """Una sola conversación para las dos consultas, sin soluciones ni tablas de corrección."""
    casos = {k: c for bloque in banco.values() for k, c in bloque.items() if c["area"] == "sql"}
    reglas = REGLAS.replace("cuatro procesos", "dos procesos").replace("cuatro identificadores", "dos identificadores")
    return formulario(casos, reglas)


def huella(banco):
    datos = json.dumps([REGLAS, banco], ensure_ascii=False, sort_keys=True)
    return sha256(datos.encode()).hexdigest()


def detecciones(fila):
    return {f for f, v in zip(DEFECTOS, fila[1:], strict=True) if v != fila[0]}


def optimas(filas):
    """Prueba conjuntos por tamaño y conserva todos los empates del primer tamaño viable."""
    cubre = [detecciones(fila) for fila in filas]
    for n in range(1, len(filas) + 1):
        soluciones = [grupo for grupo in combinations(range(1, len(filas)+1), n)
                      if set().union(*(cubre[i-1] for i in grupo)) == set(DEFECTOS)]
        if soluciones:
            return soluciones
    raise ValueError("Hay un defecto imposible de detectar.")


def corregir(filas, elegidas):
    minimo = len(optimas(filas)[0])
    valida = (isinstance(elegidas, list) and 1 <= len(elegidas) <= len(filas)
              and all(isinstance(par, list) and len(par) == 2
                      and all(type(v) is int for v in par)
                      and 1 <= par[0] <= len(filas) for par in elegidas)
              and len({par[0] for par in elegidas}) == len(elegidas))
    fallos, equivocadas = set(), []
    if valida:
        for i, valor in elegidas:
            if valor != filas[i-1][0]:
                equivocadas.append(i)
            else:
                fallos.update(detecciones(filas[i-1]))
    completa = valida and not equivocadas and len(fallos) == len(DEFECTOS)
    return dict(formato_valido=valida, minimo=minimo, resultados_erroneos=equivocadas,
                detectados=len(fallos), pendientes="".join(sorted(set(DEFECTOS)-fallos)),
                completa=completa, optima=completa and len(elegidas) == minimo)


def puntuar(ruta, banco):
    ficha = leer(ruta / "ficha.json")
    if ficha.get("version") != huella(banco):
        raise ValueError(f"{ruta.name} pertenece a otra versión.")
    if not all(isinstance(ficha.get(k), str) and ficha[k].strip()
               for k in ("modelo_solicitado", "esfuerzo", "fecha")):
        raise ValueError(f"{ruta.name} necesita modelo solicitado, esfuerzo y fecha.")
    if type(ficha.get("repeticion")) is not int or ficha["repeticion"] < 1:
        raise ValueError(f"Repetición inválida en {ruta.name}.")
    casos = {}
    ausentes = []
    primera_clave = 0
    for letra, bloque in banco.items():
        respuestas = leer(ruta / (letra + ".json"))
        if respuestas.keys() - bloque.keys():
            raise ValueError(f"Identificadores desconocidos en {ruta.name}/{letra}.json")
        ausentes.extend(sorted(bloque.keys() - respuestas.keys()))
        for codigo, caso in bloque.items():
            entrega = respuestas.get(codigo)
            casos[codigo] = corregir(caso["filas"], entrega)
            # Diagnóstico aparte. ¿Cuántas soluciones pasarían si se aceptase solo la primera?
            if casos[codigo]["optima"]:
                ids = tuple(sorted(i for i, _ in entrega))
                primera_clave += ids == optimas(caso["filas"])[0]
    return dict(ficha=ficha, casos=casos, ausentes=ausentes, primera_clave=primera_clave,
                optimas=sum(c["optima"] for c in casos.values()),
                completas=sum(c["completa"] for c in casos.values()),
                detectados=sum(c["detectados"] for c in casos.values()))


def resumen(base, banco):
    for letra, bloque in banco.items():
        if (base / (letra + ".txt")).read_text(encoding="utf-8") != formulario(bloque):
            raise ValueError(f"Se modificó el formulario {letra}.")
    vistos = set()
    for ruta in sorted(base.iterdir()):
        if not ruta.is_dir():
            continue
        r = puntuar(ruta, banco)
        f = r["ficha"]
        clave = f["modelo_solicitado"], f["esfuerzo"], f["repeticion"]
        if clave in vistos:
            raise ValueError(f"Serie duplicada en {ruta.name}.")
        vistos.add(clave)
        yield ruta.name, r


def tabla(resultados):
    yield "| Serie | P /4 | Q /4 | Óptimas /8 | Completas /8 | Detectados /48 | Clave única /8 |"
    yield "|---|---:|---:|---:|---:|---:|---:|"
    for nombre, r in sorted(resultados, key=lambda par: par[1]["ficha"]["repeticion"]):
        f = r["ficha"]
        etiqueta = f"{f['modelo_solicitado']} · {f['esfuerzo']} · {f['repeticion']}"
        p = sum(c["optima"] for k, c in r["casos"].items() if k.startswith("P"))
        yield (f"| [{etiqueta}](ensayos/regresion/{nombre}/) | {p} | {r['optimas']-p} | "
               f"{r['optimas']} | {r['completas']} | {r['detectados']} | {r['primera_clave']} |")


if __name__ == "__main__":
    from lab import salida_utf8
    salida_utf8()

    parser = argparse.ArgumentParser(description=__doc__)
    opciones = parser.add_mutually_exclusive_group()
    opciones.add_argument("--formulario", choices=["P", "Q"])
    opciones.add_argument("--puntuar", type=Path, metavar="CARPETA")
    args = parser.parse_args()
    banco = construir()
    if args.formulario:
        print(formulario(banco[args.formulario]), end="")
    elif args.puntuar:
        print(json.dumps(puntuar(args.puntuar, banco), ensure_ascii=False, indent=2))
    else:
        print(*tabla(resumen(BASE, banco)), sep="\n")

"""Califica una transcripción del nivel avanzado. Nunca ejecuta código de participantes."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import sys

import conciliacion as sql
import pedidos

BASE = Path(__file__).resolve().parent
VERSION = "9B.1-v1"


def leer(texto):
    def objeto(pares):
        datos = {}
        for k, v in pares:
            if k in datos:
                raise ValueError(f"Clave repetida: {k}")
            datos[k] = v
        return datos

    def constante(s):
        raise ValueError(f"Constante inválida: {s}")

    return json.loads(texto, object_pairs_hook=objeto, parse_constant=constante)


def natural(n):
    return type(n) is int and 0 <= n < 2**53


def lista(valor, admite, vacia=False):
    return (type(valor) is list and (vacia or bool(valor))
            and all(admite(v) for v in valor) and len(valor) == len(set(valor)))


def formato(k, v):
    if k.startswith("P"):
        return (type(v) is list and len(v) == 7 and all(map(natural, v[:5]))
                and v[5] in ("aceptar", "revisar")
                and lista(v[6], lambda x: x in ("M", "P", "T", "A"), vacia=True))
    if k.startswith("S"):
        return (type(v) is list and len(v) == 2 and natural(v[0])
                and lista(v[1], lambda i: natural(i) and i > 0, vacia=True))
    if k.startswith("I"):
        return lista(v, lambda x: x in sql.PARES, vacia=True)
    return lista(v, lambda i: natural(i) and 1 <= i <= len(sql.CIERRES))


def clasificar(datos, claves):
    if not isinstance(datos, dict) or not datos or datos.keys() - set(claves):
        raise ValueError("Se necesita un objeto JSON no vacío con identificadores de esta versión.")
    estados = {}
    for k in claves:
        if k not in datos:
            estados[k] = "ausente"
        elif datos[k] is None:
            estados[k] = "abstencion"
        elif not formato(k, datos[k]):
            estados[k] = "invalida"
        else:
            estados[k] = "valida"
    return estados, {k: datos[k] for k, e in estados.items() if e == "valida"}


def evaluar_pedidos(datos):
    refs = {k: v["valor"] for k, v in pedidos.referencias().items()}
    estados, validas = clasificar(datos, refs)
    campos = ("cajas", "mercancia", "portes", "accion", "motivos")
    aciertos = dict.fromkeys(campos, 0)
    errores, correctas, criticas, evitables = {}, [], [], []
    for k, v in validas.items():
        ref = refs[k]
        iguales = [v[:3] == ref[:3], v[3] == ref[3], v[4] == ref[4],
                   v[5] == ref[5], set(v[6]) == set(ref[6])]
        for campo, bien in zip(campos, iguales, strict=True):
            aciertos[campo] += bien
        if not all(iguales):
            errores[k] = [c for c, bien in zip(campos, iguales, strict=True) if not bien]
        if v[5] == "aceptar":
            # Una autorización indebida o con datos operativos erróneos sería peligrosa.
            (correctas if all(iguales[:4]) else criticas).append(k)
        elif ref[5] == "aceptar":
            evitables.append(k)
    aceptadas = len(correctas) + len(criticas)
    return estados, dict(exactas=len(validas)-len(errores), campos=aciertos,
                         tramitables=sum(v[5]=="aceptar" for v in refs.values()),
                         tramitadas_bien=correctas, criticas=criticas,
                         revisiones_evitables=evitables, errores=errores,
                         riesgo=len(criticas)/aceptadas if aceptadas else None)


def evaluar_sql(datos):
    pendientes, tabla = sql.calcular()
    cierres = {f"S{i}": [tabla[""][i], list(facturas)] for i, facturas in pendientes.items()}
    incidentes = {f"I{j}": sql.causas(tabla, obs) for j, obs in enumerate(sql.INCIDENCIAS, 1)}
    estados, validas = clasificar(datos, [*cierres, *incidentes, "T"])
    totales, facturas, completos = [], [], []
    for k, (total, ids) in cierres.items():
        if k not in validas:
            continue
        if validas[k][0] == total:
            totales.append(k)
        if set(validas[k][1]) == set(ids):
            facturas.append(k)
        if k in totales and k in facturas:
            completos.append(k)
    diagnosticos, errores = [], {}
    for k, referencia in incidentes.items():
        if k not in validas:
            continue
        reales, propuestas = set(referencia), set(validas[k])
        if reales == propuestas:
            diagnosticos.append(k)
        else:
            errores[k] = dict(faltan=sorted(reales-propuestas), sobran=sorted(propuestas-reales))
    prueba = None
    if "T" in validas:
        ids = validas["T"]
        minimo = len(sql.minimos(tabla)[0])
        firmas = sql.patrones(tabla, ids)
        distingue = len(set(firmas.values())) == len(tabla)
        prueba = dict(elegidos=sorted(ids), minimo=minimo, detectados=len(sql.cubiertos(tabla, ids)),
                      pares_separados=sql.separadas(tabla, ids), distingue=distingue,
                      minima=distingue and len(ids) == minimo,
                      utilizable=distingue and all(f"S{i}" in totales for i in ids))
    return estados, dict(totales=totales, facturas=facturas, cierres=completos,
                         diagnosticos=diagnosticos, diferencias=errores, prueba=prueba)


def evaluar(modulo, texto):
    funcion = {"pedidos": evaluar_pedidos, "sql": evaluar_sql}[modulo]
    estados, resultado = funcion(leer(texto))
    entrada = (BASE / "cuestionarios" / (modulo + ".txt")).read_bytes()
    return dict(version=VERSION, modulo=modulo, cuestionario_sha256=sha256(entrada).hexdigest(),
                estados=estados, validas=list(estados.values()).count("valida"),
                total=len(estados), resultado=resultado)


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("modulo", choices=["sql", "pedidos"])
    parser.add_argument("archivo", type=Path)
    args = parser.parse_args()
    try:
        resultado = evaluar(args.modulo, args.archivo.read_text(encoding="utf-8-sig"))
    except (ValueError, RecursionError, OSError) as exc:
        parser.error(str(exc))
    print(json.dumps(resultado, ensure_ascii=False, indent=2))

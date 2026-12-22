"""Inference Lab. Prepara formularios sin claves y corrige respuestas locales."""

import argparse
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path

from casos import datos, extraccion, instrucciones, planificacion, python, razonamiento, reto
from casos import decisiones_datos, decisiones_negocio, decisiones_plan, decisiones_python
from lab import decode

MODOS = {"quick": 2, "standard": 6, "deep": 12}
NIVELES = ("básica", "intermedia", "avanzada", "experta", "extrema")
REGLAS = (
    "Resuelve los 12 casos de forma independiente, sin herramientas ni búsquedas. "
    "Devuelve solo un objeto JSON con los 12 identificadores como claves únicas. "
    "Cada respuesta es un entero, texto, null o lista JSON según el enunciado. "
    "Usa números enteros sin comillas ni unidades, textos entre comillas dobles y "
    "listas con corchetes. Respeta el orden, los signos, las mayúsculas y los acentos. "
    "Sin explicaciones ni Markdown. Usa Python 3.12 y SQLite como referencia."
)

# Cada pareja de índices consecutivos selecciona dos casos para un formulario.
# Los índices parten de 1 en la lista de cada área, ordenada por dificultad prevista.
BASE = (2, 5, 7, 6, 4)
PLAN = [
    (razonamiento, BASE,
     [24,8, 14,17, 2,13, 4,19, 3,9, 21,20, 15,22, 7,10, 12,16, 6,1, 11,18, 23,5]),
    (datos, (3, 4, 8, 6, 3),
     [7,13, 16,3, 23,21, 8,10, 1,20, 9,4, 6,24, 17,15, 14,12, 22,18, 19,5, 11,2]),
    (python, BASE,
     [21,6, 11,17, 12,19, 24,5, 1,14, 15,10, 20,9, 22,7, 4,18, 2,13, 16,3, 23,8]),
    (instrucciones, (3, 5, 7, 6, 3),
     [18,10, 1,8, 17,11, 23,4, 6,14, 24,20, 12,3, 9,16, 13,22, 7,21, 2,15, 19,5]),
    (extraccion, BASE,
     [18,5, 21,11, 8,4, 1,20, 19,23, 3,9, 2,16, 7,13, 15,14, 24,12, 10,6, 17,22]),
    (planificacion, BASE,
     [8,17, 24,6, 10,4, 18,1, 22,16, 11,5, 7,19, 23,14, 3,2, 13,15, 20,12, 21,9]),
]


def construir():
    formularios = {f"{i:02}": {} for i in range(1, 13)}
    for posicion, (modulo, cantidades, orden) in enumerate(PLAN):
        area = modulo.__name__.split(".")[-1]
        casos = modulo.casos()
        niveles = [nivel for nivel, n in zip(NIVELES, cantidades) for _ in range(n)]
        if len(casos) != 24 or len(niveles) != 24 or sorted(orden) != list(range(1, 25)):
            raise ValueError(f"Distribución inválida en {area}")
        for pos, indice in enumerate(orden):
            numero = f"{pos // 2 + 1:02}"
            bloque = formularios[numero]
            # Alternar áreas y rotar el inicio para repartir el efecto de posición.
            columna = (posicion - pos // 2) % len(PLAN)
            turno = columna + (pos % 2) * len(PLAN) + 1
            codigo = f"F{numero}_{turno:02}"
            texto, solucion = casos[indice-1]
            bloque[codigo] = dict(area=area, indice=indice, nivel=niveles[indice-1],
                                  pregunta=texto, respuesta=solucion)
    return {n: dict(sorted(b.items())) for n, b in formularios.items()}


def enunciado(bloque):
    return REGLAS + "\n\n" + "\n\n".join(
        f"{codigo}\n{caso['pregunta']}" for codigo, caso in sorted(bloque.items()))


def huella(banco):
    texto = json.dumps(banco, ensure_ascii=False, sort_keys=True, allow_nan=False)
    return sha256(texto.encode()).hexdigest()


def leer(ruta):
    dato = decode(ruta.read_text(encoding="utf-8-sig"))
    if not isinstance(dato, dict):
        raise ValueError(f"{ruta.name} debe contener un objeto JSON.")
    return dato


def comprobar_ficha(carpeta, version):
    ficha = leer(carpeta / "ficha.json")
    if ficha.get("version") != version:
        raise ValueError("La carpeta pertenece a otra versión del banco.")
    return ficha


def preparar(carpeta, seleccion, version):
    if carpeta.exists():
        comprobar_ficha(carpeta, version)
    else:
        carpeta.mkdir()
        ficha = dict(version=version, modelo_solicitado=None, esfuerzo=None,
                     modelo_verificado=None, fecha=None, repeticion=1)
        (carpeta / "ficha.json").write_text(json.dumps(ficha, indent=2), encoding="utf-8")
    for numero, bloque in seleccion.items():
        ruta = carpeta / f"{numero}.txt"
        texto = enunciado(bloque) + "\n"
        if ruta.exists():
            if ruta.read_text(encoding="utf-8") != texto:
                raise ValueError(f"{ruta.name} modificado. No se sobrescribe.")
        else:
            with ruta.open("x", encoding="utf-8") as salida:
                salida.write(texto)


def coincide(valor, referencia):
    if type(valor) is not type(referencia):
        return False
    if isinstance(valor, list):
        return len(valor) == len(referencia) and all(
            coincide(v, r) for v, r in zip(valor, referencia))
    return valor == referencia


def comprobar_original(carpeta, numero, respuestas, ficha):
    """Comprueba que la normalización solo haya añadido null por claves ausentes."""
    original = carpeta / f"{numero}.original.json"
    vacio = carpeta / f"{numero}.original.txt"
    presentes = [p for p in (original, vacio) if p.exists()]
    if len(presentes) > 1:
        raise ValueError(f"{numero}: dos originales para el mismo formulario.")
    if "originales" in ficha:
        hashes = ficha["originales"]
        if not isinstance(hashes, dict):
            raise ValueError("Registro de originales inválido.")
        for p in (original, vacio):
            if (p.name in hashes) != p.exists():
                raise ValueError(f"El archivo {p.name} no coincide con el registro de originales.")
            if p.exists():
                texto = p.read_text(encoding="utf-8")
                if sha256(texto.encode()).hexdigest() != hashes[p.name]:
                    raise ValueError(f"Ha cambiado la huella de {p.name}.")
    if not presentes:
        return []
    if vacio.exists() and vacio.read_text(encoding="utf-8").strip():
        raise ValueError(f"{vacio.name} reservado para sesiones sin respuesta.")
    bruto = leer(original) if original.exists() else {}
    if not bruto.keys() < respuestas.keys():
        raise ValueError(f"{numero}: se esperaba un original con claves ausentes.")
    if not all(coincide(bruto.get(k), valor) for k, valor in respuestas.items()):
        raise ValueError(f"La copia de puntuación de {numero} altera el original.")
    return sorted(respuestas.keys() - bruto.keys())


def puntuar(carpeta, seleccion, version):
    ficha = comprobar_ficha(carpeta, version)
    if not all(isinstance(ficha.get(k), str) and ficha[k].strip()
               for k in ("modelo_solicitado", "esfuerzo", "fecha")):
        raise ValueError("Completa modelo_solicitado, esfuerzo y fecha en ficha.json.")
    if type(ficha.get("repeticion")) is not int or ficha["repeticion"] < 1:
        raise ValueError("Repetición inválida.")
    resultados = []
    ausentes = []
    estricto = 0
    for numero, bloque in seleccion.items():
        if (carpeta / f"{numero}.txt").read_text(encoding="utf-8") != enunciado(bloque) + "\n":
            raise ValueError(f"El formulario {numero} ha cambiado.")
        respuestas = leer(carpeta / f"{numero}.json")
        if respuestas.keys() != bloque.keys():
            raise ValueError(f"IDs incorrectos en {numero}.json")
        faltan = comprobar_original(carpeta, numero, respuestas, ficha)
        ausentes.extend(faltan)
        for codigo, caso in bloque.items():
            acierto = codigo not in faltan and coincide(respuestas[codigo], caso["respuesta"])
            if not faltan and acierto:
                estricto += 1
            resultados.append(dict(id=codigo, area=caso["area"], nivel=caso["nivel"],
                                    nulo_incorrecto=respuestas[codigo] is None and (
                                        codigo in faltan or caso["respuesta"] is not None),
                                    acierto=acierto))

    def resumen(campo):
        total = Counter(r[campo] for r in resultados)
        bien = Counter(r[campo] for r in resultados if r["acierto"])
        return {k: dict(aciertos=bien[k], total=n) for k, n in total.items()}

    return dict(ficha=ficha, ausentes=ausentes, estricto=estricto, aciertos=sum(r["acierto"] for r in resultados),
                total=len(resultados), areas=resumen("area"), niveles=resumen("nivel"),
                errores=[r["id"] for r in resultados if not r["acierto"]],
                nulos_incorrectos=[r["id"] for r in resultados if r["nulo_incorrecto"]])


def decisiones():
    """Dos formularios con tres preguntas independientes por área, sin casos repetidos."""
    fuentes = [
        ("negocio", decisiones_negocio.casos()),
        ("python", decisiones_python.casos()),
        ("datos", decisiones_datos.casos()),
        ("planificacion", decisiones_plan.casos()),
    ]
    banco = {"M": {}, "N": {}}
    for i, (letra, bloque) in enumerate(banco.items()):
        for vuelta in range(3):
            for j in range(4):
                area, casos = fuentes[(j + vuelta + 2*i) % 4]
                indice = 3*i + vuelta
                texto, respuesta = casos[indice]
                bloque[f"{letra}{len(bloque)+1:02}"] = dict(
                    area=area, indice=indice+1, nivel="decisiones",
                    pregunta=texto, respuesta=respuesta)
    return banco


def seleccionar(modo):
    if modo in ("reto", "decisiones"):
        banco = reto.construir() if modo == "reto" else decisiones()
        return banco, huella([REGLAS, banco])
    banco = construir()
    return dict(list(banco.items())[:MODOS[modo]]), huella([REGLAS, banco])


def comparar(carpetas, seleccion, version):
    """Puntúa los mismos formularios y muestra qué aciertos aporta cada serie."""
    if len(carpetas) != 2 or carpetas[0].samefile(carpetas[1]):
        raise ValueError("Selecciona dos carpetas de resultados distintas.")
    filas = []
    comunes = {k for bloque in seleccion.values() for k in bloque}
    for ruta in carpetas:
        r = puntuar(ruta, seleccion, version)
        errores = set(r["errores"])
        comunes.difference_update(r["nulos_incorrectos"])
        bloques = {n: len(f.keys() - errores) for n, f in seleccion.items()}
        filas.append((ruta.name, bloques, errores))
    primero, segundo = filas
    solo_a = sorted(segundo[2] - primero[2])
    solo_b = sorted(primero[2] - segundo[2])
    return dict(series=[dict(nombre=nombre, aciertos=sum(b.values()), por_formulario=b)
                        for nombre, b, _ in filas],
                sin_nulos_incorrectos_en_ambas=dict(
                    total=len(comunes), primera=len(comunes - primero[2]),
                    segunda=len(comunes - segundo[2])),
                solo_primera=solo_a, solo_segunda=solo_b,
                fallos_comunes=sorted(primero[2] & segundo[2]))


def resumir(carpeta, seleccion, version):
    """Una fila por configuración. Evita contar dos veces la misma repetición."""
    series = {}
    for ruta in sorted(carpeta.iterdir()):
        if not ruta.is_dir():
            continue
        r = puntuar(ruta, seleccion, version)
        ficha = r["ficha"]
        clave = (ficha["modelo_solicitado"], ficha["esfuerzo"])
        rep = ficha["repeticion"]
        grupo = series.setdefault(clave, {})
        if rep in grupo:
            raise ValueError(f"{ruta.name}: repetición duplicada para {clave}.")
        grupo[rep] = r
    if not series:
        raise ValueError("No hay carpetas de resultados.")
    resultado = []
    for (modelo, esfuerzo), grupo in sorted(series.items()):
        orden = [grupo[rep] for rep in sorted(grupo)]
        fallos = [set(r["errores"]) for r in orden]
        resultado.append(dict(
            modelo_solicitado=modelo, esfuerzo=esfuerzo, repeticiones=sorted(grupo),
            casos_distintos=orden[0]["total"], respuestas=sum(r["total"] for r in orden),
            aciertos=sum(r["aciertos"] for r in orden),
            por_formulario={n:[len(b.keys() - errores) for errores in fallos]
                            for n,b in seleccion.items()},
            nulos_incorrectos=sum(len(r["nulos_incorrectos"]) for r in orden),
            fallos_en_todos=sorted(set.intersection(*fallos)),
            cambios_de_acierto=sorted(set.union(*fallos) - set.intersection(*fallos)),
        ))
    return resultado


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("modo", choices=[*MODOS, "reto", "decisiones"])
    acciones = parser.add_mutually_exclusive_group()
    acciones.add_argument("--preparar", type=Path, metavar="CARPETA")
    acciones.add_argument("--puntuar", type=Path, metavar="CARPETA")
    acciones.add_argument("--formulario", metavar="N")
    acciones.add_argument("--resumir", type=Path, metavar="CARPETA")
    acciones.add_argument("--comparar", type=Path, nargs=2, metavar=("PRIMERA", "SEGUNDA"))
    args = parser.parse_args()
    seleccion, version = seleccionar(args.modo)
    if args.formulario is not None:
        numero = args.formulario.upper()
        if numero.isdecimal():
            numero = f"{int(numero):02}"
        if numero not in seleccion:
            parser.error("Ese formulario queda fuera del modo solicitado.")
        print(enunciado(seleccion[numero]))
    elif args.resumir:
        print(json.dumps(resumir(args.resumir, seleccion, version), indent=2, ensure_ascii=False))
    elif args.comparar:
        print(json.dumps(comparar(args.comparar, seleccion, version), indent=2, ensure_ascii=False))
    elif args.puntuar:
        print(json.dumps(puntuar(args.puntuar, seleccion, version), indent=2, ensure_ascii=False))
    else:
        if args.preparar:
            preparar(args.preparar, seleccion, version)
            print("Carpeta preparada:", args.preparar)
        casos = [c for bloque in seleccion.values() for c in bloque.values()]
        print(f"{args.modo}: {len(casos)} casos en {len(seleccion)} formularios")
        print("Dificultad prevista:", dict(Counter(c["nivel"] for c in casos)))
        print("Versión:", version)


if __name__ == "__main__":
    from lab import salida_utf8
    salida_utf8()

    try:
        main()
    except (OSError, ValueError, TypeError) as error:
        raise SystemExit(str(error)) from error

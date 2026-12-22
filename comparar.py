"""Reproduce sin red un estudio exportado por comparar.html."""
import argparse
from datetime import date
from hashlib import sha256
import json
import re
from pathlib import Path

import evaluar
import exportar_panel
from lab import decode, salida_utf8

FORMATO = "inference-lab/reto-1"
ACTUAL = "inference-lab/reto-2"
CORRECTOR = "exacto-2"
ESTADOS = ("recibido", "proveedor", "tiempo", "formato", "no_enviado")
MEDIDAS = exportar_panel.MEDIDAS
CAMPOS = ("proveedor", "modelo", "esfuerzo", "canal", "fecha")


def respuesta_valida(valor):
    if valor is None or isinstance(valor, str):
        return True
    if type(valor) is int:
        return abs(valor) < 2**53
    return isinstance(valor, list) and all(respuesta_valida(v) for v in valor)


def importar(entregas, ids, *, pedidos=False):
    """Una entrega combinada o un objeto por formulario, sin completar huecos."""
    if not isinstance(entregas, list) or not 1 <= len(entregas) <= 2:
        raise ValueError("Se necesita uno o dos objetos JSON.")
    respuestas = {}
    for texto in entregas:
        if not isinstance(texto, str):
            raise ValueError("Se esperaba el texto JSON original.")
        datos = decode(texto.strip().removeprefix("\ufeff"))
        if not isinstance(datos, dict):
            raise ValueError("La entrega debe ser un objeto JSON.")
        for k, valor in datos.items():
            if k not in ids or k in respuestas:
                raise ValueError(f"Identificador desconocido o repetido: {k}")
            # En pedidos, lab.orders deriva a revisión cada línea inválida por separado.
            if not pedidos and not respuesta_valida(valor):
                raise ValueError(f"{k}: usa enteros seguros, textos, listas o null.")
            respuestas[k] = valor
    return respuestas


def banco_local():
    """El cálculo de v2 no necesita los archivos de las rondas históricas."""
    bloques, version = evaluar.seleccionar("reto")
    preguntas = {k: [c["area"], c["pregunta"], c["respuesta"]]
                 for bloque in bloques.values() for k, c in bloque.items()}
    return dict(version=version, preguntas=preguntas)


def huella(datos):
    # El esquema solo incluye claves ASCII, enteros seguros, textos, listas y null.
    texto = json.dumps(datos, ensure_ascii=False, sort_keys=True,
                       separators=(",", ":"), allow_nan=False)
    return sha256(texto.encode("utf-8")).hexdigest()


def crear(series):
    """Sella el historial de entrada. Las puntuaciones se calculan al abrir."""
    datos = dict(formato=ACTUAL, version=banco_local()["version"],
                 corrector=CORRECTOR, series=series)
    estudio = dict(**datos, sha256=huella(datos))
    comparar(estudio)
    return estudio


def migrar(series, catalogo):
    archivos = {d["carpeta"]: (m, n, d) for m, grupo in catalogo["modelos"].items()
                for n, d in grupo.items()}
    for serie in series:
        if not isinstance(serie, dict):
            raise ValueError("Configuración inválida.")
        if set(serie) == {"archivo"}:
            clave = serie["archivo"]
            if not isinstance(clave, str) or clave not in archivos:
                raise ValueError("El registro histórico no existe.")
            modelo, esfuerzo, datos = archivos[clave]
            respuestas = {k: v for k, v in datos["respuestas"].items()
                          if k not in datos["ausentes"]}
            serie = dict(proveedor="OpenAI", modelo=modelo, esfuerzo=esfuerzo,
                         canal="Codex", fecha=datos["fecha"], archivo=clave,
                         entregas=[json.dumps(respuestas, ensure_ascii=False)])
        elif set(serie) == {*CAMPOS, "entregas"}:
            serie = dict(serie, archivo=None)
        else:
            raise ValueError("Revisa los campos de la configuración.")
        yield dict(**serie, vuelta=1, formularios=dict(X="recibido", Y="recibido"),
                   medidas=dict.fromkeys(MEDIDAS))


def validar(serie, *, bloques=("X", "Y"), archivo_repetible=False):
    campos = {*CAMPOS, "archivo", "entregas", "vuelta", "formularios", "medidas"}
    if isinstance(serie, dict) and "captura" in serie:
        if serie["captura"] not in ("chatgpt", "gemini", "simulada") or serie.get("archivo") is not None:
            raise ValueError("Origen de ejecución inválido.")
        campos.add("captura")
    if not isinstance(serie, dict) or set(serie) != campos:
        raise ValueError("Revisa los campos de la ejecución.")
    for k in CAMPOS:
        v = serie[k]
        if not isinstance(v, str) or not 1 <= len(v.strip()) <= 100:
            raise ValueError(f"Campo inválido: {k}")
    fecha = serie["fecha"].strip()
    if date.fromisoformat(fecha).isoformat() != fecha:
        raise ValueError("Usa una fecha AAAA-MM-DD.")
    vuelta = serie["vuelta"]
    if type(vuelta) is not int or not 1 <= vuelta < 2**53:
        raise ValueError("Vuelta inválida.")
    archivo = serie["archivo"]
    if archivo is not None and (not isinstance(archivo, str) or not archivo.strip()
                                or len(archivo) > 100 or (vuelta != 1 and not archivo_repetible)):
        raise ValueError("Identificador de archivo inválido.")
    formas = serie["formularios"]
    if (not isinstance(formas, dict) or set(formas) != set(bloques)
            or any(v not in ESTADOS for v in formas.values())):
        raise ValueError("Estado de formulario inválido.")
    medidas = serie["medidas"]
    if not isinstance(medidas, dict) or set(medidas) != set(MEDIDAS):
        raise ValueError("Medidas inválidas.")
    for k, v in medidas.items():
        if v is None:
            continue
        if k == "coste_usd":
            if not isinstance(v, str) or not re.fullmatch(r"[0-9]+(?:\.[0-9]+)?", v):
                raise ValueError("Coste inválido.")
        elif type(v) is not int or not 0 <= v < 2**53:
            raise ValueError(f"Medida inválida: {k}")


def desglosar(serie, preguntas):
    validar(serie)
    formas = serie["formularios"]
    disponibles = {k for k in preguntas if formas[k[0]] == "recibido"}
    if disponibles:
        respuestas = importar(serie["entregas"], disponibles)
    elif serie["entregas"] != []:
        raise ValueError("No se admiten respuestas para formularios fallidos.")
    else:
        respuestas = {}

    estados = {}
    for k, (_, _, referencia) in preguntas.items():
        if k not in disponibles:
            estado = "sin_evaluar"
        elif k not in respuestas:
            estado = "ausente"
        elif evaluar.coincide(respuestas[k], referencia):
            estado = "acierto"
        elif respuestas[k] is None:
            estado = "nulo"
        else:
            estado = "error"
        estados[k] = estado
    meta = {k: serie[k].strip() for k in CAMPOS}
    origen = "archivo" if serie["archivo"] is not None else serie.get("captura", "manual")
    return dict(**meta, origen=origen, archivo=serie["archivo"], vuelta=serie["vuelta"],
                criterio_vacios="historico_codex" if origen == "archivo" else "por_estado",
                formularios_sin_claves=[letra for letra in "XY" if formas[letra] == "recibido"
                                        and not any(k.startswith(letra) for k in respuestas)],
                formularios=formas, medidas=serie["medidas"], evaluadas=len(disponibles),
                aciertos=list(estados.values()).count("acierto"),
                errores=list(estados.values()).count("error"),
                omisiones=sum(e in ("ausente", "nulo") for e in estados.values()),
                estados=estados)


def comparar(estudio, catalogo=None):
    if not isinstance(estudio, dict) or estudio.get("formato") not in (FORMATO, ACTUAL):
        raise ValueError("El archivo no es un estudio de Reto.")
    series = estudio.get("series")
    if not isinstance(series, list) or len(series) < 2:
        raise ValueError("Selecciona al menos dos ejecuciones.")
    if estudio["formato"] == ACTUAL:
        if set(estudio) != {"formato", "version", "corrector", "series", "sha256"}:
            raise ValueError("Campos de estudio inválidos.")
        if estudio["corrector"] != CORRECTOR:
            raise ValueError("La versión del corrector no coincide.")
        if estudio["sha256"] != huella({k: v for k, v in estudio.items() if k != "sha256"}):
            raise ValueError("La huella del estudio no coincide.")
        catalogo = banco_local()
    else:
        catalogo = catalogo or exportar_panel.reto()
        series = migrar(series, catalogo)
    if estudio.get("version") != catalogo["version"]:
        raise ValueError("La versión del banco no coincide.")
    ids = catalogo["preguntas"]
    filas = [desglosar(s, ids) for s in series]
    claves = {tuple(f[k] for k in (*CAMPOS, "vuelta")) for f in filas}
    if len(claves) != len(filas):
        raise ValueError("Ejecución duplicada. Cambia la vuelta si has repetido la prueba.")
    cambios = [k for k in ids if len({f["estados"][k] == "acierto" for f in filas
                                      if f["estados"][k] != "sin_evaluar"}) > 1]
    return dict(version=catalogo["version"], corrector=CORRECTOR, preguntas=len(ids),
                series=filas, diferencias=cambios, omisiones=sum(f["omisiones"] for f in filas),
                sin_evaluar=sum(len(ids) - f["evaluadas"] for f in filas))


if __name__ == "__main__":
    salida_utf8()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("estudio", type=Path)
    args = parser.parse_args()
    try:
        resultado = comparar(evaluar.leer(args.estudio))
        print(json.dumps(resultado, ensure_ascii=False, indent=2))
    except (OSError, ValueError, RecursionError) as error:
        parser.error(str(error))

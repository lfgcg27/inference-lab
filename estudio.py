"""Estudio local unificado. Se conservan las entradas y se recalcula cada resultado."""
import argparse
from copy import deepcopy
import json
from pathlib import Path

import comparar
import evaluar
import exportar_panel
import lab
import regresion

FORMATO = "inference-lab/estudio-1"
MODULOS = ("general", "pedidos", "sql")


def _identidad(serie):
    return tuple(serie[k].strip() for k in comparar.CAMPOS) + (serie["vuelta"],)


def evaluar_modulo(nombre, modulo):
    if not isinstance(modulo, dict) or not isinstance(modulo.get("protocolo"), str):
        raise ValueError(f"{nombre}: falta el protocolo.")
    cabecera, bloques = exportar_panel.banco_aplicado(nombre, modulo["protocolo"])
    if (set(modulo) != {*cabecera, "series"}
            or any(modulo[k] != valor for k, valor in cabecera.items())):
        raise ValueError(f"{nombre}: revisa la versión del banco, protocolo y corrector.")
    if not isinstance(modulo["series"], list) or not modulo["series"]:
        raise ValueError(f"{nombre}: falta la ejecución.")
    vistos, resultados = set(), []
    for serie in modulo["series"]:
        comparar.validar(serie, bloques=bloques, archivo_repetible=(nombre == "sql"))
        if cabecera["protocolo"] == "sql-2":
            estados = serie["formularios"]
            if estados["P"] != estados["Q"] or (estados["P"] == "recibido" and
                    (not isinstance(serie["entregas"], list) or len(serie["entregas"]) != 1)):
                raise ValueError("SQL: las dos consultas comparten un único envío.")
        clave = _identidad(serie)
        if clave in vistos:
            raise ValueError(f"{nombre}: ejecución duplicada.")
        vistos.add(clave)
        disponibles = {k: caso for letra, grupo in bloques.items()
                       if serie["formularios"][letra] == "recibido" for k, caso in grupo.items()}
        if disponibles:
            respuestas = comparar.importar(serie["entregas"], disponibles,
                                           pedidos=nombre == "pedidos" and serie["archivo"] is None)
        elif serie["entregas"] != []:
            raise ValueError(f"{nombre}: hay respuestas de una prueba no recibida.")
        else:
            respuestas = {}
        # Una solicitud fallida nunca cuenta como una decisión de negocio o una prueba SQL.
        resultado = None
        if disponibles and nombre == "pedidos":
            recibidas = {k: respuestas.get(k) for k in disponibles}
            resultado = lab.orders(recibidas, disponibles)
        elif disponibles:
            resultado = {k: regresion.corregir(filas, respuestas.get(k))
                         for k, filas in disponibles.items()}
        resultados.append(dict(evaluadas=len(disponibles),
                               sin_evaluar=sum(map(len, bloques.values())) - len(disponibles),
                               ausentes=sorted(disponibles.keys() - respuestas.keys()),
                               resultado=resultado))
    return resultados


def revisar(doc):
    """Valida incluso los módulos que no están visibles. No confía en notas importadas."""
    if (not isinstance(doc, dict) or doc.get("formato") != FORMATO
            or set(doc) != {"formato", "sha256", *MODULOS}):
        raise ValueError("Formato o campos de estudio no reconocidos.")
    if not any(doc[k] is not None for k in MODULOS):
        raise ValueError("El estudio está vacío.")
    if doc["sha256"] != comparar.huella({k: v for k, v in doc.items() if k != "sha256"}):
        raise ValueError("La huella del estudio unificado no coincide.")
    general = doc["general"]
    resultado = dict.fromkeys(MODULOS)
    if general is not None:
        if not isinstance(general, dict) or general.get("formato") != comparar.ACTUAL:
            raise ValueError("El bloque general debe ser un estudio Reto v2.")
        # Incluye las diferencias entre aciertos. Son una vista de las mismas respuestas.
        resultado["general"] = comparar.comparar(general)
    for nombre in ("pedidos", "sql"):
        if doc[nombre] is not None:
            resultado[nombre] = evaluar_modulo(nombre, doc[nombre])
    return resultado


def crear(*, general=None, pedidos=None, sql=None):
    """Los módulos ausentes quedan a null. Las copias no comparten datos con el original."""
    base = deepcopy(dict(formato=FORMATO, general=general, pedidos=pedidos, sql=sql))
    doc = dict(**base, sha256=comparar.huella(base))
    revisar(doc)
    return doc


def abrir(datos):
    """Acepta un estudio unificado o una comparación de cualquiera de las dos versiones."""
    if not isinstance(datos, dict):
        raise ValueError("Se necesita un objeto JSON.")
    if datos.get("formato") == FORMATO:
        revisar(datos)
        return deepcopy(datos)
    if datos.get("formato") == comparar.FORMATO:
        if set(datos) != {"formato", "version", "series"}:
            raise ValueError("Campos no reconocidos en Reto v1.")
        archivo = exportar_panel.reto()
        # Verificar la versión de origen antes de que crear() selle con la versión instalada.
        comparar.comparar(datos, archivo)
        datos = comparar.crear(list(comparar.migrar(datos["series"], archivo)))
    return crear(general=datos)


def _mismo_registro(a, b):
    if a == b:
        return True
    # El navegador compacta el JSON de las copias de archivo. Respetar el texto
    # exacto de entregas manuales o de proveedor, incluso sus espacios.
    if a["archivo"] is None or any(a[k] != b.get(k) for k in a if k != "entregas"):
        return False
    return [lab.decode(t) for t in a["entregas"]] == [lab.decode(t) for t in b["entregas"]]


def _pendiente_automatico(serie):
    return (serie.get("captura") in ("chatgpt", "gemini", "simulada")
            and serie["archivo"] is None and not serie["entregas"]
            and all(v == "no_enviado" for v in serie["formularios"].values())
            and all(v is None for v in serie["medidas"].values()))


def _combinar_fila(a, b):
    if _mismo_registro(a, b):
        return a
    # Nunca se mezclan partes de intentos distintos, aunque solo faltase Y.
    if a.get("captura") == b.get("captura"):
        for pendiente, intento in ((a, b), (b, a)):
            if (_pendiente_automatico(pendiente)
                    and any(v != "no_enviado" for v in intento["formularios"].values())):
                return intento
    return None


def unir(*documentos):
    """Incorpora estudios completos. Una coincidencia exacta se conserva una sola vez."""
    bloques = dict.fromkeys(MODULOS)
    for datos in documentos:
        doc = abrir(datos)
        for nombre in MODULOS:
            nuevo = doc[nombre]
            anterior = bloques[nombre]
            if nuevo is None:
                continue
            if anterior is None:
                bloques[nombre] = nuevo
                continue
            if nombre != "general" and anterior["protocolo"] != nuevo["protocolo"]:
                raise ValueError(f"{nombre}: usa archivos separados para cuestionarios diferentes.")
            existentes = {_identidad(s): s for s in anterior["series"]}
            for serie in nuevo["series"]:
                clave = _identidad(serie)
                if clave in existentes:
                    serie = _combinar_fila(existentes[clave], serie)
                    if serie is None:
                        raise ValueError(f"{nombre}: misma ejecución con contenido distinto. "
                                         "Conserva ambos archivos o identifica una nueva vuelta.")
                existentes[clave] = serie
            anterior["series"] = list(existentes.values())
            if nombre == "general":
                bloques[nombre] = comparar.crear(anterior["series"])
    return crear(**bloques)


def historico(nombre):
    """Proyecta los registros sintéticos incluidos. Nunca consulta carpetas personales."""
    if nombre == "general":
        catalogo = exportar_panel.reto()
        ids = [{"archivo": d["carpeta"]} for grupo in catalogo["modelos"].values()
               for d in grupo.values()]
        return crear(general=comparar.crear(list(comparar.migrar(ids, catalogo))))
    cabecera, bloques = exportar_panel.banco_aplicado(nombre)
    series = exportar_panel.series_aplicadas(nombre, bloques)
    return crear(**{nombre: dict(**cabecera, series=series)})


def guardar(ruta, doc):
    """Escritura exclusiva. Para la vista anterior se puede extraer el bloque general."""
    abrir(doc)
    texto = json.dumps(doc, ensure_ascii=False, indent=2) + "\n"
    with ruta.open("x", encoding="utf-8", newline="\n") as salida:
        salida.write(texto)


def main():
    lab.salida_utf8()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archivos", type=Path, nargs="*", help="JSON de Reto o de estudio")
    parser.add_argument("--historico", choices=MODULOS, nargs="+", default=[],
                        help="Añadir solo los módulos indicados del archivo de demostración")
    salida = parser.add_mutually_exclusive_group()
    salida.add_argument("--guardar", type=Path, help="Guardar en un archivo nuevo")
    salida.add_argument("--extraer-general", type=Path, help="Exportar Reto v2 para comparar.html")
    args = parser.parse_args()
    if not args.archivos and not args.historico:
        parser.error("Indica un estudio o selecciona módulos con --historico.")
    try:
        entradas = [evaluar.leer(p) for p in args.archivos]
        entradas.extend(historico(m) for m in args.historico)
        doc = unir(*entradas)
        informe = revisar(doc)
        for k in MODULOS:
            titulo = "SQL" if k == "sql" else k.capitalize()
            if doc[k] is None:
                print(titulo, "· sin datos")
                continue
            evaluaciones = informe[k]["series"] if k == "general" else informe[k]
            print(titulo, "· ejecuciones", len(evaluaciones),
                  "· casos evaluados", sum(e["evaluadas"] for e in evaluaciones))
        if args.guardar:
            guardar(args.guardar, doc)
        if args.extraer_general:
            if doc["general"] is None:
                raise ValueError("Este estudio no contiene una comparación general.")
            guardar(args.extraer_general, doc["general"])
    except (OSError, ValueError, RecursionError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()

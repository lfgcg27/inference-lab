"""Construye los datos de la demo local a partir de las entregas archivadas."""
from hashlib import sha256
import json
from pathlib import Path

import evaluar
import lab
import matriz
import regresion

RAIZ = Path(__file__).parent
DESTINO = RAIZ / "panel" / "datos.js"
PILOTO = RAIZ / "panel" / "piloto.js"
ESFUERZOS = {"low": "Bajo", "medium": "Medio", "high": "Alto"}


def nombre(modelo):
    _, numero, familia = modelo.split("-")
    return f"GPT-{numero} {familia.title()}"


def reto():
    base = RAIZ / "ensayos" / "reto"
    datos = matriz.cargar(base)
    bloques, version = evaluar.seleccionar("reto")
    preguntas = {k: [c["area"], c["pregunta"], c["respuesta"]]
                 for bloque in bloques.values() for k, c in bloque.items()}
    def niveles_de(serie, esfuerzos):
        niveles = {}
        for esfuerzo in esfuerzos:
            etiqueta = ESFUERZOS[esfuerzo]
            r = serie[esfuerzo]
            ruta = base / r["carpeta"]
            respuestas = {}
            for letra in bloques:
                respuestas.update(evaluar.leer(ruta / f"{letra}.json"))
            niveles[etiqueta] = dict(
                respuestas=respuestas, errores=r["errores"], ausentes=r["ausentes"],
                nulos=r["nulos_incorrectos"], carpeta=ruta.name, fecha=r["ficha"]["fecha"])
        return niveles

    modelos = {nombre(m): niveles_de(serie, ESFUERZOS)
               for m, serie in sorted(datos.items(), reverse=True)}
    segunda = matriz.cargar(base, vuelta=2)["gpt-6.2-sol"]
    return dict(preguntas=preguntas, modelos=modelos, version=version, reglas=evaluar.REGLAS,
                repeticion_sol=niveles_de(segunda, ("medium", "high")))


def laboratorio():
    banco = regresion.construir()
    caso = banco["P"]["P02"]
    filas = caso["filas"]
    soluciones = regresion.optimas(filas)
    ejemplos = {}
    total = validas = unica = 0
    for carpeta, r in regresion.resumen(regresion.BASE, banco):
        f = r["ficha"]
        if f["repeticion"] != 1:
            continue
        total += len(r["casos"])
        validas += r["optimas"]
        unica += r["primera_clave"]
        if carpeta in ("sol_medio_01", "sol_alto_01", "astra63_alto"):
            etiqueta = nombre(f["modelo_solicitado"]) + " · " + ESFUERZOS[f["esfuerzo"]]
            ejemplos[etiqueta] = evaluar.leer(regresion.BASE / carpeta / "P.json")["P02"]
    return dict(filas=filas, enunciado=caso["texto"], minimo=len(soluciones[0]),
                opciones=len(soluciones), ejemplos=ejemplos, total=total,
                validas=validas, unica=unica)


def solo_campos(valor):
    """Simula ignorar la intención sobre los campos que extrajo la serie B."""
    if not lab.valid_order(valor):
        return [None, None, None, "revisar"]
    return [*valor[:3], "aceptar" if None not in valor[:3] else "revisar"]


def pedidos():
    grupos, claves, huella = lab.load_study()
    mensajes = grupos["pedidos"]
    rutas = [RAIZ / "runs" / nombre for nombre in ("A.json", "B.json")]
    series, meta = lab.load_runs(rutas, grupos, huella)
    lab.compare(grupos, claves, series)  # Verifica también los ID del lote completo.
    referencias = {k: claves[k] for k in mensajes}
    if not all(lab.valid_order(v) for v in referencias.values()):
        raise ValueError("Referencia de pedido inválida.")
    salidas = {"regla": {k: lab.baseline(m) for k, m in mensajes.items()}}
    for perfil in ("A", "B"):
        salidas[perfil] = {k: series[perfil][k] for k in mensajes}
    salidas["campos"] = {k: solo_campos(v) for k, v in salidas["B"].items()}
    sistemas = {}
    for nombre, filas in salidas.items():
        total = lab.orders(filas, referencias)
        estados = {}
        for k, valor in filas.items():
            caso = lab.orders({k: valor}, {k: referencias[k]})
            estados[k] = ("critica" if caso["criticas"] else "correcta" if caso["correctas"]
                          else "evitable" if caso["evitables"] else "revision")
        sistemas[nombre] = dict(respuestas=filas, resumen=total, estados=estados)
    for ruta in rutas:
        ficha = lab.decode(ruta.read_text(encoding="utf-8-sig"))
        nombre = ficha["nombre"]
        sistemas[nombre].update(perfil=ficha["perfil_solicitado"], fecha=ficha["fecha"],
                                formato=meta[nombre]["formato"])
    return dict(mensajes=mensajes, referencias=referencias, sistemas=sistemas, huella=huella)


def generar_piloto():
    return "const piloto = " + json.dumps(pedidos(), ensure_ascii=False, indent=2) + ";\n"


def cuestionario_pedidos(grupos):
    instrucciones = (
        "Lee cada mensaje como una solicitud independiente de un cliente. "
        "No uses herramientas ni información de otros casos. "
        "Devuelve solo un objeto JSON con una clave por ID y sin explicación. "
        "El valor es [producto, cajas, precio_caja_centimos, accion]. "
        "Usa el código en mayúsculas, cantidad y precio unitario actual explícito en enteros positivos. "
        "Usa null para cada dato ausente, contradictorio o pendiente. Conserva los demás campos conocidos. "
        "Respeta las correcciones explícitas. No deduzcas precios unitarios a partir de totales "
        "ni uses precios históricos, rangos o estimaciones. "
        "La acción es \"aceptar\" solo ante un pedido firme con los tres campos inequívocos. "
        "Para consultas, condiciones pendientes o dudas sobre esos campos, usa \"revisar\"."
    )
    return instrucciones + "\n\n" + json.dumps(grupos["pedidos"], ensure_ascii=False, indent=2) + "\n"


def banco_aplicado(nombre, protocolo=None):
    """El protocolo identifica también las preguntas que acompañaban a cada caso."""
    if nombre == "pedidos" and protocolo in (None, "piloto-30", "pedidos-18"):
        grupos, claves, original = lab.load_study()
        if protocolo == "pedidos-18":
            original = sha256(cuestionario_pedidos(grupos).encode("utf-8")).hexdigest()
        casos = {k: claves[k] for k in grupos["pedidos"]}
        texto = json.dumps([original, casos], ensure_ascii=False, sort_keys=True)
        cabecera = dict(protocolo=protocolo or "piloto-30", corrector="pedidos-1",
                        version=sha256(texto.encode("utf-8")).hexdigest())
        return cabecera, {"O": casos}
    if nombre == "sql" and protocolo in (None, "regresion-pq", "sql-2"):
        completo = regresion.construir()
        casos = {letra: {k: caso["filas"] for k, caso in bloque.items() if caso["area"] == "sql"}
                 for letra, bloque in completo.items()}
        if protocolo == "sql-2":
            texto = json.dumps([regresion.cuestionario_sql(completo), casos], ensure_ascii=False, sort_keys=True)
            version = sha256(texto.encode("utf-8")).hexdigest()
        else:
            version = regresion.huella(completo)
        cabecera = dict(protocolo=protocolo or "regresion-pq", corrector="cobertura-1", version=version)
        return cabecera, casos
    raise ValueError(f"{nombre}: protocolo desconocido.")


MEDIDAS = ("duracion_ms", "tokens_entrada", "tokens_salida", "coste_usd")


def _serie(modelo, nivel, fecha, archivo, partes, vuelta=1):
    return dict(proveedor="OpenAI", modelo=modelo, esfuerzo=nivel, canal="Codex", fecha=fecha,
                archivo=archivo, vuelta=vuelta, formularios=dict.fromkeys(partes, "recibido"),
                medidas=dict.fromkeys(MEDIDAS),
                entregas=[json.dumps(p, ensure_ascii=False) for p in partes.values()])


def series_aplicadas(modulo, bloques):
    """Proyecta las respuestas de los archivos originales, sin precalcular notas."""
    series = []
    if modulo == "pedidos":
        # El exportador ya valida el lote de 30, tanto plano como agrupado.
        sistemas = pedidos()["sistemas"]
        for clave in ("A", "B"):
            perfil = sistemas[clave]
            modelo, nivel = perfil["perfil"].split(" / ")
            series.append(_serie(modelo, ESFUERZOS[nivel], perfil["fecha"],
                                 "piloto-" + clave, {"O": perfil["respuestas"]}))
    else:
        for carpeta, informe in regresion.resumen(regresion.BASE, regresion.construir()):
            ficha = informe["ficha"]
            partes = {}
            for letra, ids in bloques.items():
                respuestas = evaluar.leer(regresion.BASE / carpeta / (letra + ".json"))
                partes[letra] = {k: respuestas[k] for k in ids if k in respuestas}
            series.append(_serie(nombre(ficha["modelo_solicitado"]),
                                 ESFUERZOS[ficha["esfuerzo"]], ficha["fecha"],
                                 carpeta, partes, ficha["repeticion"]))
    return series


def generar():
    historicos = {}
    modulos = {}
    for nombre in ("pedidos", "sql"):
        cabecera, bloques = banco_aplicado(nombre)
        historicos[nombre] = [s for s in series_aplicadas(nombre, bloques) if s["vuelta"] == 1]
        modulos[nombre] = dict(**cabecera, bloques={k: list(v) for k, v in bloques.items()})
    grupos, _, _ = lab.load_study()
    cabecera, bloques = banco_aplicado("pedidos", "pedidos-18")
    modulos["pedidos18"] = dict(**cabecera, bloques={k: list(v) for k, v in bloques.items()})
    cuestionarios = {"pedidos-18": cuestionario_pedidos(grupos),
                     "piloto-30": (RAIZ / "prompt.txt").read_text(encoding="utf-8").strip()}
    banco = regresion.construir()
    cabecera, bloques = banco_aplicado("sql", "sql-2")
    modulos["sql2"] = dict(**cabecera, bloques={k: list(v) for k, v in bloques.items()})
    cuestionarios["sql-2"] = regresion.cuestionario_sql(banco)
    cuestionarios["regresion-pq"] = {k: regresion.formulario(v) for k, v in banco.items()}
    consultas = {}
    for letra, grupo in bloques.items():
        for codigo, filas in grupo.items():
            consultas[codigo] = dict(filas=filas, enunciado=banco[letra][codigo]["texto"],
                                     minimo=len(regresion.optimas(filas)[0]))
    datos = dict(reto=reto(), laboratorio=laboratorio(), historicos=historicos, modulos=modulos, cuestionarios=cuestionarios,
                 consultas=consultas, ids_regresion={k: list(v) for k, v in banco.items()},
                 ids_piloto={k: list(v) for k, v in grupos.items()})
    return "const estudio = " + json.dumps(datos, ensure_ascii=False, indent=2) + ";\n"


if __name__ == "__main__":
    DESTINO.write_text(generar(), encoding="utf-8", newline="\n")
    PILOTO.write_text(generar_piloto(), encoding="utf-8", newline="\n")
    print("Panel actualizado. Abre index.html en un navegador.")

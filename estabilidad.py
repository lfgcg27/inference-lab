"""Compara dos vueltas de Reto en orden inverso sin contactar con proveedores."""
import argparse
import json
from pathlib import Path

import comparar
import evaluar
from lab import salida_utf8


def configurar(documentos):
    """Usa la primera pareja como referencia. Lee el orden declarado en cada archivo."""
    vueltas = []
    for doc in documentos:
        if not isinstance(doc, dict) or doc.get("formato") != comparar.ACTUAL:
            raise ValueError("Se necesita un estudio v2 de Reto.")
        filas = comparar.comparar(doc)["series"]
        if len(filas) != 2:
            raise ValueError("Cada vuelta debe ser un estudio v2 de dos ejecuciones.")
        if filas[0]["vuelta"] != filas[1]["vuelta"]:
            raise ValueError("Las dos configuraciones deben compartir número de vuelta.")
        vueltas.append(filas)
    primera, segunda = vueltas
    if primera[0]["vuelta"] >= segunda[0]["vuelta"]:
        raise ValueError("Usa dos números de vuelta distintos en orden creciente.")
    if len({(f["canal"], f["origen"]) for f in primera + segunda}) != 1:
        raise ValueError("No mezcles canales ni tipos de captura.")

    def clave(f):
        return f["proveedor"], f["modelo"], f["esfuerzo"]

    if (clave(primera[0]) == clave(primera[1])
            or list(map(clave, primera)) != list(map(clave, reversed(segunda)))):
        raise ValueError("Repite las mismas dos configuraciones en orden inverso.")
    return [primera, segunda[::-1]]


def analizar(primera, segunda):
    vueltas = configurar([primera, segunda])
    ids = list(vueltas[0][0]["estados"])
    comparaciones = []
    diferencias = []
    completos = True
    for a, b in vueltas:
        comunes = [k for k in ids if "sin_evaluar" not in (a["estados"][k], b["estados"][k])]
        completos = completos and len(comunes) == len(ids)
        solo_a = [k for k in comunes if a["estados"][k] == "acierto" and b["estados"][k] != "acierto"]
        solo_b = [k for k in comunes if b["estados"][k] == "acierto" and a["estados"][k] != "acierto"]
        ninguno = [k for k in comunes if "acierto" not in (a["estados"][k], b["estados"][k])]
        saldo = {k: int(k in solo_b) - int(k in solo_a) for k in comunes}
        bloques = {l: sum(v for k, v in saldo.items() if k.startswith(l)) for l in "XY"}
        # Los pares Xnn e Ynn son variantes de la misma familia.
        sin_familia = {n: sum(v for k, v in saldo.items() if k[1:] != n)
                       for n in sorted({k[1:] for k in ids})}
        diferencias.extend([*bloques.values(), *sin_familia.values()])
        comparaciones.append(dict(vuelta=a["vuelta"], pares=len(comunes), solo_a=solo_a,
                                  solo_b=solo_b, ninguno=ninguno, saldo=sum(saldo.values()),
                                  bloques=bloques, sin_familia=sin_familia))

    estabilidad = []
    for anterior, nueva in zip(*vueltas):
        x, y = anterior["estados"], nueva["estados"]
        pares = [k for k in ids if "sin_evaluar" not in (x[k], y[k])]
        estabilidad.append(dict(
            pares=len(pares),
            gana=[k for k in pares if x[k] != "acierto" and y[k] == "acierto"],
            pierde=[k for k in pares if x[k] == "acierto" and y[k] != "acierto"],
            sin_acierto=[k for k in pares if "acierto" not in (x[k], y[k])],
            errores_repetidos=[k for k in pares if x[k] == y[k] == "error"]))
    ventaja = None
    if completos:
        if min(diferencias) > 0:
            ventaja = "B"
        elif max(diferencias) < 0:
            ventaja = "A"
    return dict(vueltas=vueltas, comparaciones=comparaciones, estabilidad=estabilidad,
                completos=completos, ventaja=ventaja)


def casos(lista):
    return ", ".join(lista) or "ninguno"


def informe(datos):
    v1, v2 = datos["vueltas"]
    def nombre(f):
        return " · ".join(f[k] for k in ("proveedor", "modelo", "esfuerzo")).replace("\n", " ")

    # La segunda pareja está alineada con la primera para el cálculo.
    fechas = [f["fecha"] for f in (*v1, *reversed(v2))]
    orden = "Orden declarado en los archivos · A → B en la primera vuelta y B → A en la segunda."
    aviso = "No se verificó la secuencia de envío."
    if fechas != sorted(fechas):
        aviso += " Las fechas contradicen el orden declarado. Revisa las fechas y los intentos."

    lineas = [
        "# Reto · Estabilidad de dos vueltas", "",
        f"- A corresponde a {nombre(v1[0])}.",
        f"- B corresponde a {nombre(v1[1])}.",
        f"- Canal {v1[0]['canal']}. {orden} {aviso}", "",
        "| Vuelta | Configuración | Aciertos / evaluadas | Errores | Omisiones | Tiempo local (s) | Tokens entrada / salida |",
        "|---|---|---|---|---|---|---|",
    ]
    for vuelta in (v1, v2):
        for letra, f in zip("AB", vuelta):
            m = f["medidas"]
            tiempo = "—" if m["duracion_ms"] is None else f"{m['duracion_ms']/1000:.3f}"
            tokens = " / ".join("—" if m[k] is None else str(m[k])
                                for k in ("tokens_entrada", "tokens_salida"))
            puntos = f"{f['aciertos']} / {f['evaluadas']}" if f["evaluadas"] else "Sin datos"
            lineas.append(f"| {f['vuelta']} | {letra} | {puntos} | {f['errores']} | "
                          f"{f['omisiones']} | {tiempo} | {tokens} |")
    lineas += ["", "## Diferencia de aciertos de B menos A", ""]
    for c in datos["comparaciones"]:
        lineas.extend([
            f"### Vuelta {c['vuelta']} · {c['pares']} pares evaluables", "",
            f"- Aciertos exclusivos de A ({len(c['solo_a'])}) · {casos(c['solo_a'])}.",
            f"- Aciertos exclusivos de B ({len(c['solo_b'])}) · {casos(c['solo_b'])}.",
            f"- Casos sin acierto de ninguno de los dos · {casos(c['ninguno'])}."])
        if c["pares"] == 24:
            sin = c["sin_familia"]
            lineas.extend([f"- Diferencia de {c['saldo']:+} aciertos. En X fue {c['bloques']['X']:+} "
                           f"y en Y fue {c['bloques']['Y']:+}.",
                           f"- Al retirar una familia por vez, el saldo varía entre {min(sin.values()):+} "
                           f"y {max(sin.values()):+}."])
        else:
            lineas.append("- Hay formularios sin evaluar. El contraste está incompleto.")
        lineas.append("")

    lineas += ["## Cambios entre vueltas", ""]
    for letra, e in zip("AB", datos["estabilidad"]):
        iguales = e["pares"] - len(e["gana"]) - len(e["pierde"])
        lineas.extend([f"### Configuración {letra}", "",
                       f"- Conserva el estado de acierto o fallo en {iguales} de {e['pares']} preguntas comparables.",
                       f"- Nuevos aciertos · {casos(e['gana'])}.",
                       f"- Aciertos perdidos · {casos(e['pierde'])}.",
                       f"- Respuestas incorrectas en ambas vueltas · {casos(e['errores_repetidos'])}.", ""])
    if not datos["completos"]:
        conclusion = "Comparación incompleta. Sin conclusión conjunta."
    elif datos["ventaja"]:
        conclusion = f"Ventaja descriptiva consistente de {datos['ventaja']} en esta muestra."
    else:
        conclusion = "La elección sigue abierta según el criterio del piloto."
    lineas.extend(["## Interpretación", "", conclusion, "",
                   "El criterio exige ventaja en X e Y de cada vuelta y que el signo de cada saldo "
                   "se mantenga al retirar cualquier pareja de la misma familia. Requiere formularios "
                   "evaluables y cuenta las omisiones como cero. Los fallos de entrega quedan fuera.", "",
                   "Son 24 preguntas distintas de 12 familias. Las vueltas reutilizan las mismas preguntas. "
                   "La estabilidad mide si la respuesta sigue siendo correcta o incorrecta. Dos respuestas "
                   "incorrectas pueden ser distintas. El criterio es descriptivo y no demuestra superioridad general."])
    return "\n".join(lineas) + "\n"


def html_local(estudio):
    """Empaqueta la vista existente y sus datos para poder abrirla sin servidor."""
    raiz = Path(__file__).parent
    html = (raiz / "comparar.html").read_text("utf-8")
    for nombre in ("estilos", "filamentos", "comparar", "menu", "avanzado"):
        css = (raiz / "panel" / (nombre + ".css")).read_text("utf-8")
        html = html.replace(f'<link rel="stylesheet" href="panel/{nombre}.css">',
                            "<style>" + css + "</style>")
    scripts = []
    for nombre in ("datos", "tareas", "filamentos", "menu", "piloto", "pedidos-estudio", "cobertura", "sql-estudio", "resumen", "archivo-avanzado", "avanzado", "comparar"):
        codigo = (raiz / "panel" / (nombre + ".js")).read_text("utf-8")
        html = html.replace(f'<script defer src="panel/{nombre}.js"></script>', "")
        scripts.append("<script>" + codigo.replace("</script", r"<\/script") + "</script>")
    # El estudio puede contener texto del usuario. Mantenerlo fuera del código.
    datos = json.dumps(estudio, ensure_ascii=True).replace("<", r"\u003c")
    scripts.append('<script type="application/json" id="estudioLocal">' + datos + '</script>')
    scripts.append('<script>generar(JSON.parse($("estudioLocal").textContent),true).catch(avisar)</script>')
    # La copia portátil no necesita la portada ni los demás archivos del proyecto.
    html = "\n".join(linea for linea in html.splitlines() if "data-piloto" not in linea)
    html = html.replace('href="index.html"', 'href="#inicio"').replace('href="explorar.html#empate"', 'href="#inicio"')
    html = html.replace("Inference Lab, inicio", "Inference Lab, informe").replace("Ver ejemplo&nbsp;↗", "Volver al informe")
    html = html.replace("← Portada", "Inicio del informe")
    html = html.replace('<a class="back" href="#inicio">Volver al informe ↗</a>', "")
    return html.replace("</body>", "\n".join(scripts) + "\n</body>")


if __name__ == "__main__":
    salida_utf8()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("primera", type=Path)
    parser.add_argument("segunda", type=Path)
    parser.add_argument("--unir", type=Path, help="Guardar las cuatro ejecuciones para comparar.html")
    parser.add_argument("--html", type=Path, help="Informe interactivo con las respuestas incluidas")
    args = parser.parse_args()
    try:
        docs = [evaluar.leer(p) for p in (args.primera, args.segunda)]
        resultado = analizar(*docs)
        conjunto = comparar.crear(docs[0]["series"] + docs[1]["series"])
        if args.unir:
            with args.unir.open("x", encoding="utf-8") as salida:
                json.dump(conjunto, salida, ensure_ascii=False, indent=2)
        if args.html:
            with args.html.open("x", encoding="utf-8") as salida:
                salida.write(html_local(conjunto))
        print(informe(resultado), end="")
    except (ValueError, TypeError, RecursionError, OSError) as error:
        parser.error(str(error))

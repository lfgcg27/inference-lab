"""Reutiliza un estudio por bloques para comparar modelos y esfuerzos sin usar red."""
import argparse
from html import escape
from pathlib import Path

import comparar
import estabilidad
import evaluar
from lab import salida_utf8


def preparar(documentos):
    """Preserva el orden de adquisición al emparejar las filas de cada vuelta."""
    filas = []
    origenes = set()
    for doc in documentos:
        if doc.get("formato") != comparar.ACTUAL:
            raise ValueError("Se necesita un estudio v2 por bloque.")
        registros = comparar.comparar(doc)["series"]
        if len(registros) != 2 or registros[0]["esfuerzo"] != registros[1]["esfuerzo"]:
            raise ValueError("Cada bloque debe contener dos modelos al mismo esfuerzo.")
        if registros[0]["vuelta"] != registros[1]["vuelta"]:
            raise ValueError("Cada bloque debe corresponder a una sola vuelta.")
        origenes.update((f["canal"], f["origen"], f["proveedor"]) for f in registros)
        filas.extend(doc["series"])
    if len(origenes) != 1:
        raise ValueError("No mezcles canales, proveedores o tipos de captura.")
    modelos = list(dict.fromkeys(f["modelo"] for f in filas))
    niveles = list(dict.fromkeys(f["esfuerzo"] for f in filas))
    if len(modelos) != 2 or not 1 <= len(niveles) <= 2:
        raise ValueError("Se necesitan dos modelos y uno o dos niveles de esfuerzo.")
    esperado = [(v, n) for v, orden in [(1, niveles), (2, niveles[::-1])] for n in orden]
    if [(f["vuelta"], f["esfuerzo"]) for f in filas[::2]] != esperado:
        raise ValueError("Faltan bloques o no se ha invertido el orden de esfuerzos.")

    def par(campo, valor):
        subset = [f for f in filas if f[campo] == valor]
        if len(subset) != 4:
            raise ValueError("Faltan ejecuciones para este contraste.")
        estudio = comparar.crear(subset)
        datos = estabilidad.analizar(comparar.crear(subset[:2]), comparar.crear(subset[2:]))
        return estudio, datos

    pares = [par("esfuerzo", e) for e in niveles]
    if len(niveles) == 2:
        pares.extend(par("modelo", m) for m in modelos)
    return comparar.crear(filas), pares


def resumen(estudio, pares):
    datos = comparar.comparar(estudio)
    filas = datos["series"]
    if filas[0]["origen"] == "simulada":
        aviso = "**Simulación local con respuestas ficticias.**"
    else:
        aviso = "Configuraciones solicitadas. Medidas de las vueltas guardadas."
    lineas = ["# Reto · Modelos y esfuerzo", "", aviso, "",
              "| Configuración | Vuelta 1 | Vuelta 2 | Errores | Omisiones | Tiempo total (s) | Tokens de salida |",
              "|---|---:|---:|---:|---:|---:|---:|"]
    for a in filas[:len(filas)//2]:
        b, = [f for f in filas if f["vuelta"] == 2 and
              (f["modelo"], f["esfuerzo"]) == (a["modelo"], a["esfuerzo"])]
        def total(k, divisor=1):
            valores = [f["medidas"][k] for f in (a, b)]
            if None in valores:
                return "—"
            return str(sum(valores)) if divisor == 1 else f"{sum(valores)/divisor:.3f}"
        puntos = [f"{f['aciertos']}/{f['evaluadas']}" if f["evaluadas"] else "—" for f in (a, b)]
        lineas.append(f"| {a['modelo']} · {a['esfuerzo']} | {puntos[0]} | {puntos[1]} | "
                      f"{a['errores']+b['errores']} | {a['omisiones']+b['omisiones']} | "
                      f"{total('duracion_ms', 1000)} | {total('tokens_salida')} |")
    lineas.extend(["", "## ¿Se repite la diferencia?", "",
                   "El resumen mantiene la misma referencia. En el cálculo de cada par, A es la primera configuración ejecutada.", ""])
    for i, (_, d) in enumerate(pares, 1):
        a,b = d["vueltas"][0]
        campo = "modelo" if a["esfuerzo"] == b["esfuerzo"] else "esfuerzo"
        fijo = a["esfuerzo" if campo == "modelo" else "modelo"]
        if d["completos"]:
            # Conservar una misma referencia aunque se haya invertido la ejecución.
            signo = 1 if a[campo] == filas[0][campo] else -1
            base, otro = (a, b) if signo == 1 else (b, a)
            saldos = " y ".join(f"{signo*r['saldo']:+d}" for r in d["comparaciones"])
            eleccion = {"A":a[campo], "B":b[campo]}.get(d["ventaja"])
            resultado = f"Ventaja consistente de {eleccion}." if eleccion else "Elección abierta."
            detalle = f"{otro[campo]} menos {base[campo]} da {saldos} aciertos. {resultado}"
        else:
            detalle = "Faltan formularios evaluables. Elección abierta."
        lineas.append(f"- [{fijo}](par-{i}.html) · {detalle} [Ver cálculo](par-{i}.md)")
    if datos["sin_evaluar"]:
        lineas.extend(["", "Hay formularios sin evaluar. Revisa los denominadores."])
    else:
        comunes = [k for k in filas[0]["estados"] if all(f["estados"][k]=="acierto" for f in filas)]
        lineas.extend(["", f"Todos acertaron {len(comunes)} de las 24 preguntas en ambas vueltas. "
                       f"Quedaron {24-len(comunes)} con algún fallo u omisión."])
    lineas.extend(["", "Cada contraste exige ventaja en ambos formularios y vueltas, que además "
                   "se mantenga al retirar cada familia por separado. La regla es descriptiva. "
                   "Un resultado abierto no demuestra equivalencia. Se repiten 24 preguntas de 12 familias. "
                   "El tiempo incluye la espera y los tokens no equivalen a dinero ni a una fracción conocida del plan."])
    return "\n".join(lineas) + "\n"


def portada(pares):
    """Cuatro accesos al detalle. El orden de lectura es el mismo en ambos niveles."""
    raiz = Path(__file__).parent / "panel"
    css = "\n".join((raiz/f"{nombre}.css").read_text("utf-8") for nombre in ("estilos", "filamentos"))
    script = (raiz/"filamentos.js").read_text("utf-8")
    alias = {"gpt-6.3-astra":"Astra 6.3", "gpt-6.2-sol":"Sol 6.2",
             "medium":"Medio", "high":"Alto"}
    def nombre(texto):
        return escape(alias.get(texto, texto))

    enlaces, filas = [], []
    ids = ("findings", "how", "tie", "sql")
    primero = pares[0][1]["vueltas"][0][0]
    demo = "Simulación · " if primero["origen"] == "simulada" else ""
    for i, (_, dato) in enumerate(pares):
        v1, v2 = dato["vueltas"]
        campo = "modelo" if i < 2 else "esfuerzo"
        titulo = ("Esfuerzo " + nombre(v1[0]["esfuerzo"]).lower() if i < 2
                  else nombre(v1[0]["modelo"]))
        orden = sorted(range(2), key=lambda j: v1[j][campo] != primero[campo])
        nombres = [nombre(v1[j][campo]) for j in orden]
        totales = [v1[j]["aciertos"] + v2[j]["aciertos"] for j in orden]
        puntos = " · ".join(map(str, totales)) if dato["completos"] else "Parcial"
        if not dato["completos"]:
            nota = "Faltan datos"
        elif dato["ventaja"]:
            mejor = v1[0 if dato["ventaja"] == "A" else 1]
            nota = "Ventaja de " + nombre(mejor[campo])
        else:
            nota = "Elección abierta"
        enlaces.append(f"""<a class="place" id="{ids[i]}" href="par-{i+1}.html">
          <span class="pin"></span><span class="copy">
          <span class="label">{titulo} ↗</span><strong>{puntos}</strong>
          <span class="explain">{nombres[0]} · {nombres[1]}</span>
          <span class="veredicto">{nota}</span></span></a>""")
        if i < 2:
            for j in orden:
                a, b = v1[j], v2[j]
                def total(k, divisor):
                    valores = [f["medidas"][k] for f in (a, b)]
                    if None in valores:
                        return "—"
                    return str(sum(valores)) if divisor == 1 else f"{sum(valores)/divisor:.1f}".replace(".", ",")
                vals = [f"{f['aciertos']} / {f['evaluadas']}" if f["evaluadas"] else "—" for f in (a,b)]
                filas.append(f"""<tr><th scope="row">{nombre(a['modelo'])} · {nombre(a['esfuerzo'])}</th>
                <td>{vals[0]}</td><td>{vals[1]}</td><td>{total('duracion_ms',1000)}</td>
                <td>{total('tokens_salida',1)}</td></tr>""")
    plantilla = (raiz/"contrastes.html").read_text("utf-8")
    return plantilla.format(css=css, script=script, demo=demo, enlaces="".join(enlaces), filas="".join(filas))


def exportar(carpeta, destino):
    rutas = sorted(carpeta.glob("bloque-*.json"))
    estudio, pares = preparar([evaluar.leer(p) for p in rutas])
    texto = resumen(estudio, pares)
    destino.mkdir(exist_ok=False)
    for i, (doc, datos) in enumerate(pares, 1):
        (destino/f"par-{i}.md").write_text(estabilidad.informe(datos), encoding="utf-8")
        (destino/f"par-{i}.html").write_text(estabilidad.html_local(doc), encoding="utf-8")
    (destino/"resumen.md").write_text(texto, encoding="utf-8")
    if len(pares) == 4:
        (destino/"informe.html").write_text(portada(pares), encoding="utf-8")
    return texto


if __name__ == "__main__":
    salida_utf8()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bloques", type=Path)
    parser.add_argument("destino", type=Path, help="Directorio nuevo de informes privados")
    args = parser.parse_args()
    try:
        print(exportar(args.bloques, args.destino), end="")
    except (OSError, ValueError, RecursionError, TypeError) as error:
        parser.error(str(error))

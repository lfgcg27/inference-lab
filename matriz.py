"""Vista de la primera vuelta de Reto. Imprime Markdown sin llamar a modelos."""

from pathlib import Path

from evaluar import leer, puntuar, seleccionar


ESFUERZOS = ("low", "medium", "high")
AREAS = ("razonamiento", "datos", "python", "instrucciones", "extraccion", "planificacion")


def cargar(carpeta, vuelta=1):
    banco, version = seleccionar("reto")
    resultados = {}
    for ruta in sorted(carpeta.iterdir()):
        if not ruta.is_dir():
            continue
        repeticion = leer(ruta / "ficha.json").get("repeticion")
        if type(repeticion) is not int or repeticion < 1:
            raise ValueError(f"{ruta.name}: repetición inválida.")
        if repeticion != vuelta:
            continue
        r = puntuar(ruta, banco, version)
        f = r["ficha"]
        modelo, esfuerzo = f["modelo_solicitado"], f["esfuerzo"]
        serie = resultados.setdefault(modelo, {})
        if esfuerzo in serie:
            raise ValueError(f"Hay dos registros para {modelo}, {esfuerzo}, vuelta {vuelta}.")
        r["carpeta"] = ruta.name
        r["por_formulario"] = {n: len(b.keys() - set(r["errores"])) for n, b in banco.items()}
        serie[esfuerzo] = r
    return resultados


def matriz(resultados):
    if not resultados:
        raise ValueError("No hay resultados para la vuelta indicada.")
    yield "| Modelo solicitado | Bajo | Medio | Alto |"
    yield "|---|---:|---:|---:|"
    for modelo, serie in sorted(resultados.items(), reverse=True):
        if set(serie) != set(ESFUERZOS):
            raise ValueError(f"Se necesitan los tres esfuerzos para {modelo}.")
        valores = [str(serie[e]["aciertos"]) for e in ESFUERZOS]
        yield f"| {modelo} | " + " | ".join(valores) + " |"


def desglose(resultados):
    yield "| Serie | X | Y | Total | Omis. | Estricto | Razón | Datos | Python | Instr. | Extr. | Plan |"
    yield "|---|" + "---:|" * 11
    for modelo, serie in sorted(resultados.items(), reverse=True):
        for e in ESFUERZOS:
            r = serie[e]
            valores = [r["por_formulario"][k] for k in "XY"]
            valores.extend([r["aciertos"], len(r["nulos_incorrectos"]), r["estricto"]])
            valores.extend(r["areas"][area]["aciertos"] for area in AREAS)
            enlace = f"[{modelo} · {e}](ensayos/reto/{r['carpeta']}/)"
            yield f"| {enlace} | " + " | ".join(map(str, valores)) + " |"


def contraste(resultados, inicial="medium", final="high"):
    """Descompone la diferencia entre aciertos comunes y cobertura."""
    comunes = inicial_total = final_total = inicial_comun = final_comun = 0
    for serie in resultados.values():
        a, b = serie[inicial], serie[final]
        omitidas = set(a["nulos_incorrectos"]) | set(b["nulos_incorrectos"])
        comunes += a["total"] - len(omitidas)
        inicial_comun += a["total"] - len(set(a["errores"]) | omitidas)
        final_comun += b["total"] - len(set(b["errores"]) | omitidas)
        inicial_total += a["aciertos"]
        final_total += b["aciertos"]
    return dict(pares_contestados=comunes, inicial=inicial_total, final=final_total,
                inicial_comun=inicial_comun, final_comun=final_comun,
                diferencia_comun=final_comun-inicial_comun,
                diferencia_cobertura=(final_total-final_comun)-(inicial_total-inicial_comun))


if __name__ == "__main__":
    from lab import salida_utf8
    salida_utf8()

    datos = cargar(Path(__file__).parent / "ensayos" / "reto")
    print(*matriz(datos), "", *desglose(datos), sep="\n")
    print("\nMedio frente a alto", contraste(datos))

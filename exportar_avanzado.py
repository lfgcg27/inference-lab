"""Construye la referencia local. Solo usa capturas ficticias y el corrector congelado."""
import json
from pathlib import Path
import subprocess
import sys

RAIZ = Path(__file__).resolve().parent
BANCO = RAIZ / "avanzado" / "Inference-Lab-9B.1"
PILOTO = BANCO.with_name("Inference-Lab-9B.2")
SALIDA = RAIZ / "panel" / "archivo-avanzado.js"


def leer(ruta):
    return json.loads(ruta.read_text("utf8"))


def construir():
    # Proceso aislado para que los módulos del piloto usen su propio corrector.
    subprocess.run([sys.executable, "-B", str(PILOTO / "reproducir.py")],
                   check=True, stdout=subprocess.DEVNULL)
    datos = (RAIZ / "panel" / "datos.js").read_text("utf8")
    modelos = json.loads(datos.removeprefix("const estudio = ").strip().removesuffix(";"))["reto"]["modelos"]
    resultados = leer(PILOTO / "resultados.json")
    banco = leer(BANCO / "control.json")
    registro = leer(PILOTO / "asignacion.json")
    perfiles = {}
    niveles = {"Bajo": "low", "Medio": "medium", "Alto": "high"}
    for modelo, grupo in modelos.items():
        for nivel, general in grupo.items():
            etiqueta = modelo.lower().replace(" ", "-") + " / " + niveles[nivel]
            if etiqueta not in resultados["perfiles"]:
                continue
            perfil = {}
            for modulo, codigo in resultados["perfiles"][etiqueta].items():
                nota = resultados["notas"][codigo]
                original = (PILOTO / "respuestas" / modulo / (codigo + ".txt")).read_text("utf8")
                perfil[modulo] = dict(id=codigo, original=original, **nota)
            perfiles[general["carpeta"]] = perfil
    if len(perfiles) != 6 or registro["version"] != banco["version"]:
        raise ValueError("Revisar el catálogo y el protocolo del piloto")
    preguntas = {k: (BANCO / "cuestionarios" / (k + ".txt")).read_text("utf8")
                 for k in ("pedidos", "sql")}
    archivo = dict(fecha=registro["fecha"], version=banco["version"], perfiles=perfiles,
                   preguntas=preguntas, pedidos=banco["pedidos"], sql=banco["sql"])
    return "const archivoAvanzado = " + json.dumps(archivo, ensure_ascii=False, indent=2) + ";\n"


if __name__ == "__main__":
    SALIDA.write_text(construir(), encoding="utf8", newline="\n")

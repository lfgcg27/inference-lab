"""Reproduce el piloto avanzado desde transcripciones, sin red ni escrituras."""
from pathlib import Path
from hashlib import sha256
import json
import sys

BASE = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE.parent / "Inference-Lab-9B.1"))
import corregir
import verificar

ASIGNACION = "4ac2d862ac5e1a5cd9295f2e80d86ce271d2b0b70a79d4f11c366eb939338731"


def huella(p):
    return sha256(p.read_bytes()).hexdigest()


def por_codigo():
    control = corregir.BASE / "control.json"
    if verificar.serializar() != control.read_text(encoding="utf-8"):
        raise ValueError("El banco 9B.1 ha cambiado")
    notas = {}
    for ruta in sorted((BASE / "respuestas").glob("*/*.txt")):
        codigo, modulo = ruta.stem, ruta.parent.name
        if codigo in notas:
            raise ValueError("Dos transcripciones con el mismo código")
        bruto = ruta.read_text(encoding="utf-8")
        try:
            a = corregir.evaluar(modulo, bruto)
        except (ValueError, RecursionError):
            a = dict(modulo=modulo, estados={}, resultado=None, validas=0, total=14 if modulo=="pedidos" else 15)
        principal = [v for k,v in a["estados"].items() if k != "T"]
        a.update(transporte="recibido", respuesta_sha256=huella(ruta),
                 principal_completo=principal.count("valida") == 14)
        notas[codigo] = a
    return notas


def amplitud(valores):
    return max(valores)-min(valores) if valores else None


def filtro(notas, modulo):
    grupo = [a for a in notas.values() if a["modulo"] == modulo]
    completos = [a["resultado"] for a in grupo if a["principal_completo"]]
    n = len(completos)
    if modulo == "pedidos":
        puntos = [r["exactas"] for r in completos]
        discrepancias = sorted(k for k in {id_ for r in completos for id_ in r["errores"]}
                               if len({k in r["errores"] for r in completos}) > 1)
        variacion = len({(len(r["tramitadas_bien"]),len(r["criticas"])) for r in completos}) > 1
        util = len(discrepancias) >= 2 and variacion
        detalle = dict(discrepancias=discrepancias, variacion_operativa=variacion)
    else:
        cierres = [len(r["cierres"]) for r in completos]
        diagnosticos = [len(r["diagnosticos"]) for r in completos]
        puntos = [a+b for a,b in zip(cierres,diagnosticos,strict=True)]
        util = bool(n and max(amplitud(cierres),amplitud(diagnosticos)) >= 2)
        detalle = dict(distancia_cierres=amplitud(cierres), distancia_diagnosticos=amplitud(diagnosticos),
                       t_validas=sum(a["estados"].get("T")=="valida" for a in grupo))
    maximos, ceros = puntos.count(14), puntos.count(0)
    criterio = ("cobertura insuficiente" if n < 5 else "techo" if maximos >= n-1 else
                "suelo" if ceros >= n-1 else "señal insuficiente" if not util else "supera filtros")
    return dict(intentos=len(grupo), completos=n, maximos=maximos, ceros=ceros, criterio=criterio, **detalle)


def informe():
    notas = por_codigo()
    filtros = {m: filtro(notas,m) for m in ("pedidos","sql")}
    asignacion = BASE / "asignacion.json"
    if huella(asignacion) != ASIGNACION:
        raise ValueError("La asignación no coincide con la fijada antes del piloto")
    registro = corregir.leer(asignacion.read_text(encoding="utf-8"))
    filas = registro["ejecuciones"]
    if len(notas) != 12 or {r["id"] for r in filas} != notas.keys():
        raise ValueError("Revisar el registro de entregas")
    perfiles = {}
    for orden, r in enumerate(filas, 1):
        m, codigo = r["modulo"], r["id"]
        if notas[codigo]["modulo"] != m or r["orden"] != orden:
            raise ValueError("Revisar orden de envío y procedencia")
        perfil = r["modelo_solicitado"] + " / " + r["esfuerzo_solicitado"]
        perfiles.setdefault(perfil, {})[m] = codigo
    if len(perfiles) != 6 or any(len(p) != 2 for p in perfiles.values()):
        raise ValueError("Revisar cobertura por configuración")
    return dict(asignacion_sha256=ASIGNACION, control_sha256=huella(corregir.BASE / "control.json"),
                filtros=filtros, perfiles=perfiles, notas=notas)


def serializar():
    return json.dumps(informe(),ensure_ascii=False,indent=2,sort_keys=True) + "\n"


if __name__ == "__main__":
    if hasattr(sys.stdout,"reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    datos = serializar()
    if datos != (BASE / "resultados.json").read_text(encoding="utf-8"):
        raise SystemExit("Resultados distintos de la captura de 9B.2")
    for nombre, salida in json.loads(datos)["filtros"].items():
        print(nombre, salida)
    print("Las doce transcripciones, sus huellas, la asignación y el recálculo coinciden.")

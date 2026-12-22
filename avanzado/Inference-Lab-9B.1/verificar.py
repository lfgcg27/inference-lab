"""Verifica los materiales congelados de 9B.1 y reproduce los controles sintéticos."""
from hashlib import sha256
from itertools import combinations
import json
import re
import sys

import conciliacion as sql
import corregir
import pedidos

BASE = corregir.BASE
ARCHIVOS = ("cuestionarios/pedidos.txt", "cuestionarios/sql.txt", "pedidos.py",
            "conciliacion.py", "corregir.py", "test_avanzado.py", "verificar.py", "protocolo.md", "LEEME.html")


def simular(regla):
    # Se parte siempre de las cantidades ya interpretadas. Variamos una regla por control.
    simulacion = {}
    for k, (cajas, dias, declarados, pendiente) in pedidos.DATOS.items():
        ref = pedidos.valorar(cajas, dias, declarados, pendiente)["valor"]
        m = ref[3]
        bruto = sum(n * (t[2] if n >= 6 else t[1])
                    for n,t in zip(cajas, pedidos.TARIFA.values(), strict=True))
        if regla == "redondeo_global" and sum(cajas) >= 9:
            m = (bruto * 925 + 500) // 1000
        base = bruto if regla == "portes_antes_del_descuento" else m
        envios = 1 if regla == "un_solo_porte" else len(dias)
        p = 375 * envios if base < 6000 else 0
        calculo = {"M": m, "P": p, "T": m+p}
        avisos = [x for x,v in declarados.items() if v != calculo[x]]
        if pendiente and regla != "ignorar_autorizacion":
            avisos.append("A")
        if regla == "comprobar_solo_total":
            avisos = [a for a in avisos if a not in ("M","P")]
        if regla == "revisar_todo":
            accion = "revisar"
        else:
            accion = "revisar" if avisos else "aceptar"
        simulacion[k] = [*cajas,m,p,accion,avisos]
    _, r = corregir.evaluar_pedidos(simulacion)
    return dict(exactas=r["exactas"], errores=r["errores"], criticas=r["criticas"],
                evitables=r["revisiones_evitables"], correctas=len(r["tramitadas_bien"]))


def control():
    textos = {m: (BASE / "cuestionarios" / (m+".txt")).read_text(encoding="utf-8")
              for m in ("pedidos","sql")}
    if textos["sql"] != sql.cuestionario():
        raise ValueError("El enunciado SQL difiere de las tablas")
    if re.findall(r"^P[0-9]+(?=\.)", textos["pedidos"], re.M) != list(pedidos.DATOS):
        raise ValueError("Revisar el orden o los ID de los pedidos")
    pendientes, tabla = sql.calcular()
    pagina = (BASE / "LEEME.html").read_text(encoding="utf-8")
    matriz = re.search(r'<script id="versiones" type="application/json">(.*?)</script>', pagina)
    totales = {k or "correcta":list(t.values()) for k,t in tabla.items()}
    if not matriz or json.loads(matriz[1]) != totales:
        raise ValueError("La matriz del informe difiere de SQLite")
    optimas = sql.minimos(tabla)
    grupos = list(combinations(tabla[""], len(optimas[0])))
    controles = ["redondeo_global", "portes_antes_del_descuento", "un_solo_porte",
                 "ignorar_autorizacion", "comprobar_solo_total", "revisar_todo"]
    cierres = {f"S{i}": [tabla[""][i], list(p)] for i,p in pendientes.items()}
    incidencias = {f"I{j}": sql.causas(tabla,t) for j,t in enumerate(sql.INCIDENCIAS,1)}
    return dict(version=corregir.VERSION,
                sha256={s: sha256((BASE/s).read_bytes()).hexdigest() for s in ARCHIVOS},
                caracteres={m:len(s) for m,s in textos.items()},
                pedidos=pedidos.referencias(), controles_pedidos={k:simular(k) for k in controles},
                sql=dict(cierres=cierres, incidencias=incidencias, selecciones_minimas=optimas,
                         combinaciones_del_tamano_minimo=len(grupos),
                         detectan_todos=sum(len(sql.cubiertos(tabla,t))==len(sql.FALLOS) for t in grupos),
                         totales_por_version=totales))


def serializar():
    return json.dumps(control(),ensure_ascii=False,indent=2) + "\n"


if __name__ == "__main__":
    if hasattr(sys.stdout,"reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if serializar() != (BASE/"control.json").read_text(encoding="utf-8"):
        raise SystemExit("Diferencia con 9B.1. Comprobar versión y controles antes de comparar.")
    print("9B.1 verificada. Coinciden cuestionarios, referencias, protocolo, código y controles.")

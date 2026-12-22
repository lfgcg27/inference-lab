"""Tarificación ficticia, con importes enteros en céntimos."""
TARIFA = {"K31": (8, 640, 605), "M08": (12, 950, 905), "R52": (10, 475, 450)}


def valorar(cajas, dias, declarados, pendiente):
    if len(cajas) != len(TARIFA) or any(type(n) is not int or n < 0 for n in cajas):
        raise ValueError("Revisar cajas")
    if not dias or not sum(cajas) or len(set(dias)) != len(dias):
        raise ValueError("Revisar entregas")
    if declarados.keys() - {"M", "P", "T"} or type(pendiente) is not bool:
        raise ValueError("Revisar declaraciones")
    netos = []
    for n, (_, normal, volumen) in zip(cajas, TARIFA.values(), strict=True):
        bruto = n * (volumen if n >= 6 else normal)
        netos.append((bruto * 925 + 500) // 1000 if sum(cajas) >= 9 else bruto)
    mercancia = sum(netos)
    portes = 0 if mercancia >= 6000 else 375 * len(dias)
    calculados = {"M": mercancia, "P": portes, "T": mercancia + portes}
    motivos = [k for k in calculados if k in declarados and declarados[k] != calculados[k]]
    if pendiente:
        motivos.append("A")
    valor = [*cajas, mercancia, portes, "revisar" if motivos else "aceptar", motivos]
    return dict(valor=valor, netos=netos, total=mercancia + portes)


# Por mensaje se anotan cajas definitivas, días con entrega, declaraciones vigentes y bloqueo.
DATOS = {
    "P01": ([4, 2, 0], ["lu"], {"T": 4835}, False),
    "P02": ([6, 1, 4], ["lu", "mi"], {"P": 0, "T": 5995}, False),
    "P03": ([3, 2, 6], ["ma", "ju"], {"M": 6031, "T": 6032}, False),
    "P04": ([5, 0, 3], ["lu", "vi"], {"T": 5375}, True),
    "P05": ([0, 3, 8], ["ma"], {"T": 6341}, False),
    "P06": ([6, 2, 2], ["ju"], {"T": 6370}, False),
    "P07": ([0, 4, 6], ["lu", "mi"], {"M": 6012, "P": 375}, True),
    "P08": ([3, 1, 8], ["lu", "ju"], {"P": 375, "T": 6735}, False),
    "P09": ([2, 3, 5], ["mi", "vi"], {"P": 0}, False),
    "P10": ([6, 3, 0], ["ma", "ju"], {"T": 6745}, False),
    "P11": ([2, 4, 3], ["ma", "vi"], {"T": 6017}, False),
    "P12": ([4, 3, 5], ["lu", "mi", "vi"], {}, False),
    "P13": ([3, 3, 2], ["lu", "ju"], {"T": 6170}, False),
    "P14": ([3, 4, 2], ["lu", "ju"], {"T": 6170}, False),
}


def referencias():
    return {k: valorar(*args) for k, args in DATOS.items()}

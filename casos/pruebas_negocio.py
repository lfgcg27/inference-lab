"""Reglas de dos empresas ficticias para la prueba de regresión."""


def puntos(datos, f):
    base, extra, cupon, socio = datos
    neto = max(0, base - (0 if f == "A" else cupon))
    if f == "B":
        neto += extra
    puntos_base = (neto + (5 if f == "C" else 0)) // 10
    umbral = neto > 40 if f == "D" else neto >= 40
    bono = 4 if umbral and (socio or f == "E") else 0
    if f == "F" and socio:
        return 2 * (puntos_base + bono)
    return puntos_base * (2 if socio else 1) + bono


def demora(datos, f):
    inicio, hora, cierre, prioridad = datos

    def laborable(dia):
        if dia == 10 and f != "A":
            return False
        return (dia - 1) % 7 < (6 if f == "B" else 5)

    primero = inicio
    if laborable(inicio) and hora >= (17 if f == "C" else 16):
        primero += 1
    while not laborable(primero):
        primero += 1
    uso = sum(laborable(d) for d in range(primero, cierre + (0 if f == "D" else 1)))
    margen = 2 if prioridad and f != "E" else 3
    exceso = max(0, uso - margen)
    return exceso * 7 if f == "F" else min(21, exceso * 7)


def ejercicio(texto, datos, regla):
    filas = [[regla(d, f) for f in "-ABCDEF"] for d in datos]
    return texto + "\n" + "\n".join(f"{i}. {d}" for i, d in enumerate(datos, 1)), filas


def casos():
    fidelidad = """Fidelización. Cada escenario es (artículos, envío, cupón, socio 1/0), en euros enteros. El neto es artículos menos cupón con mínimo cero. Excluye el envío. Da un punto por cada 10 euros completos de neto. Duplica esos puntos para socios. Después, solo a socios con neto de al menos 40, suma un bono de 4 puntos. Devuelve los puntos totales.
A ignora el cupón. B suma el envío al neto ya calculado antes de aplicar las reglas de puntos. C redondea el neto al múltiplo de diez más próximo solo para calcular los puntos base, con empates hacia arriba. D exige más de 40 para el bono. E también da el bono a no socios que alcanzan el umbral. F incluye el bono antes de duplicar."""
    compras = [(44, 3, 4, 1), (47, 2, 0, 0), (53, 1, 11, 1),
               (29, 4, 0, 0), (41, 5, 1, 0), (36, 1, 0, 1),
               (49, 5, 9, 1), (33, 2, 12, 0), (39, 3, 0, 1)]
    servicio = """Acuerdo de servicio. Cada escenario es (día de alta, hora entera, día de cierre, prioridad 1/0). Día 1 lunes. Laborables de lunes a viernes salvo el festivo del día 10. Se empieza a contar el día del alta si es laborable y la hora es anterior a las 16. En otro caso empieza el siguiente día laborable posterior al alta. Cuenta los laborables desde ese inicio hasta el cierre inclusive, cero si el cierre es anterior al inicio. Hay dos días de margen para prioridad y tres para el resto. Devuelve la penalización de 7 por laborable sobre el margen con un tope de 21.
A ignora el festivo. B considera laborable también el sábado. C admite las 16 como hora anterior al corte. D excluye el día de cierre. E usa tres días de margen para todos. F quita el tope de 21."""
    altas = [(1, 16, 5, 0), (4, 15, 8, 1), (9, 10, 15, 0),
             (5, 17, 12, 0), (2, 8, 15, 1), (11, 16, 17, 0),
             (10, 17, 16, 1), (3, 12, 6, 0), (8, 9, 11, 0)]
    return [ejercicio(fidelidad, compras, puntos), ejercicio(servicio, altas, demora)]

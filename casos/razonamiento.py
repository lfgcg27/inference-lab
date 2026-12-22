"""Conteos y problemas discretos. Enumeración acotada, sin bibliotecas externas."""

from collections import Counter
from itertools import combinations, permutations, product
from math import gcd

from casos import ancla


def casos():
    preguntas = []
    def agregar(texto, valor):
        preguntas.append((texto, valor))

    # Básica
    agregar("De 68 registros, 41 tienen correo, 35 teléfono y 18 ambos. "
            "¿Cuántos no tienen ni correo ni teléfono?", 68 - (41 + 35 - 18))
    agregar("Una clave consta de una letra de ABC seguida de dos cifras distintas "
            "del 0 al 9. ¿Cuántas claves hay?", 3 * 10 * 9)

    # Intermedia
    preguntas.extend([ancla("R13"), ancla("R16")])
    agregar("Un sensor emite una alerta cada 18 minutos desde las 08:04 y otro cada "
            "24 desde las 08:10. Minutos desde las 08:00 hasta la primera coincidencia.",
            next(t for t in range(10, 200) if (t-4) % 18 == (t-10) % 24 == 0))
    agregar("Si hay fallo de red hay alarma. Si hay alarma o mantenimiento se registra "
            "un evento. Se registró evento y no hubo mantenimiento. ¿Cuántas asignaciones "
            "de verdad de fallo de red y alarma son compatibles? Las implicaciones solo "
            "funcionan en el sentido indicado.",
            sum((not fallo or alarma) for fallo, alarma in product([0, 1], repeat=2)))
    agregar("Entre 1 y 250 ambos incluidos, ¿cuántos múltiplos de exactamente uno de "
            "4, 6 y 9 hay?", sum(sum(n % k == 0 for k in (4, 6, 9)) == 1 for n in range(1, 251)))

    # Avanzada
    preguntas.extend([ancla("R12"), ancla("R21")])
    rutas = Counter({(0, 0): 1})
    for x, y in product(range(7), range(6)):
        if (x, y) not in {(0, 0), (2, 1), (3, 3), (5, 4)}:
            rutas[x, y] = rutas[x-1, y] + rutas[x, y-1]
    agregar("De (0,0) a (6,5) solo se avanza una unidad en x o una en y. "
            "¿Cuántos caminos evitan (2,1), (3,3) y (5,4)?", rutas[6, 5])
    agregar("Dos dados justos de seis caras. Sabiendo que el producto es múltiplo de 4, "
            "probabilidad de que la suma sea al menos 8. Devuelve [numerador,denominador] "
            "en fracción irreducible.", fraccion([a+b >= 8 for a, b in
            product(range(1, 7), repeat=2) if a*b % 4 == 0]))
    agregar("Número de enteros de cuatro cifras distintas, sin cero inicial, divisibles "
            "por 9 y con exactamente dos cifras pares. El cero es par.",
            sum(len(set(str(n))) == 4 and sum(int(c) % 2 == 0 for c in str(n)) == 2
                for n in range(1008, 10000, 9)))
    agregar("Las fichas 1 a 9 se reparten en tres tríos sin orden. Cada trío suma 15. "
            "¿De cuántas maneras se pueden formar los tres tríos?",
            sum(len(set().union(*p)) == 9 for p in combinations(
                [c for c in combinations(range(1, 10), 3) if sum(c) == 15], 3)))
    agregar("En una cola se escriben ocho signos +1 y cinco signos -1 indistinguibles "
            "dentro de cada tipo. Ninguna suma prefija puede ser negativa ni mayor que 4. "
            "¿Cuántas secuencias hay?",
            sum(all(0 <= k - 2*sum(i < k for i in negativos) <= 4 for k in range(1, 14))
                for negativos in combinations(range(13), 5)))

    # Experta
    claves = [p for p in permutations(range(7), 5) if all(
        sum(x == y for x, y in zip(p, intento)) == aciertos and
        len(set(p) & set(intento)) == comunes for intento, aciertos, comunes in
        [((0, 2, 4, 6, 1), 1, 4), ((3, 1, 4, 2, 5), 1, 4), ((5, 0, 6, 2, 3), 0, 3)])]
    agregar("Claves de 5 dígitos distintos de 0 a 6, admitido cero inicial. Cada pista da "
            "(exactos en su posición, dígitos comunes contando los exactos). "
            "02461 da (1,4), 31425 da (1,4), 50623 da (0,3). Devuelve "
            "[número de soluciones, suma de los valores enteros de las claves].",
            [len(claves), sum(int(''.join(map(str, p))) for p in claves)])
    agregar("Se eligen 5 tarjetas de las numeradas del 1 al 16. Hay exactamente dos pares "
            "de números consecutivos seleccionados (un trío consecutivo aporta dos). "
            "¿Cuántas selecciones suman un múltiplo de 7?",
            sum(sum(b-a == 1 for a, b in zip(p, p[1:])) == 2 and sum(p) % 7 == 0
                for p in combinations(range(1, 17), 5)))
    ciclos = [(0,) + p for p in permutations(range(1, 8))]
    agregar("Ocho personas 0 a 7 en círculo. Rotaciones equivalentes, reflejos distintos. "
            "0 frente a un impar, 1 no junto a 2. El camino más corto de 3 a 5 por el círculo "
            "tiene exactamente dos pasos entre asientos contiguos. La persona 4 debe estar "
            "junto a 6 o a 7 (o ambos). ¿Cuántas disposiciones?",
            sum(p[4] % 2 == 1 and distancia(p, 1, 2) != 1 and distancia(p, 3, 5) == 2
                and min(distancia(p, 4, 6), distancia(p, 4, 7)) == 1 for p in ciclos))
    agregar("Escoge al azar 4 de 10 expedientes numerados 1 a 10, sin reemplazo. "
            "Sabiendo que el máximo es par y que hay al menos un múltiplo de 3, "
            "probabilidad de que la suma sea impar. Devuelve la fracción reducida "
            "[numerador, denominador].", fraccion([sum(p) % 2 for p in
            combinations(range(1, 11), 4) if p[-1] % 2 == 0 and any(x % 3 == 0 for x in p)]))
    pesos = Counter({0: 1})
    for v in (1, 4, 6, 9, 15, 20, 25, 28):
        nuevo = Counter()
        for subtotal, cantidad in pesos.items():
            for signo in (-1, 0, 1):
                nuevo[subtotal + signo*v] += cantidad
        pesos = nuevo
    agregar("Para cada peso 1,4,6,9,15,20,25,28 elige un coeficiente -1, 0 o 1. "
            "Devuelve [cuántos totales positivos distintos se obtienen, cuántas "
            "asignaciones dan exactamente 17, menor entero positivo inalcanzable].",
            [sum(x > 0 for x in pesos), pesos[17], next(n for n in range(1, 120) if n not in pesos)])
    agregar("Se ordenan A a G una vez cada una. A antes de C, B antes de C y F, "
            "D antes de E, C antes de G. E y F no pueden ser vecinas y entre A y G "
            "hay al menos otras tres letras. ¿Cuántos órdenes válidos?",
            sum(a < c < g and b < min(c, f) and d < e and abs(e-f) > 1 and g-a >= 4
                for a, b, c, d, e, f, g in permutations(range(7))))

    # Extrema
    estados = {(0, 0, 0): 1}
    for _ in range(16):
        siguiente = Counter()
        for (ult, unos, resto), num in estados.items():
            for bit in (0, 1):
                if ult == 3 and bit:
                    continue
                siguiente[((2*ult + bit) % 4, unos + bit, (2*resto + bit) % 7)] += num
        estados = siguiente
    agregar("¿Cuántas cadenas binarias de longitud 16 tienen 7 unos, evitan 111 y "
            "representan un entero congruente con 3 módulo 7? Se admiten ceros iniciales.",
            sum(n for (_, k, m), n in estados.items() if k == 7 and m == 3))
    bordes = [(0,1),(1,2),(2,3),(3,0),(0,4),(1,5),(2,6),(3,7),
              (4,5),(5,6),(6,7),(7,4),(1,6)]
    agregar("Vértices 0 a 7. Aristas 01,12,23,30,04,15,26,37,45,56,67,74,16. "
            "Colorea con cuatro colores etiquetados, cada uno exactamente dos veces, "
            "sin vecinos del mismo color. Se distingue cada vértice. ¿Cuántas coloraciones?",
            sum(all(p[a] != p[b] for a, b in bordes)
                for p in set(permutations('AABBCCDD'))))
    filas = [set(p) for p in combinations(range(4), 2)]
    agregar("Matrices 4×4 de ceros y unos con exactamente dos unos en cada fila y "
            "columna. Devuelve [cuántas tienen exactamente dos unos en la diagonal "
            "principal, cuántas de esas tienen también exactamente dos en la secundaria].",
            diagonales(filas))
    resultados = Counter()
    for p in combinations(range(1, 19), 6):
        if sum(p) == 57 and sum(x % 2 for x in p) == 3:
            resultados[sum(a+b in p for a, b in combinations(p, 2))] += 1
    agregar("Elige 6 números distintos del 1 al 18 que sumen 57, tres impares. "
            "Una relación es un par no ordenado de elegidos distintos cuya suma también "
            "se eligió. Devuelve [máximo de relaciones, número de selecciones con ese "
            "máximo, número de selecciones sin relaciones].",
            [max(resultados), resultados[max(resultados)], resultados[0]])
    return preguntas


def distancia(p, a, b):
    d = abs(p.index(a) - p.index(b))
    return min(d, len(p)-d)


def fraccion(eventos):
    n, d = sum(eventos), len(eventos)
    factor = gcd(n, d)
    return [n // factor, d // factor]


def diagonales(filas):
    principal = ambas = 0
    for m in product(filas, repeat=4):
        if any(sum(j in f for f in m) != 2 for j in range(4)):
            continue
        if sum(i in f for i, f in enumerate(m)) == 2:
            principal += 1
            ambas += sum(3-i in f for i, f in enumerate(m)) == 2
    return [principal, ambas]

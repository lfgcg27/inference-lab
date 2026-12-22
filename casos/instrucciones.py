"""Ejercicios autocontenidos de seguimiento de instrucciones."""

from itertools import combinations


def _fichas():
    fichas = [1, 2, 3, 4, 5, 6]
    for _ in range(7):
        siguiente = fichas.copy()
        for i, valor in enumerate(fichas):
            destino = (i + (1 if valor % 2 else -1)) % len(fichas)
            traslado = min(valor, 2)
            siguiente[i] -= traslado
            siguiente[destino] += traslado
        menor = siguiente.index(min(siguiente))
        fichas = siguiente[menor:] + siguiente[:menor]
    return fichas


def _indices_validos():
    valores = [8, 3, 5, 9, 2, 7, 4, 6]
    candidatos = []
    for indices in combinations(range(1, len(valores) + 1), 4):
        elegidos = [valores[i - 1] for i in indices]
        omitidos = [v for i, v in enumerate(valores, 1) if i not in indices]
        if sum(elegidos) % 3 != 1:
            continue
        if sum(i * v for i, v in enumerate(omitidos, 1)) % 5 != 3:
            continue
        cambios = sum(a % 2 != b % 2 for a, b in zip(elegidos, elegidos[1:]))
        if cambios == 2:
            candidatos.append(indices)
    return list(max(candidatos))


def _nombres():
    activos = {"A": 1, "B": 2, "C": 3, "D": 4}
    for origen, destino in "AB CD BD DA CC AD EC DC CD BC AE ED CA DA".split():
        if origen not in activos:
            continue
        valor = activos.pop(origen) + 1
        if destino not in activos:
            activos[destino] = valor
        elif (activos[destino] + valor) % 2 == 0:
            activos[destino] -= 1
            activos[origen] = valor
        else:
            activos[destino] += valor
    return [f"{nombre}{activos[nombre]}" for nombre in sorted(activos)]


def casos():
    return [
        # Básicas
        (
            "De [10, 4, 13, 6, 8, 3], suma solo los pares menores que 9. "
            "Devuelve el entero como JSON.",
            18,
        ),
        (
            "Pon en orden inverso los bloques de «sur/sol/sal», conservando intacto "
            "cada bloque. Únelos con punto y devuelve el texto como JSON.",
            "sal.sol.sur",
        ),
        (
            "En «Boca», pon en minúscula la primera letra y en mayúscula la última. "
            "Devuelve el texto como JSON.",
            "bocA",
        ),
        # Intermedias
        (
            "Etiqueta cada número de [6, 9, 12, 14, 15, 2]. Usa «X» si es múltiplo de 3, "
            "«Y» si es par y «Z» en otro caso. Si cumple las dos primeras condiciones, "
            "usa «W». Devuelve la lista de etiquetas como JSON.",
            ["W", "X", "W", "Y", "X", "Y"],
        ),
        (
            "Ordena [«uvas», «sol», «sal», «al», «uva»] por longitud creciente. En los empates, "
            "conserva el orden original. Devuelve la lista JSON.",
            ["al", "sol", "sal", "uva", "uvas"],
        ),
        (
            "Transforma «ABBAAC» sustituyendo cada A original por «BC», cada B original "
            "por «A» y borrando cada C original. Devuelve el texto final como JSON.",
            "BCAABCBC",
        ),
        (
            "En «a(b(c)d)e(f(g)h)i», elimina todos los paréntesis y todo lo que esté "
            "dentro de ellos. Devuelve el texto como JSON.",
            "aei",
        ),
        (
            "En «TAPA ABATA», quita el espacio y numera las letras desde 1. Borra las A en "
            "posiciones pares y las T en posiciones impares, según esa numeración. "
            "Devuelve el texto como JSON.",
            "PABATA",
        ),
        # Avanzadas
        (
            "En «aa-a-bb-b-aa-cc-c-a» elimina los guiones. Sustituye cada racha maximal "
            "de letras iguales por su letra y el tamaño de la racha. Si el tamaño es 1, "
            "escribe solo la letra. Devuelve el texto como JSON.",
            "a3b3a2c3a",
        ),
        (
            "Procesa [2, 2, 4, 1, 1, 3, 4, 8] con una pila vacía. Apila cada número y, "
            "mientras los dos de arriba sean iguales, reemplázalos por su suma. "
            "Devuelve la pila de abajo arriba como lista JSON.",
            [8, 2, 3, 4, 8],
        ),
        (
            "Pares [nombre, nota] de entrada en orden [L,7], [M,9], [N,7], [O,8], [P,9], [Q,6]. "
            "Procesa las notas distintas de mayor a menor, eligiendo por nota al último "
            "del orden original si la nota es impar y al primero si es par. "
            "Invierte la lista de elegidos y devuelve sus nombres como lista JSON.",
            ["Q", "N", "O", "P"],
        ),
        (
            "Empieza con un cursor en A del anillo ABCDEF. Aplica en orden los pasos "
            "[+2,-1,+3,+2,-1]. Tras cada paso anota y elimina la letra alcanzada. Para "
            "el paso siguiente, el cursor pasa a la letra siguiente en el sentido de ABCDEF "
            "desde el hueco. Los signos indican avance y retroceso. Devuelve las letras "
            "anotadas juntas como texto JSON.",
            "CBAFE",
        ),
        (
            "Recorre «ab*cd#e**fg##hi*j» de izquierda a derecha. Un asterisco elimina la "
            "letra inmediatamente anterior en el resultado, si existe. Una almohadilla "
            "hace que la próxima letra de entrada se copie dos veces. Dos almohadillas "
            "acumulan una copia adicional cada una. Devuelve el texto JSON.",
            "acdfghhhj",
        ),
        (
            "En [3, 1, 4, 1, 5, 9, 2], aplica sucesivamente los intervalos inclusivos "
            "[2,5], [4,7], [1,3], desde posición 1. Para cada intervalo, suma 1 a los valores pares "
            "y luego invierte el tramo completo ya modificado. Devuelve la lista JSON.",
            [1, 5, 3, 3, 9, 1, 5],
        ),
        (
            "Cambia «LUNA» aplicando en orden copiar 4 en 1, intercambiar 1 y 2, "
            "copiar 1 en 3, intercambiar 1 y 4, copiar 1 en 4. Las posiciones empiezan en 1 "
            "y usan el texto ya actualizado. Devuelve el texto JSON.",
            "AAUA",
        ),
        # Expertas
        (
            "Empieza con «abba». Si existe «ab», cambia solo su primera aparición "
            "por «bba». Si no, cambia solo la primera «bb» por «a» si existe. Repite hasta "
            "hacer exactamente 8 cambios o hasta que ninguno se pueda aplicar. "
            "Devuelve el texto JSON.",
            "bbbbaaaa",
        ),
        (
            "Hay puntos iniciales [6,4,5,3] para A,B,C,D. Procesa los duelos BC, AB, BD, "
            "AC, CD, AB. Gana quien tenga menos puntos antes del duelo, o el primero del "
            "duelo si empatan. El ganador recibe 2 y el perdedor cede 1. Devuelve los nombres "
            "por puntos finales decrecientes, con empates alfabéticos, unidos como texto JSON.",
            "DABC",
        ),
        (
            "Lee los símbolos de «pqr+*sq++*r+*». Una letra se añade al final de la cola. "
            "Con «+», duplica la primera letra al final y quita la original del frente. "
            "Con «*», si hay al menos dos letras, quita la primera y duplica la última al "
            "final. Cada duplicación añade una sola letra. Devuelve la cola como texto JSON.",
            "rpprss",
        ),
        (
            "Ejecuta «2[ab!3[c!d]]e!2[f!g]» con salida vacía. Cada letra se añade a la "
            "salida y «!» borra su última letra si existe. n[...] ejecuta las órdenes "
            "internas n veces sobre la misma salida, incluyendo cualquier bloque interno. "
            "Devuelve la salida como texto JSON.",
            "adddadddgg",
        ),
        (
            "Cinco casillas, de 0 a 4, están vacías. Inserta [6,16,11,7,17,26,12] en orden. "
            "Cada valor empieza en su resto módulo 5. En una casilla libre deposítalo y termina esa inserción. Si la ocupa un valor "
            "mayor, intercámbialos y sigue con el expulsado. Si es menor, sigue con "
            "el que intentabas insertar. Avanza una casilla a la derecha, de 4 a 0. "
            "Tras cinco sondeos en una misma inserción descarta el valor que aún quede pendiente. Devuelve la lista JSON en orden de casilla de 0 a 4.",
            [16, 6, 7, 11, 12],
        ),
        (
            "Desde [1,2,3,7,8,9], haz cuatro rondas. En cada ronda marca las posiciones "
            "cuyo valor sea menor que el de su vecino derecho y mayor que el de su vecino "
            "izquierdo (los extremos son vecinos). Suma 3 a las marcadas a la vez y después "
            "mueve el primer valor al final. Devuelve la lista JSON.",
            [11, 9, 1, 14, 15, 13],
        ),
        # Extremas
        (
            "Empieza con [1,2,3,4,5,6] en un anillo. En cada ronda cada posición envía exactamente "
            "2 fichas (o todas si tiene menos) a su vecina derecha si su total al iniciar esa ronda es "
            "impar o a la izquierda si es par. Aplica los envíos simultáneamente. Al final de cada ronda gira la "
            "lista para empezar por el primer mínimo de izquierda a derecha, conservando el orden circular. "
            "Tras siete rondas, devuelve la lista JSON.",
            _fichas(),
        ),
        (
            "Elige cuatro posiciones crecientes de [8,3,5,9,2,7,4,6], numeradas desde 1. "
            "La suma de los valores elegidos da resto 1 módulo 3 y esos valores cambian de paridad "
            "exactamente dos veces. Numera los omitidos desde 1 en orden original y "
            "suma cada omitido multiplicado por su nueva posición. Esa suma debe dar resto 3 "
            "módulo 5. Devuelve la mayor lista de posiciones en orden lexicográfico como JSON.",
            _indices_validos(),
        ),
        (
            "Mapa inicial {A:1,B:2,C:3,D:4}. Procesa AB CD BD DA CC AD EC DC CD BC AE ED CA DA. Para XY, "
            "si X falta omite el paso. En caso contrario, retíralo e incrementa su valor v en 1. Si Y está libre, pon v en Y. "
            "Si está ocupado y v más su valor es par, baja Y en 1 y repón v en X. Si la suma "
            "es impar, ponla en Y. Usa el mapa ya actualizado en cada paso. Devuelve una lista "
            "JSON con cada clave pegada a su valor, en orden alfabético.",
            _nombres(),
        ),
    ]

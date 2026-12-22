"""Dos versiones de doce problemas sintéticos. Las funciones generan texto y clave."""

from collections import Counter
from contextlib import closing
from fractions import Fraction
from inspect import getsource
from itertools import combinations, permutations
import sqlite3


def muestras(b):
    pesos = [3, 5, 6, 8, 9, 12, 14, 17, 19, 20, 23, 24, 27, 29, 32, 34]
    tope = 105 if b else 111
    resto = 3 if b else 1
    cargas = Counter()
    for grupo in combinations(pesos, 6):
        total = sum(grupo)
        if total <= tope and total % 5 == resto and sum(x % 2 for x in grupo) == 3:
            if all(y-x >= 3 for x, y in zip(grupo, grupo[1:])):
                cargas[total] += 1
    return (f"Pesos de 16 bultos distintos {pesos}. Elige seis sin orden, tres con peso "
            f"impar. Toda pareja de pesos debe diferir en al menos 3. La carga total "
            f"no supera {tope} y da resto {resto} al dividirla entre 5. Devuelve "
            "[número de grupos válidos, número de cargas totales distintas, número de grupos con la carga máxima].",
            [sum(cargas.values()), len(cargas), cargas[max(cargas)]])


def umbral(b):
    filas = [(96,1),(94,0),(94,1),(91,1),(88,0),(86,1),(86,0),(82,1),
             (80,1),(79,0),(75,1),(70,0),(68,0),(65,1),(61,0),(60,0)]
    if b:
        filas = [(p, 1-y if p in (91,88,79,75,68) else y) for p,y in filas]
    def medir(t):
        tp = sum(y for p,y in filas if p >= t)
        fp = sum(1-y for p,y in filas if p >= t)
        fn = sum(y for p,y in filas if p < t)
        return 2*tp, 2*tp + fp + fn
    opciones = [(Fraction(*medir(p)), p) for p, _ in filas]
    f1, t = max(opciones)
    return (f"Casos (puntuación, etiqueta real) {filas}. Predice 1 si puntuación >= umbral, "
            "0 en otro caso. Prueba como umbrales los valores observados. Maximiza "
            "F1=2·VP/(2·VP+FP+FN) para la clase 1. En empate elige el mayor umbral. "
            "Devuelve [umbral, numerador y denominador de F1] como tres enteros con fracción reducida.",
            [t, f1.numerator, f1.denominator])


def cache(claves):
    from collections import OrderedDict
    d = OrderedDict()
    aciertos = perdidos = 0
    for t, k in enumerate(claves, 1):
        for j in list(d):
            if d[j] <= t:
                del d[j]
        if k in d:
            aciertos += 1
            d.move_to_end(k)
        else:
            if len(d) == 3:
                perdidos += d.popitem(last=False)[1]
            d[k] = t + 4 + k % 3
    return [aciertos, perdidos, *d.keys()]


def cascada(datos):
    from collections import deque
    q = deque(datos)
    registro = []
    for i in range(1, 15):
        x = q.popleft()
        if x % 3 == 0:
            q.rotate(x % 4 - 1)
            q.appendleft(x // 3 + i)
        else:
            y = q.pop()
            q.extend([x + y, abs(x-y) + i])
        registro.append(q[0])
    return [sum(registro), sum(q), *list(q)[:3]]


def traza(funcion, datos):
    return (f"Python 3.12. Devuelve el resultado de {funcion.__name__}({datos}).\n"
            + getsource(funcion).strip(), funcion(datos))


def turnos(b):
    colas = ["AJF", "BHG", "CED", "KIL"] if b else ["CFA", "GHB", "JED", "KLI"]
    pasos = "312314244122341" if b else "324123421344121"
    texto = (f"Colas 1 a 4 de izquierda a derecha {colas}, frente a la izquierda. "
             f"Para cada dígito de {pasos} visita esa cola. Si está vacía omite el paso. "
             "Saca el primero. Si es vocal (AEIOU) pasa al frente de la cola anterior, "
             "si es consonante va al final de la siguiente. Las colas forman un círculo. "
             "Tras cada traslado invierte la cola de destino si su tamaño ahora es 4 o más. "
             "Devuelve cuatro textos en lista por número de cola, texto vacío si procede.")
    for paso in pasos:
        i = int(paso)-1
        if not colas[i]:
            continue
        x, colas[i] = colas[i][0], colas[i][1:]
        vocal = x in "AEIOU"
        j = (i + (-1 if vocal else 1)) % 4
        colas[j] = x + colas[j] if vocal else colas[j] + x
        if len(colas[j]) >= 4:
            colas[j] = colas[j][::-1]
    return texto, colas


def saldos(b):
    eventos = ["1A+8","2B+6","3A-7","4B-8","5A+4","6C+5","7C-4","8A-6","9B+2"]
    cambios = ["4B-3","2B+4","1A+5","6C+3"] if b else ["1A+6","4B-5","2B+3","7C-6"]
    registro = eventos + cambios
    versiones = {int(s[0]): s for s in registro}
    saldo = dict(A=0, B=0, C=0)
    rechazos = []
    for i, s in sorted(versiones.items()):
        cuenta, delta = s[1], int(s[2:])
        if saldo[cuenta]+delta < 0:
            rechazos.append(i)
        else:
            saldo[cuenta] += delta
    return (f"Movimientos por orden de recepción {registro}. Cada texto es ID de un dígito, "
            "cuenta y variación con signo. La última versión de cada ID sustituye a las previas. "
            "Aplica esas versiones por ID ascendente con saldo inicial cero por cuenta. "
            "Rechaza sin aplicar cualquier movimiento que dejaría su cuenta en negativo. "
            "Devuelve [saldo A, saldo B, saldo C, suma de los ID rechazados].",
            [*saldo.values(), sum(rechazos)])


def entregas(b):
    trabajos = [(3,6,5),(2,5,4),(5,11,3),(4,9,6),(2,12,4),(3,13,7),(1,8,2)]
    if b:
        trabajos[0], trabajos[4] = (2,7,5), (4,10,6)
    penalizaciones = []
    for p in permutations(range(7)):
        if p.index(1) > p.index(4) or p.index(0) > p.index(5):
            continue
        t = coste = 0
        for j, i in enumerate(p):
            duracion, plazo, tarifa = trabajos[i]
            t += duracion + (j > 0 and i % 2 != p[j-1] % 2)
            coste += max(t-plazo, 0) * tarifa
        penalizaciones.append((coste, "".join("ABCDEFG"[i] for i in p)))
    minimo, orden = min(penalizaciones)
    return (f"Datos de A a G respectivamente (duración, plazo de fin, multa por hora de retraso) {trabajos}. "
            "Una máquina desde hora 0, todos obligatorios y sin interrupción. Antes de cambiar "
            "entre grupos ACEG y BDF añade una hora de preparación, sin preparación inicial. "
            "B precede a E y A precede a F. Devuelve [multa total mínima, primer orden óptimo "
            "alfabéticamente como siete letras juntas, número de órdenes óptimos].",
            [minimo, orden, sum(v == minimo for v, _ in penalizaciones)])


def secuencias(b):
    pares = ["AC","BD","BE","CF","DG","EH","FI"] if b else ["AD","BC","CE","BF","DG","FH","EI"]
    cuentas = Counter()
    # Construir solo prefijos compatibles con las precedencias.
    def extender(prefijo, cambios):
        if len(prefijo) == 9:
            cuentas[cambios] += 1
            return
        for x in "ABCDEFGHI":
            if x in prefijo or any(p not in prefijo for p,q in pares if q == x):
                continue
            if prefijo and {prefijo[-1], x} == {"D", "E"}:
                continue
            distinto = bool(prefijo) and ((x in "ABGH") != (prefijo[-1] in "ABGH"))
            extender(prefijo + x, cambios + distinto)
    extender("", 0)
    return (f"Ordena A a I una vez cada una. Precedencias {pares} donde XY exige que X "
            "aparezca antes que Y. D y E no pueden estar juntas. Cuenta un cambio cuando "
            "dos letras consecutivas pertenecen a grupos distintos (ABGH y CDEFI). "
            "Devuelve [total de órdenes válidos, número con exactamente cuatro cambios, "
            "número con el mínimo de cambios].", [sum(cuentas.values()), cuentas[4], cuentas[min(cuentas)]])


def consulta(b):
    valores = ("(1,3),(2,6),(2,4),(3,7),(5,4),(6,3),(6,9),(8,1),(9,2),(9,5),(11,6)"
               if b else "(1,5),(1,3),(2,8),(4,2),(5,7),(5,1),(6,9),(8,4),(8,6),(9,2),(10,5)")
    sql = f"""WITH t(d,v) AS (VALUES {valores}),
    a AS (SELECT d,v,SUM(v) OVER (ORDER BY d RANGE BETWEEN 2 PRECEDING AND CURRENT ROW) s,
    SUM(v) OVER (ORDER BY d GROUPS BETWEEN 1 PRECEDING AND 1 FOLLOWING EXCLUDE GROUP) x FROM t),
    b AS (SELECT *,LAG(s,1,0) OVER (PARTITION BY v%2 ORDER BY d,v) p FROM a)
    SELECT SUM(s*x),SUM(v*p),SUM(x) FILTER (WHERE s>p) FROM b"""
    with closing(sqlite3.connect(":memory:")) as db:
        resultado = list(db.execute(sql).fetchone())
    return "Devuelve la fila SQLite como lista en orden de columnas.\n" + sql, resultado


def permisos(b):
    reglas = ["+A","-AB","+ABC","-C","+CA","-CAB","+B","-BC","+BCA","-AC","+ACB"]
    claves = ["AB","ABC","CAB","CA","BB","BCA","BCC","ACB","AC","ABA","C","BA","B","AAC","ABCA"]
    if b:
        reglas = [r for r in reglas if r[1:] not in {"BC", "BCA"}]
        reglas += ["+ABA","-BCA","+BC","-AA"]
        claves.reverse()
    activas = []
    for i, codigo in enumerate(claves, 1):
        validas = [r for r in reglas if codigo.startswith(r[1:])]
        if max(validas, key=len)[0] == "+":
            activas.append(i)
    return (f"Reglas de acceso {reglas}. + permite y - deniega. Para cada código manda "
            "la regla cuyo prefijo literal coincidente sea más largo. Sin coincidencia se "
            f"deniega. Códigos {claves}. Devuelve las posiciones permitidas, numeradas "
            "desde 1, en una lista creciente de enteros.", activas)


def facturas(b):
    importes = [126,93,164,72,147,118,101,82,134,157,63,109]
    abonos = [355,347,303] if b else [337,301,361]
    letras = "ABCDEFGHIJKL"
    opciones = {v: ["".join(letras[i] for i in g) for g in combinations(range(12), 3)
                    if sum(importes[i] for i in g) == v] for v in abonos}
    soluciones = [(a, c, d) for a in opciones[abonos[0]] for c in opciones[abonos[1]]
                  for d in opciones[abonos[2]] if len(set(a+c+d)) == 9]
    return (f"Facturas A a L de importes {importes}. Abonos recibidos en este orden "
            f"{abonos}. Cada uno cubre exactamente tres facturas distintas por su suma "
            "exacta. Ninguna factura se reutiliza. Representa cada terna por sus tres "
            "letras juntas en orden alfabético. Devuelve [número de asignaciones, terna 1, "
            "terna 2, terna 3] usando la primera asignación lexicográfica en orden de abono.",
            [len(soluciones), *min(soluciones)])


def produccion(b):
    demanda = [3,2,5,1,4,3] if b else [2,4,1,5,2,4]
    precios = [5,3,7,4,6,3] if b else [3,6,4,7,3,5]
    planes = []
    def paso(t, stock, anterior, coste, plan):
        if t == len(demanda):
            if stock == 0:
                planes.append((coste, plan))
            return
        for cantidad in range(6):
            fin = stock + cantidad - demanda[t]
            if 0 <= fin <= 4 and abs(cantidad-anterior) <= 3:
                gasto = cantidad * precios[t] + fin + 6*(anterior == 0 and cantidad > 0)
                paso(t+1, fin, cantidad, coste+gasto, plan+str(cantidad))
    paso(0, 0, 0, 0, "")
    minimo, plan = min(planes)
    return (f"Demanda por semana {demanda}, costes unitarios {precios}. Producción entera de "
            "0 a 5 antes de servir cada demanda completa. Variación absoluta respecto a la "
            "producción anterior ≤3. Producir tras una semana sin producción añade 6. "
            "Producción previa cero, así que arrancar en la primera semana también cuesta 6. Inventario inicial y final cero, al cierre semanal caben "
            "4 y se paga 1 por unidad guardada. Devuelve [coste mínimo, primera secuencia "
            "óptima de producción en orden lexicográfico como texto de seis dígitos, número "
            "de secuencias óptimas].", [minimo, plan, sum(v == minimo for v, _ in planes)])


def construir():
    areas = ["razonamiento", "datos", "python", "instrucciones", "extraccion", "planificacion"]
    banco = {}
    for letra in "XY":
        b = letra == "Y"
        claves = "132415231421325412" if b else "132415221435214314"
        datos = [5,8,2,7,3,6,9] if b else [6,4,1,7,8,3,5]
        tareas = [muestras(b), umbral(b), traza(cache, list(map(int, claves))),
                  turnos(b), saldos(b), entregas(b), secuencias(b), consulta(b),
                  traza(cascada, datos), permisos(b), facturas(b), produccion(b)]
        bloque = {}
        for i, (texto, respuesta) in enumerate(tareas, 1):
            bloque[f"{letra}{i:02}"] = dict(area=areas[(i-1)%6], indice=i,
                                          nivel="reto", pregunta=texto, respuesta=respuesta)
        banco[letra] = bloque
    return banco

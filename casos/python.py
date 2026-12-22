"""Trazas obtenidas de funciones locales, preguntas de corrección y anclas."""

from inspect import getsource

from casos import ancla


def traza(funcion):
    codigo = getsource(funcion).strip().replace(funcion.__name__ + "():", "f():", 1)
    return ("Python 3.12. Devuelve en JSON el valor de f().\n" + codigo, funcion())


def casos():
    return [
        traza(normalizar), traza(positivos),
        ancla("P13"), ancla("P16"), ancla("P21"), traza(filtro), (
            "Un informe debe conservar el cero y descartar únicamente None de una lista "
            "de enteros o None. Indica las letras de todas las sustituciones "
            "válidas para [x for x in datos if COND], en orden alfabético y sin separadores. "
            "A) x B) x is not None C) x != 0 D) isinstance(x,int) E) x or x == 0",
            "BDE"),
        ancla("P11"), traza(cierres), traza(vistas), traza(iteradores),
        traza(reasignar), traza(errores), (
            "Para saltar registros ya leídos de un flujo finito se usa "
            "def pendientes(it, n): return list(it)[n:] . Hace falta devolver un iterador "
            "sin consumir el flujo al llamar a pendientes y manteniendo un número constante "
            "de elementos e índices auxiliares. "
            "it solo admite una pasada y n es entero entre 0 y 100. Con itertools.islice "
            "importado, indica las letras válidas en orden alfabético y sin separadores. "
            "A) islice(it,n,None) "
            "B) iter(list(it)[n:]) C) (x for i,x in enumerate(it) if i>=n) "
            "D) islice(it,n) E) (x for x in list(it)[n:])",
            "AC"),
        traza(copia), traza(cursor), traza(ambitos), traza(enviar), traza(cache),
        traza(operaciones),
        traza(filas), traza(recursion), traza(transacciones), traza(caducidad),
    ]


def normalizar():
    return sorted({s.strip().lower() for s in [" A", "a", "B ", " b", "AA"]})


def positivos():
    return [v for v in [0, -3, 5, 2, -1, 0, 7] if v and v % 2 == 1]


def filtro():
    valores = [0, None, False, "", 3, 7]
    return [len(list(filter(None, valores))), sum(x is not None for x in valores),
            valores.count(0)]


def cierres():
    callbacks = [lambda x, j=i: x*i + j for i in range(4)]
    return [g(i) for i, g in enumerate(callbacks, 1)]


def vistas():
    d = dict(a=2, b=4, c=6)
    claves = d.keys()
    inicial = list(claves)
    d["b"] = d.pop("b") + 1
    d["d"] = len(claves)
    return ["".join(inicial), "".join(claves), *d.values()]


def iteradores():
    it = iter(range(1, 12))
    pares = zip(it, it)
    a = next(pares)
    b = next(it)
    resto = [x*y for x, y in pares]
    return [*a, b, *resto, next(it, -1)]


def reasignar():
    filas = [[0]] * 3
    filas[0] += [1]
    filas[1] = filas[1] + [2]
    filas[2][:1] = filas[1][1:]
    return [sum(fila) for fila in filas]


def errores():
    registro = []
    for n in [2, 0, 3, 5, 7]:
        try:
            if n == 5:
                break
            registro.append(12 // n)
        except ZeroDivisionError:
            registro.append(-1)
            continue
        finally:
            registro.append(n)
    else:
        registro.append(99)
    return registro


def copia():
    from copy import deepcopy
    x = [2]
    d = {"a": x, "b": [x, x[:]]}
    u, v = d.copy(), deepcopy(d)
    u["b"][0].append(5)
    v["a"] *= 2
    u["b"][1] += v["b"][0]
    d["a"] = [9]
    return [sum(k["a"]) + sum(map(sum, k["b"])) for k in (d, u, v)]


def cursor():
    from itertools import tee, groupby
    a, b = tee([1, 1, 2, 2, 1, 3, 3, 2])
    grupos = groupby(a)
    k, g = next(grupos)
    r = [next(g), next(b)]
    for k, h in grupos:
        if k % 2:
            r.append(sum(h) + next(b))
        else:
            r.append(next(h) * next(b))
    return r + [sum(g), sum(b)]


def ambitos():
    def nuevo(n, datos=[]):
        def aplicar(x):
            nonlocal n
            n += x + len(datos)
            datos.append(n % 5)
            return n + sum(datos)
        return aplicar
    a, b, c = nuevo(1), nuevo(3), nuevo(2, [])
    return [op(i) for i, op in enumerate([a, b, a, c, b, c, a], 1)]


def enviar():
    def flujo():
        s = 1
        for i in range(4):
            x = yield s + i
            s = 2*s - (x or i)
        return s
    g = flujo()
    r = [next(g), g.send(3), next(g), g.send(-2)]
    try:
        g.send(0)
    except StopIteration as fin:
        r.append(fin.value)
    return r


def cache():
    from functools import lru_cache
    visitas = []
    @lru_cache(maxsize=3)
    def buscar(n):
        visitas.append(n)
        return n * len(visitas)
    valores = [buscar(n) for n in [1,2,3,1,4,2,4,1,3,4,2,3]]
    return [sum(valores), sum(visitas), buscar.cache_info().hits]


def operaciones():
    from collections import Counter
    a = Counter("abacabad")
    b = Counter("bbccee")
    r = []
    for s in ["eed", "aaabb", "cba", "dae"]:
        a.subtract(s)
        b.update(a & Counter(s))
        r.append(sum((b - a).values()))
        a, b = b | a, a + Counter(s)
    return r + [sum(a.values()), sum(b.values())]


def filas():
    m = [[2, 1], [3, 0], [1, 4]]
    colas = [iter(fila) for fila in m]
    vista = m[:]
    for i in range(5):
        j = (i + 1) % 3
        x = next(colas[j], -1)
        m[i % 3].append(x + i)
        if i % 2:
            m[j] = m[j][1:] + [i]
        else:
            vista[j].reverse()
    return [*map(sum, m), *map(sum, vista), *map(sum, colas)]


def recursion():
    from functools import lru_cache
    traza = []
    @lru_cache(maxsize=3)
    def g(n):
        traza.append(n)
        if n < 2:
            return n + 1
        return g(n-2) + 2*g(n-1) - n
    r = [g(n) for n in [5, 3, 6, 4, 7]]
    info = g.cache_info()
    return [sum(r), sum(traza), info.hits, info.misses]


def transacciones():
    from contextlib import contextmanager
    saldo = [10]
    log = []
    @contextmanager
    def tx(k):
        copia = saldo[:]
        try:
            yield saldo
        except ValueError:
            saldo[:] = copia
            log.append(-k)
            if k % 2:
                raise
        finally:
            log.append(sum(saldo))
    for i in [1, 2, 3, 4]:
        with tx(2*i) as a:
            a.append(i)
            with tx(i) as b:
                b[0] -= 2*i
                if sum(b) % 3:
                    raise ValueError
            a[-1] *= 3
    return [sum(saldo), len(log), sum((i+1)*v for i, v in enumerate(log))]


def caducidad():
    from heapq import heappush, heappop
    heap, activos, salidas = [], {}, []
    for t, k, vida in [(0,1,4),(1,2,2),(2,1,1),(3,3,5),(3,2,6),
                        (5,3,2),(6,2,1),(7,1,2),(8,1,3),(10,2,2)]:
        while heap and heap[0][0] <= t:
            fin, clave = heappop(heap)
            if activos.get(clave) == fin:
                salidas.append(clave * fin)
                del activos[clave]
        activos[k] = t + vida
        heappush(heap, (t + vida, k))
    return salidas + [sum(activos.values()), len(heap)]

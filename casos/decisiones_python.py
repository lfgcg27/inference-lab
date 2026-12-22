"""Seis problemas autocontenidos de semántica y depuración para Python 3.12."""

from collections import deque
from contextlib import ExitStack
from itertools import combinations, product
import re


def _separador(alfabeto, limite, ejecutar, valido):
    for longitud in range(limite + 1):
        for letras in product(alfabeto, repeat=longitud):
            palabra = "".join(letras)
            if valido(palabra) and len({ejecutar(palabra, x, y)
                                        for x, y in product(range(2), repeat=2)}) == 4:
                return palabra
    raise AssertionError("Falta un separador")


def _suite(filas):
    for n in range(1, len(filas) + 1):
        for indices in combinations(range(len(filas)), n):
            firmas = set(zip(*(filas[i] for i in indices)))
            if len(firmas) == len(filas[0]):
                return list(indices)
    raise AssertionError("Implementaciones indistinguibles")


def _ventanas():
    pregunta = """Python 3.12. Se busca el índice del máximo más antiguo de cada ventana completa de tres dígitos. Hay cuatro versiones, con (e,t) en {0,1}². Devuelve solo el str binario de longitud mínima (desempate lexicográfico, '0'<'1') que produzca cuatro listas de salida distintas. Como invariante, ninguna racha puede superar tres dígitos.
def f(s,e,t):
    q=[]; r=[]
    for i,c in enumerate(s):
        while q and q[0] < i-2-e: q.pop(0)
        while q and (s[q[-1]] < c or (t and s[q[-1]] == c)): q.pop()
        q.append(i)
        if i>=2: r.append(q[0])
    return r"""

    def ejecutar(s, e, t):
        resultado = []
        for i in range(2, len(s)):
            ventana = range(max(0, i - 2 - e), i + 1)
            resultado.append(max(ventana, key=lambda j: (s[j], j if t else -j)))
        return tuple(resultado)

    return pregunta, _separador("01", 12, ejecutar,
                                lambda s: "0000" not in s and "1111" not in s)


def _salidas():
    pregunta = """Python 3.12, ExitStack de contextlib. Cada letra es una salida registrada, de izquierda a derecha. Indica como lista de str los resultados de ejecutar run para 'BAC','CAB','ACB','BCA' en ese orden.
def run(s):
    r=[]
    def cb(c):
        def f(t,v,b):
            r.append(c+('0' if t is None else t.__name__[0]))
            if c=='B' and t is not None: raise KeyError()
            return c=='A' and t is KeyError
        return f
    try:
        with ExitStack() as x:
            for c in s[:2]: x.push(cb(c))
            y=x.pop_all()
            x.push(cb(s[2]))
            with y: raise ValueError()
    except Exception as z: r.append(type(z).__name__[0])
    else: r.append('0')
    return ''.join(r)"""

    def run(s):
        r = []

        def cb(c):
            def f(t, v, b):
                r.append(c + ("0" if t is None else t.__name__[0]))
                if c == "B" and t is not None:
                    raise KeyError()
                return c == "A" and t is KeyError
            return f

        try:
            with ExitStack() as x:
                for c in s[:2]:
                    x.push(cb(c))
                y = x.pop_all()
                x.push(cb(s[2]))
                with y:
                    raise ValueError()
        except Exception as z:
            r.append(type(z).__name__[0])
        else:
            r.append("0")
        return "".join(r)

    return pregunta, [run(s) for s in ("BAC", "CAB", "ACB", "BCA")]


def _cortes():
    pregunta = """Python 3.12. Cinco implementaciones extraen posiciones de v=[0,1,2,3]. Para cada prueba con slice s, fija (a,b,k)=s.indices(4). Las salidas son listas:
A v[s]
B v[a:b:k]
C v[a:(None if b==-1 else b):k]
D list(range(a,b,k))[::abs(k)]
E v[(s.start or None):(s.stop or None):k]
El catálogo numerado desde 0 es, en orden, v[::-1], v[0::-1], v[3:0:-1], v[:-9:-2], v[-9::-1], v[-9:3:-1], v[::2], v[:0:2], v[-1::-2], v[1:-8:-1]. Cada entrada especifica el slice s, sin evaluar v[s] previamente. Devuelve como lista de enteros crecientes la suite mínima que distingue por sus salidas a cada par de implementaciones. Desempata por orden lexicográfico."""

    v = list(range(4))
    cortes = [slice(None, None, -1), slice(0, None, -1), slice(3, 0, -1),
              slice(None, -9, -2), slice(-9, None, -1), slice(-9, 3, -1),
              slice(None, None, 2), slice(None, 0, 2), slice(-1, None, -2),
              slice(1, -8, -1)]
    filas = []
    for s in cortes:
        a, b, k = s.indices(4)
        salidas = [v[s], v[a:b:k], v[a:(None if b == -1 else b):k],
                   list(range(a, b, k))[::abs(k)], v[(s.start or None):(s.stop or None):k]]
        filas.append([tuple(x) for x in salidas])
    return pregunta, _suite(filas)


def _cache():
    pregunta = """Python 3.12. Una caché admite dos claves. Letras minúsculas son lecturas, mayúsculas escrituras. Una lectura fallida no inserta. Los bits r,w controlan si un acierto mueve la clave al final. Tras el prefijo fijo ABACaA, busca un sufijo que haga distintas las cuatro trazas completas para (r,w) en {0,1}². Devuelve solo el sufijo más corto, desempate según ABCabc. En la cadena completa se prohíben dos operaciones idénticas consecutivas.
def f(s,r,w):
    d={}; t=''
    for c in s:
        k=c.lower(); h=k in d
        if c.islower(): t+=str(int(h))
        if h and (r if c.islower() else w): del d[k]; d[k]=0
        if not h and c.isupper():
            if len(d)==2: del d[next(iter(d))]
            d[k]=0
    return t"""

    def ejecutar(s, r, w):
        d = deque()
        traza = []
        for c in s:
            k = c.lower()
            if c.islower():
                traza.append(k in d)
            if k in d:
                if (r if c.islower() else w):
                    d.remove(k)
                    d.append(k)
            elif c.isupper():
                if len(d) == 2:
                    d.popleft()
                d.append(k)
        return tuple(traza)

    prefijo = "ABACaA"
    def valido(s):
        return all(a != b for a, b in zip(prefijo[-1] + s, s))

    clave = _separador("ABCabc", 5, lambda s, r, w: ejecutar(prefijo + s, r, w), valido)
    return pregunta, clave


def _generadores():
    pregunta = """Python 3.12. Para cada modo 'x','s','c' ejecuta prueba(m). Devuelve la lista de sus tres str en ese orden.
def prueba(m):
    t=[]
    def hijo():
        try:
            try: v=yield 'a'
            except ValueError: v=yield 'b'
            return v or 'z'
        finally: t.append('f')
    def padre():
        try:
            v=yield from hijo()
            t.append(v)
            yield 'p'
        finally: t.append('g')
    p=padre(); t.append(next(p))
    if m!='s': t.append(p.throw(ValueError()))
    if m=='c': p.close()
    else:
        t.append(p.send('' if m=='x' else 'k'))
        t.append(next(p,'d'))
    return ''.join(t)"""

    def prueba(m):
        t = []

        def hijo():
            try:
                try:
                    v = yield "a"
                except ValueError:
                    v = yield "b"
                return v or "z"
            finally:
                t.append("f")

        def padre():
            try:
                v = yield from hijo()
                t.append(v)
                yield "p"
            finally:
                t.append("g")

        p = padre()
        t.append(next(p))
        if m != "s":
            t.append(p.throw(ValueError()))
        if m == "c":
            p.close()
        else:
            t.append(p.send("" if m == "x" else "k"))
            t.append(next(p, "d"))
        return "".join(t)

    return pregunta, [prueba(m) for m in "xsc"]


def _patrones():
    pregunta = r"""Python 3.12, módulo re. Cinco validadores devuelven bool del Match obtenido:
A re.fullmatch('a+',s)
B re.match('a+$',s)
C re.search('^a+$',s,re.M)
D re.search('a+$',s)
E re.match('a+$',s,re.M)
El catálogo, numerado desde 0, contiene estos literales Python en orden: 'a', 'aa\n', 'x\naa', 'aa\nx', 'xaa\n', '\naa\nx', 'x\na\n', 'ba', 'a\n\n', ''. En el catálogo \n representa un salto de línea. Devuelve la lista creciente de índices de la suite más corta tal que los cinco validadores tengan firmas booleanas diferentes entre sí. Desempata por orden lexicográfico."""

    muestras = ["a", "aa\n", "x\naa", "aa\nx", "xaa\n", "\naa\nx", "x\na\n",
                "ba", "a\n\n", ""]
    filas = [[bool(re.fullmatch("a+", s)), bool(re.match("a+$", s)),
              bool(re.search("^a+$", s, re.M)), bool(re.search("a+$", s)),
              bool(re.match("a+$", s, re.M))] for s in muestras]
    return pregunta, _suite(filas)


def casos():
    return [f() for f in (_ventanas, _salidas, _cortes, _cache, _generadores, _patrones)]

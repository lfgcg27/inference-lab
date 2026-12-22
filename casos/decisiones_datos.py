"""Seis ejercicios autocontenidos con claves reproducibles."""
from contextlib import closing
from itertools import product
import sqlite3


def _sql(sql):
    with closing(sqlite3.connect(":memory:")) as db:
        return db.execute(sql).fetchall()


def _auditoria():
    q = (
        "En dos sedes S,T y dos brazos A,B se cuentan éxitos binarios. "
        "Cada tupla es (personas, éxitos confirmados, resultados pendientes): "
        "SA=(8,3,4), SB=(6,1,3), TA=(4,0,3), TB=(8,3,4). Los demás fracasaron. "
        "Al cerrar todos los pendientes, los cuatro grupos suman 15 éxitos. "
        "En S quedarán al menos tantos éxitos nuevos como en T, y en los dos "
        "brazos habrá el mismo número de éxitos nuevos o una diferencia de uno. "
        "Sea D la media simple de las dos diferencias intrasede de tasas finales "
        "(A menos B), con todas las personas en los denominadores. Responde "
        "[mínimo de 48D, máximo de 48D, número de valores distintos de 48D]."
    )
    scores = set()
    for a, b, c, d in product(range(5), range(4), range(4), range(5)):
        if a+b+c+d == 8 and a+b >= c+d and abs(a+c-b-d) <= 1:
            scores.add(3*(3+a) - 4*(1+b) + 6*c - 3*(3+d))
    return q, [min(scores), max(scores), len(scores)]


def _versiones():
    q = (
        "Una tabla SQLite para una sola cuenta tiene filas (id,t,v), con id=1..n en orden, "
        "t en {NULL,0,1} y v en {0,1}. Cuatro métodos devuelven conjuntos de id. "
        "A: ordena por t DESC,id DESC, toma una fila y conserva su id si v=1. "
        "B: filtra v=1, ordena igual y toma una fila. C: devuelve los id con v=1 "
        "y t=(SELECT MAX(t) FROM tabla). D: devuelve los id vivos (v=1) para los "
        "que NO EXISTE otra fila con t estrictamente mayor según SQL. En SQLite "
        "NULL va al final en DESC. Busca un historial donde los cuatro conjuntos "
        "sean distintos dos a dos. Codifica (NULL,0),(NULL,1),(0,0),(0,1),(1,0),(1,1) "
        "por 0..5. Responde la cadena de códigos por id creciente, de longitud mínima "
        "y, en caso de empate, lexicográficamente menor."
    )
    for n in range(1, 6):
        for codes in product(range(6), repeat=n):
            # -1 ordena como NULL en t DESC.
            times = [k//2-1 for k in codes]
            alive = [i for i, k in enumerate(codes) if k % 2]
            winner = max(range(n), key=lambda i: (times[i], i))
            a = (winner,) if winner in alive else ()
            b = (max(alive, key=lambda i: (times[i], i)),) if alive else ()
            c = tuple(i for i in alive if times[i] == max(times) and times[i] >= 0)
            d = tuple(i for i in alive if times[i] == -1 or times[i] == max(times))
            if len({a, b, c, d}) == 4:
                return q, "".join(map(str, codes))
    raise AssertionError("Falta testigo")


def _ventanas():
    q = (
        "SQLite. e(id,g,t,x) contiene (1,1,0,4),(2,1,0,NULL),(3,1,1,4),"
        "(4,1,1,-1),(5,1,3,2),(6,2,0,NULL),(7,2,2,5),(8,2,2,0),(9,2,3,-2). "
        "En una subconsulta sobre e calcula p=SUM(x) FILTER(WHERE x>0) OVER "
        "(PARTITION BY g ORDER BY t GROUPS BETWEEN 1 PRECEDING AND CURRENT ROW "
        "EXCLUDE TIES) y h=COUNT(x) OVER (PARTITION BY g ORDER BY t RANGE BETWEEN "
        "1 PRECEDING AND CURRENT ROW EXCLUDE CURRENT ROW). La consulta exterior "
        "conserva filas con COALESCE(p,0)>h y devuelve SUM(id*h) y SUM(p) por g. "
        "Responde [primer agregado de g=1, segundo de g=1, primero de g=2, segundo de g=2]."
    )
    rows = _sql("""
        WITH e(id,g,t,x) AS (VALUES (1,1,0,4),(2,1,0,NULL),(3,1,1,4),
            (4,1,1,-1),(5,1,3,2),(6,2,0,NULL),(7,2,2,5),(8,2,2,0),(9,2,3,-2)),
        w AS (SELECT *, SUM(x) FILTER(WHERE x>0) OVER (PARTITION BY g ORDER BY t
            GROUPS BETWEEN 1 PRECEDING AND CURRENT ROW EXCLUDE TIES) p,
            COUNT(x) OVER (PARTITION BY g ORDER BY t RANGE BETWEEN 1 PRECEDING
            AND CURRENT ROW EXCLUDE CURRENT ROW) h FROM e)
        SELECT SUM(id*h),SUM(p) FROM w WHERE COALESCE(p,0)>h GROUP BY g ORDER BY g
    """)
    return q, [x for row in rows for x in row]


def _panel():
    q = (
        "Panel de 20 personas, diez en cada sede. Todas tienen una medida binaria "
        "antes y otra después. Antes hubo 7 y 4 positivos en las sedes 1 y 2, "
        "respectivamente. Al desaparecer identificadores, solo consta que después "
        "hubo 12 positivos en total y que el número de positivos de la sede 1 "
        "superó estrictamente al de la 2. Una revisión independiente certifica "
        "que en la sede 2 al menos dos pasaron de positivo a negativo y que en la "
        "sede 1 como máximo dos pasaron de negativo a positivo. El número total "
        "de cambios de signo en la sede 2 superó al de la sede 1 por al menos 3. "
        "Responde [mínimo total de cambios, máximo total de cambios, número de "
        "pares distintos (cambios sede 1,cambios sede 2) compatibles]."
    )
    pairs = set()
    for loss1, gain1, loss2, gain2 in product(range(8), range(3), range(2,5), range(7)):
        p1, p2 = 7-loss1+gain1, 4-loss2+gain2
        changes = loss1+gain1, loss2+gain2
        if p1+p2 == 12 and p1 > p2 and changes[1]-changes[0] >= 3:
            pairs.add(changes)
    return q, [min(map(sum,pairs)), max(map(sum,pairs)), len(pairs)]


def _bolsas():
    q = (
        "SQLite. r(x), s(x) son bolsas con x en {NULL,0,1}. Se quiere el conjunto "
        "de valores con más copias en r que en s, contando NULL como un valor. "
        "Consultas candidatas, todas con SELECT DISTINCT r.x FROM r WHERE P. "
        "Sea F(u,op)= (SELECT COUNT(*) FROM u AS z WHERE z.x op r.x). "
        "A usa P: F(r,IS)>F(s,IS). B usa F(r,=)>F(s,=). C usa "
        "F(r,IS)>F(s,=). D usa NOT EXISTS(SELECT 1 FROM s WHERE s.x IS r.x). "
        "Busca una sola instancia en que fallen simultáneamente todas las candidatas "
        "que puedan fallar. Minimiza filas totales y después lexicográficamente el "
        "vector de seis multiplicidades [rNULL,r0,r1,sNULL,s0,s1]. Responde una "
        "lista plana que empiece con las letras de las consultas siempre correctas "
        "en una sola cadena alfabética y continúe con las seis multiplicidades. "
        "Si esa instancia es imposible, responde solo la cadena de letras."
    )
    # B solo puede omitir NULL (rNULL>sNULL), mientras C solo puede
    # añadir NULL (0<rNULL<=sNULL). Ambas posibilidades existen por separado.
    def outputs(r, s):
        target = {i for i in range(3) if r[i] > s[i]}
        b = target - {0}
        c = b | ({0} if r[0] else set())
        d = {i for i in range(3) if r[i] and not s[i]}
        return target, b, c, d
    universal = [True]*4
    for counts in product(range(3), repeat=6):
        vals = outputs(counts[:3], counts[3:])
        universal = [u and v == vals[0] for u,v in zip(universal,vals)]
        assert vals[0] in (vals[1], vals[2])
    return q, "".join(k for k,u in zip("ABCD",universal) if u)


def _atribucion():
    q = (
        "SQLite. Eventos e(id,k,t): (1,0,3),(2,0,5),(3,NULL,4),(4,1,2),(5,0,1),"
        "(6,NULL,6). Reglas r(i,k,t,v): (1,0,1,4),(2,0,3,7),(3,0,3,NULL),"
        "(4,NULL,2,8),(5,NULL,4,NULL),(6,NULL,4,3),(7,1,3,9),(8,0,5,-2). "
        "Cada evento toma la primera regla con r.k IS e.k y r.t<=e.t ordenada por "
        "r.t DESC,i DESC; si falta regla o su v es NULL aporta 0, si no aporta id*v. "
        "Calcula la suma de aportes bajo cuatro versiones independientes: original; "
        "sustituir IS por =; excluir r.v IS NULL antes de ordenar; sustituir <= por < "
        "y desempatar por i ASC. Responde las cuatro sumas como lista en ese orden."
    )
    base = """
        WITH e(id,k,t) AS (VALUES (1,0,3),(2,0,5),(3,NULL,4),(4,1,2),(5,0,1),(6,NULL,6)),
        r(i,k,t,v) AS (VALUES (1,0,1,4),(2,0,3,7),(3,0,3,NULL),(4,NULL,2,8),
        (5,NULL,4,NULL),(6,NULL,4,3),(7,1,3,9),(8,0,5,-2))
        SELECT SUM(id*COALESCE((SELECT v FROM r WHERE r.k {match} e.k AND
        r.t {op} e.t {extra} ORDER BY r.t DESC,i {tie} LIMIT 1),0)) FROM e
    """
    variants = [("IS","<=","","DESC"), ("=","<=","","DESC"),
                ("IS","<=","AND v IS NOT NULL","DESC"), ("IS","<","","ASC")]
    return q, [_sql(base.format(match=m,op=o,extra=x,tie=t))[0][0] for m,o,x,t in variants]


def casos():
    return [_auditoria(), _versiones(), _ventanas(), _panel(), _bolsas(), _atribucion()]

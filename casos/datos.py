"""Análisis de datos y consultas ejecutables en SQLite sobre tablas en memoria."""

from contextlib import closing
import sqlite3

from casos import ancla


def casos():
    preguntas = []
    with closing(sqlite3.connect(":memory:")) as db:
        def sql(consulta):
            consulta = " ".join(consulta.split())
            valores, = db.execute(consulta).fetchall()
            formato = "el valor" if len(valores) == 1 else "la fila como lista en orden de columnas"
            preguntas.append((f"SQLite. Devuelve {formato}.\n{consulta}",
                              valores[0] if len(valores) == 1 else list(valores)))

        # Básica
        preguntas.append(("Valores ordenados 2,3,4,8,11,101. Devuelve la mediana.", 6))
        preguntas.append(("Ingresos de marzo 1500 y de abril 1800. ¿Qué porcentaje entero "
                          "crecieron respecto de marzo?", (1800-1500)*100//1500))
        sql("WITH t(x) AS (VALUES (3),(NULL),(3),(0)) SELECT COUNT(*),COUNT(x),COUNT(DISTINCT x) FROM t")

        # Intermedia
        preguntas.extend([ancla("D13"), ancla("D14"), ancla("D12")])
        sql("""WITH t(id,importe) AS (VALUES (1,5),(2,8),(3,2),(4,7)),
               b(id) AS (VALUES (1),(NULL))
               SELECT COUNT(*) FROM t WHERE id NOT IN (SELECT id FROM b)""")

        # Avanzada
        preguntas.append(ancla("D21"))
        sql("""WITH a(k,v) AS (VALUES (1,5),(1,8),(2,1),(3,4)),
               b(k,w) AS (VALUES (1,2),(1,3),(3,8),(3,NULL))
               SELECT COUNT(*),SUM(v),SUM(w),SUM(v*COALESCE(w,1))
               FROM a LEFT JOIN b USING(k)""")
        sql("""WITH t(x) AS (VALUES (1),(1),(2),(3),(3),(3),(7))
               SELECT SUM(r), SUM(d), SUM(n) FROM
               (SELECT RANK() OVER w r, DENSE_RANK() OVER w d, NTILE(3) OVER w n
               FROM t WINDOW w AS (ORDER BY x))""")
        preguntas.append(("Una línea asigna 200 minutos a 8 unidades buenas y 2 defectuosas. "
                          "Otra usa 300 para 18 buenas y 2 defectuosas. Devuelve "
                          "[buenas por 1000 minutos conjuntos, proporción conjunta de "
                          "defectuosas en puntos básicos redondeada al entero más cercano].",
                          [(8+18)*1000//500, round(4*10000/30)]))
        sql("""WITH t(k,v) AS (VALUES ('a',2),('a',5),('b',NULL),('b',6),('c',1),('d',3))
               SELECT COUNT(*),SUM(s) FROM
               (SELECT k,SUM(v) s FROM t GROUP BY k HAVING COUNT(*)>1 OR SUM(v)>=3)""")
        sql("""WITH t(k,ts,v) AS (VALUES (1,2,8),(1,4,2),(1,5,7),(2,1,6),(2,6,9),(3,7,3))
               SELECT SUM(v) FROM t a WHERE ts=(SELECT MAX(ts) FROM t b
               WHERE b.k=a.k AND b.ts<=4)""")
        preguntas.append(("Se reparten 10001 céntimos entre A, B y C proporcionalmente a "
                          "pesos 17, 25 y 31. Trunca cada cuota y asigna los céntimos restantes "
                          "de uno en uno a las mayores partes fraccionarias, una vez por cuota. "
                          "Devuelve [A,B,C] en céntimos.", reparto(10001, [17,25,31])))
        sql("""WITH t(c,d) AS (VALUES ('A',1),('A',1),('A',8),('B',3),('B',9),('C',2),('C',9))
               SELECT COUNT(*),COUNT(DISTINCT a.c) FROM t a JOIN t b
               ON a.c=b.c AND b.d BETWEEN a.d+7 AND a.d+8""")

        # Experta
        sql("""WITH t(id,v) AS (VALUES (1,6),(2,NULL),(3,2),(4,9),(5,NULL),(6,3)),
               s AS (SELECT id,COALESCE(v,LAG(v,1,0) OVER (ORDER BY id)) x FROM t),
               r AS (SELECT id,SUM(x) OVER (ORDER BY id ROWS BETWEEN 2 PRECEDING
               AND CURRENT ROW) y FROM s)
               SELECT SUM(y),SUM(id*y) FROM r WHERE y>=14""")
        sql("""WITH t(k,v) AS (VALUES (1,8),(1,2),(2,4),(4,5),(4,7),(5,1)),
               r AS (SELECT SUM(v) OVER (ORDER BY k RANGE BETWEEN 1 PRECEDING AND
               1 FOLLOWING EXCLUDE CURRENT ROW) a, SUM(v) OVER (ORDER BY k GROUPS BETWEEN
               1 PRECEDING AND CURRENT ROW EXCLUDE TIES) b FROM t)
               SELECT SUM(a),SUM(b),MAX(b) FROM r""")
        sql("""WITH ventas(k,d,n) AS (VALUES ('A',1,5),('A',3,6),('B',5,4),('C',2,3)),
               tarifas(k,d,rev,p) AS (VALUES ('A',1,1,9),('A',3,1,8),('A',3,2,7),
               ('B',2,1,12),('B',6,1,5),('C',4,1,6)),
               v AS (SELECT n,(SELECT p FROM tarifas t WHERE t.k=s.k AND t.d<=s.d
               ORDER BY t.d DESC,rev DESC LIMIT 1) precio FROM ventas s)
               SELECT SUM(n*precio),SUM(n) FILTER (WHERE precio IS NULL) FROM v""")
        preguntas.append(("Inventario FIFO inicial vacío. Movimientos cronológicos por unidad "
                          "en céntimos. Entran 6 a 120, entran 4 a 145, salen 8, entran 5 "
                          "a 132, se devuelven al almacén las últimas 3 unidades de aquella "
                          "salida en orden inverso de salida, al coste original y al final "
                          "de la cola. Salen 8. Devuelve [coste neto total de salidas tras "
                          "descontar devoluciones, valor del inventario final].", fifo()))
        sql("""WITH t(id,ini,fin) AS (VALUES (1,1,5),(2,2,3),(3,4,7),(4,7,9),(5,8,12),(6,11,13)),
               p AS (SELECT *,MAX(fin) OVER (ORDER BY ini ROWS BETWEEN UNBOUNDED PRECEDING
               AND 1 PRECEDING) prev FROM t),
               g AS (SELECT *,SUM(CASE WHEN ini<prev THEN 0 ELSE 1 END) OVER (ORDER BY ini) n FROM p)
               SELECT COUNT(*),SUM(largo),MAX(peso) FROM
               (SELECT n,MAX(fin)-MIN(ini) largo,SUM(id) peso FROM g GROUP BY n)""")
        sql("""WITH t(c,d,v) AS (VALUES (1,1,9),(1,2,-4),(1,3,5),(2,1,6),(2,3,-7),(3,2,8),(3,3,1)),
               r AS (SELECT c,d,SUM(v) OVER (PARTITION BY c ORDER BY d) saldo FROM t),
               s AS (SELECT *,RANK() OVER (PARTITION BY d ORDER BY saldo DESC) puesto FROM r)
               SELECT SUM(c*d),SUM(saldo),COUNT(*) FROM s WHERE puesto<=2 AND saldo>0""")

        # Extrema
        sql("""WITH RECURSIVE arista(a,b,w) AS (VALUES (1,2,2),(1,3,4),(2,3,1),(3,2,1),
               (2,4,4),(3,4,2),(4,5,1),(3,5,5),(2,5,7)),
               r(n,c,v) AS (SELECT 1,0,'1' UNION ALL
               SELECT b,c+w,v||b FROM r JOIN arista ON a=n WHERE instr(v,b)=0 AND c+w<=10)
               SELECT COUNT(*),SUM(c),MIN(c),SUM(length(v)*c) FROM r WHERE n=5""")
        sql("""WITH t(k,d,v) AS (VALUES (1,1,5),(1,5,6),(1,6,-3),(1,9,2),(1,12,8),
               (2,1,7),(2,3,2),(2,7,9),(2,8,-2),(2,13,4)),
               p AS (SELECT *,d-LAG(d) OVER (PARTITION BY k ORDER BY d) gap FROM t),
               s AS (SELECT *,SUM(CASE WHEN gap<=3 THEN 0 ELSE 1 END)
               OVER (PARTITION BY k ORDER BY d) g FROM p),
               a AS (SELECT k,g,SUM(v) x,MAX(d)-MIN(d)+1 dur FROM s GROUP BY k,g),
               b AS (SELECT *,ROW_NUMBER() OVER (PARTITION BY k ORDER BY x DESC,g) r FROM a)
               SELECT SUM(x*r),SUM(dur*g),SUM(x*dur) FROM b WHERE r<=2""")
        sql("""WITH t(i,v) AS (VALUES (1,3),(2,1),(3,3),(4,2),(5,4),(6,2),(7,1),(8,5)),
               p AS (SELECT i,v,SUM(i) OVER (ORDER BY v GROUPS BETWEEN 1 PRECEDING
               AND 1 FOLLOWING EXCLUDE GROUP) x FROM t),
               q AS (SELECT i,x,LAG(x,1,0) OVER (ORDER BY i) y,
               SUM(x) OVER (PARTITION BY v%2 ORDER BY i ROWS BETWEEN 1 PRECEDING
               AND 1 FOLLOWING) z FROM p)
               SELECT SUM(x*y),SUM(z*i),SUM(z) FILTER (WHERE x>y) FROM q""")
    return preguntas


def reparto(total, pesos):
    cuotas = [divmod(total * p, sum(pesos)) for p in pesos]
    importes = [n for n, resto in cuotas]
    prioridad = sorted(range(len(pesos)), key=lambda i: -cuotas[i][1])
    for i in prioridad[:total - sum(importes)]:
        importes[i] += 1
    return importes


def fifo():
    inicial = [120]*6 + [145]*4
    primera = inicial[:8]
    devolucion = primera[-3:][::-1]
    cola = inicial[8:] + [132]*5 + devolucion
    return [sum(primera) - sum(devolucion) + sum(cola[:8]), sum(cola[8:])]

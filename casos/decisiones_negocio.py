"""Casos de decisiones operativas con estado parcial o información incompleta."""

from itertools import combinations, permutations, product


def registro():
    texto = (
        "Inventario inicial 0. Se aplicó una vez cada operación atómica A a F. "
        "A suma 2, B suma 3, C retira 3 solo si hay suficiente, D retira 2 solo si hay "
        "suficiente, E suma 1 solo si hay menos de 3 y F reduce el saldo a 2 si es mayor. "
        "Un retiro fallido se descarta. El registro solo garantiza las precedencias AC, "
        "BD, CE, DF, AF y BE (XY significa X antes de Y). Se observó saldo final 2. "
        "Devuelve [número de órdenes compatibles, primer orden alfabético, último orden "
        "alfabético, retiradas que SIEMPRE tuvieron éxito] usando letras juntas en cada "
        "texto y orden alfabético para la última respuesta, texto vacío si ninguna.")
    posibles = []
    comunes = set("CD")
    for p in permutations("ABCDEF"):
        if any(p.index(i) > p.index(j) for i,j in ("AC","BD","CE","DF","AF","BE")):
            continue
        saldo = 0
        retiros = set()
        for paso in p:
            if paso in "AB":
                saldo += 2 if paso == "A" else 3
            elif paso in "CD":
                cantidad = 3 if paso == "C" else 2
                if saldo >= cantidad:
                    retiros.add(paso)
                    saldo -= cantidad
            elif paso == "E" and saldo < 3:
                saldo += 1
            elif paso == "F":
                saldo = min(saldo, 2)
        if saldo == 2:
            comunes &= retiros
            posibles.append("".join(p))
    return texto, [len(posibles), min(posibles), max(posibles), "".join(sorted(comunes))]


def enlace():
    texto = (
        "Seis abonos de 1 a 6 pagan las facturas A a F, una a una y sin repetir. "
        "Los candidatos por abono en orden son ABC, BCD, AC, BEF, DF, AEF. "
        "Si 1 paga A, 4 no paga E. El 4 paga F si y solo si 6 no paga F. "
        "Una asignación se expresa con seis letras en orden de abono. "
        "Devuelve [número de asignaciones, consenso, primera asignación alfabética, "
        "última asignación alfabética]. En el consenso escribe la letra si es obligatoria "
        "y un guion - en cada posición indeterminada, todo sin espacios.")
    posibles = []
    for p in permutations("ABCDEF"):
        if not all(x in grupo for x, grupo in zip(p, ["ABC","BCD","AC","BEF","DF","AEF"])):
            continue
        if p[0] == "A" and p[3] == "E":
            continue
        if (p[3] == "F") == (p[5] != "F"):
            posibles.append("".join(p))
    consenso = "".join(t[0] if len(set(t)) == 1 else "-" for t in zip(*posibles))
    return texto, [len(posibles), consenso, min(posibles), max(posibles)]


def automatizacion():
    texto = (
        "Tres tipos de incidencias A,B,C. En cada lote hay exactamente 10, al menos 2 "
        "de cada tipo y tantas A como B o más. Elige antes de ver la mezcla uno de cuatro "
        "flujos. Sus costes por incidencia (A,B,C) y coste fijo por lote son "
        "P(1,7,5)+0, Q(4,2,6)+2, R(5,5,1)+0, S(3,4,4)+3. Para cada mezcla el "
        "arrepentimiento es el coste de tu flujo menos el del mejor para esa mezcla. "
        "Devuelve [flujo que minimiza el peor arrepentimiento, ese arrepentimiento, "
        "flujo que minimiza el peor coste, ese coste]. Desempata con la menor letra.")
    costes = {"P": (1,7,5,0), "Q": (4,2,6,2), "R": (5,5,1,0), "S": (3,4,4,3)}
    peores = {k: 0 for k in costes}
    perdidas = peores.copy()
    for a,b,c in product(range(2,7), repeat=3):
        if a+b+c != 10 or a < b:
            continue
        gasto = {k: a*x+b*y+c*z+f for k,(x,y,z,f) in costes.items()}
        for k,v in gasto.items():
            peores[k] = max(peores[k], v)
            perdidas[k] = max(perdidas[k], v-min(gasto.values()))
    r = min(perdidas, key=perdidas.get)
    p = min(peores, key=peores.get)
    return texto, [r, perdidas[r], p, peores[p]]


def conflicto():
    texto = (
        "Se activan exactamente tres rutas distintas de A a F. Ocho informes: "
        "1 A activa implica B activa. 2 Exactamente una de B y C activa. "
        "3 D y E tienen el mismo estado. 4 F inactiva. 5 C activa implica E activa. "
        "6 A y D no pueden estar ambas activas. 7 Al menos una de A y F activa. "
        "8 B activa implica D activa. Descarta el mínimo número de informes para recuperar "
        "consistencia sin relajar las tres activaciones. Devuelve [mínimo, número de "
        "conjuntos de descartes mínimos, primer conjunto de descartes como texto de "
        "dígitos crecientes, las rutas activas en al menos una solución de ese primer "
        "conjunto como unión de letras ordenadas sin separadores]. Usa orden lexicográfico.")
    grupos = {}
    for rutas in combinations("ABCDEF",3):
        a,b,c,d,e,f = (k in rutas for k in "ABCDEF")
        ok = (not a or b, b != c, d == e, not f, not c or e, not (a and d), a or f, not b or d)
        descartes = "".join(str(i) for i,x in enumerate(ok,1) if not x)
        grupos.setdefault(descartes,set()).update(rutas)
    minimo = min(map(len,grupos))
    opciones = sorted(k for k in grupos if len(k)==minimo)
    return texto, [minimo,len(opciones),opciones[0],"".join(sorted(grupos[opciones[0]]))]


def reintentos():
    texto = (
        "Saldo inicial 12. Dos productores emiten en orden A,B,C y D,E,F respectivamente. "
        "Ambos órdenes se conservan al intercalar los seis mensajes. Contenido (clave, "
        "cargo) A(x,7), B(y,4), C(z,3), D(y,2), E(x,5), F(z,1). Cada cargo se acepta "
        "si hay saldo y su clave no fue aceptada antes. Solo una aceptación consume saldo "
        "y bloquea la clave. Tras los seis mensajes quedan 0. Devuelve [número de "
        "intercalaciones posibles con ese saldo, cantidad de conjuntos distintos de mensajes "
        "aceptados, letras de mensajes que se aceptaron siempre, primer orden compatible]. "
        "Usa letras juntas, intersección ordenada o texto vacío, y orden alfabético.")
    ordenes, conjuntos = [], set()
    for posiciones in combinations(range(6),3):
        izq,der = iter("ABC"),iter("DEF")
        orden = "".join(next(izq) if i in posiciones else next(der) for i in range(6))
        saldo, aceptados, usadas = 12, set(), set()
        for k in orden:
            clave, n = dict(A=("x",7), B=("y",4), C=("z",3), D=("y",2), E=("x",5), F=("z",1))[k]
            if n <= saldo and clave not in usadas:
                saldo -= n
                aceptados.add(k)
                usadas.add(clave)
        if saldo == 0:
            ordenes.append(orden)
            conjuntos.add(frozenset(aceptados))
    comunes = set("ABCDEF").intersection(*conjuntos)
    return texto, [len(ordenes),len(conjuntos),"".join(sorted(comunes)),min(ordenes)]


def conciliacion():
    publicado = [11,14,12]
    texto = (
        "Cinco lotes A a E de 12, 9, 8, 6, 5 unidades. Cada lote se asigna entero a una "
        "de tres sedes X,Y,Z. Las tres reciben al menos un lote. C no va a Z, A no va "
        "a Y y B y D van a sedes distintas. Un único total publicado entre "
        f"X={publicado[0]}, Y={publicado[1]}, Z={publicado[2]} es erróneo. Devuelve [número de asignaciones posibles, letras de las sedes "
        "cuyo total podría ser erróneo en orden alfabético sin separadores, menor total "
        "real posible de Y, primera asignación lexicográfica en texto de cinco letras por "
        "orden de lote].")
    soluciones = {}
    for p in product("XYZ",repeat=5):
        if len(set(p))<3 or p[2]=="Z" or p[0]=="Y" or p[1]==p[3]:
            continue
        total = {k: sum(v for i,v in zip(p,[12,9,8,6,5]) if i==k) for k in "XYZ"}
        mal = [k for k,n in zip("XYZ",publicado) if total[k]!=n]
        if len(mal)==1:
            soluciones["".join(p)] = (mal[0], total["Y"])
    return texto, [len(soluciones), "".join(sorted({k for k,_ in soluciones.values()})),
                   min(n for _,n in soluciones.values()),min(soluciones)]


def casos():
    return [registro(), enlace(), automatizacion(), conflicto(), reintentos(), conciliacion()]

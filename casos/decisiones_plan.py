"""Planificación robusta y decisiones con información parcial."""

from functools import lru_cache
from itertools import combinations, permutations, product


def guardias():
    texto = (
        "Contrata hoy personas de 1 a 7 por costes 4,3,4,2,3,4,6 respectivamente. Sus "
        "habilidades en orden son AB, BC, AC, CD, AD, BD, ABC. Mañana faltará una de las "
        "contratadas, cualquiera. Tras conocer la baja asignas cuatro puestos simultáneos "
        "A,B,C,D a cuatro personas disponibles distintas y capacitadas. Debes poder cubrir "
        "todo ante cualquier baja. Devuelve [coste mínimo, primer equipo óptimo, número de "
        "equipos óptimos, personas presentes en todos los equipos óptimos]. Equipos e "
        "intersección como textos de dígitos crecientes, comparación lexicográfica y texto "
        "vacío si la intersección es vacía.")
    competencias = ["AB","BC","AC","CD","AD","BD","ABC"]
    costes = [4,3,4,2,3,4,6]
    def cubre(equipo):
        return any(all(p in competencias[i] for p,i in zip("ABCD", orden))
                   for orden in permutations(equipo, 4))
    factibles = []
    for n in range(5,8):
        for equipo in combinations(range(7),n):
            if all(cubre(set(equipo)-{ausente}) for ausente in equipo):
                factibles.append((sum(costes[i] for i in equipo),
                                  "".join(str(i+1) for i in equipo)))
    minimo, primero = min(factibles)
    mejores = [s for c,s in factibles if c==minimo]
    return texto, [minimo,primero,len(mejores),"".join(sorted(set.intersection(*map(set,mejores))))]


def diagnostico():
    texto = (
        "Un pedido está en uno de ocho estados 1..8. Pruebas binarias A,B,C,D,E,F de "
        "costes 2,1,3,2,1,2. Dan sí exactamente en los estados de estos textos, en orden: "
        "1234,125,1367,2468,347,158. Puedes elegir cada siguiente prueba según las "
        "respuestas ya vistas. Identifica el estado exacto minimizando el coste en el peor "
        "caso. Compara con elegir de antemano un conjunto fijo y ejecutarlo entero. "
        "Devuelve [coste adaptativo, todas las primeras pruebas adaptativas óptimas, "
        "coste fijo mínimo, primer conjunto fijo óptimo]. Letras juntas en orden alfabético "
        "y desempate lexicográfico para el conjunto fijo.")
    pruebas = dict(zip("ABCDEF",["1234","125","1367","2468","347","158"]))
    coste = dict(zip(pruebas,[2,1,3,2,1,2]))
    def candidatos(estados):
        for k,si in pruebas.items():
            a = "".join(x for x in estados if x in si)
            b = "".join(x for x in estados if x not in si)
            if a and b:
                yield coste[k]+max(optimo(a),optimo(b)),k
    @lru_cache(None)
    def optimo(estados):
        return 0 if len(estados)==1 else min(candidatos(estados))[0]
    estados = "12345678"
    mejor = optimo(estados)
    primeras = "".join(k for v,k in candidatos(estados) if v==mejor)
    fijos = []
    for n in range(1,7):
        for s in combinations(pruebas,n):
            if len({tuple(x in pruebas[k] for k in s) for x in estados})==8:
                fijos.append((sum(coste[k] for k in s),"".join(s)))
    return texto,[mejor,primeras,*min(fijos)]


def intervalos():
    texto = (
        "Una sala admite eventos A..H con intervalos [inicio,fin) y beneficios respectivos "
        "A(0,3,6) B(0,2,6) C(2,4,6) D(3,5,7) E(4,7,9) F(5,7,6) G(6,9,10) H(7,9,5). "
        "Elige un conjunto sin solapes antes de saber qué único evento elegido se cancelará. "
        "No podrás rellenar su hueco. Maximiza el beneficio garantizado tras la peor "
        "cancelación. A igualdad de garantía maximiza el beneficio antes de cancelar. "
        "Devuelve [garantía óptima, beneficio inicial tras desempate, primer conjunto que "
        "alcanza ambos, cantidad de conjuntos que alcanzan el criterio primario "
        "incluidos los que también ganan el desempate]. Usa letras juntas en orden "
        "alfabético y orden lexicográfico.")
    eventos = [(0,3,6),(0,2,6),(2,4,6),(3,5,7),(4,7,9),(5,7,6),(6,9,10),(7,9,5)]
    planes = {}
    for n in range(1,9):
        for grupo in combinations(range(8),n):
            if any(eventos[i][1]>eventos[j][0] for i,j in zip(grupo,grupo[1:])):
                continue
            ganancias = [eventos[i][2] for i in grupo]
            planes["".join("ABCDEFGH"[i] for i in grupo)] = (sum(ganancias)-max(ganancias),sum(ganancias))
    g,t = max(planes.values())
    return texto,[g,t,min(k for k,v in planes.items() if v==(g,t)),sum(a==g for a,_ in planes.values())]


def contratos():
    texto = (
        "Tres servicios A,B,C deben quedar cubiertos. Contrata hoy cualquier subconjunto "
        "de proveedores 1..6. Cubren respectivamente AB, AC, BC, A, B, C y cuestan "
        "6,6,5,2,3,2. Mañana se sabrá qué pareja de proveedores está caída: 12, 35, "
        "46 o 23. Después podrás añadir como máximo un proveedor disponible no contratado "
        "pagando su precio más 3. No hay reembolsos. Minimiza el peor coste total garantizando "
        "cobertura en todos los escenarios. Devuelve [peor coste óptimo, primera contratación "
        "inicial óptima, número de contrataciones iniciales óptimas, coste óptimo si no se "
        "permite añadir proveedores]. Equipos como dígitos juntos en orden creciente y "
        "desempate lexicográfico.")
    cubre = dict(zip("123456",["AB","AC","BC","A","B","C"]))
    precio = dict(zip(cubre,[6,6,5,2,3,2]))
    def peor(plan, extra):
        costes = []
        for baja in ["12","35","46","23"]:
            falta = set("ABC")-set("".join(cubre[k] for k in plan if k not in baja))
            rescate = [precio[k]+3 for k in cubre if extra and k not in plan+baja and falta<=set(cubre[k])]
            if falta and not rescate:
                return None
            costes.append(min(rescate) if falta else 0)
        return sum(precio[k] for k in plan)+max(costes)
    planes = ["".join(p) for n in range(7) for p in combinations(cubre,n)]
    def evaluar(extra):
        return [(v,p) for p in planes if (v:=peor(p,extra)) is not None]
    opciones = evaluar(True)
    valor,equipo = min(opciones)
    return texto,[valor,equipo,sum(v==valor for v,_ in opciones),min(evaluar(False))[0]]


def averia():
    texto = (
        "Hay cinco máquinas A..E. Fallan exactamente dos. Cada prueba 1..7 señala si al "
        "menos una de las averiadas pertenece a su grupo. Grupos en orden AB, BC, CD, DE, "
        "AE, AC, BD. Antes de probar nada sabes que la prueba 6 dará sí y la 2 dará no, "
        "o bien la 6 dará no y la 2 dará sí. Elige un conjunto fijo de pruebas que "
        "distinga todas las parejas aún posibles, incluso si se pierde el resultado de "
        "una cualquiera de las pruebas elegidas. No se repiten pruebas y se conoce qué "
        "resultado se perdió. Devuelve [número de parejas aún posibles, tamaño mínimo "
        "del conjunto, primer conjunto mínimo como texto de dígitos crecientes, número de "
        "conjuntos mínimos]. Si es imposible usa [número de parejas,0,\"\",0].")
    firmas = [tuple(not set(p).isdisjoint(t) for t in ("AB","BC","CD","DE","AE","AC","BD"))
              for p in combinations("ABCDE",2)]
    firmas = [f for f in firmas if f[5]!=f[1]]
    for n in range(1,8):
        planes = [s for s in combinations(range(7),n)
                  if all(sum(a[i]!=b[i] for i in s)>=2 for a,b in combinations(firmas,2))]
        if planes:
            return texto,[len(firmas),n,"".join(str(i+1) for i in planes[0]),len(planes)]
    return texto,[len(firmas),0,"",0]


def proyecto():
    texto = (
        "Un proyecto exige completar A..F. A y B arrancan sin requisitos. C requiere A, "
        "D requiere A y B, E requiere B y F requiere C,D,E. Personal ilimitado. Duraciones "
        "de A..F en días 4,5,6,4,5,2. Se puede reducir cada duración en hasta 2 días "
        "enteros pagando por día 3,2,1,4,2,6 respectivamente. Antes de empezar elige las "
        "reducciones. Después, exactamente una tarea entre A..E sufrirá un día extra. "
        "Garantiza terminar en 10 días como máximo al menor coste. Devuelve [coste, primer "
        "plan óptimo como seis dígitos de reducción A..F en orden, número de planes óptimos, "
        "coste mínimo si no hubiera retraso]. Desempata lexicográficamente.")
    opciones = []
    for r in product(range(3),repeat=6):
        a,b,c,d,e,f = [x-y for x,y in zip([4,5,6,4,5,2],r)]
        plazo = max(a+c,max(a,b)+d,b+e)+f
        coste = sum(x*y for x,y in zip(r,[3,2,1,4,2,6]))
        opciones.append((plazo,coste,"".join(map(str,r))))
    # Una tarea de una ruta crítica puede retrasarse. Basta y hace falta un día de holgura.
    robustos = [(c,p) for t,c,p in opciones if t<=9]
    v,p = min(robustos)
    return texto,[v,p,sum(c==v for c,_ in robustos),min(c for t,c,_ in opciones if t<=10)]


def casos():
    return [guardias(), diagnostico(), intervalos(), contratos(), averia(), proyecto()]

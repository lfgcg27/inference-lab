"""Problemas sintéticos de planificación empresarial, por dificultad prevista."""

from functools import lru_cache
from itertools import combinations, permutations, product


def casos():
    problemas = []
    def agregar(pregunta, respuesta):
        problemas.append((pregunta, respuesta))

    # Básicos
    agregar(
        "Un mostrador puede atender hasta 9 citas por turno. Quedan 47 citas pendientes y "
        "todas se pueden asignar a cualquier turno. ¿Cuántos turnos hay que abrir como "
        "mínimo?",
        6,
    )
    agregar(
        "Una revisión de 35 minutos empieza a las 10:15. Tras una pausa obligatoria de 10 "
        "minutos viene una firma de 20 minutos. ¿Cuál es la primera hora de fin de la "
        "firma? Responde en formato HH:MM.",
        "11:20",
    )

    # Intermedios
    agregar(
        "Una imprenta cobra 42 euros por preparar cada tirada y 3 por ejemplar. Un taller "
        "digital cobra 5 por ejemplar sin preparación. Para una sola tirada, ¿a partir de "
        "qué número entero de ejemplares es estrictamente más barata la imprenta?",
        22,
    )
    agregar(
        "Una editorial debe encuadernar 140 libros. Tiene 4 horas con una máquina de 24 "
        "libros/hora y luego solo una de 11 libros/hora. Si empieza a las 08:00 y trabaja "
        "sin pausas, ¿a qué hora acaba como pronto? Usa HH:MM.",
        "16:00",
    )
    agregar(
        "Un estudio puede hacer A y B desde el día 0. A dura 4 días, B dura 6. C dura 5 y "
        "exige A terminada. D dura 2 y exige B y C terminadas. Con personal ilimitado, "
        "¿cuántos días dura como mínimo el proyecto completo?",
        11,
    )
    agregar(
        "Un almacén debe despachar hoy al menos 40 piezas. Los únicos contenedores "
        "disponibles llevan 18, 15, 13 y 9 piezas y deben salir enteros. ¿Cuál es el menor "
        "número de piezas que puede despachar cumpliendo el pedido?",
        min(sum(s) for n in range(5) for s in combinations((18, 15, 13, 9), n) if sum(s) >= 40),
    )
    agregar(
        "Un fotógrafo dispone de 09:00 a 12:04. Cada retrato ocupa 22 minutos y entre dos "
        "retratos consecutivos necesita 5 minutos de limpieza. ¿Cuántos retratos completos "
        "caben como máximo?",
        (184 + 5) // 27,
    )

    # Avanzados
    lotes = [(3, 5, 23), (5, 2, 26), (4, 4, 24), (2, 3, 15), (6, 1, 25)]
    agregar(
        "Cinco encargos indivisibles consumen (horas de diseño, horas de taller) y dejan "
        "margen: A(3,5;23), B(5,2;26), C(4,4;24), D(2,3;15), E(6,1;25). Con 12 horas de "
        "diseño y 10 de taller, ¿qué margen total máximo puede obtenerse aceptando cada "
        "encargo como mucho una vez?",
        max(sum(z
            for x,y,z in s) for n in range(6) for s in combinations(lotes,n)
            if sum(x for x,y,z in s)<=12 and sum(y for x,y,z in s)<=10),
    )
    agregar(
        "Debes cortar barras de 10 metros para obtener piezas de longitudes 6, 6, 5, 5, 4, "
        "3, 1 metros sin unir recortes. No hay pérdida al cortar y puedes guardar "
        "sobrantes. ¿Cuántas barras nuevas hacen falta como mínimo?",
        3,
    )
    agregar(
        "En una caja hay 18 unidades al inicio del lunes. La demanda de lunes a viernes es "
        "6, 9, 4, 7 y 8. Solo puedes recibir una entrega antes de abrir el miércoles. Debes "
        "satisfacer cada demanda y cerrar cada día con al menos 3 unidades. ¿Cuántas "
        "unidades debes recibir como mínimo?",
        19,
    )
    agregar(
        "En una estación única se procesan tres órdenes A, B y C, disponibles al inicio. "
        "Sus duraciones son 4, 2 y 5 horas y sus pesos son 3, 4 y 2 respectivamente. "
        "Minimiza la suma de los productos de cada hora de terminación por su peso, "
        "contando desde cero. Devuelve "
        "las letras en orden como un solo texto sin separadores.",
        "BAC",
    )
    agregar(
        "Una lanzadera enlaza planta y depósito en 18 minutos por sentido. Carga 8 cajas en "
        "planta en 6 minutos y descarga hasta 8 en depósito en 4 minutos. También tarda 6 "
        "minutos en cargar menos de 8. Parte vacía en planta. ¿En cuántos minutos puede "
        "dejar descargadas 21 cajas?",
        2*(6+18+4+18)+6+18+4,
    )
    agregar(
        "Un alquiler ofrece 7 días por 44 euros, 3 por 21 o 1 por 12. Los bonos empiezan el "
        "día que elijas, cubren días naturales consecutivos y pueden solaparse. Se necesita "
        "equipo los días 1, 3, 4, 7, 8, 10. ¿Cuál es el coste mínimo?",
        _bonos((1,3,4,7,8,10)),
    )
    def prioridad(par):
        asistentes = ('ABC', 'ADE', 'BCF', 'DFG', 'AEG')
        clientes = set(''.join(asistentes[h-9] for h in par))
        return -len(clientes), par

    agregar(
        "Una analista debe impartir exactamente dos talleres de una hora, en horas enteras "
        "distintas de 9 a 13 inclusive. A cada hora pueden asistir estos clientes: 9=ABC, "
        "10=ADE, 11=BCF, 12=DFG, 13=AEG. Maximiza clientes distintos y, entre empates, "
        "elige la pareja cronológicamente más temprana en orden lexicográfico. Devuelve una "
        "lista con ambas horas enteras en orden.",
        list(min(combinations(range(9, 14), 2), key=prioridad)),
    )

    # Expertos
    tiempos = [(3,6),(5,2),(4,5),(2,4),(6,3)]
    def fin_flujo(orden):
        primera = segunda = 0
        for i in orden:
            a,b = tiempos[i]
            primera += a
            segunda = max(primera, segunda)+b
        return segunda
    agregar(
        "Cinco tiradas pasan primero por impresión y luego por secado. Cada máquina admite "
        "una tirada a la vez y ambas siguen el mismo orden. Las horas (impresión,secado) "
        "son A(3,6), B(5,2), C(4,5), D(2,4), E(6,3). Pueden esperar entre máquinas. "
        "Devuelve las cinco letras seguidas, sin separadores, del orden que minimiza la "
        "hora de finalización de la última tirada. En caso de empate elige "
        "el menor alfabéticamente.",
        ''.join('ABCDE'[i] for i in min(permutations(range(5)),key=lambda p:(fin_flujo(p),p))),
    )
    agregar(
        "Tres sucursales demandan 4, 5 y 3 cajas. Dos centros disponen respectivamente de 12 "
        "y 8. Enviar una caja a cada sucursal cuesta respectivamente (2,6,3) desde el "
        "primero y (5,2,7) desde el segundo. Usar ambos centros añade un único coste de "
        "coordinación de 23. ¿Cuál es el coste mínimo total sirviendo toda la demanda?",
        min(2*a + 6*b + 3*c + 5*(4-a) + 2*(5-b) + 7*(3-c) + 23*(a+b+c < 12)
            for a,b,c in product(range(5),range(6),range(4))
            if 4 <= a+b+c <= 12),
    )
    def cubre_demanda(personal):
        for hora, minimo in enumerate((2, 3, 4, 3, 2, 2)):
            if sum(personal[j] for j in range(4) if j <= hora < j+3) < minimo:
                return False
        return True

    agregar(
        "Hay que dotar seis bloques horarios consecutivos con al menos 2, 3, 4, 3, 2 y 2 "
        "personas. Se contrata por turnos de exactamente tres bloques seguidos dentro de "
        "esos seis, sin límite de personas por inicio. Los cuatro posibles inicios cuestan "
        "13, 9, 11 y 14 por persona. ¿Cuál es el menor coste?",
        min(sum(n*c
            for n,c in zip(p,(13,9,11,14))) for p in product(range(5),repeat=4)
            if cubre_demanda(p)),
    )
    agregar(
        "Puedes abrir exactamente dos oficinas entre A,B,C,D,E situadas en los kilómetros "
        "0,3,7,10,16. En esos puntos hay respectivamente 4,7,3,8,5 visitas. Cada visita "
        "viaja a la oficina abierta más cercana. El coste es la suma de kilómetros de ida "
        "de todas las visitas. ¿Cuál es el coste mínimo?",
        min(sum(w*min(abs(x-a),abs(x-b))
            for x,w in zip((0,3,7,10,16),(4,7,3,8,5))) for a,b in combinations((0,3,7,10,16),2)),
    )
    trabajos = [(3,4,2),(2,3,5),(5,9,4),(2,8,3),(4,11,6)]
    def penalizacion(orden):
        hora = coste = 0
        for i in orden:
            duracion,plazo,peso = trabajos[i]
            hora += duracion
            coste += max(0,hora-plazo)*peso
        return coste
    agregar(
        "Una técnica trabaja sola desde la hora 0. Cinco pedidos tienen (duración, plazo, "
        "multa por hora de retraso): A(3,4,2), B(2,3,5), C(5,9,4), D(2,8,3), E(4,11,6). "
        "Cada uno debe completarse sin interrupción. E solo puede empezar tras A. ¿Qué "
        "multa total mínima puede lograr?",
        min(penalizacion(p) for p in permutations(range(5)) if p.index(0)<p.index(4)),
    )
    ofertas = [(10, 6), (16, 4), (8, 7)]
    agregar(
        "Una tienda debe fijar hoy cuántas unidades comprar a coste 4. Podría vender 6, 4 o "
        "7 unidades a precios respectivos de 10, 16 u 8 según el único escenario que "
        "ocurra. El sobrante vale cero. Define el arrepentimiento como el beneficio perdido "
        "frente a conocer ese escenario antes de comprar. ¿Qué compra entera minimiza el "
        "peor arrepentimiento? En empate elige la menor.",
        min(range(8),key=lambda q:max((v-4)*d-(v*min(q,d)-4*q) for v,d in ofertas)),
    )

    # Extremos
    agregar(
        "En cuatro semanas debes servir 2,4,1,5 unidades, en ese orden. Produces antes de "
        "servir cada semana, hasta 5 unidades enteras. Arrancar producción cuesta 7 si la "
        "semana anterior produjiste cero (también al inicio). Costes unitarios semanales: "
        "3,5,2,6. Guardar cuesta 1 por unidad al cierre semanal y caben 4. Inventario "
        "inicial y final cero. ¿Cuál es el coste mínimo?",
        _produccion(),
    )
    agregar(
        "Una sola furgoneta sale de O a la hora 0, visita A,B,C,D una vez y vuelve a O. "
        "Tiempos simétricos: OA=3, OB=5, OC=4, OD=6, AB=2, AC=4, AD=5, BC=3, BD=4, CD=2. "
        "Cada visita dura 2. B solo admite inicios entre 6 y 12 inclusive; D, desde 13. Se "
        "permite esperar. C debe preceder a D. Minimiza la hora de regreso y desempata por "
        "orden alfabético. Responde con las cuatro letras de visita juntas.",
        _ruta(),
    )
    agregar(
        "Elige dos proyectos entre A,B,C,D,E. Sus costes son 3,4,5,2,4 y sus ingresos en "
        "mercado alto/bajo son 12/4, 9/8, 8/12, 6/7, 11/5. Tras conocer el mercado puedes "
        "sustituir uno de los elegidos por otro pagando 4 extra o mantener ambos. Solo "
        "pagas los costes de los ejecutados. Maximiza el menor beneficio entre mercados; "
        "desempata alfabéticamente. Devuelve las dos letras de la selección inicial "
        "en orden alfabético como un solo texto sin separadores.",
        _cartera(),
    )
    agregar(
        "Hay dos cuadrillas idénticas. Cada tarea ocupa una sin interrupción. A,B,C,D,E,F "
        "duran 3,4,2,5,3,4 horas. C exige A; D exige A; E exige B y C; F exige C. D y F "
        "comparten además un equipo exclusivo. Todo está disponible desde la hora 0, salvo "
        "esas restricciones. Tras completar las seis tareas, ¿cuál es la mínima hora de "
        "cierre?",
        _cuadrillas(),
    )
    return problemas


def _bonos(dias):
    @lru_cache(None)
    def coste(pendientes):
        if not pendientes:
            return 0
        return min(precio + coste(tuple(d for d in pendientes if d >= pendientes[0]+largo))
                   for largo,precio in ((1,12),(3,21),(7,44)))
    return coste(dias)


def _produccion():
    estados = {(0,False):0}
    for demanda,precio in zip((2,4,1,5),(3,5,2,6)):
        siguientes = {}
        for (stock,activa),coste in estados.items():
            for cantidad in range(6):
                saldo = stock+cantidad-demanda
                if 0<=saldo<=4:
                    clave = saldo,cantidad>0
                    total = coste+cantidad*precio+saldo+7*(cantidad>0 and not activa)
                    siguientes[clave] = min(total,siguientes.get(clave,total))
        estados = siguientes
    return min(v for (stock,_),v in estados.items() if stock==0)


def _ruta():
    tiempos = dict(zip(('AO','BO','CO','DO','AB','AC','AD','BC','BD','CD'),(3,5,4,6,2,4,5,3,4,2)))
    opciones = []
    for p in permutations('ABCD'):
        if p.index('C') > p.index('D'):
            continue
        hora = 0
        for origen,destino in zip(('O',)+p,p+('O',)):
            hora += tiempos[''.join(sorted((origen,destino)))]
            if destino=='B' and hora>12:
                break
            apertura = {'B':6,'D':13}.get(destino,0)
            hora = max(hora,apertura)+2*(destino!='O')
        else:
            opciones.append((hora,''.join(p)))
    return min(opciones)[1]


def _cartera():
    costes = (3,4,5,2,4)
    pares = list(combinations(range(5),2))
    def garantia(par):
        beneficios = []
        for ventas in ((12,9,8,6,11),(4,8,12,7,5)):
            beneficios.append(max(sum(ventas[i]-costes[i] for i in final)-4*(par!=final)
                                  for final in pares if set(par)&set(final)))
        return min(beneficios)
    return ''.join('ABCDE'[i] for i in max(pares,key=garantia))


def _cuadrillas():
    duraciones = (3,4,2,5,3,4)
    requisitos = ((),(),(0,),(0,),(1,2),(2,))
    mejor = sum(duraciones)
    for orden in permutations(range(6)):
        if any(orden.index(p)>orden.index(i) for i in orden for p in requisitos[i]):
            continue
        for asignacion in product(range(2),repeat=5):
            libre = [0,0]
            fin = [0]*6
            equipo = 0
            for i,k in zip(orden,(0,)+asignacion):
                inicio = max([libre[k]]+[fin[p] for p in requisitos[i]])
                if i in (3,5):
                    inicio = max(inicio,equipo)
                    equipo = inicio+duraciones[i]
                libre[k] = fin[i] = inicio+duraciones[i]
            mejor = min(mejor,max(fin))
    return mejor

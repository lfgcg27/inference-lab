"""Casos de selección de pruebas de regresión."""


_LECTURAS = (
    "0x 2z 3x 6y 7z 8y",
    "4y 5y 6y 7z 8y",
    "3z 4x 5y 6z 8x 9z",
    "2z 3y 4z 5x 6z 8x",
    "0z 1z 2x 4z 6y 8z 9x",
    "0x 3z 5x 7y 8z 9x",
    "1z 3x 4y 5z 8y 9x",
    "1z 4y 5x 6x 7y 8z 9x",
    "0y 1x 2y 6y 7z 8x 9y",
)

_EVENTOS = (
    "3y+7 2x+2 1y-8 6x-3 5x-8 2y-3",
    "1z-3 1x-3 3z+7 6y-8 7y+4 7x+2",
    "3z-5 4y-5 4y+4 6z+2",
    "2y-5 2z+4 1z+2 2x-3 1x-5",
    "3x-3 1x-3 4x+4 4y+4",
    "1y+7 1x+7 2y-3 2z-5",
    "3z-8 1x-8 1x+4 1z+4 4z+7",
    "1y-5 2y+7 5z-5 2z-5 2z+2",
    "2z+2 2x-3 2x+2 5x+2",
)


def _origen(lecturas, fallo):
    cache = {}
    consultas = 0
    for t, clave in lecturas:
        ttl = 6 if fallo == "A" else 4 if fallo == "E" else 5
        cache = {k: alta for k, alta in cache.items() if t - alta < ttl}
        if clave in cache:
            if fallo != "C":
                alta = cache.pop(clave)
                cache[clave] = t if fallo == "B" else alta
        else:
            consultas += 1
            if len(cache) == (3 if fallo == "F" else 2):
                victima = next(reversed(cache)) if fallo == "D" else next(iter(cache))
                del cache[victima]
            cache[clave] = t
    return consultas


def _saldo(eventos, fallo):
    saldo, version = 6, 0
    vistos = set()
    for v, clave, importe in eventos:
        if fallo != "A" and v < version:
            continue
        if v == version and fallo != "B":
            continue
        if clave in vistos and fallo != "C":
            if fallo == "D":
                version = v
            continue
        if saldo + importe < 0:
            if fallo != "E":
                version = v
            if fallo == "F":
                vistos.add(clave)
            continue
        saldo += importe
        version = v
        vistos.add(clave)
    return saldo


def _caso(texto, datos, simular):
    filas = []
    for i, serie in enumerate(datos, 1):
        texto += f"\n{i}. {serie}"
        pasos = [(int(s[0]), s[1], *([int(s[2:])] if s[2:] else []))
                 for s in serie.split()]
        filas.append([simular(pasos, variante) for variante in "-ABCDEF"])
    return texto, filas


def casos():
    cache = """Caché del catálogo

Cada escenario arranca con una caché vacía de dos claves. Lee de izquierda a derecha. 3x significa que en el segundo 3 se solicita la clave x. La salida es el número total de consultas al servidor de origen.

Antes de cada solicitud elimina todas las entradas cuya edad sea al menos 5 segundos. La edad se cuenta desde la inserción. Si la clave está presente, se marca como la usada más recientemente sin cambiar la hora de inserción. Si falta, consulta el origen una vez y, si la caché está llena, expulsa la clave cuyo último uso sea más antiguo. Inserta la clave solicitada con la hora actual. Insertar también cuenta como usar.

Cada variante cambia una sola regla.
A. Elimina por edad a partir de 6 segundos.
B. Cada acierto reinicia también la edad de la clave consultada.
C. Los aciertos no actualizan el orden de uso.
D. Al faltar espacio expulsa la clave usada más recientemente.
E. Elimina por edad a partir de 4 segundos.
F. La capacidad es de tres claves.

Solicitudes por escenario"""
    saldo = """Servicio de créditos de impresión

Cada escenario empieza con saldo 6, versión guardada 0 y ninguna clave registrada. Procesa los eventos en orden de llegada, de izquierda a derecha. 3x-5 indica versión 3, clave de operación x y ajuste de −5 créditos. La salida es el saldo final.

Aplica estos pasos en orden a cada evento.
1) Si su versión es menor o igual que la guardada, ignóralo sin cambios.
2) Si su clave ya está registrada, ignóralo sin cambios, aunque el ajuste sea distinto.
3) Sustituye la versión guardada por la del evento. Si aplicar el ajuste dejaría el saldo negativo, termina este evento sin cambiar saldo ni claves.
4) Suma el ajuste al saldo y registra la clave para el resto del escenario.

Cada variante cambia una sola regla.
A. En 1 solo ignora versiones iguales. Una versión inferior puede incluso sustituir a la guardada en 3.
B. En 1 solo ignora versiones inferiores.
C. Omite el paso 2.
D. Al descartar en 2 guarda la versión del evento.
E. Si falta saldo en 3 conserva la versión previa.
F. Si falta saldo en 3 registra también la clave.

Eventos por escenario"""
    return [_caso(cache, _LECTURAS, _origen), _caso(saldo, _EVENTOS, _saldo)]

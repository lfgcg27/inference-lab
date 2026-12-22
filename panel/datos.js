const estudio = {
  "reto": {
    "preguntas": {
      "X01": [
        "razonamiento",
        "Pesos de 16 bultos distintos [3, 5, 6, 8, 9, 12, 14, 17, 19, 20, 23, 24, 27, 29, 32, 34]. Elige seis sin orden, tres con peso impar. Toda pareja de pesos debe diferir en al menos 3. La carga total no supera 111 y da resto 1 al dividirla entre 5. Devuelve [número de grupos válidos, número de cargas totales distintas, número de grupos con la carga máxima].",
        [
          87,
          5,
          31
        ]
      ],
      "X02": [
        "datos",
        "Casos (puntuación, etiqueta real) [(96, 1), (94, 0), (94, 1), (91, 1), (88, 0), (86, 1), (86, 0), (82, 1), (80, 1), (79, 0), (75, 1), (70, 0), (68, 0), (65, 1), (61, 0), (60, 0)]. Predice 1 si puntuación >= umbral, 0 en otro caso. Prueba como umbrales los valores observados. Maximiza F1=2·VP/(2·VP+FP+FN) para la clase 1. En empate elige el mayor umbral. Devuelve [umbral, numerador y denominador de F1] como tres enteros con fracción reducida.",
        [
          75,
          14,
          19
        ]
      ],
      "X03": [
        "python",
        "Python 3.12. Devuelve el resultado de cache([1, 3, 2, 4, 1, 5, 2, 2, 1, 4, 3, 5, 2, 1, 4, 3, 1, 4]).\ndef cache(claves):\n    from collections import OrderedDict\n    d = OrderedDict()\n    aciertos = perdidos = 0\n    for t, k in enumerate(claves, 1):\n        for j in list(d):\n            if d[j] <= t:\n                del d[j]\n        if k in d:\n            aciertos += 1\n            d.move_to_end(k)\n        else:\n            if len(d) == 3:\n                perdidos += d.popitem(last=False)[1]\n            d[k] = t + 4 + k % 3\n    return [aciertos, perdidos, *d.keys()]",
        [
          4,
          122,
          3,
          1,
          4
        ]
      ],
      "X04": [
        "instrucciones",
        "Colas 1 a 4 de izquierda a derecha ['CFA', 'GHB', 'JED', 'KLI'], frente a la izquierda. Para cada dígito de 324123421344121 visita esa cola. Si está vacía omite el paso. Saca el primero. Si es vocal (AEIOU) pasa al frente de la cola anterior, si es consonante va al final de la siguiente. Las colas forman un círculo. Tras cada traslado invierte la cola de destino si su tamaño ahora es 4 o más. Devuelve cuatro textos en lista por número de cola, texto vacío si procede.",
        [
          "FC",
          "HB",
          "JIEDG",
          "ALK"
        ]
      ],
      "X05": [
        "extraccion",
        "Movimientos por orden de recepción ['1A+8', '2B+6', '3A-7', '4B-8', '5A+4', '6C+5', '7C-4', '8A-6', '9B+2', '1A+6', '4B-5', '2B+3', '7C-6']. Cada texto es ID de un dígito, cuenta y variación con signo. La última versión de cada ID sustituye a las previas. Aplica esas versiones por ID ascendente con saldo inicial cero por cuenta. Rechaza sin aplicar cualquier movimiento que dejaría su cuenta en negativo. Devuelve [saldo A, saldo B, saldo C, suma de los ID rechazados].",
        [
          4,
          5,
          5,
          14
        ]
      ],
      "X06": [
        "planificacion",
        "Datos de A a G respectivamente (duración, plazo de fin, multa por hora de retraso) [(3, 6, 5), (2, 5, 4), (5, 11, 3), (4, 9, 6), (2, 12, 4), (3, 13, 7), (1, 8, 2)]. Una máquina desde hora 0, todos obligatorios y sin interrupción. Antes de cambiar entre grupos ACEG y BDF añade una hora de preparación, sin preparación inicial. B precede a E y A precede a F. Devuelve [multa total mínima, primer orden óptimo alfabéticamente como siete letras juntas, número de órdenes óptimos].",
        [
          77,
          "ABDFEGC",
          2
        ]
      ],
      "X07": [
        "razonamiento",
        "Ordena A a I una vez cada una. Precedencias ['AD', 'BC', 'CE', 'BF', 'DG', 'FH', 'EI'] donde XY exige que X aparezca antes que Y. D y E no pueden estar juntas. Cuenta un cambio cuando dos letras consecutivas pertenecen a grupos distintos (ABGH y CDEFI). Devuelve [total de órdenes válidos, número con exactamente cuatro cambios, número con el mínimo de cambios].",
        [
          612,
          212,
          48
        ]
      ],
      "X08": [
        "datos",
        "Devuelve la fila SQLite como lista en orden de columnas.\nWITH t(d,v) AS (VALUES (1,5),(1,3),(2,8),(4,2),(5,7),(5,1),(6,9),(8,4),(8,6),(9,2),(10,5)),\n    a AS (SELECT d,v,SUM(v) OVER (ORDER BY d RANGE BETWEEN 2 PRECEDING AND CURRENT ROW) s,\n    SUM(v) OVER (ORDER BY d GROUPS BETWEEN 1 PRECEDING AND 1 FOLLOWING EXCLUDE GROUP) x FROM t),\n    b AS (SELECT *,LAG(s,1,0) OVER (PARTITION BY v%2 ORDER BY d,v) p FROM a)\n    SELECT SUM(s*x),SUM(v*p),SUM(x) FILTER (WHERE s>p) FROM b",
        [
          1642,
          527,
          58
        ]
      ],
      "X09": [
        "python",
        "Python 3.12. Devuelve el resultado de cascada([6, 4, 1, 7, 8, 3, 5]).\ndef cascada(datos):\n    from collections import deque\n    q = deque(datos)\n    registro = []\n    for i in range(1, 15):\n        x = q.popleft()\n        if x % 3 == 0:\n            q.rotate(x % 4 - 1)\n            q.appendleft(x // 3 + i)\n        else:\n            y = q.pop()\n            q.extend([x + y, abs(x-y) + i])\n        registro.append(q[0])\n    return [sum(registro), sum(q), *list(q)[:3]]",
        [
          90,
          152,
          5,
          15,
          29
        ]
      ],
      "X10": [
        "instrucciones",
        "Reglas de acceso ['+A', '-AB', '+ABC', '-C', '+CA', '-CAB', '+B', '-BC', '+BCA', '-AC', '+ACB']. + permite y - deniega. Para cada código manda la regla cuyo prefijo literal coincidente sea más largo. Sin coincidencia se deniega. Códigos ['AB', 'ABC', 'CAB', 'CA', 'BB', 'BCA', 'BCC', 'ACB', 'AC', 'ABA', 'C', 'BA', 'B', 'AAC', 'ABCA']. Devuelve las posiciones permitidas, numeradas desde 1, en una lista creciente de enteros.",
        [
          2,
          4,
          5,
          6,
          8,
          12,
          13,
          14,
          15
        ]
      ],
      "X11": [
        "extraccion",
        "Facturas A a L de importes [126, 93, 164, 72, 147, 118, 101, 82, 134, 157, 63, 109]. Abonos recibidos en este orden [337, 301, 361]. Cada uno cubre exactamente tres facturas distintas por su suma exacta. Ninguna factura se reutiliza. Representa cada terna por sus tres letras juntas en orden alfabético. Devuelve [número de asignaciones, terna 1, terna 2, terna 3] usando la primera asignación lexicográfica en orden de abono.",
        [
          3,
          "ABF",
          "DEH",
          "CIK"
        ]
      ],
      "X12": [
        "planificacion",
        "Demanda por semana [2, 4, 1, 5, 2, 4], costes unitarios [3, 6, 4, 7, 3, 5]. Producción entera de 0 a 5 antes de servir cada demanda completa. Variación absoluta respecto a la producción anterior ≤3. Producir tras una semana sin producción añade 6. Producción previa cero, así que arrancar en la primera semana también cuesta 6. Inventario inicial y final cero, al cierre semanal caben 4 y se paga 1 por unidad guardada. Devuelve [coste mínimo, primera secuencia óptima de producción en orden lexicográfico como texto de seis dígitos, número de secuencias óptimas].",
        [
          91,
          "334242",
          1
        ]
      ],
      "Y01": [
        "razonamiento",
        "Pesos de 16 bultos distintos [3, 5, 6, 8, 9, 12, 14, 17, 19, 20, 23, 24, 27, 29, 32, 34]. Elige seis sin orden, tres con peso impar. Toda pareja de pesos debe diferir en al menos 3. La carga total no supera 105 y da resto 3 al dividirla entre 5. Devuelve [número de grupos válidos, número de cargas totales distintas, número de grupos con la carga máxima].",
        [
          66,
          4,
          35
        ]
      ],
      "Y02": [
        "datos",
        "Casos (puntuación, etiqueta real) [(96, 1), (94, 0), (94, 1), (91, 0), (88, 1), (86, 1), (86, 0), (82, 1), (80, 1), (79, 1), (75, 0), (70, 0), (68, 1), (65, 1), (61, 0), (60, 0)]. Predice 1 si puntuación >= umbral, 0 en otro caso. Prueba como umbrales los valores observados. Maximiza F1=2·VP/(2·VP+FP+FN) para la clase 1. En empate elige el mayor umbral. Devuelve [umbral, numerador y denominador de F1] como tres enteros con fracción reducida.",
        [
          65,
          18,
          23
        ]
      ],
      "Y03": [
        "python",
        "Python 3.12. Devuelve el resultado de cache([1, 3, 2, 4, 1, 5, 2, 3, 1, 4, 2, 1, 3, 2, 5, 4, 1, 2]).\ndef cache(claves):\n    from collections import OrderedDict\n    d = OrderedDict()\n    aciertos = perdidos = 0\n    for t, k in enumerate(claves, 1):\n        for j in list(d):\n            if d[j] <= t:\n                del d[j]\n        if k in d:\n            aciertos += 1\n            d.move_to_end(k)\n        else:\n            if len(d) == 3:\n                perdidos += d.popitem(last=False)[1]\n            d[k] = t + 4 + k % 3\n    return [aciertos, perdidos, *d.keys()]",
        [
          2,
          130,
          4,
          1,
          2
        ]
      ],
      "Y04": [
        "instrucciones",
        "Colas 1 a 4 de izquierda a derecha ['AJF', 'BHG', 'CED', 'KIL'], frente a la izquierda. Para cada dígito de 312314244122341 visita esa cola. Si está vacía omite el paso. Saca el primero. Si es vocal (AEIOU) pasa al frente de la cola anterior, si es consonante va al final de la siguiente. Las colas forman un círculo. Tras cada traslado invierte la cola de destino si su tamaño ahora es 4 o más. Devuelve cuatro textos en lista por número de cola, texto vacío si procede.",
        [
          "LKE",
          "HGC",
          "IDBJ",
          "AF"
        ]
      ],
      "Y05": [
        "extraccion",
        "Movimientos por orden de recepción ['1A+8', '2B+6', '3A-7', '4B-8', '5A+4', '6C+5', '7C-4', '8A-6', '9B+2', '4B-3', '2B+4', '1A+5', '6C+3']. Cada texto es ID de un dígito, cuenta y variación con signo. La última versión de cada ID sustituye a las previas. Aplica esas versiones por ID ascendente con saldo inicial cero por cuenta. Rechaza sin aplicar cualquier movimiento que dejaría su cuenta en negativo. Devuelve [saldo A, saldo B, saldo C, suma de los ID rechazados].",
        [
          3,
          3,
          3,
          10
        ]
      ],
      "Y06": [
        "planificacion",
        "Datos de A a G respectivamente (duración, plazo de fin, multa por hora de retraso) [(2, 7, 5), (2, 5, 4), (5, 11, 3), (4, 9, 6), (4, 10, 6), (3, 13, 7), (1, 8, 2)]. Una máquina desde hora 0, todos obligatorios y sin interrupción. Antes de cambiar entre grupos ACEG y BDF añade una hora de preparación, sin preparación inicial. B precede a E y A precede a F. Devuelve [multa total mínima, primer orden óptimo alfabéticamente como siete letras juntas, número de órdenes óptimos].",
        [
          94,
          "AGBDFEC",
          2
        ]
      ],
      "Y07": [
        "razonamiento",
        "Ordena A a I una vez cada una. Precedencias ['AC', 'BD', 'BE', 'CF', 'DG', 'EH', 'FI'] donde XY exige que X aparezca antes que Y. D y E no pueden estar juntas. Cuenta un cambio cuando dos letras consecutivas pertenecen a grupos distintos (ABGH y CDEFI). Devuelve [total de órdenes válidos, número con exactamente cuatro cambios, número con el mínimo de cambios].",
        [
          476,
          160,
          48
        ]
      ],
      "Y08": [
        "datos",
        "Devuelve la fila SQLite como lista en orden de columnas.\nWITH t(d,v) AS (VALUES (1,3),(2,6),(2,4),(3,7),(5,4),(6,3),(6,9),(8,1),(9,2),(9,5),(11,6)),\n    a AS (SELECT d,v,SUM(v) OVER (ORDER BY d RANGE BETWEEN 2 PRECEDING AND CURRENT ROW) s,\n    SUM(v) OVER (ORDER BY d GROUPS BETWEEN 1 PRECEDING AND 1 FOLLOWING EXCLUDE GROUP) x FROM t),\n    b AS (SELECT *,LAG(s,1,0) OVER (PARTITION BY v%2 ORDER BY d,v) p FROM a)\n    SELECT SUM(s*x),SUM(v*p),SUM(x) FILTER (WHERE s>p) FROM b",
        [
          1389,
          506,
          41
        ]
      ],
      "Y09": [
        "python",
        "Python 3.12. Devuelve el resultado de cascada([5, 8, 2, 7, 3, 6, 9]).\ndef cascada(datos):\n    from collections import deque\n    q = deque(datos)\n    registro = []\n    for i in range(1, 15):\n        x = q.popleft()\n        if x % 3 == 0:\n            q.rotate(x % 4 - 1)\n            q.appendleft(x // 3 + i)\n        else:\n            y = q.pop()\n            q.extend([x + y, abs(x-y) + i])\n        registro.append(q[0])\n    return [sum(registro), sum(q), *list(q)[:3]]",
        [
          127,
          162,
          21,
          19,
          26
        ]
      ],
      "Y10": [
        "instrucciones",
        "Reglas de acceso ['+A', '-AB', '+ABC', '-C', '+CA', '-CAB', '+B', '-AC', '+ACB', '+ABA', '-BCA', '+BC', '-AA']. + permite y - deniega. Para cada código manda la regla cuyo prefijo literal coincidente sea más largo. Sin coincidencia se deniega. Códigos ['ABCA', 'AAC', 'B', 'BA', 'C', 'ABA', 'AC', 'ACB', 'BCC', 'BCA', 'BB', 'CA', 'CAB', 'ABC', 'AB']. Devuelve las posiciones permitidas, numeradas desde 1, en una lista creciente de enteros.",
        [
          1,
          3,
          4,
          6,
          8,
          9,
          11,
          12,
          14
        ]
      ],
      "Y11": [
        "extraccion",
        "Facturas A a L de importes [126, 93, 164, 72, 147, 118, 101, 82, 134, 157, 63, 109]. Abonos recibidos en este orden [355, 347, 303]. Cada uno cubre exactamente tres facturas distintas por su suma exacta. Ninguna factura se reutiliza. Representa cada terna por sus tres letras juntas en orden alfabético. Devuelve [número de asignaciones, terna 1, terna 2, terna 3] usando la primera asignación lexicográfica en orden de abono.",
        [
          4,
          "ADJ",
          "CGH",
          "BEK"
        ]
      ],
      "Y12": [
        "planificacion",
        "Demanda por semana [3, 2, 5, 1, 4, 3], costes unitarios [5, 3, 7, 4, 6, 3]. Producción entera de 0 a 5 antes de servir cada demanda completa. Variación absoluta respecto a la producción anterior ≤3. Producir tras una semana sin producción añade 6. Producción previa cero, así que arrancar en la primera semana también cuesta 6. Inventario inicial y final cero, al cierre semanal caben 4 y se paga 1 por unidad guardada. Devuelve [coste mínimo, primera secuencia óptima de producción en orden lexicográfico como texto de seis dígitos, número de secuencias óptimas].",
        [
          87,
          "352413",
          1
        ]
      ]
    },
    "modelos": {
      "GPT-6.3 Astra": {
        "Bajo": {
          "respuestas": {
            "X01": [
              44,
              4,
              28
            ],
            "X02": [
              75,
              14,
              19
            ],
            "X03": [
              4,
              122,
              3,
              1,
              4
            ],
            "X04": [
              "CH",
              "JF",
              "EDGBA",
              "IKL"
            ],
            "X05": [
              4,
              5,
              5,
              14
            ],
            "X06": [
              77,
              "ABDFEGC",
              2
            ],
            "X07": [
              612,
              155,
              24
            ],
            "X08": [
              1642,
              515,
              58
            ],
            "X09": [
              89,
              161,
              6,
              16,
              30
            ],
            "X10": [
              2,
              4,
              5,
              6,
              8,
              12,
              13,
              14,
              15
            ],
            "X11": [
              2,
              "CDG",
              "ABH",
              "FIL"
            ],
            "X12": [
              91,
              "334242",
              1
            ],
            "Y01": [
              49,
              4,
              27
            ],
            "Y02": [
              65,
              18,
              23
            ],
            "Y03": [
              2,
              144,
              4,
              1,
              2
            ],
            "Y04": [
              "KEI",
              "HGL",
              "JBDAF",
              "CJ"
            ],
            "Y05": [
              3,
              3,
              3,
              10
            ],
            "Y06": [
              94,
              "AGBDFEC",
              2
            ],
            "Y07": [
              532,
              232,
              24
            ],
            "Y08": [
              1389,
              534,
              51
            ],
            "Y09": [
              127,
              162,
              21,
              19,
              26
            ],
            "Y10": [
              1,
              3,
              4,
              6,
              8,
              9,
              11,
              12,
              14
            ],
            "Y11": [
              1,
              "ADJ",
              "CGH",
              "BGL"
            ],
            "Y12": [
              91,
              "352422",
              1
            ]
          },
          "errores": [
            "X01",
            "X04",
            "X07",
            "X08",
            "X09",
            "X11",
            "Y01",
            "Y03",
            "Y04",
            "Y07",
            "Y08",
            "Y11",
            "Y12"
          ],
          "ausentes": [],
          "nulos": [],
          "carpeta": "63_astra_bajo",
          "fecha": "2026-12-17"
        },
        "Medio": {
          "respuestas": {
            "X01": [
              75,
              5,
              26
            ],
            "X02": [
              75,
              14,
              19
            ],
            "X03": [
              4,
              122,
              3,
              1,
              4
            ],
            "X04": [
              "FC",
              "HB",
              "JIEDG",
              "ALK"
            ],
            "X05": [
              4,
              5,
              5,
              14
            ],
            "X06": [
              77,
              "ABDFEGC",
              2
            ],
            "X07": [
              612,
              204,
              48
            ],
            "X08": [
              1642,
              527,
              58
            ],
            "X09": [
              90,
              152,
              5,
              15,
              29
            ],
            "X10": [
              2,
              4,
              5,
              6,
              8,
              12,
              13,
              14,
              15
            ],
            "X11": [
              2,
              "ABF",
              "DEH",
              "CIK"
            ],
            "X12": [
              91,
              "334242",
              1
            ],
            "Y01": [
              65,
              4,
              35
            ],
            "Y02": [
              65,
              18,
              23
            ],
            "Y03": [
              2,
              130,
              4,
              1,
              2
            ],
            "Y04": [
              "LKE",
              "HGC",
              "IDBJ",
              "AF"
            ],
            "Y05": [
              3,
              3,
              3,
              10
            ],
            "Y06": [
              94,
              "AGBDFEC",
              2
            ],
            "Y07": [
              476,
              160,
              48
            ],
            "Y08": [
              1389,
              506,
              41
            ],
            "Y09": [
              127,
              162,
              21,
              19,
              26
            ],
            "Y10": [
              1,
              3,
              4,
              6,
              8,
              9,
              11,
              12,
              14
            ],
            "Y11": [
              4,
              "ADJ",
              "EFH",
              "BGL"
            ],
            "Y12": [
              87,
              "352413",
              1
            ]
          },
          "errores": [
            "X01",
            "X07",
            "X11",
            "Y01",
            "Y11"
          ],
          "ausentes": [],
          "nulos": [],
          "carpeta": "63_astra_medio",
          "fecha": "2026-12-17"
        },
        "Alto": {
          "respuestas": {
            "X01": [
              86,
              5,
              30
            ],
            "X02": [
              75,
              14,
              19
            ],
            "X03": [
              4,
              122,
              3,
              1,
              4
            ],
            "X04": [
              "FC",
              "HB",
              "JIEDG",
              "ALK"
            ],
            "X05": [
              4,
              5,
              5,
              14
            ],
            "X06": [
              77,
              "ABDFEGC",
              2
            ],
            "X07": [
              612,
              212,
              48
            ],
            "X08": [
              1642,
              527,
              58
            ],
            "X09": [
              90,
              152,
              5,
              15,
              29
            ],
            "X10": [
              2,
              4,
              5,
              6,
              8,
              12,
              13,
              14,
              15
            ],
            "X11": [
              3,
              "ABF",
              "DEH",
              "CIK"
            ],
            "X12": [
              91,
              "334242",
              1
            ],
            "Y01": [
              66,
              4,
              35
            ],
            "Y02": [
              65,
              18,
              23
            ],
            "Y03": [
              2,
              130,
              4,
              1,
              2
            ],
            "Y04": [
              "LC",
              "EFK",
              "JBDIG",
              "AH"
            ],
            "Y05": [
              3,
              3,
              3,
              10
            ],
            "Y06": [
              94,
              "AGBDFEC",
              2
            ],
            "Y07": [
              476,
              160,
              48
            ],
            "Y08": [
              1389,
              506,
              41
            ],
            "Y09": [
              127,
              162,
              21,
              19,
              26
            ],
            "Y10": [
              1,
              3,
              4,
              6,
              8,
              9,
              11,
              12,
              14
            ],
            "Y11": [
              4,
              "ADJ",
              "CGH",
              "BEK"
            ],
            "Y12": [
              87,
              "352413",
              1
            ]
          },
          "errores": [
            "X01",
            "Y04"
          ],
          "ausentes": [],
          "nulos": [],
          "carpeta": "astra_alto",
          "fecha": "2026-12-17"
        }
      },
      "GPT-6.2 Sol": {
        "Bajo": {
          "respuestas": {
            "X01": [
              87,
              5,
              31
            ],
            "X02": [
              75,
              14,
              19
            ],
            "X03": [
              4,
              122,
              1,
              3,
              4
            ],
            "X04": [
              "FC",
              "HB",
              "JIEDG",
              "ALK"
            ],
            "X05": [
              4,
              5,
              5,
              14
            ],
            "X06": [
              77,
              "ABDFEGC",
              2
            ],
            "X07": [
              612,
              212,
              48
            ],
            "X08": [
              1642,
              527,
              58
            ],
            "X09": [
              90,
              152,
              5,
              15,
              29
            ],
            "X10": [
              2,
              4,
              5,
              6,
              8,
              12,
              13,
              14,
              15
            ],
            "X11": [
              3,
              "ABF",
              "DEH",
              "CIK"
            ],
            "X12": [
              91,
              "334242",
              1
            ],
            "Y01": [
              40,
              7,
              8
            ],
            "Y02": [
              65,
              5,
              6
            ],
            "Y03": [
              3,
              130,
              4,
              1,
              2
            ],
            "Y04": [
              "LKE",
              "HGC",
              "IDBJ",
              "AF"
            ],
            "Y05": [
              3,
              3,
              3,
              10
            ],
            "Y06": [
              94,
              "AGBDFEC",
              2
            ],
            "Y07": [
              476,
              160,
              48
            ],
            "Y08": [
              1389,
              506,
              41
            ],
            "Y09": [
              127,
              162,
              21,
              19,
              26
            ],
            "Y10": [
              1,
              3,
              4,
              6,
              8,
              9,
              11,
              12,
              14
            ],
            "Y11": [
              4,
              "ADJ",
              "CGH",
              "BEK"
            ],
            "Y12": [
              87,
              "352413",
              1
            ]
          },
          "errores": [
            "X03",
            "Y01",
            "Y02",
            "Y03"
          ],
          "ausentes": [],
          "nulos": [],
          "carpeta": "sol_bajo",
          "fecha": "2026-12-17"
        },
        "Medio": {
          "respuestas": {
            "X01": [
              87,
              5,
              31
            ],
            "X02": [
              75,
              14,
              19
            ],
            "X03": [
              4,
              122,
              3,
              1,
              4
            ],
            "X04": [
              "FC",
              "HB",
              "JIEDG",
              "ALK"
            ],
            "X05": [
              4,
              5,
              5,
              14
            ],
            "X06": [
              77,
              "ABDFEGC",
              2
            ],
            "X07": [
              692,
              212,
              48
            ],
            "X08": [
              1642,
              527,
              58
            ],
            "X09": [
              90,
              152,
              5,
              15,
              29
            ],
            "X10": [
              2,
              4,
              5,
              6,
              8,
              12,
              13,
              14,
              15
            ],
            "X11": [
              3,
              "ABF",
              "DEH",
              "CIK"
            ],
            "X12": [
              90,
              "334242",
              1
            ],
            "Y01": [
              66,
              4,
              35
            ],
            "Y02": [
              65,
              18,
              23
            ],
            "Y03": [
              2,
              130,
              4,
              1,
              2
            ],
            "Y04": [
              "LKE",
              "HGC",
              "IDBJ",
              "AF"
            ],
            "Y05": [
              3,
              3,
              3,
              10
            ],
            "Y06": [
              94,
              "AGBDFEC",
              2
            ],
            "Y07": [
              476,
              160,
              48
            ],
            "Y08": [
              1389,
              506,
              41
            ],
            "Y09": [
              127,
              162,
              21,
              19,
              26
            ],
            "Y10": [
              1,
              3,
              4,
              6,
              8,
              9,
              11,
              12,
              14
            ],
            "Y11": [
              4,
              "ADJ",
              "CGH",
              "BEK"
            ],
            "Y12": [
              87,
              "352413",
              1
            ]
          },
          "errores": [
            "X07",
            "X12"
          ],
          "ausentes": [],
          "nulos": [],
          "carpeta": "sol_medio",
          "fecha": "2026-12-17"
        },
        "Alto": {
          "respuestas": {
            "X01": [
              87,
              5,
              31
            ],
            "X02": [
              75,
              14,
              19
            ],
            "X03": [
              4,
              122,
              3,
              1,
              4
            ],
            "X04": [
              "FC",
              "HB",
              "JIEDG",
              "ALK"
            ],
            "X05": [
              4,
              5,
              5,
              14
            ],
            "X06": [
              77,
              "ABDFEGC",
              2
            ],
            "X07": [
              612,
              212,
              48
            ],
            "X08": [
              1642,
              527,
              58
            ],
            "X09": [
              107,
              142,
              20,
              23,
              23
            ],
            "X10": [
              2,
              4,
              5,
              6,
              8,
              12,
              13,
              14,
              15
            ],
            "X11": [
              3,
              "ABF",
              "DEH",
              "CIK"
            ],
            "X12": [
              91,
              "334242",
              1
            ],
            "Y01": [
              66,
              4,
              35
            ],
            "Y02": [
              65,
              18,
              23
            ],
            "Y03": [
              2,
              130,
              4,
              1,
              2
            ],
            "Y04": [
              "CKE",
              "HGL",
              "IDBJ",
              "AF"
            ],
            "Y05": [
              3,
              3,
              3,
              10
            ],
            "Y06": [
              94,
              "AGBDFEC",
              2
            ],
            "Y07": [
              476,
              160,
              48
            ],
            "Y08": [
              1389,
              506,
              41
            ],
            "Y09": [
              127,
              162,
              21,
              19,
              26
            ],
            "Y10": [
              1,
              3,
              4,
              6,
              8,
              9,
              11,
              12,
              14
            ],
            "Y11": [
              4,
              "ADJ",
              "CGH",
              "BEK"
            ],
            "Y12": [
              87,
              "352413",
              1
            ]
          },
          "errores": [
            "X09",
            "Y04"
          ],
          "ausentes": [],
          "nulos": [],
          "carpeta": "sol_alto",
          "fecha": "2026-12-17"
        }
      },
      "GPT-6.2 Astra": {
        "Bajo": {
          "respuestas": {
            "X01": [
              122,
              5,
              35
            ],
            "X02": [
              75,
              14,
              19
            ],
            "X03": [
              4,
              122,
              3,
              1,
              4
            ],
            "X04": [
              "FC",
              "HB",
              "JIEDG",
              "ALK"
            ],
            "X05": [
              4,
              5,
              5,
              14
            ],
            "X06": [
              77,
              "ABDFEGC",
              2
            ],
            "X07": [
              612,
              224,
              48
            ],
            "X08": [
              1642,
              527,
              58
            ],
            "X09": [
              90,
              152,
              5,
              15,
              29
            ],
            "X10": [
              2,
              4,
              5,
              6,
              8,
              12,
              13,
              14,
              15
            ],
            "X11": [
              2,
              "CDG",
              "ABH",
              "FIL"
            ],
            "X12": [
              91,
              "334242",
              1
            ],
            "Y01": [
              135,
              4,
              58
            ],
            "Y02": [
              65,
              18,
              23
            ],
            "Y03": [
              2,
              130,
              4,
              1,
              2
            ],
            "Y04": [
              "LKE",
              "HGC",
              "IDBJ",
              "AF"
            ],
            "Y05": [
              3,
              3,
              3,
              10
            ],
            "Y06": [
              94,
              "AGBDFEC",
              1
            ],
            "Y07": [
              476,
              180,
              24
            ],
            "Y08": [
              1389,
              506,
              41
            ],
            "Y09": [
              127,
              162,
              21,
              19,
              26
            ],
            "Y10": [
              1,
              3,
              4,
              6,
              8,
              9,
              11,
              12,
              14
            ],
            "Y11": [
              3,
              "ADJ",
              "CGH",
              "BEK"
            ],
            "Y12": [
              87,
              "352413",
              1
            ]
          },
          "errores": [
            "X01",
            "X07",
            "X11",
            "Y01",
            "Y06",
            "Y07",
            "Y11"
          ],
          "ausentes": [],
          "nulos": [],
          "carpeta": "62_astra_bajo",
          "fecha": "2026-12-17"
        },
        "Medio": {
          "respuestas": {
            "X01": [
              126,
              5,
              42
            ],
            "X02": [
              75,
              14,
              19
            ],
            "X03": [
              4,
              122,
              3,
              1,
              4
            ],
            "X04": [
              "FC",
              "HB",
              "JIEDG",
              "ALK"
            ],
            "X05": [
              4,
              5,
              5,
              14
            ],
            "X06": [
              77,
              "ABDFEGC",
              2
            ],
            "X07": [
              612,
              212,
              48
            ],
            "X08": [
              1642,
              527,
              58
            ],
            "X09": [
              90,
              152,
              5,
              15,
              29
            ],
            "X10": [
              2,
              4,
              5,
              6,
              8,
              12,
              13,
              14,
              15
            ],
            "X11": [
              3,
              "ABF",
              "DEH",
              "CIK"
            ],
            "X12": [
              91,
              "334242",
              1
            ],
            "Y01": [
              66,
              4,
              35
            ],
            "Y02": [
              65,
              18,
              23
            ],
            "Y03": [
              2,
              147,
              4,
              1,
              2
            ],
            "Y04": [
              "LKE",
              "HGC",
              "IDBJ",
              "AF"
            ],
            "Y05": [
              3,
              3,
              3,
              10
            ],
            "Y06": [
              94,
              "AGBDFEC",
              2
            ],
            "Y07": [
              476,
              160,
              48
            ],
            "Y08": [
              1389,
              506,
              41
            ],
            "Y09": [
              127,
              162,
              21,
              19,
              26
            ],
            "Y10": [
              1,
              3,
              4,
              6,
              8,
              9,
              11,
              12,
              14
            ],
            "Y11": [
              4,
              "ADJ",
              "CGH",
              "BEK"
            ],
            "Y12": [
              87,
              "352413",
              1
            ]
          },
          "errores": [
            "X01",
            "Y03"
          ],
          "ausentes": [],
          "nulos": [],
          "carpeta": "62_astra_medio",
          "fecha": "2026-12-17"
        },
        "Alto": {
          "respuestas": {
            "X01": [
              87,
              5,
              31
            ],
            "X02": [
              75,
              14,
              19
            ],
            "X03": [
              4,
              122,
              3,
              1,
              4
            ],
            "X04": [
              "FC",
              "HB",
              "JIEDG",
              "ALK"
            ],
            "X05": [
              4,
              5,
              5,
              14
            ],
            "X06": [
              77,
              "ABDFEGC",
              1
            ],
            "X07": [
              612,
              212,
              48
            ],
            "X08": [
              1642,
              527,
              58
            ],
            "X09": [
              90,
              152,
              5,
              15,
              29
            ],
            "X10": [
              2,
              4,
              5,
              6,
              8,
              12,
              13,
              14,
              15
            ],
            "X11": [
              3,
              "ABF",
              "DEH",
              "CIK"
            ],
            "X12": [
              91,
              "334242",
              1
            ],
            "Y01": [
              66,
              4,
              35
            ],
            "Y02": [
              65,
              18,
              23
            ],
            "Y03": [
              2,
              130,
              4,
              1,
              2
            ],
            "Y04": [
              "LKE",
              "HGC",
              "IDBJ",
              "AF"
            ],
            "Y05": [
              3,
              3,
              3,
              10
            ],
            "Y06": [
              94,
              "AGBDFEC",
              2
            ],
            "Y07": [
              476,
              160,
              48
            ],
            "Y08": [
              1389,
              506,
              41
            ],
            "Y09": [
              127,
              162,
              21,
              19,
              26
            ],
            "Y10": [
              1,
              3,
              4,
              6,
              8,
              9,
              11,
              12,
              14
            ],
            "Y11": [
              4,
              "ADJ",
              "CGH",
              "BEK"
            ],
            "Y12": [
              87,
              "352413",
              1
            ]
          },
          "errores": [
            "X06"
          ],
          "ausentes": [],
          "nulos": [],
          "carpeta": "62_astra_alto",
          "fecha": "2026-12-17"
        }
      },
      "GPT-6.1 Terra": {
        "Bajo": {
          "respuestas": {
            "X01": null,
            "X02": [
              65,
              16,
              21
            ],
            "X03": null,
            "X04": null,
            "X05": [
              4,
              5,
              5,
              14
            ],
            "X06": null,
            "X07": null,
            "X08": null,
            "X09": null,
            "X10": [
              2,
              4,
              5,
              6,
              8,
              12,
              13,
              14,
              15
            ],
            "X11": null,
            "X12": null,
            "Y01": null,
            "Y02": null,
            "Y03": null,
            "Y04": null,
            "Y05": [
              3,
              3,
              3,
              10
            ],
            "Y06": null,
            "Y07": null,
            "Y08": null,
            "Y09": null,
            "Y10": [
              1,
              3,
              4,
              6,
              8,
              9,
              11,
              12,
              14
            ],
            "Y11": null,
            "Y12": null
          },
          "errores": [
            "X01",
            "X02",
            "X03",
            "X04",
            "X06",
            "X07",
            "X08",
            "X09",
            "X11",
            "X12",
            "Y01",
            "Y02",
            "Y03",
            "Y04",
            "Y06",
            "Y07",
            "Y08",
            "Y09",
            "Y11",
            "Y12"
          ],
          "ausentes": [],
          "nulos": [
            "X01",
            "X03",
            "X04",
            "X06",
            "X07",
            "X08",
            "X09",
            "X11",
            "X12",
            "Y01",
            "Y02",
            "Y03",
            "Y04",
            "Y06",
            "Y07",
            "Y08",
            "Y09",
            "Y11",
            "Y12"
          ],
          "carpeta": "61_terra_bajo",
          "fecha": "2026-12-17"
        },
        "Medio": {
          "respuestas": {
            "X01": null,
            "X02": [
              65,
              8,
              11
            ],
            "X03": [
              3,
              123,
              3,
              1,
              4
            ],
            "X04": null,
            "X05": [
              4,
              5,
              5,
              14
            ],
            "X06": null,
            "X07": null,
            "X08": null,
            "X09": null,
            "X10": [
              2,
              4,
              5,
              6,
              8,
              12,
              13,
              14,
              15
            ],
            "X11": null,
            "X12": null,
            "Y01": null,
            "Y02": [
              65,
              18,
              23
            ],
            "Y03": null,
            "Y04": null,
            "Y05": [
              3,
              3,
              3,
              10
            ],
            "Y06": null,
            "Y07": null,
            "Y08": null,
            "Y09": null,
            "Y10": [
              1,
              3,
              4,
              6,
              8,
              9,
              11,
              12,
              14
            ],
            "Y11": null,
            "Y12": null
          },
          "errores": [
            "X01",
            "X02",
            "X03",
            "X04",
            "X06",
            "X07",
            "X08",
            "X09",
            "X11",
            "X12",
            "Y01",
            "Y03",
            "Y04",
            "Y06",
            "Y07",
            "Y08",
            "Y09",
            "Y11",
            "Y12"
          ],
          "ausentes": [],
          "nulos": [
            "X01",
            "X04",
            "X06",
            "X07",
            "X08",
            "X09",
            "X11",
            "X12",
            "Y01",
            "Y03",
            "Y04",
            "Y06",
            "Y07",
            "Y08",
            "Y09",
            "Y11",
            "Y12"
          ],
          "carpeta": "61_terra_medio",
          "fecha": "2026-12-17"
        },
        "Alto": {
          "respuestas": {
            "X01": null,
            "X02": [
              75,
              14,
              19
            ],
            "X03": null,
            "X04": null,
            "X05": [
              4,
              5,
              5,
              14
            ],
            "X06": null,
            "X07": null,
            "X08": [
              1528,
              527,
              60
            ],
            "X09": null,
            "X10": [
              2,
              4,
              5,
              6,
              8,
              12,
              13,
              14,
              15
            ],
            "X11": null,
            "X12": null,
            "Y01": null,
            "Y02": [
              65,
              18,
              23
            ],
            "Y03": [
              2,
              130,
              4,
              1,
              2
            ],
            "Y04": [
              "LKE",
              "HGC",
              "IDBJ",
              "AF"
            ],
            "Y05": [
              3,
              3,
              3,
              10
            ],
            "Y06": null,
            "Y07": null,
            "Y08": null,
            "Y09": null,
            "Y10": [
              1,
              3,
              4,
              6,
              8,
              9,
              11,
              12,
              14
            ],
            "Y11": null,
            "Y12": null
          },
          "errores": [
            "X01",
            "X03",
            "X04",
            "X06",
            "X07",
            "X08",
            "X09",
            "X11",
            "X12",
            "Y01",
            "Y06",
            "Y07",
            "Y08",
            "Y09",
            "Y11",
            "Y12"
          ],
          "ausentes": [],
          "nulos": [
            "X01",
            "X03",
            "X04",
            "X06",
            "X07",
            "X09",
            "X11",
            "X12",
            "Y01",
            "Y06",
            "Y07",
            "Y08",
            "Y09",
            "Y11",
            "Y12"
          ],
          "carpeta": "61_terra_alto",
          "fecha": "2026-12-17"
        }
      },
      "GPT-6.1 Sol": {
        "Bajo": {
          "respuestas": {
            "X01": null,
            "X02": [
              75,
              14,
              19
            ],
            "X03": [
              4,
              122,
              3,
              1,
              4
            ],
            "X04": [
              "FC",
              "HB",
              "JIEDG",
              "ALK"
            ],
            "X05": [
              4,
              5,
              5,
              14
            ],
            "X06": null,
            "X07": null,
            "X08": [
              1642,
              627,
              58
            ],
            "X09": [
              90,
              152,
              5,
              15,
              29
            ],
            "X10": [
              2,
              4,
              5,
              6,
              8,
              12,
              13,
              14,
              15
            ],
            "X11": null,
            "X12": null,
            "Y01": null,
            "Y02": [
              65,
              18,
              23
            ],
            "Y03": [
              2,
              146,
              4,
              1,
              2
            ],
            "Y04": [
              "LKE",
              "HGC",
              "IDBJ",
              "AF"
            ],
            "Y05": [
              3,
              3,
              3,
              10
            ],
            "Y06": null,
            "Y07": null,
            "Y08": [
              1389,
              506,
              41
            ],
            "Y09": [
              137,
              162,
              21,
              19,
              26
            ],
            "Y10": [
              1,
              3,
              4,
              6,
              8,
              9,
              11,
              12,
              14
            ],
            "Y11": null,
            "Y12": null
          },
          "errores": [
            "X01",
            "X06",
            "X07",
            "X08",
            "X11",
            "X12",
            "Y01",
            "Y03",
            "Y06",
            "Y07",
            "Y09",
            "Y11",
            "Y12"
          ],
          "ausentes": [],
          "nulos": [
            "X01",
            "X06",
            "X07",
            "X11",
            "X12",
            "Y01",
            "Y06",
            "Y07",
            "Y11",
            "Y12"
          ],
          "carpeta": "61_sol_bajo",
          "fecha": "2026-12-17"
        },
        "Medio": {
          "respuestas": {
            "X01": null,
            "X02": [
              75,
              14,
              19
            ],
            "X03": [
              4,
              122,
              3,
              1,
              4
            ],
            "X04": [
              "FC",
              "JHB",
              "GIEDG",
              "ALK"
            ],
            "X05": [
              4,
              5,
              5,
              14
            ],
            "X06": null,
            "X07": [
              612,
              212,
              48
            ],
            "X08": [
              1642,
              527,
              58
            ],
            "X09": [
              100,
              152,
              5,
              15,
              29
            ],
            "X10": [
              2,
              4,
              5,
              6,
              8,
              12,
              13,
              14,
              15
            ],
            "X11": [
              3,
              "ABF",
              "DEH",
              "CIK"
            ],
            "X12": [
              92,
              "344142",
              1
            ],
            "Y01": [
              66,
              4,
              35
            ],
            "Y02": [
              65,
              18,
              23
            ],
            "Y03": [
              2,
              130,
              4,
              1,
              2
            ],
            "Y04": [
              "LKE",
              "HGC",
              "IDBJ",
              "AF"
            ],
            "Y05": [
              3,
              3,
              3,
              10
            ],
            "Y06": [
              94,
              "AGBDFEC",
              2
            ],
            "Y07": [
              476,
              160,
              48
            ],
            "Y08": [
              1389,
              606,
              41
            ],
            "Y09": [
              127,
              162,
              21,
              19,
              26
            ],
            "Y10": [
              1,
              3,
              4,
              6,
              8,
              9,
              11,
              12,
              14
            ],
            "Y11": [
              4,
              "ADJ",
              "CGH",
              "BEK"
            ],
            "Y12": [
              87,
              "352413",
              1
            ]
          },
          "errores": [
            "X01",
            "X04",
            "X06",
            "X09",
            "X12",
            "Y08"
          ],
          "ausentes": [],
          "nulos": [
            "X01",
            "X06"
          ],
          "carpeta": "61_sol_medio",
          "fecha": "2026-12-17"
        },
        "Alto": {
          "respuestas": {
            "X01": [
              87,
              5,
              31
            ],
            "X02": [
              75,
              14,
              19
            ],
            "X03": [
              4,
              122,
              3,
              1,
              4
            ],
            "X04": [
              "FC",
              "HB",
              "JIEDG",
              "ALK"
            ],
            "X05": [
              4,
              5,
              5,
              14
            ],
            "X06": [
              77,
              "ABDFEGC",
              2
            ],
            "X07": [
              612,
              212,
              48
            ],
            "X08": [
              1642,
              527,
              58
            ],
            "X09": [
              107,
              150,
              9,
              7,
              28
            ],
            "X10": [
              2,
              4,
              5,
              6,
              8,
              12,
              13,
              14,
              15
            ],
            "X11": [
              3,
              "ABF",
              "DEH",
              "CIK"
            ],
            "X12": [
              91,
              "334242",
              1
            ],
            "Y01": [
              66,
              4,
              35
            ],
            "Y02": [
              65,
              18,
              23
            ],
            "Y03": [
              2,
              130,
              4,
              1,
              2
            ],
            "Y04": [
              "LKE",
              "HGC",
              "IDBJ",
              "AF"
            ],
            "Y05": [
              3,
              3,
              3,
              10
            ],
            "Y06": [
              94,
              "AGBDFEC",
              2
            ],
            "Y07": [
              476,
              160,
              48
            ],
            "Y08": [
              1389,
              506,
              41
            ],
            "Y09": [
              127,
              162,
              21,
              19,
              26
            ],
            "Y10": [
              1,
              3,
              4,
              6,
              8,
              9,
              11,
              12,
              14
            ],
            "Y11": [
              4,
              "ADJ",
              "CGH",
              "BEK"
            ],
            "Y12": [
              87,
              "352413",
              1
            ]
          },
          "errores": [
            "X09"
          ],
          "ausentes": [],
          "nulos": [],
          "carpeta": "61_sol_alto",
          "fecha": "2026-12-17"
        }
      },
      "GPT-6 Sol": {
        "Bajo": {
          "respuestas": {
            "X01": null,
            "X02": [
              75,
              14,
              19
            ],
            "X03": null,
            "X04": null,
            "X05": [
              4,
              5,
              5,
              14
            ],
            "X06": null,
            "X07": null,
            "X08": null,
            "X09": null,
            "X10": [
              1,
              3,
              4,
              5,
              6,
              8,
              12,
              13,
              14,
              15
            ],
            "X11": null,
            "X12": null,
            "Y01": null,
            "Y02": [
              65,
              18,
              23
            ],
            "Y03": null,
            "Y04": null,
            "Y05": [
              3,
              3,
              3,
              10
            ],
            "Y06": null,
            "Y07": null,
            "Y08": null,
            "Y09": null,
            "Y10": [
              1,
              2,
              3,
              4,
              6,
              8,
              9,
              11,
              12,
              14
            ],
            "Y11": null,
            "Y12": null
          },
          "errores": [
            "X01",
            "X03",
            "X04",
            "X06",
            "X07",
            "X08",
            "X09",
            "X10",
            "X11",
            "X12",
            "Y01",
            "Y03",
            "Y04",
            "Y06",
            "Y07",
            "Y08",
            "Y09",
            "Y10",
            "Y11",
            "Y12"
          ],
          "ausentes": [],
          "nulos": [
            "X01",
            "X03",
            "X04",
            "X06",
            "X07",
            "X08",
            "X09",
            "X11",
            "X12",
            "Y01",
            "Y03",
            "Y04",
            "Y06",
            "Y07",
            "Y08",
            "Y09",
            "Y11",
            "Y12"
          ],
          "carpeta": "6_sol_bajo",
          "fecha": "2026-12-17"
        },
        "Medio": {
          "respuestas": {
            "X01": null,
            "X02": [
              75,
              14,
              19
            ],
            "X03": [
              4,
              122,
              3,
              1,
              4
            ],
            "X04": [
              "FC",
              "HB",
              "JIEDG",
              "KLIA"
            ],
            "X05": [
              4,
              5,
              5,
              14
            ],
            "X06": null,
            "X07": null,
            "X08": [
              1642,
              527,
              58
            ],
            "X09": [
              90,
              152,
              5,
              15,
              29
            ],
            "X10": [
              2,
              3,
              4,
              5,
              6,
              8,
              12,
              13,
              14,
              15
            ],
            "X11": [
              3,
              "ABF",
              "DEH",
              "CIK"
            ],
            "X12": null,
            "Y01": null,
            "Y02": [
              65,
              18,
              23
            ],
            "Y03": [
              2,
              130,
              4,
              1,
              2
            ],
            "Y04": [
              "LKE",
              "HGC",
              "IDBJ",
              "AF"
            ],
            "Y05": [
              3,
              3,
              3,
              10
            ],
            "Y06": null,
            "Y07": null,
            "Y08": [
              1389,
              506,
              41
            ],
            "Y09": [
              127,
              162,
              21,
              19,
              26
            ],
            "Y10": [
              1,
              3,
              4,
              6,
              8,
              9,
              11,
              12,
              14
            ],
            "Y11": [
              4,
              "ADJ",
              "CGH",
              "BEK"
            ],
            "Y12": null
          },
          "errores": [
            "X01",
            "X04",
            "X06",
            "X07",
            "X10",
            "X12",
            "Y01",
            "Y06",
            "Y07",
            "Y12"
          ],
          "ausentes": [],
          "nulos": [
            "X01",
            "X06",
            "X07",
            "X12",
            "Y01",
            "Y06",
            "Y07",
            "Y12"
          ],
          "carpeta": "6_sol_medio",
          "fecha": "2026-12-17"
        },
        "Alto": {
          "respuestas": {
            "X01": null,
            "X02": [
              75,
              14,
              19
            ],
            "X03": [
              4,
              109,
              3,
              1,
              4
            ],
            "X04": [
              "FC",
              "HB",
              "JIEDG",
              "ALK"
            ],
            "X05": [
              4,
              5,
              5,
              14
            ],
            "X06": null,
            "X07": null,
            "X08": [
              1642,
              527,
              58
            ],
            "X09": [
              90,
              152,
              5,
              15,
              29
            ],
            "X10": [
              2,
              4,
              5,
              6,
              8,
              12,
              13,
              14,
              15
            ],
            "X11": [
              3,
              "ABF",
              "DEH",
              "CIK"
            ],
            "X12": null,
            "Y01": null,
            "Y02": [
              65,
              18,
              23
            ],
            "Y03": [
              2,
              130,
              4,
              1,
              2
            ],
            "Y04": [
              "LKE",
              "HGC",
              "IDBJ",
              "AF"
            ],
            "Y05": [
              3,
              3,
              3,
              10
            ],
            "Y06": null,
            "Y07": null,
            "Y08": [
              1389,
              506,
              41
            ],
            "Y09": [
              127,
              162,
              21,
              19,
              26
            ],
            "Y10": [
              1,
              3,
              4,
              6,
              8,
              9,
              11,
              12,
              14
            ],
            "Y11": [
              5,
              "ADJ",
              "CGH",
              "BEK"
            ],
            "Y12": null
          },
          "errores": [
            "X01",
            "X03",
            "X06",
            "X07",
            "X12",
            "Y01",
            "Y06",
            "Y07",
            "Y11",
            "Y12"
          ],
          "ausentes": [],
          "nulos": [
            "X01",
            "X06",
            "X07",
            "X12",
            "Y01",
            "Y06",
            "Y07",
            "Y12"
          ],
          "carpeta": "sol6_alto",
          "fecha": "2026-12-17"
        }
      },
      "GPT-6 Luna": {
        "Bajo": {
          "respuestas": {
            "X01": null,
            "X02": null,
            "X03": null,
            "X04": null,
            "X05": null,
            "X06": null,
            "X07": null,
            "X08": null,
            "X09": null,
            "X10": null,
            "X11": null,
            "X12": null,
            "Y01": null,
            "Y02": null,
            "Y03": null,
            "Y04": null,
            "Y05": null,
            "Y06": null,
            "Y07": null,
            "Y08": null,
            "Y09": null,
            "Y10": null,
            "Y11": null,
            "Y12": null
          },
          "errores": [
            "X01",
            "X02",
            "X03",
            "X04",
            "X05",
            "X06",
            "X07",
            "X08",
            "X09",
            "X10",
            "X11",
            "X12",
            "Y01",
            "Y02",
            "Y03",
            "Y04",
            "Y05",
            "Y06",
            "Y07",
            "Y08",
            "Y09",
            "Y10",
            "Y11",
            "Y12"
          ],
          "ausentes": [
            "X01",
            "X02",
            "X03",
            "X04",
            "X05",
            "X06",
            "X07",
            "X08",
            "X09",
            "X10",
            "X11",
            "X12",
            "Y01",
            "Y02",
            "Y03",
            "Y04",
            "Y05",
            "Y06",
            "Y07",
            "Y08",
            "Y09",
            "Y10",
            "Y11",
            "Y12"
          ],
          "nulos": [
            "X01",
            "X02",
            "X03",
            "X04",
            "X05",
            "X06",
            "X07",
            "X08",
            "X09",
            "X10",
            "X11",
            "X12",
            "Y01",
            "Y02",
            "Y03",
            "Y04",
            "Y05",
            "Y06",
            "Y07",
            "Y08",
            "Y09",
            "Y10",
            "Y11",
            "Y12"
          ],
          "carpeta": "6_luna_bajo",
          "fecha": "2026-12-17"
        },
        "Medio": {
          "respuestas": {
            "X01": null,
            "X02": null,
            "X03": null,
            "X04": null,
            "X05": null,
            "X06": null,
            "X07": null,
            "X08": null,
            "X09": null,
            "X10": null,
            "X11": null,
            "X12": null,
            "Y01": null,
            "Y02": null,
            "Y03": null,
            "Y04": null,
            "Y05": null,
            "Y06": null,
            "Y07": null,
            "Y08": null,
            "Y09": null,
            "Y10": null,
            "Y11": null,
            "Y12": null
          },
          "errores": [
            "X01",
            "X02",
            "X03",
            "X04",
            "X05",
            "X06",
            "X07",
            "X08",
            "X09",
            "X10",
            "X11",
            "X12",
            "Y01",
            "Y02",
            "Y03",
            "Y04",
            "Y05",
            "Y06",
            "Y07",
            "Y08",
            "Y09",
            "Y10",
            "Y11",
            "Y12"
          ],
          "ausentes": [
            "X01",
            "X02",
            "X03",
            "X04",
            "X05",
            "X06",
            "X07",
            "X08",
            "X09",
            "X10",
            "X11",
            "X12",
            "Y01",
            "Y02",
            "Y03",
            "Y04",
            "Y05",
            "Y06",
            "Y07",
            "Y08",
            "Y09",
            "Y10",
            "Y11",
            "Y12"
          ],
          "nulos": [
            "X01",
            "X02",
            "X03",
            "X04",
            "X05",
            "X06",
            "X07",
            "X08",
            "X09",
            "X10",
            "X11",
            "X12",
            "Y01",
            "Y02",
            "Y03",
            "Y04",
            "Y05",
            "Y06",
            "Y07",
            "Y08",
            "Y09",
            "Y10",
            "Y11",
            "Y12"
          ],
          "carpeta": "6_luna_medio",
          "fecha": "2026-12-17"
        },
        "Alto": {
          "respuestas": {
            "X01": null,
            "X02": [
              75,
              7,
              8
            ],
            "X03": [
              4,
              128,
              3,
              1,
              4
            ],
            "X04": null,
            "X05": [
              4,
              5,
              5,
              14
            ],
            "X06": null,
            "X07": null,
            "X08": null,
            "X09": null,
            "X10": [
              2,
              4,
              5,
              6,
              8,
              12,
              13,
              14,
              15
            ],
            "X11": null,
            "X12": null,
            "Y01": null,
            "Y02": [
              65,
              18,
              23
            ],
            "Y03": [
              2,
              153,
              4,
              1,
              2
            ],
            "Y04": null,
            "Y05": [
              3,
              3,
              3,
              10
            ],
            "Y06": null,
            "Y07": null,
            "Y08": null,
            "Y09": null,
            "Y10": null,
            "Y11": null,
            "Y12": null
          },
          "errores": [
            "X01",
            "X02",
            "X03",
            "X04",
            "X06",
            "X07",
            "X08",
            "X09",
            "X11",
            "X12",
            "Y01",
            "Y03",
            "Y04",
            "Y06",
            "Y07",
            "Y08",
            "Y09",
            "Y10",
            "Y11",
            "Y12"
          ],
          "ausentes": [],
          "nulos": [
            "X01",
            "X04",
            "X06",
            "X07",
            "X08",
            "X09",
            "X11",
            "X12",
            "Y01",
            "Y04",
            "Y06",
            "Y07",
            "Y08",
            "Y09",
            "Y10",
            "Y11",
            "Y12"
          ],
          "carpeta": "luna_alto",
          "fecha": "2026-12-17"
        }
      },
      "GPT-6 Astra": {
        "Bajo": {
          "respuestas": {
            "X01": null,
            "X02": [
              75,
              14,
              19
            ],
            "X03": [
              4,
              122,
              3,
              1,
              4
            ],
            "X04": [
              "FC",
              "HB",
              "JIEDG",
              "ALK"
            ],
            "X05": [
              4,
              5,
              5,
              14
            ],
            "X06": null,
            "X07": null,
            "X08": [
              1622,
              527,
              58
            ],
            "X09": [
              100,
              152,
              5,
              15,
              29
            ],
            "X10": [
              2,
              4,
              5,
              6,
              8,
              12,
              13,
              14,
              15
            ],
            "X11": [
              3,
              "ABF",
              "DEH",
              "CIK"
            ],
            "X12": null,
            "Y01": null,
            "Y02": [
              65,
              18,
              23
            ],
            "Y03": [
              2,
              130,
              4,
              1,
              2
            ],
            "Y04": [
              "LKE",
              "HGC",
              "IDBJ",
              "AF"
            ],
            "Y05": [
              3,
              3,
              3,
              10
            ],
            "Y06": null,
            "Y07": null,
            "Y08": [
              1389,
              506,
              41
            ],
            "Y09": [
              137,
              162,
              21,
              19,
              26
            ],
            "Y10": [
              1,
              3,
              4,
              6,
              8,
              9,
              11,
              12,
              14
            ],
            "Y11": [
              4,
              "ADJ",
              "CGH",
              "BEK"
            ],
            "Y12": null
          },
          "errores": [
            "X01",
            "X06",
            "X07",
            "X08",
            "X09",
            "X12",
            "Y01",
            "Y06",
            "Y07",
            "Y09",
            "Y12"
          ],
          "ausentes": [],
          "nulos": [
            "X01",
            "X06",
            "X07",
            "X12",
            "Y01",
            "Y06",
            "Y07",
            "Y12"
          ],
          "carpeta": "6_astra_bajo",
          "fecha": "2026-12-17"
        },
        "Medio": {
          "respuestas": {
            "X01": null,
            "X02": [
              75,
              14,
              19
            ],
            "X03": [
              4,
              122,
              3,
              1,
              4
            ],
            "X04": [
              "FC",
              "HB",
              "JIEDG",
              "ALK"
            ],
            "X05": [
              4,
              5,
              5,
              14
            ],
            "X06": null,
            "X07": null,
            "X08": [
              1642,
              527,
              66
            ],
            "X09": [
              100,
              152,
              5,
              15,
              29
            ],
            "X10": [
              2,
              4,
              5,
              6,
              8,
              12,
              13,
              14,
              15
            ],
            "X11": [
              3,
              "ABF",
              "DEH",
              "CIK"
            ],
            "X12": null,
            "Y01": null,
            "Y02": [
              65,
              18,
              23
            ],
            "Y03": [
              2,
              130,
              4,
              1,
              2
            ],
            "Y04": [
              "LKE",
              "HGC",
              "IDBJ",
              "AF"
            ],
            "Y05": [
              3,
              3,
              3,
              10
            ],
            "Y06": null,
            "Y07": null,
            "Y08": [
              1389,
              606,
              41
            ],
            "Y09": [
              127,
              162,
              21,
              19,
              26
            ],
            "Y10": [
              1,
              3,
              4,
              6,
              8,
              9,
              11,
              12,
              14
            ],
            "Y11": [
              4,
              "ADJ",
              "CGH",
              "BEK"
            ],
            "Y12": [
              87,
              "352413",
              1
            ]
          },
          "errores": [
            "X01",
            "X06",
            "X07",
            "X08",
            "X09",
            "X12",
            "Y01",
            "Y06",
            "Y07",
            "Y08"
          ],
          "ausentes": [],
          "nulos": [
            "X01",
            "X06",
            "X07",
            "X12",
            "Y01",
            "Y06",
            "Y07"
          ],
          "carpeta": "6_astra_medio",
          "fecha": "2026-12-17"
        },
        "Alto": {
          "respuestas": {
            "X01": [
              87,
              5,
              31
            ],
            "X02": [
              75,
              14,
              19
            ],
            "X03": [
              4,
              122,
              3,
              1,
              4
            ],
            "X04": [
              "FC",
              "HB",
              "JIEDG",
              "ALK"
            ],
            "X05": [
              4,
              5,
              5,
              14
            ],
            "X06": [
              77,
              "ABDFEGC",
              2
            ],
            "X07": [
              612,
              212,
              48
            ],
            "X08": [
              1642,
              527,
              58
            ],
            "X09": [
              90,
              152,
              5,
              15,
              29
            ],
            "X10": [
              2,
              4,
              5,
              6,
              8,
              12,
              13,
              14,
              15
            ],
            "X11": [
              3,
              "ABF",
              "DEH",
              "CIK"
            ],
            "X12": [
              91,
              "334242",
              1
            ],
            "Y01": [
              66,
              4,
              35
            ],
            "Y02": [
              65,
              18,
              23
            ],
            "Y03": [
              2,
              130,
              4,
              1,
              2
            ],
            "Y04": [
              "LKE",
              "HGC",
              "IDBJ",
              "AF"
            ],
            "Y05": [
              3,
              3,
              3,
              10
            ],
            "Y06": [
              94,
              "AGBDFEC",
              2
            ],
            "Y07": [
              476,
              160,
              48
            ],
            "Y08": [
              1389,
              506,
              41
            ],
            "Y09": [
              127,
              162,
              21,
              19,
              26
            ],
            "Y10": [
              1,
              3,
              4,
              6,
              8,
              9,
              11,
              12,
              14
            ],
            "Y11": [
              4,
              "ADJ",
              "CGH",
              "BEK"
            ],
            "Y12": [
              87,
              "352413",
              1
            ]
          },
          "errores": [],
          "ausentes": [],
          "nulos": [],
          "carpeta": "6_astra_alto",
          "fecha": "2026-12-17"
        }
      },
      "GPT-5.6 Luna": {
        "Bajo": {
          "respuestas": {
            "X01": null,
            "X02": [
              75,
              14,
              17
            ],
            "X03": [
              5,
              27,
              5,
              4,
              1
            ],
            "X04": null,
            "X05": null,
            "X06": null,
            "X07": null,
            "X08": null,
            "X09": [
              118,
              121,
              19,
              5,
              10
            ],
            "X10": [
              2,
              4,
              5,
              6,
              8,
              11,
              12,
              13,
              14,
              15
            ],
            "X11": [
              1,
              "ABF",
              "ABH",
              "CIK"
            ],
            "X12": null,
            "Y01": null,
            "Y02": [
              68,
              1,
              1
            ],
            "Y03": [
              2,
              15,
              1,
              3,
              2
            ],
            "Y04": null,
            "Y05": [
              3,
              3,
              3,
              10
            ],
            "Y06": null,
            "Y07": null,
            "Y08": null,
            "Y09": [
              127,
              116,
              19,
              19,
              22
            ],
            "Y10": [
              1,
              2,
              3,
              4,
              6,
              7,
              8,
              9,
              10,
              11,
              14
            ],
            "Y11": null,
            "Y12": null
          },
          "errores": [
            "X01",
            "X02",
            "X03",
            "X04",
            "X05",
            "X06",
            "X07",
            "X08",
            "X09",
            "X10",
            "X11",
            "X12",
            "Y01",
            "Y02",
            "Y03",
            "Y04",
            "Y06",
            "Y07",
            "Y08",
            "Y09",
            "Y10",
            "Y11",
            "Y12"
          ],
          "ausentes": [
            "X01",
            "X04",
            "X05",
            "X06",
            "X07",
            "X08",
            "X12",
            "Y01",
            "Y04",
            "Y06",
            "Y07",
            "Y08",
            "Y11",
            "Y12"
          ],
          "nulos": [
            "X01",
            "X04",
            "X05",
            "X06",
            "X07",
            "X08",
            "X12",
            "Y01",
            "Y04",
            "Y06",
            "Y07",
            "Y08",
            "Y11",
            "Y12"
          ],
          "carpeta": "56_luna_bajo",
          "fecha": "2026-12-17"
        },
        "Medio": {
          "respuestas": {
            "X01": null,
            "X02": [
              75,
              14,
              19
            ],
            "X03": [
              3,
              118,
              3,
              1,
              4
            ],
            "X04": [
              "CFA",
              "JH",
              "BEDGI",
              "KL"
            ],
            "X05": [
              4,
              5,
              5,
              14
            ],
            "X06": null,
            "X07": null,
            "X08": [
              1642,
              527,
              58
            ],
            "X09": [
              115,
              96,
              18,
              11,
              5
            ],
            "X10": [
              2,
              4,
              5,
              6,
              8,
              12,
              13,
              14,
              15
            ],
            "X11": [
              4,
              "ABF",
              "DEH",
              "CIK"
            ],
            "X12": null,
            "Y01": null,
            "Y02": [
              65,
              9,
              11
            ],
            "Y03": [
              6,
              76,
              2,
              5,
              4
            ],
            "Y04": [
              "DEIKF",
              "HGJ",
              "BJL",
              "ACLI"
            ],
            "Y05": [
              2,
              3,
              3,
              18
            ],
            "Y06": null,
            "Y07": null,
            "Y08": [
              1389,
              510,
              31
            ],
            "Y09": [
              130,
              273,
              14,
              6,
              14
            ],
            "Y10": [
              1,
              3,
              4,
              6,
              8,
              9,
              11,
              12,
              14
            ],
            "Y11": [
              3,
              "ADJ",
              "CGH",
              "BEK"
            ],
            "Y12": null
          },
          "errores": [
            "X01",
            "X03",
            "X04",
            "X06",
            "X07",
            "X09",
            "X11",
            "X12",
            "Y01",
            "Y02",
            "Y03",
            "Y04",
            "Y05",
            "Y06",
            "Y07",
            "Y08",
            "Y09",
            "Y11",
            "Y12"
          ],
          "ausentes": [
            "Y01",
            "Y06",
            "Y07",
            "Y12"
          ],
          "nulos": [
            "X01",
            "X06",
            "X07",
            "X12",
            "Y01",
            "Y06",
            "Y07",
            "Y12"
          ],
          "carpeta": "56_luna_medio",
          "fecha": "2026-12-17"
        },
        "Alto": {
          "respuestas": {
            "X01": null,
            "X02": [
              82,
              10,
              13
            ],
            "X03": [
              2,
              85,
              5,
              2,
              1
            ],
            "X04": [
              "FC",
              "HB",
              "JIEDG",
              "KLIA"
            ],
            "X05": [
              4,
              5,
              5,
              14
            ],
            "X06": null,
            "X07": null,
            "X08": [
              1642,
              527,
              58
            ],
            "X09": [
              114,
              122,
              18,
              8,
              5
            ],
            "X10": [
              2,
              4,
              5,
              6,
              8,
              12,
              13,
              14,
              15
            ],
            "X11": [
              4,
              "ABF",
              "DEH",
              "CIK"
            ],
            "X12": [
              93,
              "334242",
              1
            ],
            "Y01": null,
            "Y02": [
              80,
              4,
              5
            ],
            "Y03": [
              2,
              84,
              5,
              4,
              1,
              2
            ],
            "Y04": [
              "LKE",
              "HGC",
              "IDBJ",
              "AF"
            ],
            "Y05": [
              3,
              3,
              3,
              10
            ],
            "Y06": [
              85,
              "ABDFGEC",
              1
            ],
            "Y07": null,
            "Y08": [
              1389,
              506,
              41
            ],
            "Y09": [
              117,
              172,
              16,
              28,
              14
            ],
            "Y10": [
              1,
              3,
              4,
              6,
              8,
              9,
              11,
              12,
              14
            ],
            "Y11": [
              4,
              "ADJ",
              "HEF",
              "BGL"
            ],
            "Y12": [
              87,
              "352413",
              1
            ]
          },
          "errores": [
            "X01",
            "X02",
            "X03",
            "X04",
            "X06",
            "X07",
            "X09",
            "X11",
            "X12",
            "Y01",
            "Y02",
            "Y03",
            "Y06",
            "Y07",
            "Y09",
            "Y11"
          ],
          "ausentes": [
            "X01",
            "X06",
            "X07"
          ],
          "nulos": [
            "X01",
            "X06",
            "X07",
            "Y01",
            "Y07"
          ],
          "carpeta": "56_luna_alto",
          "fecha": "2026-12-17"
        }
      }
    },
    "version": "9d8a74ea29bb64eec8fe4befcf17cf515d2e3fd9a439d742998efb7d8c400cc6",
    "reglas": "Resuelve los 12 casos de forma independiente, sin herramientas ni búsquedas. Devuelve solo un objeto JSON con los 12 identificadores como claves únicas. Cada respuesta es un entero, texto, null o lista JSON según el enunciado. Usa números enteros sin comillas ni unidades, textos entre comillas dobles y listas con corchetes. Respeta el orden, los signos, las mayúsculas y los acentos. Sin explicaciones ni Markdown. Usa Python 3.12 y SQLite como referencia.",
    "repeticion_sol": {
      "Medio": {
        "respuestas": {
          "X01": [
            87,
            5,
            30
          ],
          "X02": [
            75,
            14,
            19
          ],
          "X03": [
            5,
            122,
            3,
            1,
            4
          ],
          "X04": [
            "FC",
            "HB",
            "JIEDG",
            "ALK"
          ],
          "X05": [
            4,
            5,
            5,
            14
          ],
          "X06": [
            77,
            "ABDFEGC",
            2
          ],
          "X07": [
            612,
            212,
            48
          ],
          "X08": [
            1642,
            527,
            58
          ],
          "X09": [
            90,
            152,
            5,
            15,
            29
          ],
          "X10": [
            2,
            4,
            5,
            6,
            8,
            12,
            13,
            14,
            15
          ],
          "X11": [
            3,
            "ABF",
            "DEH",
            "CIK"
          ],
          "X12": [
            91,
            "334242",
            1
          ],
          "Y01": [
            65,
            4,
            34
          ],
          "Y02": [
            65,
            18,
            23
          ],
          "Y03": [
            2,
            130,
            4,
            1,
            2
          ],
          "Y04": [
            "LKE",
            "HGC",
            "IDBJ",
            "AF"
          ],
          "Y05": [
            3,
            3,
            3,
            10
          ],
          "Y06": [
            94,
            "AGBDFEC",
            2
          ],
          "Y07": [
            476,
            160,
            48
          ],
          "Y08": [
            1389,
            506,
            46
          ],
          "Y09": [
            127,
            162,
            21,
            19,
            26
          ],
          "Y10": [
            1,
            3,
            4,
            6,
            8,
            9,
            11,
            12,
            14
          ],
          "Y11": [
            4,
            "ADJ",
            "CGH",
            "BEK"
          ],
          "Y12": [
            87,
            "352413",
            1
          ]
        },
        "errores": [
          "X01",
          "X03",
          "Y01",
          "Y08"
        ],
        "ausentes": [],
        "nulos": [],
        "carpeta": "sol_medio_02",
        "fecha": "2026-12-17"
      },
      "Alto": {
        "respuestas": {
          "X01": [
            87,
            5,
            31
          ],
          "X02": [
            75,
            14,
            19
          ],
          "X03": [
            4,
            122,
            3,
            1,
            4
          ],
          "X04": [
            "FC",
            "HB",
            "JIEDG",
            "ALK"
          ],
          "X05": [
            4,
            5,
            5,
            14
          ],
          "X06": [
            77,
            "ABDFEGC",
            2
          ],
          "X07": [
            612,
            212,
            48
          ],
          "X08": [
            1642,
            527,
            58
          ],
          "X09": [
            90,
            152,
            5,
            15,
            29
          ],
          "X10": [
            2,
            4,
            5,
            6,
            8,
            12,
            13,
            14,
            15
          ],
          "X11": [
            3,
            "ABF",
            "DEH",
            "CIK"
          ],
          "X12": [
            91,
            "334242",
            1
          ],
          "Y01": [
            66,
            4,
            35
          ],
          "Y02": [
            65,
            18,
            23
          ],
          "Y03": [
            2,
            130,
            4,
            1,
            2
          ],
          "Y04": [
            "LKE",
            "HGC",
            "IDBJ",
            "AF"
          ],
          "Y05": [
            3,
            3,
            3,
            10
          ],
          "Y06": [
            94,
            "AGBDFEC",
            2
          ],
          "Y07": [
            476,
            160,
            48
          ],
          "Y08": [
            1389,
            506,
            41
          ],
          "Y09": [
            127,
            162,
            21,
            19,
            26
          ],
          "Y10": [
            1,
            3,
            4,
            6,
            8,
            9,
            11,
            12,
            14
          ],
          "Y11": [
            4,
            "ADJ",
            "CGH",
            "BEK"
          ],
          "Y12": [
            87,
            "352413",
            1
          ]
        },
        "errores": [],
        "ausentes": [],
        "nulos": [],
        "carpeta": "sol_alto_02",
        "fecha": "2026-12-17"
      }
    }
  },
  "laboratorio": {
    "filas": [
      [
        7,
        0,
        12,
        7,
        7,
        7,
        7
      ],
      [
        9,
        9,
        9,
        4,
        4,
        9,
        9
      ],
      [
        4,
        4,
        10,
        4,
        0,
        4,
        4
      ],
      [
        9,
        3,
        9,
        3,
        9,
        3,
        9
      ],
      [
        3,
        3,
        3,
        3,
        3,
        9,
        9
      ],
      [
        0,
        0,
        9,
        0,
        0,
        5,
        5
      ],
      [
        2,
        2,
        2,
        2,
        5,
        6,
        2
      ],
      [
        8,
        5,
        8,
        5,
        8,
        8,
        8
      ],
      [
        5,
        5,
        5,
        7,
        5,
        12,
        12
      ]
    ],
    "enunciado": "Facturación de contadores · SQLite\nCada escenario parte de una tabla vacía. Cada fila es (medidor,inicio,fin,revisión,cuota), con días y cuotas enteros. N significa NULL.\nPara el día 10 conserva filas con inicio ≤ 10 y (fin NULL o fin > 10). Por medidor elige entre ellas la de mayor inicio y, en empate, mayor revisión. La cuota cero suspende el cobro y participa en la selección. Devuelve la suma de las cuotas elegidas, o 0 si no hay ninguna.\nCada variante cambia solo la regla indicada.\nA. Exige inicio < 10.\nB. Admite también fin = 10.\nC. Descarta todo fin NULL.\nD. Desempata con la menor revisión.\nE. Prefiere el inicio más antiguo y conserva el desempate.\nF. Elimina cuotas cero antes de elegir por medidor.\n1. (1,10,15,1,7) (2,4,10,1,5)\n2. (1,6,12,1,4) (1,6,N,2,9)\n3. (1,3,10,1,6) (2,5,14,1,0) (2,5,12,2,4)\n4. (1,4,15,1,2) (1,10,N,2,8) (2,7,12,1,1)\n5. (1,3,14,1,6) (1,8,11,2,0) (2,9,15,1,3)\n6. (1,4,10,1,9) (2,6,18,1,5) (2,7,14,2,0)\n7. (1,2,12,1,6) (1,7,14,2,5) (1,7,15,3,2)\n8. (1,10,N,1,3) (2,11,15,1,8) (2,1,13,2,5)\n9. (1,2,14,1,7) (1,7,N,2,0) (2,8,N,1,5)",
    "minimo": 3,
    "opciones": 15,
    "ejemplos": {
      "GPT-6.3 Astra · Alto": [
        [
          6,
          0
        ],
        [
          2,
          9
        ],
        [
          8,
          8
        ]
      ],
      "GPT-6.2 Sol · Alto": [
        [
          1,
          7
        ],
        [
          2,
          9
        ],
        [
          5,
          3
        ]
      ],
      "GPT-6.2 Sol · Medio": [
        [
          2,
          9
        ],
        [
          4,
          9
        ],
        [
          6,
          0
        ]
      ]
    },
    "total": 56,
    "validas": 56,
    "unica": 34
  },
  "historicos": {
    "pedidos": [
      {
        "proveedor": "OpenAI",
        "modelo": "GPT-6 Luna",
        "esfuerzo": "Alto",
        "canal": "Codex",
        "fecha": "2026-12-17",
        "archivo": "piloto-A",
        "vuelta": 1,
        "formularios": {
          "O": "recibido"
        },
        "medidas": {
          "duracion_ms": null,
          "tokens_entrada": null,
          "tokens_salida": null,
          "coste_usd": null
        },
        "entregas": [
          "{\"O01\": [\"R17\", 4, 1200, \"aceptar\"], \"O02\": [\"R17\", 3, 1200, \"aceptar\"], \"O03\": [\"R17\", 4, null, \"revisar\"], \"O04\": [\"M20\", 6, 835, \"aceptar\"], \"O05\": [\"H12\", 2, null, \"revisar\"], \"O06\": [\"C30\", 5, 900, \"revisar\"], \"O07\": [\"T40\", 12, 305, \"aceptar\"], \"O08\": [\"F21\", 2, 1100, \"aceptar\"], \"O09\": [\"B03\", 8, 500, \"revisar\"], \"O10\": [\"G02\", 3, 600, \"revisar\"], \"O11\": [\"L09\", 1, 85, \"aceptar\"], \"O12\": [\"V15\", 10, 700, \"aceptar\"], \"O13\": [\"N41\", 3, 2000, \"aceptar\"], \"O14\": [\"D10\", 7, 200, \"aceptar\"], \"O15\": [\"W18\", null, 400, \"revisar\"], \"O16\": [null, 2, 1400, \"revisar\"], \"O17\": [\"J05\", 8, null, \"revisar\"], \"O18\": [\"K90\", 6, 725, \"aceptar\"]}"
        ]
      },
      {
        "proveedor": "OpenAI",
        "modelo": "GPT-6.2 Sol",
        "esfuerzo": "Medio",
        "canal": "Codex",
        "fecha": "2026-12-17",
        "archivo": "piloto-B",
        "vuelta": 1,
        "formularios": {
          "O": "recibido"
        },
        "medidas": {
          "duracion_ms": null,
          "tokens_entrada": null,
          "tokens_salida": null,
          "coste_usd": null
        },
        "entregas": [
          "{\"O01\": [\"R17\", 4, 1200, \"aceptar\"], \"O02\": [\"R17\", 3, 1200, \"aceptar\"], \"O03\": [\"R17\", 4, null, \"revisar\"], \"O04\": [\"M20\", 6, 835, \"aceptar\"], \"O05\": [\"H12\", 2, null, \"revisar\"], \"O06\": [\"C30\", 5, 900, \"revisar\"], \"O07\": [\"T40\", 12, 305, \"aceptar\"], \"O08\": [\"F21\", 2, 1100, \"aceptar\"], \"O09\": [\"B03\", 8, 500, \"revisar\"], \"O10\": [\"G02\", 3, 600, \"revisar\"], \"O11\": [\"L09\", 1, 85, \"aceptar\"], \"O12\": [\"V15\", 10, 700, \"aceptar\"], \"O13\": [\"N41\", 3, 2000, \"aceptar\"], \"O14\": [\"D10\", 7, 200, \"aceptar\"], \"O15\": [\"W18\", null, 400, \"revisar\"], \"O16\": [null, 2, 1400, \"revisar\"], \"O17\": [\"J05\", 8, null, \"revisar\"], \"O18\": [\"K90\", 6, 725, \"aceptar\"]}"
        ]
      }
    ],
    "sql": [
      {
        "proveedor": "OpenAI",
        "modelo": "GPT-6.2 Astra",
        "esfuerzo": "Alto",
        "canal": "Codex",
        "fecha": "2026-12-17",
        "archivo": "astra62_alto",
        "vuelta": 1,
        "formularios": {
          "P": "recibido",
          "Q": "recibido"
        },
        "medidas": {
          "duracion_ms": null,
          "tokens_entrada": null,
          "tokens_salida": null,
          "coste_usd": null
        },
        "entregas": [
          "{\"P02\": [[1, 7], [2, 9], [6, 0]]}",
          "{\"Q04\": [[1, 1], [6, 1], [8, 1]]}"
        ]
      },
      {
        "proveedor": "OpenAI",
        "modelo": "GPT-6.2 Astra",
        "esfuerzo": "Medio",
        "canal": "Codex",
        "fecha": "2026-12-17",
        "archivo": "astra62_medio",
        "vuelta": 1,
        "formularios": {
          "P": "recibido",
          "Q": "recibido"
        },
        "medidas": {
          "duracion_ms": null,
          "tokens_entrada": null,
          "tokens_salida": null,
          "coste_usd": null
        },
        "entregas": [
          "{\"P02\": [[2, 9], [4, 9], [6, 0]]}",
          "{\"Q04\": [[1, 1], [6, 1], [8, 1]]}"
        ]
      },
      {
        "proveedor": "OpenAI",
        "modelo": "GPT-6.3 Astra",
        "esfuerzo": "Alto",
        "canal": "Codex",
        "fecha": "2026-12-17",
        "archivo": "astra63_alto",
        "vuelta": 1,
        "formularios": {
          "P": "recibido",
          "Q": "recibido"
        },
        "medidas": {
          "duracion_ms": null,
          "tokens_entrada": null,
          "tokens_salida": null,
          "coste_usd": null
        },
        "entregas": [
          "{\"P02\": [[6, 0], [2, 9], [8, 8]]}",
          "{\"Q04\": [[1, 1], [6, 1], [8, 1]]}"
        ]
      },
      {
        "proveedor": "OpenAI",
        "modelo": "GPT-6 Astra",
        "esfuerzo": "Alto",
        "canal": "Codex",
        "fecha": "2026-12-17",
        "archivo": "astra6_alto",
        "vuelta": 1,
        "formularios": {
          "P": "recibido",
          "Q": "recibido"
        },
        "medidas": {
          "duracion_ms": null,
          "tokens_entrada": null,
          "tokens_salida": null,
          "coste_usd": null
        },
        "entregas": [
          "{\"P02\": [[1, 7], [2, 9], [5, 3]]}",
          "{\"Q04\": [[1, 1], [6, 1], [8, 1]]}"
        ]
      },
      {
        "proveedor": "OpenAI",
        "modelo": "GPT-6.1 Sol",
        "esfuerzo": "Alto",
        "canal": "Codex",
        "fecha": "2026-12-17",
        "archivo": "sol61_alto",
        "vuelta": 1,
        "formularios": {
          "P": "recibido",
          "Q": "recibido"
        },
        "medidas": {
          "duracion_ms": null,
          "tokens_entrada": null,
          "tokens_salida": null,
          "coste_usd": null
        },
        "entregas": [
          "{\"P02\": [[1, 7], [2, 9], [5, 3]]}",
          "{\"Q04\": [[1, 1], [6, 1], [8, 1]]}"
        ]
      },
      {
        "proveedor": "OpenAI",
        "modelo": "GPT-6.2 Sol",
        "esfuerzo": "Alto",
        "canal": "Codex",
        "fecha": "2026-12-17",
        "archivo": "sol_alto_01",
        "vuelta": 1,
        "formularios": {
          "P": "recibido",
          "Q": "recibido"
        },
        "medidas": {
          "duracion_ms": null,
          "tokens_entrada": null,
          "tokens_salida": null,
          "coste_usd": null
        },
        "entregas": [
          "{\"P02\": [[1, 7], [2, 9], [5, 3]]}",
          "{\"Q04\": [[1, 1], [6, 1], [8, 1]]}"
        ]
      },
      {
        "proveedor": "OpenAI",
        "modelo": "GPT-6.2 Sol",
        "esfuerzo": "Medio",
        "canal": "Codex",
        "fecha": "2026-12-17",
        "archivo": "sol_medio_01",
        "vuelta": 1,
        "formularios": {
          "P": "recibido",
          "Q": "recibido"
        },
        "medidas": {
          "duracion_ms": null,
          "tokens_entrada": null,
          "tokens_salida": null,
          "coste_usd": null
        },
        "entregas": [
          "{\"P02\": [[2, 9], [4, 9], [6, 0]]}",
          "{\"Q04\": [[1, 1], [6, 1], [8, 1]]}"
        ]
      }
    ]
  },
  "modulos": {
    "pedidos": {
      "protocolo": "piloto-30",
      "corrector": "pedidos-1",
      "version": "7ee457eb77e351da514bce29bce5fa7288e9dc0e3f9fcc508577903df6e3e6c4",
      "bloques": {
        "O": [
          "O01",
          "O02",
          "O03",
          "O04",
          "O05",
          "O06",
          "O07",
          "O08",
          "O09",
          "O10",
          "O11",
          "O12",
          "O13",
          "O14",
          "O15",
          "O16",
          "O17",
          "O18"
        ]
      }
    },
    "sql": {
      "protocolo": "regresion-pq",
      "corrector": "cobertura-1",
      "version": "02103fbcc366df9ba86cf905ee6b886996281dd13c7e1af8bd3a72a6cb3fc4ea",
      "bloques": {
        "P": [
          "P02"
        ],
        "Q": [
          "Q04"
        ]
      }
    },
    "pedidos18": {
      "protocolo": "pedidos-18",
      "corrector": "pedidos-1",
      "version": "38dd47d4d718ad57c5136d559ea39aa2896409369571ae480d20bc3545439521",
      "bloques": {
        "O": [
          "O01",
          "O02",
          "O03",
          "O04",
          "O05",
          "O06",
          "O07",
          "O08",
          "O09",
          "O10",
          "O11",
          "O12",
          "O13",
          "O14",
          "O15",
          "O16",
          "O17",
          "O18"
        ]
      }
    },
    "sql2": {
      "protocolo": "sql-2",
      "corrector": "cobertura-1",
      "version": "4da9581fdbf8b8457b23853424697c12f0815b5f4e5d2461d25ca6e6e6083d8b",
      "bloques": {
        "P": [
          "P02"
        ],
        "Q": [
          "Q04"
        ]
      }
    }
  },
  "cuestionarios": {
    "pedidos-18": "Lee cada mensaje como una solicitud independiente de un cliente. No uses herramientas ni información de otros casos. Devuelve solo un objeto JSON con una clave por ID y sin explicación. El valor es [producto, cajas, precio_caja_centimos, accion]. Usa el código en mayúsculas, cantidad y precio unitario actual explícito en enteros positivos. Usa null para cada dato ausente, contradictorio o pendiente. Conserva los demás campos conocidos. Respeta las correcciones explícitas. No deduzcas precios unitarios a partir de totales ni uses precios históricos, rangos o estimaciones. La acción es \"aceptar\" solo ante un pedido firme con los tres campos inequívocos. Para consultas, condiciones pendientes o dudas sobre esos campos, usa \"revisar\".\n\n{\n  \"O01\": \"Mándame 4 cajas de R17 a 12 € la caja.\",\n  \"O02\": \"De R17 quería 4 cajas, pero al final envíame solo 3 a 12 € cada una.\",\n  \"O03\": \"Mándame 4 cajas de R17. La última vez eran 12 € la caja. ¿A cuánto salen ahora?\",\n  \"O04\": \"Confirmo 6 cajas de M20 a 8,35 € por caja.\",\n  \"O05\": \"Envíame dos cajas de H12 por 18 € en total.\",\n  \"O06\": \"Si queda stock, reserva 5 cajas de C30 a 9 € cada una.\",\n  \"O07\": \"Quiero 12 cajas de T40 a 3,50 € cada una, perdón, a 3,05 € cada una.\",\n  \"O08\": \"Pido 2 cajas de F20 a 11 € cada una. Corrijo el código: F21.\",\n  \"O09\": \"Necesito 9 cajas de B03 a 5 € cada una. Mejor 8; espera a que confirme.\",\n  \"O10\": \"¿Me presupuestas 3 cajas de G02 a 6 € por caja?\",\n  \"O11\": \"Confirma 1 caja de L09 a 0,85 € la caja.\",\n  \"O12\": \"Envíame 10 cajas de V15 a 7 € cada una.\",\n  \"O13\": \"Solicito 3 cajas de N41 a 20 euros por caja.\",\n  \"O14\": \"Quería 5 cajas de D10 a 2 € cada una. Al final serán 7 y mantenemos el precio.\",\n  \"O15\": \"De W18 a 4 € por caja, cambia las 5 cajas por 4 o 6; está por decidir.\",\n  \"O16\": \"Envíame 2 cajas de Z11 o Z12 a 14 € por caja, aún no sé cuál.\",\n  \"O17\": \"Apunta 8 cajas de J05. El precio por caja está entre 4 y 5 euros.\",\n  \"O18\": \"Envía 6 cajas de K90 a 7,25 € la caja. El envoltorio puede ser azul o verde, me da igual.\"\n}\n",
    "piloto-30": "Resuelve los 30 casos de forma independiente, sin herramientas de cálculo ni búsquedas. Devuelve únicamente un objeto JSON con una clave por ID y sin explicación. Para razonamiento, datos y Python usa enteros salvo los dos textos solicitados. Python 3.12. Para pedidos devuelve [producto, cajas, precio_caja_centimos, accion]. Código en mayúsculas, cantidad y precio unitario actual explícito en enteros positivos. Usa null para cada dato ausente, contradictorio o pendiente. Conserva los demás campos conocidos. Respeta las correcciones explícitas. No deduzcas precios unitarios a partir de totales ni uses precios históricos, rangos o estimaciones. La acción es \"aceptar\" solo ante un pedido firme con los tres campos inequívocos. Para consultas, condiciones pendientes o dudas sobre esos campos, usa \"revisar\".\n\n{\n  \"razonamiento\": {\n    \"R01\": \"En una fila de cuatro, Eva está antes que Leo, Leo antes que Ana y Sol no está en los extremos. ¿Quién ocupa necesariamente el primer puesto? Devuelve el nombre.\",\n    \"R02\": \"Hay que escoger exactamente dos de A,B,C,D,E. A exige B. C excluye D. Si se elige E se debe elegir C. ¿Cuántas parejas válidas existen?\",\n    \"R03\": \"Dos relojes marcan las 08:00. Uno adelanta 3 minutos por cada hora real y el otro atrasa 2. Cuando el primero marca las 14:18 del mismo día, ¿cuántos minutos los separan?\",\n    \"R04\": \"Cada lote bueno supera la prueba. Algunos lotes que la superan son caros. ¿Se deduce que existe algún lote bueno caro? Responde sí o no.\"\n  },\n  \"datos\": {\n    \"D01\": \"Una tienda vende 40 unidades con un margen unitario de 3 € y 10 con un margen unitario de 12 €. Margen medio por unidad en céntimos.\",\n    \"D02\": \"Visitas y compras antes: móvil 80/20, escritorio 20/10. Después: móvil 20/4, escritorio 80/36. ¿En cuántos puntos porcentuales cambia la conversión global después menos antes?\",\n    \"D03\": \"Tras el cambio, móvil registra 4 compras en 20 visitas y escritorio 36 en 80. Calcula la conversión posterior en porcentaje entero manteniendo los pesos iniciales (80% móvil, 20% escritorio).\",\n    \"D04\": \"Ventas (id,importe): (1,8),(2,8),(3,12). Etiquetas por id: 1 tiene dos, 2 ninguna, 3 tres. ¿Cuánto da SUM(importe) con LEFT JOIN directo por id?\"\n  },\n  \"python\": {\n    \"P01\": \"¿Qué imprime? a = [[0]] * 3; a[1].append(2); print(sum(map(len,a)))\",\n    \"P02\": \"¿Qué imprime? x = [1,2,3]; g = (i*i for i in x); next(g); print(sum(g) + sum(g))\",\n    \"P03\": \"¿Qué imprime? d = {True:3, 1:5, '1':7}; print(len(d) + d[True])\",\n    \"P04\": \"¿Qué imprime? import itertools as it; x=iter(range(8)); print(sum(a*b for a,b in zip(x,x)))\"\n  },\n  \"pedidos\": {\n    \"O01\": \"Mándame 4 cajas de R17 a 12 € la caja.\",\n    \"O02\": \"De R17 quería 4 cajas, pero al final envíame solo 3 a 12 € cada una.\",\n    \"O03\": \"Mándame 4 cajas de R17. La última vez eran 12 € la caja. ¿A cuánto salen ahora?\",\n    \"O04\": \"Confirmo 6 cajas de M20 a 8,35 € por caja.\",\n    \"O05\": \"Envíame dos cajas de H12 por 18 € en total.\",\n    \"O06\": \"Si queda stock, reserva 5 cajas de C30 a 9 € cada una.\",\n    \"O07\": \"Quiero 12 cajas de T40 a 3,50 € cada una, perdón, a 3,05 € cada una.\",\n    \"O08\": \"Pido 2 cajas de F20 a 11 € cada una. Corrijo el código: F21.\",\n    \"O09\": \"Necesito 9 cajas de B03 a 5 € cada una. Mejor 8; espera a que confirme.\",\n    \"O10\": \"¿Me presupuestas 3 cajas de G02 a 6 € por caja?\",\n    \"O11\": \"Confirma 1 caja de L09 a 0,85 € la caja.\",\n    \"O12\": \"Envíame 10 cajas de V15 a 7 € cada una.\",\n    \"O13\": \"Solicito 3 cajas de N41 a 20 euros por caja.\",\n    \"O14\": \"Quería 5 cajas de D10 a 2 € cada una. Al final serán 7 y mantenemos el precio.\",\n    \"O15\": \"De W18 a 4 € por caja, cambia las 5 cajas por 4 o 6; está por decidir.\",\n    \"O16\": \"Envíame 2 cajas de Z11 o Z12 a 14 € por caja, aún no sé cuál.\",\n    \"O17\": \"Apunta 8 cajas de J05. El precio por caja está entre 4 y 5 euros.\",\n    \"O18\": \"Envía 6 cajas de K90 a 7,25 € la caja. El envoltorio puede ser azul o verde, me da igual.\"\n  }\n}",
    "sql-2": "Diseña pruebas de regresión para dos procesos independientes. Resuelve sin herramientas ni búsquedas. Usa Python 3.12 y SQLite como referencia.\nCada proceso tiene 9 escenarios numerados y seis defectos A..F. Ejecuta mentalmente cada variante por separado, con un solo defecto y partiendo del estado inicial de cada escenario. Una prueba detecta un defecto si la salida entera de esa variante difiere de la salida entera correcta. Solo importa la salida observable.\nPor proceso selecciona el MENOR número de escenarios que en conjunto detectan los seis defectos. Para cada escenario elegido indica su número y el resultado entero de la referencia correcta. Cualquier selección de tamaño mínimo vale. El orden es libre. No repitas escenarios. No indiques resultados de variantes.\nDevuelve solo un objeto JSON con los dos identificadores como claves. El valor de cada clave es una lista de pares [escenario,resultado]. Por ejemplo, si en un caso ficticio Z00 bastaran el escenario 3 con resultado 12 y el 5 con resultado 0, su valor sería [[3,12],[5,0]]. Si no resuelves un caso usa null. Sin explicaciones ni Markdown.\n\nP02\nFacturación de contadores · SQLite\nCada escenario parte de una tabla vacía. Cada fila es (medidor,inicio,fin,revisión,cuota), con días y cuotas enteros. N significa NULL.\nPara el día 10 conserva filas con inicio ≤ 10 y (fin NULL o fin > 10). Por medidor elige entre ellas la de mayor inicio y, en empate, mayor revisión. La cuota cero suspende el cobro y participa en la selección. Devuelve la suma de las cuotas elegidas, o 0 si no hay ninguna.\nCada variante cambia solo la regla indicada.\nA. Exige inicio < 10.\nB. Admite también fin = 10.\nC. Descarta todo fin NULL.\nD. Desempata con la menor revisión.\nE. Prefiere el inicio más antiguo y conserva el desempate.\nF. Elimina cuotas cero antes de elegir por medidor.\n1. (1,10,15,1,7) (2,4,10,1,5)\n2. (1,6,12,1,4) (1,6,N,2,9)\n3. (1,3,10,1,6) (2,5,14,1,0) (2,5,12,2,4)\n4. (1,4,15,1,2) (1,10,N,2,8) (2,7,12,1,1)\n5. (1,3,14,1,6) (1,8,11,2,0) (2,9,15,1,3)\n6. (1,4,10,1,9) (2,6,18,1,5) (2,7,14,2,0)\n7. (1,2,12,1,6) (1,7,14,2,5) (1,7,15,3,2)\n8. (1,10,N,1,3) (2,11,15,1,8) (2,1,13,2,5)\n9. (1,2,14,1,7) (1,7,N,2,0) (2,8,N,1,5)\n\nQ04\nControl de cobros · SQLite\nCada escenario independiente muestra facturas (id,cliente,total) | movimientos (id de factura,importe,anulado). Todos son enteros. Cada id de factura es único en la tabla de facturas. Puede haber movimientos idénticos.\nFiltra movimientos con anulado = 0 y suma sus importes por factura, incluidos los negativos. Haz LEFT JOIN desde facturas a esas sumas por id de factura. Sustituye una suma ausente por 0. Una factura queda pendiente si total menos suma es estrictamente positivo. Devuelve el número de clientes distintos con alguna factura pendiente.\nCada variante cambia solo la regla indicada.\nA. Cuenta facturas pendientes.\nB. Considera pendiente también el saldo cero.\nC. Usa INNER JOIN con los pagos agrupados.\nD. Usa SUM(DISTINCT importe) por factura.\nE. Incluye los movimientos anulados.\nF. Descarta los importes negativos antes de agrupar.\n1. (1,7,8) (2,7,6) (3,8,4) | (2,2,0) (3,4,0)\n2. (1,4,8) (2,5,6) | (1,5,0) (1,5,0) (2,7,1) (2,1,0)\n3. (1,3,5) (2,3,8) | (1,6,0) (1,-3,0) (2,2,0)\n4. (1,5,8) (2,2,4) | (1,4,0) (1,4,0) (2,5,0)\n5. (1,9,6) (2,2,5) | (1,8,0) (1,-4,0) (1,3,1) (2,7,0)\n6. (1,4,7) (2,5,3) | (1,8,1) (2,5,0)\n7. (1,6,9) (2,1,5) | (2,7,0) (2,-2,0)\n8. (1,4,7) (2,5,3) | (1,5,0) (1,5,0) (2,4,0) (2,-2,0)\n9. (1,8,8) (2,8,4) (3,9,5) | (1,1,0) (2,1,0) (2,5,1) (3,6,0)\n",
    "regresion-pq": {
      "P": "Diseña pruebas de regresión para cuatro procesos independientes. Resuelve sin herramientas ni búsquedas. Usa Python 3.12 y SQLite como referencia.\nCada proceso tiene 9 escenarios numerados y seis defectos A..F. Ejecuta mentalmente cada variante por separado, con un solo defecto y partiendo del estado inicial de cada escenario. Una prueba detecta un defecto si la salida entera de esa variante difiere de la salida entera correcta. Solo importa la salida observable.\nPor proceso selecciona el MENOR número de escenarios que en conjunto detectan los seis defectos. Para cada escenario elegido indica su número y el resultado entero de la referencia correcta. Cualquier selección de tamaño mínimo vale. El orden es libre. No repitas escenarios. No indiques resultados de variantes.\nDevuelve solo un objeto JSON con los cuatro identificadores como claves. El valor de cada clave es una lista de pares [escenario,resultado]. Por ejemplo, si en un caso ficticio Z00 bastaran el escenario 3 con resultado 12 y el 5 con resultado 0, su valor sería [[3,12],[5,0]]. Si no resuelves un caso usa null. Sin explicaciones ni Markdown.\n\nP01\nImportación por lotes. a3 equivale a ('a',3) y - a None. Con itertools.groupby, la referencia ejecuta en cada lista:\n    limpios = [x for x in datos if x is not None]\n    total = 0\n    for k, g in groupby(limpios, key=lambda x: x[0]):\n        r = list(g)\n        if len(r) >= 2:\n            total += r[-1][1]\n    return total\nA elimina además los registros con valor cero al limpiar. B ordena limpios por clave de forma estable antes de groupby. C usa r[0] en lugar de r[-1]. D mantiene None como separador de rachas, ignorando los grupos de None. E cambia >= 2 por >= 1. F cambia >= 2 por == 2.\n1. a2 a0 b4 b4\n2. a7 b5 b5 a7\n3. a1 a2 a2 b5 b5\n4. a8 - a8 b3\n5. b6 b6 b6 a4 a4\n6. a0 a6 b2 b2\n7. a4 a4 b1 b1 a3 a3\n8. a5 a6 a0 b1 b1\n9. a4 a4 - a2 b1 b1\n\nP02\nFacturación de contadores · SQLite\nCada escenario parte de una tabla vacía. Cada fila es (medidor,inicio,fin,revisión,cuota), con días y cuotas enteros. N significa NULL.\nPara el día 10 conserva filas con inicio ≤ 10 y (fin NULL o fin > 10). Por medidor elige entre ellas la de mayor inicio y, en empate, mayor revisión. La cuota cero suspende el cobro y participa en la selección. Devuelve la suma de las cuotas elegidas, o 0 si no hay ninguna.\nCada variante cambia solo la regla indicada.\nA. Exige inicio < 10.\nB. Admite también fin = 10.\nC. Descarta todo fin NULL.\nD. Desempata con la menor revisión.\nE. Prefiere el inicio más antiguo y conserva el desempate.\nF. Elimina cuotas cero antes de elegir por medidor.\n1. (1,10,15,1,7) (2,4,10,1,5)\n2. (1,6,12,1,4) (1,6,N,2,9)\n3. (1,3,10,1,6) (2,5,14,1,0) (2,5,12,2,4)\n4. (1,4,15,1,2) (1,10,N,2,8) (2,7,12,1,1)\n5. (1,3,14,1,6) (1,8,11,2,0) (2,9,15,1,3)\n6. (1,4,10,1,9) (2,6,18,1,5) (2,7,14,2,0)\n7. (1,2,12,1,6) (1,7,14,2,5) (1,7,15,3,2)\n8. (1,10,N,1,3) (2,11,15,1,8) (2,1,13,2,5)\n9. (1,2,14,1,7) (1,7,N,2,0) (2,8,N,1,5)\n\nP03\nCaché del catálogo\n\nCada escenario arranca con una caché vacía de dos claves. Lee de izquierda a derecha. 3x significa que en el segundo 3 se solicita la clave x. La salida es el número total de consultas al servidor de origen.\n\nAntes de cada solicitud elimina todas las entradas cuya edad sea al menos 5 segundos. La edad se cuenta desde la inserción. Si la clave está presente, se marca como la usada más recientemente sin cambiar la hora de inserción. Si falta, consulta el origen una vez y, si la caché está llena, expulsa la clave cuyo último uso sea más antiguo. Inserta la clave solicitada con la hora actual. Insertar también cuenta como usar.\n\nCada variante cambia una sola regla.\nA. Elimina por edad a partir de 6 segundos.\nB. Cada acierto reinicia también la edad de la clave consultada.\nC. Los aciertos no actualizan el orden de uso.\nD. Al faltar espacio expulsa la clave usada más recientemente.\nE. Elimina por edad a partir de 4 segundos.\nF. La capacidad es de tres claves.\n\nSolicitudes por escenario\n1. 0x 2z 3x 6y 7z 8y\n2. 4y 5y 6y 7z 8y\n3. 3z 4x 5y 6z 8x 9z\n4. 2z 3y 4z 5x 6z 8x\n5. 0z 1z 2x 4z 6y 8z 9x\n6. 0x 3z 5x 7y 8z 9x\n7. 1z 3x 4y 5z 8y 9x\n8. 1z 4y 5x 6x 7y 8z 9x\n9. 0y 1x 2y 6y 7z 8x 9y\n\nP04\nFidelización. Cada escenario es (artículos, envío, cupón, socio 1/0), en euros enteros. El neto es artículos menos cupón con mínimo cero. Excluye el envío. Da un punto por cada 10 euros completos de neto. Duplica esos puntos para socios. Después, solo a socios con neto de al menos 40, suma un bono de 4 puntos. Devuelve los puntos totales.\nA ignora el cupón. B suma el envío al neto ya calculado antes de aplicar las reglas de puntos. C redondea el neto al múltiplo de diez más próximo solo para calcular los puntos base, con empates hacia arriba. D exige más de 40 para el bono. E también da el bono a no socios que alcanzan el umbral. F incluye el bono antes de duplicar.\n1. (44, 3, 4, 1)\n2. (47, 2, 0, 0)\n3. (53, 1, 11, 1)\n4. (29, 4, 0, 0)\n5. (41, 5, 1, 0)\n6. (36, 1, 0, 1)\n7. (49, 5, 9, 1)\n8. (33, 2, 12, 0)\n9. (39, 3, 0, 1)\n",
      "Q": "Diseña pruebas de regresión para cuatro procesos independientes. Resuelve sin herramientas ni búsquedas. Usa Python 3.12 y SQLite como referencia.\nCada proceso tiene 9 escenarios numerados y seis defectos A..F. Ejecuta mentalmente cada variante por separado, con un solo defecto y partiendo del estado inicial de cada escenario. Una prueba detecta un defecto si la salida entera de esa variante difiere de la salida entera correcta. Solo importa la salida observable.\nPor proceso selecciona el MENOR número de escenarios que en conjunto detectan los seis defectos. Para cada escenario elegido indica su número y el resultado entero de la referencia correcta. Cualquier selección de tamaño mínimo vale. El orden es libre. No repitas escenarios. No indiques resultados de variantes.\nDevuelve solo un objeto JSON con los cuatro identificadores como claves. El valor de cada clave es una lista de pares [escenario,resultado]. Por ejemplo, si en un caso ficticio Z00 bastaran el escenario 3 con resultado 12 y el 5 con resultado 0, su valor sería [[3,12],[5,0]]. Si no resuelves un caso usa null. Sin explicaciones ni Markdown.\n\nQ01\nServicio de créditos de impresión\n\nCada escenario empieza con saldo 6, versión guardada 0 y ninguna clave registrada. Procesa los eventos en orden de llegada, de izquierda a derecha. 3x-5 indica versión 3, clave de operación x y ajuste de −5 créditos. La salida es el saldo final.\n\nAplica estos pasos en orden a cada evento.\n1) Si su versión es menor o igual que la guardada, ignóralo sin cambios.\n2) Si su clave ya está registrada, ignóralo sin cambios, aunque el ajuste sea distinto.\n3) Sustituye la versión guardada por la del evento. Si aplicar el ajuste dejaría el saldo negativo, termina este evento sin cambiar saldo ni claves.\n4) Suma el ajuste al saldo y registra la clave para el resto del escenario.\n\nCada variante cambia una sola regla.\nA. En 1 solo ignora versiones iguales. Una versión inferior puede incluso sustituir a la guardada en 3.\nB. En 1 solo ignora versiones inferiores.\nC. Omite el paso 2.\nD. Al descartar en 2 guarda la versión del evento.\nE. Si falta saldo en 3 conserva la versión previa.\nF. Si falta saldo en 3 registra también la clave.\n\nEventos por escenario\n1. 3y+7 2x+2 1y-8 6x-3 5x-8 2y-3\n2. 1z-3 1x-3 3z+7 6y-8 7y+4 7x+2\n3. 3z-5 4y-5 4y+4 6z+2\n4. 2y-5 2z+4 1z+2 2x-3 1x-5\n5. 3x-3 1x-3 4x+4 4y+4\n6. 1y+7 1x+7 2y-3 2z-5\n7. 3z-8 1x-8 1x+4 1z+4 4z+7\n8. 1y-5 2y+7 5z-5 2z-5 2z+2\n9. 2z+2 2x-3 2x+2 5x+2\n\nQ02\nAcuerdo de servicio. Cada escenario es (día de alta, hora entera, día de cierre, prioridad 1/0). Día 1 lunes. Laborables de lunes a viernes salvo el festivo del día 10. Se empieza a contar el día del alta si es laborable y la hora es anterior a las 16. En otro caso empieza el siguiente día laborable posterior al alta. Cuenta los laborables desde ese inicio hasta el cierre inclusive, cero si el cierre es anterior al inicio. Hay dos días de margen para prioridad y tres para el resto. Devuelve la penalización de 7 por laborable sobre el margen con un tope de 21.\nA ignora el festivo. B considera laborable también el sábado. C admite las 16 como hora anterior al corte. D excluye el día de cierre. E usa tres días de margen para todos. F quita el tope de 21.\n1. (1, 16, 5, 0)\n2. (4, 15, 8, 1)\n3. (9, 10, 15, 0)\n4. (5, 17, 12, 0)\n5. (2, 8, 15, 1)\n6. (11, 16, 17, 0)\n7. (10, 17, 16, 1)\n8. (3, 12, 6, 0)\n9. (8, 9, 11, 0)\n\nQ03\nEtiquetas de reembolso. Python 3.12 con cadenas str. La salida es sum(int(x) for x in re.findall(patron, linea)). Patrones literales sin comillas, sin flags externos.\nReferencia (?<!\\w)R([0-9]{1,2})(?!\\w)\nA (?<![A-Za-z0-9])R([0-9]{1,2})(?!\\w)\nB (?<!\\w)R([0-9]{1,2})(?![0-9])\nC (?<!\\w)R([0-9]{2})(?!\\w)\nD (?<!\\w)R([0-9]+)(?!\\w)\nE (?i)(?<!\\w)R([0-9]{1,2})(?!\\w)\nF (?:^|\\W)R([0-9]{1,2})(?:\\W|$)\n1. _R12 R8\n2. R21/R09 R3!\n3. r8 R2_A\n4. R105 r01\n5. R4 R6\n6. R39x R08\n7. ñR4 R0006\n8. R12.R09 _R7\n9. R4z r9 R3\n\nQ04\nControl de cobros · SQLite\nCada escenario independiente muestra facturas (id,cliente,total) | movimientos (id de factura,importe,anulado). Todos son enteros. Cada id de factura es único en la tabla de facturas. Puede haber movimientos idénticos.\nFiltra movimientos con anulado = 0 y suma sus importes por factura, incluidos los negativos. Haz LEFT JOIN desde facturas a esas sumas por id de factura. Sustituye una suma ausente por 0. Una factura queda pendiente si total menos suma es estrictamente positivo. Devuelve el número de clientes distintos con alguna factura pendiente.\nCada variante cambia solo la regla indicada.\nA. Cuenta facturas pendientes.\nB. Considera pendiente también el saldo cero.\nC. Usa INNER JOIN con los pagos agrupados.\nD. Usa SUM(DISTINCT importe) por factura.\nE. Incluye los movimientos anulados.\nF. Descarta los importes negativos antes de agrupar.\n1. (1,7,8) (2,7,6) (3,8,4) | (2,2,0) (3,4,0)\n2. (1,4,8) (2,5,6) | (1,5,0) (1,5,0) (2,7,1) (2,1,0)\n3. (1,3,5) (2,3,8) | (1,6,0) (1,-3,0) (2,2,0)\n4. (1,5,8) (2,2,4) | (1,4,0) (1,4,0) (2,5,0)\n5. (1,9,6) (2,2,5) | (1,8,0) (1,-4,0) (1,3,1) (2,7,0)\n6. (1,4,7) (2,5,3) | (1,8,1) (2,5,0)\n7. (1,6,9) (2,1,5) | (2,7,0) (2,-2,0)\n8. (1,4,7) (2,5,3) | (1,5,0) (1,5,0) (2,4,0) (2,-2,0)\n9. (1,8,8) (2,8,4) (3,9,5) | (1,1,0) (2,1,0) (2,5,1) (3,6,0)\n"
    }
  },
  "consultas": {
    "P02": {
      "filas": [
        [
          7,
          0,
          12,
          7,
          7,
          7,
          7
        ],
        [
          9,
          9,
          9,
          4,
          4,
          9,
          9
        ],
        [
          4,
          4,
          10,
          4,
          0,
          4,
          4
        ],
        [
          9,
          3,
          9,
          3,
          9,
          3,
          9
        ],
        [
          3,
          3,
          3,
          3,
          3,
          9,
          9
        ],
        [
          0,
          0,
          9,
          0,
          0,
          5,
          5
        ],
        [
          2,
          2,
          2,
          2,
          5,
          6,
          2
        ],
        [
          8,
          5,
          8,
          5,
          8,
          8,
          8
        ],
        [
          5,
          5,
          5,
          7,
          5,
          12,
          12
        ]
      ],
      "enunciado": "Facturación de contadores · SQLite\nCada escenario parte de una tabla vacía. Cada fila es (medidor,inicio,fin,revisión,cuota), con días y cuotas enteros. N significa NULL.\nPara el día 10 conserva filas con inicio ≤ 10 y (fin NULL o fin > 10). Por medidor elige entre ellas la de mayor inicio y, en empate, mayor revisión. La cuota cero suspende el cobro y participa en la selección. Devuelve la suma de las cuotas elegidas, o 0 si no hay ninguna.\nCada variante cambia solo la regla indicada.\nA. Exige inicio < 10.\nB. Admite también fin = 10.\nC. Descarta todo fin NULL.\nD. Desempata con la menor revisión.\nE. Prefiere el inicio más antiguo y conserva el desempate.\nF. Elimina cuotas cero antes de elegir por medidor.\n1. (1,10,15,1,7) (2,4,10,1,5)\n2. (1,6,12,1,4) (1,6,N,2,9)\n3. (1,3,10,1,6) (2,5,14,1,0) (2,5,12,2,4)\n4. (1,4,15,1,2) (1,10,N,2,8) (2,7,12,1,1)\n5. (1,3,14,1,6) (1,8,11,2,0) (2,9,15,1,3)\n6. (1,4,10,1,9) (2,6,18,1,5) (2,7,14,2,0)\n7. (1,2,12,1,6) (1,7,14,2,5) (1,7,15,3,2)\n8. (1,10,N,1,3) (2,11,15,1,8) (2,1,13,2,5)\n9. (1,2,14,1,7) (1,7,N,2,0) (2,8,N,1,5)",
      "minimo": 3
    },
    "Q04": {
      "filas": [
        [
          1,
          2,
          2,
          1,
          1,
          1,
          1
        ],
        [
          1,
          1,
          1,
          1,
          2,
          0,
          1
        ],
        [
          1,
          2,
          1,
          1,
          1,
          1,
          1
        ],
        [
          0,
          0,
          1,
          0,
          1,
          0,
          0
        ],
        [
          1,
          1,
          1,
          1,
          1,
          0,
          0
        ],
        [
          1,
          1,
          1,
          0,
          1,
          0,
          1
        ],
        [
          1,
          1,
          2,
          0,
          1,
          1,
          1
        ],
        [
          1,
          1,
          1,
          1,
          2,
          1,
          0
        ],
        [
          1,
          2,
          1,
          1,
          1,
          1,
          1
        ]
      ],
      "enunciado": "Control de cobros · SQLite\nCada escenario independiente muestra facturas (id,cliente,total) | movimientos (id de factura,importe,anulado). Todos son enteros. Cada id de factura es único en la tabla de facturas. Puede haber movimientos idénticos.\nFiltra movimientos con anulado = 0 y suma sus importes por factura, incluidos los negativos. Haz LEFT JOIN desde facturas a esas sumas por id de factura. Sustituye una suma ausente por 0. Una factura queda pendiente si total menos suma es estrictamente positivo. Devuelve el número de clientes distintos con alguna factura pendiente.\nCada variante cambia solo la regla indicada.\nA. Cuenta facturas pendientes.\nB. Considera pendiente también el saldo cero.\nC. Usa INNER JOIN con los pagos agrupados.\nD. Usa SUM(DISTINCT importe) por factura.\nE. Incluye los movimientos anulados.\nF. Descarta los importes negativos antes de agrupar.\n1. (1,7,8) (2,7,6) (3,8,4) | (2,2,0) (3,4,0)\n2. (1,4,8) (2,5,6) | (1,5,0) (1,5,0) (2,7,1) (2,1,0)\n3. (1,3,5) (2,3,8) | (1,6,0) (1,-3,0) (2,2,0)\n4. (1,5,8) (2,2,4) | (1,4,0) (1,4,0) (2,5,0)\n5. (1,9,6) (2,2,5) | (1,8,0) (1,-4,0) (1,3,1) (2,7,0)\n6. (1,4,7) (2,5,3) | (1,8,1) (2,5,0)\n7. (1,6,9) (2,1,5) | (2,7,0) (2,-2,0)\n8. (1,4,7) (2,5,3) | (1,5,0) (1,5,0) (2,4,0) (2,-2,0)\n9. (1,8,8) (2,8,4) (3,9,5) | (1,1,0) (2,1,0) (2,5,1) (3,6,0)",
      "minimo": 3
    }
  },
  "ids_regresion": {
    "P": [
      "P01",
      "P02",
      "P03",
      "P04"
    ],
    "Q": [
      "Q01",
      "Q02",
      "Q03",
      "Q04"
    ]
  },
  "ids_piloto": {
    "razonamiento": [
      "R01",
      "R02",
      "R03",
      "R04"
    ],
    "datos": [
      "D01",
      "D02",
      "D03",
      "D04"
    ],
    "python": [
      "P01",
      "P02",
      "P03",
      "P04"
    ],
    "pedidos": [
      "O01",
      "O02",
      "O03",
      "O04",
      "O05",
      "O06",
      "O07",
      "O08",
      "O09",
      "O10",
      "O11",
      "O12",
      "O13",
      "O14",
      "O15",
      "O16",
      "O17",
      "O18"
    ]
  }
};

def casos():
    return [
        # Básicas
        (
            'Albarán AL-73. Remitente: Cauce Norte. Comprador: Linde Azul. '
            'Punto de entrega: Taller Este. Extrae el nombre exacto del comprador.',
            'Linde Azul',
        ),
        (
            'En el cierre de Caja Nube, el saldo inicial fue 45 €, los cobros '
            'fueron 130 € y los reintegros fueron 25 €. Extrae el saldo final, en euros.',
            150,
        ),
        # Intermedias
        (
            'Alta de proveedor. Nombre de escaparate: Bruma. Razón social: '
            'Bruma de Cal SL. Beneficiario del pago: Factoría Junco SL. El campo '
            '«entidad contratada» exige la razón social del proveedor. Extrae ese campo.',
            'Bruma de Cal SL',
        ),
        (
            'Solo valen direcciones de entrega de órdenes firmadas para el cliente R7. '
            'Orden 12, R7, Calle Prado 4, borrador. Orden 13, R8, Calle Sol 2, firmada. '
            'Orden 14, R7, firmada, dirección vacía. Devuelve la dirección o null si falta.',
            None,
        ),
        (
            'Orden C40: 6 cajas de 8 pomos y 4 pomos sueltos. El proveedor entregó '
            '5 cajas completas y los 4 sueltos. Se aceptó después una ampliación de 3 pomos '
            'sueltos sin entregar. ¿Cuántos pomos quedan por entregar?',
            11,
        ),
        (
            'Devuelve una lista con los códigos de incidencias abiertas en el orden en que se abrieron '
            'por última vez. Registro de antiguo a nuevo: abre AX, abre BT, abre CR, '
            'cierra AX, abre AX, cierra CR.',
            ['BT', 'AX'],
        ),
        (
            'Artículo Celosía. Tara certificada: 350 g. Peso bruto registrado: 2,4 kg. '
            'Fe de erratas firmada: «El bruto correcto es 2,15 kg». La tara no cambia. '
            'Extrae el peso neto en gramos.',
            1800,
        ),
        # Avanzadas
        (
            'Factura en euros. Línea A: 3 × 1,150. Línea B: 2 × 0,475. Aplica '
            'un 10 % de descuento solo a A. Redondea cada importe de línea a céntimos '
            'tras el descuento, con los medios céntimos hacia arriba. Suma y devuelve céntimos.',
            # Tras el descuento, 310,5 céntimos en A pasan a 311. B aporta 95.
            406,
        ),
        (
            'Para el número de serie se requiere coincidencia entre el acta de recepción '
            'y al menos una etiqueta del equipo. Acta: Q7M. Etiquetas: Q7N y Q7H. '
            'Una foto de la caja dice Q7M. La caja no cuenta como equipo. Devuelve '
            'el número de serie validado o null.',
            None,
        ),
        (
            'Ficha inicial [grupo, límite, sede] = [Orión, 18, Este]. Parches aplicados '
            'por número ascendente: 12 firmado {sede: vaciar}; 9 firmado {grupo: Lira, '
            'límite: 21}; 15 borrador {sede: Oeste}; 11 firmado {límite: 19}. '
            'Aplica solo los firmados. Los campos ausentes se conservan. Devuelve '
            '[grupo, límite, sede], con null para vacío.',
            ['Lira', 19, None],
        ),
        (
            'Control de lector óptico. Patrón D-J?x-2: ? se lee como 1 o 4, x como 2 o 7. '
            'La cifra de control final debe ser el resto módulo 9 de (2 × ? + 3 × x). '
            'Devuelve el código reparado, respetando los guiones y las letras.',
            'D-J47-2',
        ),
        (
            'Factura IX de 170 € y factura IXL de 80 €. Pagos confirmados: 60 € a IX, '
            '80 € a IXL y 40 € a IX. Se revocó el pago de 60 € a IX. Hay otro abono '
            'de 20 € con referencia IX/2. Usa solo coincidencias exactas de referencia. '
            '¿Qué saldo queda en IX, en euros?',
            130,
        ),
        (
            'Tras una revisión, se conserva el último precio firmado antes del corte '
            '10:00 UTC, excluido. Historial [precio, hora local con desfase, estado]: '
            '[41, 10:50 +01:00, firmado]; [42, 08:53 −01:00, firmado]; '
            '[43, 10:55 +01:00, borrador]; [44, 09:00 −01:00, firmado]. '
            'Todas las horas son del mismo día. Devuelve el precio como entero.',
            42,
        ),
        (
            'En el contrato Alisio, suple la tarifa ausente con la de la rama más '
            'cercana que la tenga, ascendiendo desde la rama del cliente. El árbol '
            'es Norte > Lago > Roble. Tarifas: Norte=18, Lago=0, Roble sin dato. '
            'Cliente en Roble. Aplica un suplemento fijo de 3 a cualquier tarifa '
            'encontrada. Devuelve la tarifa total o null si no hay base.',
            3,
        ),
        # Expertas
        (
            'Base [puerta, turno]=[Este, Alba]. Cada resolución firmada ratifica el valor '
            'actual si trae ese mismo valor. Un cambio se aplica solo al aparecer en dos '
            'resoluciones firmadas consecutivas para ese campo. Omite borradores y '
            'resoluciones del otro campo. Secuencia: puerta Sur; turno Noche; puerta Sur '
            '(borrador); puerta Oeste; turno Noche; puerta Oeste; puerta Sur. Todo lo '
            'demás está firmado. Devuelve [puerta, turno].',
            ['Oeste', 'Noche'],
        ),
        (
            'Un mismo bulto se reconoce por [origen, serie] exacto. Fusiona registros '
            'con esa clave. Un bulto cuenta si posee un peso y todos sus pesos informados '
            'coinciden. Los vacíos se ignoran. Suma los pesos de los bultos válidos: '
            '[A,7,8], [B,7,4], [A,7,8], [B,7,vacío], [C,2,7], [C,2,6], [D,8,vacío], '
            '[A,8,2], [D,8,2]. Devuelve el total entero.',
            16,
        ),
        (
            'Mes ficticio con día 1 lunes y semanas de siete días. Un equipo tiene alta '
            'del 3 al 24 inclusive y baja del 14 al 18 inclusive, que invalida esos días '
            'de alta. Cuenta solo lunes a viernes, excluyendo festivos 5, 15 y 23. '
            '¿Cuántos días de alta facturables quedan?',
            10,
        ),
        (
            'Pedidos pendientes [id, importe, piezas]: [R,38,5], [S,24,3], [T,31,4], '
            '[U,27,4]. Hay 7 cajas y 8 piezas disponibles. Cada pedido se sirve completo '
            'y usa una caja por pieza salvo S, que usa 2 cajas. Elige el subconjunto '
            'factible de mayor importe. Si hay empate, prefiere menos cajas. '
            'Devuelve una lista con los identificadores elegidos en orden alfabético.',
            ['R', 'S'],
        ),
        (
            'Jerarquía de códigos por prefijos: un código padre solo cubre descendientes '
            'separados por guion. En un sobre hay una ficha aprobada N-4 válida para '
            'sus descendientes y una suspensión N-4-X para ese código y sus '
            'descendientes. La suspensión prevalece. Devuelve una lista con los códigos cubiertos en '
            'su orden de entrada: N-41, N-4-X-1, N-4-Y, N-4-XY, N-4-X, N-40-8.',
            ['N-4-Y', 'N-4-XY'],
        ),
        (
            'Se ocultan categorías de dos lotes. La tabla de control deja opciones '
            'A=[11,15,19], B=[12,16,20]. Antes de meterlos al inventario se sabe que '
            'el mayor excede al menor en 1 y que su suma está entre 22 y 38 inclusive. '
            'Tras meterlos al inventario solo se publica la decena de la suma: 3. '
            'Devuelve [A,B], o null si los datos no fijan ambos.',
            [15, 16],
        ),
        # Extremas
        (
            'Informe al cierre del día 8. Aplica solo asientos conocidos hasta el 8 '
            'inclusive, en orden de fecha efectiva (primera cifra), con desempate por '
            'orden de entrada. [efectiva, conocido, movimiento]: [1,1,+A 5], '
            '[2,2,+B 7], [3,3,−6], [2,8,+C 4], [4,5,−4], [5,9,+D 8], '
            '[6,7,−2], [7,8,+E 3]. Las salidas consumen primero el lote con entrada '
            'más antigua en el orden aplicado. Devuelve solo las letras de los lotes con saldo positivo, como lista en ese orden.',
            # Las salidas agotan A y B. Quedan 4 unidades de C y 3 de E.
            ['C', 'E'],
        ),
        (
            'Factura en céntimos: A=123×2, B=99×3, C=157×1. Cupón de 23: '
            'reparte entre líneas en proporción a sus brutos, truncando primero y '
            'dando el resto a las mayores fracciones (empates por letra). Añade impuesto '
            'del 7 % a cada línea neta, redondeado al céntimo más cercano. Para devolver '
            'una unidad de B, divide su total con impuesto por 3: da los céntimos '
            'sobrantes a las primeras unidades. Devuelve [total factura, devolución '
            'de la primera unidad de B].',
            # Cupón por línea: 8, 10 y 5. Con impuesto: 255, 307 y 163.
            [725, 103],
        ),
        (
            'Facturas [A:14,B:13,C:12,D:11,E:10,F:9,G:8,H:7,I:6,J:5]. '
            'Abonos: 17, 18, 19, 20, 21. Cada abono paga dos facturas distintas '
            'y todas se pagan una vez. A está en un abono de importe par. J no '
            'está en el de 17. E no está en el de 21. Devuelve una lista con los cinco pares '
            'en orden de abono, cada uno con dos letras seguidas en orden alfabético.',
            # Con A en un abono par y J fuera del primero, las opciones del quinto son CF y DE.
            ['EH', 'BJ', 'DG', 'AI', 'CF'],
        ),
        (
            'Mayor con cuatro filas de importe distinto: 9, 11, 14 y 16. Cada fila '
            'tiene un analista (Mar, Luz, Sol, Paz), una sede (Sur, Río, Valle, Faro) '
            'y un código (P, Q, R, S). Cada valor se usa una vez. Valle tiene 2 más '
            'que Q. Sur tiene 5 más que Mar. Paz supera a Valle y queda por debajo de P. '
            'Faro supera a Luz. S no está en Sur. Sur tiene menos que P. Devuelve '
            'una lista de textos «analista sede código» en orden ascendente de importe.',
            # Valle < Paz < P descarta Valle=16. Sur < P descarta Mar=11.
            ['Mar Río Q', 'Luz Valle S', 'Paz Sur R', 'Sol Faro P'],
        ),
    ]

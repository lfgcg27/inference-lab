# Inference Lab · ¿Cambia la respuesta cuando cambia la condición?

**17 de diciembre de 2026 · Banco de desarrollo, primera ronda.** El perfil equilibrado acertó las 18 parejas. El ligero acertó 12 y resolvió solo una variante de cada una de las seis restantes. La mayor diferencia se concentró en Python. En el piloto anterior, los dos perfiles habían resuelto los cuatro ejercicios de Python.

## Resultados reproducibles

| Área | Ligero · aciertos | Equilibrado · aciertos | Ligero · parejas completas | Equilibrado · parejas completas |
|---|---:|---:|---:|---:|
| Razonamiento | 10/12 | 12/12 | 4/6 | 6/6 |
| Datos y SQL | 11/12 | 12/12 | 5/6 | 6/6 |
| Python | 9/12 | 12/12 | 3/6 | 6/6 |
| Total en este banco | 30/36 | 36/36 | 12/18 | 18/18 |

**Qué probaría a continuación.** En una tarea técnica que dependa de referencias mutables, ventanas SQL o condiciones combinatorias, usaría el perfil equilibrado como primera opción provisional. Para comprobar si el esfuerzo adicional compensa, comparar el mismo modelo con dos esfuerzos distintos y medir también tiempo y consumo. En estas cuatro sesiones, las mediciones de precio, latencia del proveedor y tokens quedaron sin observar.

### Los seis desacuerdos

| Caso | Ligero | Referencia y equilibrado | Cómo verificar el resultado |
|---|---:|---:|---|
| R12 · Capacidad 12 | 47 | 49 | A, C y E pesan 12 y suman 49. La enumeración de los 64 subconjuntos confirma que es el máximo permitido. |
| R21 · Letras repetidas | 33 | 30 | Hay cuatro posiciones iniciales posibles para el par de A. Para las B contiguas quedan 3, 2, 2 y 3 huecos respectivamente. Para cada elección quedan tres posiciones para D. |
| D21 · Ventana por filas | 121 | 111 | Los acumulados en orden son 5, 13, 21, 31 y 41. En la variante por rango son 5, 21, 21, 41 y 41. |
| P13 · Lista compartida | 40 | 20 | Las dos claves apuntan a la misma lista. Sus elementos suman 10 y se recorre dos veces. |
| P16 · Cola limitada | 29 | 28 | Tras insertar por la izquierda y rotar, la cola contiene 2, 5, 4 y 1. Los pesos van de 1 a 4. |
| P21 · Resta de contadores | 3 | 4 | La operación `-=` descarta los recuentos nulos o negativos. Quedan 3 de x y 1 de z. |

Las explicaciones reconstruyen el resultado de referencia. Los agentes entregaron respuestas finales, por lo que las causas internas de los errores quedan abiertas.

## Diseño

El [piloto](estudio.md) tiene 30 casos. Los 36 nuevos se distribuyen en 18 [parejas](banco/pares.json). Cada pareja cambia una condición y conserva el resto del enunciado. Por ejemplo, D13 y D22 abren una sesión al superar 30 minutos o al alcanzar ese intervalo. Tres pausas duran exactamente 30 minutos. La primera política da tres sesiones y la segunda, seis.

Las variantes se reparten entre A y B con seis preguntas por área en cada formulario. A y B aquí designan cuestionarios. Las configuraciones de los agentes se llaman ligero y equilibrado. Cada sesión recibió un único formulario en español, con instrucciones de devolver enteros en un objeto JSON sin herramientas de cálculo. Se usaron cuatro conversaciones independientes, dos por perfil. Los agentes evaluados tuvieron acceso al formulario correspondiente. Se transcribieron los valores y se normalizaron los espacios.

| Perfil solicitado | Esfuerzo | Registros |
|---|---|---|
| GPT-6 Luna | Alto | [Ficha](banco/ligero/ficha.json) · [A](banco/ligero/A.json) · [B](banco/ligero/B.json) |
| GPT-6.2 Sol | Medio | [Ficha](banco/equilibrado/ficha.json) · [A](banco/equilibrado/A.json) · [B](banco/equilibrado/B.json) |

Los perfiles combinan modelo, instrucciones de rol y esfuerzo. La identidad efectiva del modelo queda sin confirmar. Las diferencias corresponden al conjunto de condiciones de cada perfil.

**Referencia.** Antes de administrar las pruebas se comprobaron las 36 soluciones mediante enumeración, Python 3.12 y SQLite. Una segunda resolución independiente coincidió en 36 de 36. Puedes repetir los [cálculos](test_soluciones.py) con `python -m unittest -v test_soluciones`. Los empates de D21 tienen valores idénticos, de modo que el orden interno de los empates no afecta a la suma. [Preguntas](banco/preguntas.json) · [Respuestas de referencia](banco/referencias.json)

**Puntuación.** Cuenta un acierto por respuesta de valor y tipo exactos. Un booleano o texto numérico pierde el punto. Una pareja completa exige sus dos aciertos. La ausencia de una clave, una clave duplicada o una huella de cuestionario distinta detiene la comparación. Los dos perfiles coinciden en 30 aciertos. Hay seis casos favorables al equilibrado y cero al ligero. La diferencia descriptiva es 16,7 puntos porcentuales.

**Límites.** Cada pareja comparte estructura y cada formulario comparte contexto. Tratar las 36 preguntas como observaciones independientes subestimaría esa dependencia. La ronda cubre un solo intento por formulario y perfil. Las puntuaciones altas justifican ampliar la dificultad antes de atribuir una ventaja general. El piloto y la ampliación se informan por separado.

## Cómo repetir la comparación

1. Ejecuta `python banco.py` para consultar la huella y `python banco.py --formulario A` para obtener las instrucciones y preguntas. Repite con B. Envía cada formulario completo en una conversación nueva, con idénticas condiciones y sin exponer las referencias. Usa solo el texto de la salida.
2. En una carpeta nueva por configuración y repetición, guarda las respuestas originales como `A.json` y `B.json`. Crea `ficha.json` siguiendo la ficha de ejemplo, con la huella actual en `cuestionario`. Actualiza perfil, fecha, condiciones y repetición. Deja como null las mediciones desconocidas.
3. Ejecuta `python banco.py carpeta1 carpeta2 --json` para obtener los errores por ID. Para revisar el experimento incluido, sustituye las carpetas por `banco/ligero banco/equilibrado`.
4. La huella comprueba el cuestionario declarado en la ficha. Para investigar cumplimiento de formato, conserva además la salida original si resulta ilegible. Registra el fallo por separado y evita reemplazar selectivamente un intento fallido.

## Protocolo para la siguiente ronda

- Comparar un factor cada vez. Empezar por un modelo y dos esfuerzos con las mismas instrucciones de rol, herramientas, idioma y formularios. Alternar el orden de los perfiles. Objetivo inicial de tres repeticiones por formulario y configuración, con sesiones nuevas. Si el cliente impide fijar una condición, registrar la comparación como exploratoria.
- Medir aciertos por tarea, parejas completas y variación entre repeticiones. Registrar intentos fallidos y tiempo de sesión aparte de la latencia del proveedor. Para calcular coste por acierto se necesita coste observado y al menos un acierto.
- Fijar la política de selección antes de abrir la reserva. En tareas generales, comparar aciertos y desempatar por parejas completas. Mantener el empate si falta evidencia de rendimiento. En pedidos, priorizar evitar aprobaciones críticas y después maximizar aciertos automáticos.
- La reserva externa incluye seis casos nuevos por cada una de las tres áreas y seis de pedidos. Revisión independiente de referencias, con sustitución de dos casos por solapamiento y nueva comprobación. Sus preguntas se mantienen fuera del desarrollo. Para la prueba final, usar `python banco.py --reserva RUTA --formulario F` y puntuar con `python banco.py --reserva RUTA carpeta1 carpeta2`. Cada carpeta final llevará la huella que muestre `python banco.py --reserva RUTA` y un único `F.json`. Aplicar una sola vez por configuración fijada y comunicar el resultado por separado.

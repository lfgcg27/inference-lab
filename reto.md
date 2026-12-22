# Inference Lab · ¿Qué diferencias detecta el nuevo banco?

**17 de diciembre de 2026 · Calibración exploratoria en Codex**

El nuevo modo **Reto** distingue algunas configuraciones en dos formularios diferentes. Aún resulta difícil ordenar con confianza las configuraciones que se acercan al máximo. En particular, el resultado de GPT-6.2 Sol medio frente a alto depende de la repetición.

El [piloto Quick](calibracion.md) había dado 24/24 a ambos esfuerzos. El [formulario 12 del banco general](ensayos/diagnostico12.json) añadió doce preguntas diferentes y produjo otro 12/12 para cada uno. Conservamos esos resultados y los 144 problemas generales. Para medir diferencias más finas creamos un módulo aparte con **24 problemas adicionales**.

## Qué ocurrió en el nuevo banco

Cada serie consta de dos sesiones, X e Y. En cada sesión se resuelven doce preguntas. Una familia está completa cuando el modelo acierta las dos versiones. Los nulos incorrectos ya cuentan como fallos.

| Configuración solicitada | X /12 | Y /12 | Total /24 | Nulos | Familias completas /12 |
|---|---:|---:|---:|---:|---:|
| [GPT-6 Luna · alto](ensayos/reto/luna_alto/ficha.json) | 2 | 2 | **4** | 17 | 1 |
| [GPT-6 Sol · alto](ensayos/reto/sol6_alto/ficha.json) | 7 | 7 | **14** | 8 | 6 |
| [GPT-6.2 Sol · bajo](ensayos/reto/sol_bajo/ficha.json) | 11 | 9 | **20** | 0 | 9 |
| [GPT-6.2 Sol · medio · 1](ensayos/reto/sol_medio/ficha.json) | 10 | 12 | **22** | 0 | 10 |
| [GPT-6.2 Sol · alto · 1](ensayos/reto/sol_alto/ficha.json) | 11 | 11 | **22** | 0 | 10 |
| [GPT-6.2 Sol · medio · 2](ensayos/reto/sol_medio_02/ficha.json) | 10 | 10 | **20** | 0 | 9 |
| [GPT-6.2 Sol · alto · 2](ensayos/reto/sol_alto_02/ficha.json) | 12 | 12 | **24** | 0 | 12 |
| [GPT-6.3 Astra · alto](ensayos/reto/astra_alto/ficha.json) | 11 | 11 | **22** | 0 | 10 |

**Comparación entre modelos al mismo esfuerzo.** Luna alto acertó 2/12 en cada formulario frente a 11/12 de Astra alto en cada uno. El primero devolvió 17 valores nulos. En los siete casos con respuesta de contenido de Luna, acertó cuatro y Astra los siete. Ese subconjunto depende de qué decidió contestar Luna y sirve solo para entender de dónde procede la distancia. Las dos sesiones de Luna declararon después que recibieron el texto completo y usaron null para los problemas sin resolver.

**Cuánto influye dejar preguntas en blanco.** GPT-6 Sol alto obtuvo 7/12 en cada formulario. Omitió ambas versiones de las familias 01, 06, 07 y 12. En los 16 problemas restantes, GPT-6 Sol y GPT-6.2 Sol alto obtuvieron 14/16 cada uno en la primera vuelta. Los ocho puntos de diferencia en el total corresponden a los ocho problemas que GPT-6 Sol dejó sin resolver y GPT-6.2 Sol acertó. La capacidad de completar la tarea importa y se informa por separado de la precisión en el subconjunto común.

**Comparación entre esfuerzos de GPT-6.2 Sol.** En el primer intento empataron a 22. Cada uno acertó dos casos que el otro falló. En la repetición, alto acertó los 24 y medio acertó 20. Juntos suman **46/48 para alto y 42/48 para medio**. En X el balance acumulado es 23 frente a 20 y en Y, 23 frente a 22. Es una ventaja descriptiva de 8,3 puntos porcentuales. La primera ronda no la confirmó y se trata de los mismos 24 problemas repetidos. El esfuerzo bajo se probó una vez y obtuvo 20/24.

**El empate también aporta información.** Sol alto y Astra alto empataron a 22 en el primer intento. Ambos fallaron Y04, un ejercicio de colas circulares. Solo Astra falló X01 al contar cargas y solo Sol falló X09 al seguir una cola de Python. En el segundo intento de Sol alto desaparecieron esos errores. No hay evidencia suficiente para ordenar ambos modelos.

## Qué aporta cada familia

Cada columna indica en cuántas de las dos versiones se obtuvo la respuesta exacta. Las familias comparten el método de resolución entre X e Y. Sus dos versiones evalúan la transferencia del procedimiento a datos distintos.

| Configuración | 01 | 02 | 03 | 04 | 05 | 06 | 07 | 08 | 09 | 10 | 11 | 12 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 6 Luna · alto | 0 | 1 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| 6 Sol · alto | 0 | 2 | 1 | 2 | 2 | 0 | 0 | 2 | 2 | 2 | 1 | 0 |
| 6.2 Sol · bajo | 1 | 1 | 0 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| 6.2 Sol · medio · 1 | 2 | 2 | 2 | 2 | 2 | 2 | 1 | 2 | 2 | 2 | 2 | 1 |
| 6.2 Sol · alto · 1 | 2 | 2 | 2 | 1 | 2 | 2 | 2 | 2 | 1 | 2 | 2 | 2 |
| 6.2 Sol · medio · 2 | 0 | 2 | 1 | 2 | 2 | 2 | 2 | 1 | 2 | 2 | 2 | 2 |
| 6.2 Sol · alto · 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| 6.3 Astra · alto | 1 | 2 | 2 | 1 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |

| Familia | Área | Tarea |
|---|---|---|
| 01 | Razonamiento | Contar cargas con restricciones de peso y paridad |
| 02 | Datos | Ajustar un umbral de clasificación maximizando F1 con empates |
| 03 | Python | Seguir una caché con caducidad y expulsiones |
| 04 | Instrucciones | Simular traslados entre colas circulares |
| 05 | Extracción | Consolidar correcciones y rechazar cargos sin saldo |
| 06 | Planificación | Minimizar multas con precedencias y tiempos de preparación |
| 07 | Razonamiento | Contar secuencias válidas y cambios de grupo |
| 08 | Datos | Combinar ventanas de SQLite con distinta granularidad |
| 09 | Python | Rastrear una cola de doble extremo que cambia en cada paso |
| 10 | Instrucciones | Resolver prioridades por longitud de prefijo |
| 11 | Extracción | Conciliar facturas y abonos con varias asignaciones posibles |
| 12 | Planificación | Optimizar producción, almacenamiento y arranques |

[Preguntas y claves](casos/reto.py) · [Controles de cálculo](test_reto.py)

La lectura exploratoria se fijó antes de recibir las respuestas. Se buscó el mismo sentido de una diferencia en X e Y. La repetición de Sol medio y alto se decidió tras ver el primer formulario. Sol bajo y GPT-6 Sol alto se añadieron después para comprobar cuánto del contraste dependía de las omisiones. Los casos de un formulario comparten contexto y los modelos no tienen el mismo número de intentos. No se debe comparar el mejor intento de una configuración con el único intento de otra.

## Cómo se realizó

Se solicitó una sesión de Codex sin historial compartido por formulario, siempre con el mismo rol predeterminado. Cada una recibió la ruta de un único archivo y la instrucción de leerlo una vez y resolver sin cálculos por software ni búsquedas. Se guardó la primera entrega final en JSON mediante transcripción. Solo se puntuaron las entregas finales, excluyendo mensajes provisionales. El orden de lanzamiento de las cuatro configuraciones iniciales se invirtió de X a Y. Hubo sesiones concurrentes.

Antes de administrar Y se corrigieron dos prefijos con permisos opuestos en Y10. X se conservó idéntico. Se puntuaron los 24 casos sin descartar los que no separaron modelos. Las pruebas incluyen un cálculo alternativo por familia. Por ejemplo, el óptimo de las entregas se obtiene por enumeración y se comprueba por programación dinámica. La consulta SQL se contrasta con un recorrido en Python.

Hubo un corte antes de recibir las dos entregas de GPT-6 Sol alto. Se volvieron a solicitar X e Y y solo se puntuaron las entregas completas. Los identificadores de modelo y esfuerzo corresponden a los ajustes solicitados. No se verificó la configuración efectiva, la cuota consumida, el coste ni la latencia. El ensayo describe estas sesiones de Codex. No se evaluó la interfaz de ChatGPT.

## Reproducción local

El modo `reto` tiene versión propia y necesita otra carpeta. Estas órdenes recalculan los resultados guardados con Python 3.12 y su biblioteca estándar. No invocan modelos.

```console
python -m unittest -q
python evaluar.py reto --comparar ensayos/reto/luna_alto ensayos/reto/astra_alto
python evaluar.py reto --comparar ensayos/reto/sol6_alto ensayos/reto/sol_alto
python evaluar.py reto --comparar ensayos/reto/sol_medio ensayos/reto/sol_alto
python evaluar.py reto --comparar ensayos/reto/sol_medio_02 ensayos/reto/sol_alto_02
python evaluar.py reto --puntuar ensayos/reto/sol_bajo
```

Para una prueba posterior, `python evaluar.py reto --preparar nueva_serie` genera X.txt, Y.txt y ficha.json. Usa una carpeta por configuración y repetición. Envía solo el contenido de cada formulario en una sesión nueva. Guarda X.json e Y.json y completa la ficha como explica la [guía del banco](banco-144.md). El comando `--comparar` muestra los aciertos exclusivos de cada carpeta, los fallos comunes y el resultado al excluir de ambas series todo caso que tenga un nulo incorrecto en alguna de ellas. Un null correcto se conserva.

## Decisión

Usaría Quick para detectar problemas básicos y Reto para detectar diferencias amplias. Si dos configuraciones quedan cerca, mantendría el empate hasta comprobarlo en más familias de problemas y repeticiones. No hay evidencia de que pagar más o aumentar el esfuerzo compense de forma general. En una ampliación conviene variar el tipo de razonamiento y conservar las preguntas de control, evitando seleccionar ejercicios por favorecer a una configuración.

La reserva privada quedó fuera del desarrollo. La [ronda amplia de 27 configuraciones](ronda.md) se completó después de esta calibración.

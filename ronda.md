# Inference Lab · ¿Qué aporta aumentar el esfuerzo?

**17 de diciembre de 2026 · Reto · 27 configuraciones solicitadas en Codex**

[Abrir el panel interactivo local](explorar.html#modelos) · [Ver las respuestas](ensayos/reto/) · [Revisar el código de cálculo](matriz.py)

Al pasar de medio a alto, siete modelos mejoraron y dos empataron. Se ganaron **29 aciertos sobre 216 oportunidades**. Al separar las respuestas que se pueden comparar directamente de las omisiones, aparecen dos efectos distintos. Hubo 13 aciertos netos más en preguntas que ambos esfuerzos contestaron y otros 16 donde solo uno llegó a contestar.

## Aciertos sobre 24 en la primera vuelta

| Modelo solicitado | Bajo | Medio | Alto |
|---|---:|---:|---:|
| gpt-6.3-astra | 11 | 19 | 22 |
| gpt-6.2-sol | 20 | 22 | 22 |
| gpt-6.2-astra | 17 | 22 | 23 |
| gpt-6.1-terra | 4 | 5 | 8 |
| gpt-6.1-sol | 11 | 18 | 23 |
| gpt-6-sol | 4 | 14 | 14 |
| gpt-6-luna | 0 | 0 | 4 |
| gpt-6-astra | 13 | 14 | 24 |
| gpt-5.6-luna | 1 | 5 | 8 |

Cada celda corresponde a los mismos dos formularios de 12 preguntas. Un cero en GPT-6 Luna bajo o medio indica que las sesiones no entregaron respuestas utilizables. El panel permite filtrar por área y consultar qué preguntas se acertaron, se fallaron o quedaron sin contestar.

### Cuándo cambiaría la elección

- **GPT-6.2 Sol.** Probaría medio como punto de partida en tareas de este tipo que puedas verificar. En la primera vuelta empataron a 22. Medio acertó en exclusiva X09 e Y04 y alto acertó en exclusiva X07 y X12. En la segunda vuelta alto consiguió 24 y medio 20. En [Decisiones](decisiones.md), con otros problemas, la diferencia acumulada fue de un acierto en 48 respuestas. Para decisiones con consecuencias importantes verificaría el resultado por una vía independiente.
- **GPT-6.3 Astra.** Alto aventajó a medio en los dos formularios, 11 a 9 en X y 11 a 10 en Y. Ambos contestaron todo. Alto acertó en exclusiva X07, X11, Y01 e Y11. Medio acertó en exclusiva Y04. La mejora se concentra en razonamiento (de 1 a 3 aciertos) y extracción (de 2 a 4), con un retroceso en instrucciones (de 4 a 3). En planificación ambos consiguieron 4 de 4. Cada área necesita más casos para fundamentar una recomendación.
- **Máximo observado.** GPT-6 Astra alto alcanzó 24. A un acierto quedaron GPT-6.2 Astra alto y GPT-6.1 Sol alto. El primero encontró el orden y la multa óptimos de X06 pero contó una sola secuencia óptima en vez de dos. El segundo falló una traza de Python en X09. Una sola vuelta con preguntas relacionadas deja abierta la clasificación entre ellos.

## De dónde salen los 29 aciertos adicionales

| Esfuerzo | Aciertos sobre 216 | Omisiones | Respuestas incorrectas con contenido | Aciertos con formato estricto |
|---|---:|---:|---:|---:|
| Bajo | 81 | 93 | 42 | 80 |
| Medio | 119 | 66 | 31 | 118 |
| Alto | 148 | 45 | 23 | 145 |

En 149 pares de modelo y pregunta hubo una respuesta con contenido en ambos esfuerzos. Medio acertó 119 y alto 132. En los demás pares, alto obtuvo 16 aciertos y medio ninguno. El subconjunto común depende de qué se decidió contestar y da más peso a los modelos que completan más preguntas. GPT-6 Luna, por ejemplo, no aporta ningún par común entre medio y alto. El desglose explica el total observado, sin estimar un efecto causal.

**Formato de entrega.** Hubo ocho formularios incompletos de 54. GPT-5.6 Luna omitió claves en ambos formularios de bajo, en Y de medio y en X de alto. GPT-6 Luna dejó X de bajo sin texto y devolvió un objeto vacío en los otros tres formularios de bajo y medio. Las cuatro sesiones de GPT-6 Luna declararon después haber leído el cuestionario. Esta declaración no se verificó independientemente.

La puntuación por caso conserva las respuestas presentes y penaliza cada ausencia. Como decisión de tratamiento de datos durante la ronda, se guardó cada original incompleto en un archivo `*.original.json` o, para la salida vacía, `*.original.txt`. Se completaron solo las claves ausentes con null en la copia de puntuación. El evaluador original sigue rechazando identificadores incompletos. El criterio estricto descarta los aciertos de todo formulario al que falten claves. Un null explícito en una entrega completa solo afecta a su pregunta. La columna de omisiones reúne los nulos incorrectos y las ausencias.

## Resultados por tarea

X e Y se puntúan sobre 12. Cada una de las seis áreas tiene cuatro casos, de modo que un cambio de una sola respuesta mueve la puntuación del área 25 puntos porcentuales. Las columnas finales corresponden a razonamiento, datos, Python, instrucciones, extracción y planificación.

| Serie | X | Y | Total | Omis. | Estricto | Razón | Datos | Python | Instr. | Extr. | Plan |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| [gpt-6.3-astra · low](ensayos/reto/63_astra_bajo/) | 6 | 5 | 11 | 0 | 11 | 0 | 2 | 2 | 2 | 2 | 3 |
| [gpt-6.3-astra · medium](ensayos/reto/63_astra_medio/) | 9 | 10 | 19 | 0 | 19 | 1 | 4 | 4 | 4 | 2 | 4 |
| [gpt-6.3-astra · high](ensayos/reto/astra_alto/) | 11 | 11 | 22 | 0 | 22 | 3 | 4 | 4 | 3 | 4 | 4 |
| [gpt-6.2-sol · low](ensayos/reto/sol_bajo/) | 11 | 9 | 20 | 0 | 20 | 3 | 3 | 2 | 4 | 4 | 4 |
| [gpt-6.2-sol · medium](ensayos/reto/sol_medio/) | 10 | 12 | 22 | 0 | 22 | 3 | 4 | 4 | 4 | 4 | 3 |
| [gpt-6.2-sol · high](ensayos/reto/sol_alto/) | 11 | 11 | 22 | 0 | 22 | 4 | 4 | 3 | 3 | 4 | 4 |
| [gpt-6.2-astra · low](ensayos/reto/62_astra_bajo/) | 9 | 8 | 17 | 0 | 17 | 0 | 4 | 4 | 4 | 2 | 3 |
| [gpt-6.2-astra · medium](ensayos/reto/62_astra_medio/) | 11 | 11 | 22 | 0 | 22 | 3 | 4 | 3 | 4 | 4 | 4 |
| [gpt-6.2-astra · high](ensayos/reto/62_astra_alto/) | 11 | 12 | 23 | 0 | 23 | 4 | 4 | 4 | 4 | 4 | 3 |
| [gpt-6.1-terra · low](ensayos/reto/61_terra_bajo/) | 2 | 2 | 4 | 19 | 4 | 0 | 0 | 0 | 2 | 2 | 0 |
| [gpt-6.1-terra · medium](ensayos/reto/61_terra_medio/) | 2 | 3 | 5 | 17 | 5 | 0 | 1 | 0 | 2 | 2 | 0 |
| [gpt-6.1-terra · high](ensayos/reto/61_terra_alto/) | 3 | 5 | 8 | 15 | 8 | 0 | 2 | 1 | 3 | 2 | 0 |
| [gpt-6.1-sol · low](ensayos/reto/61_sol_bajo/) | 6 | 5 | 11 | 10 | 11 | 0 | 3 | 2 | 4 | 2 | 0 |
| [gpt-6.1-sol · medium](ensayos/reto/61_sol_medio/) | 7 | 11 | 18 | 2 | 18 | 3 | 3 | 3 | 3 | 4 | 2 |
| [gpt-6.1-sol · high](ensayos/reto/61_sol_alto/) | 11 | 12 | 23 | 0 | 23 | 4 | 4 | 3 | 4 | 4 | 4 |
| [gpt-6-sol · low](ensayos/reto/6_sol_bajo/) | 2 | 2 | 4 | 18 | 4 | 0 | 2 | 0 | 0 | 2 | 0 |
| [gpt-6-sol · medium](ensayos/reto/6_sol_medio/) | 6 | 8 | 14 | 8 | 14 | 0 | 4 | 4 | 2 | 4 | 0 |
| [gpt-6-sol · high](ensayos/reto/sol6_alto/) | 7 | 7 | 14 | 8 | 14 | 0 | 4 | 3 | 4 | 3 | 0 |
| [gpt-6-luna · low](ensayos/reto/6_luna_bajo/) | 0 | 0 | 0 | 24 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| [gpt-6-luna · medium](ensayos/reto/6_luna_medio/) | 0 | 0 | 0 | 24 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| [gpt-6-luna · high](ensayos/reto/luna_alto/) | 2 | 2 | 4 | 17 | 4 | 0 | 1 | 0 | 1 | 2 | 0 |
| [gpt-6-astra · low](ensayos/reto/6_astra_bajo/) | 6 | 7 | 13 | 8 | 13 | 0 | 3 | 2 | 4 | 4 | 0 |
| [gpt-6-astra · medium](ensayos/reto/6_astra_medio/) | 6 | 8 | 14 | 7 | 14 | 0 | 2 | 3 | 4 | 4 | 1 |
| [gpt-6-astra · high](ensayos/reto/6_astra_alto/) | 12 | 12 | 24 | 0 | 24 | 4 | 4 | 4 | 4 | 4 | 4 |
| [gpt-5.6-luna · low](ensayos/reto/56_luna_bajo/) | 0 | 1 | 1 | 14 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| [gpt-5.6-luna · medium](ensayos/reto/56_luna_medio/) | 4 | 1 | 5 | 8 | 4 | 0 | 2 | 0 | 2 | 1 | 0 |
| [gpt-5.6-luna · high](ensayos/reto/56_luna_alto/) | 3 | 5 | 8 | 5 | 5 | 0 | 2 | 0 | 3 | 2 | 1 |

## Diseño, coste y límites

**Alcance fijado antes de puntuar las nuevas sesiones.** Se usa la primera vuelta de Reto, con los formularios X e Y completos, el mismo orden de preguntas por formulario y corrección exacta. La muestra reúne nueve modelos por tres esfuerzos. Se recuperan seis primeras vueltas previas. En las otras 21 configuraciones se pide una sesión por formulario. Se conserva por separado cualquier intento inválido. Una omisión explícita mediante null cuenta como error cuando la clave exige una respuesta.

**Comprobación de estabilidad.** Se priorizan dos contrastes de esfuerzo medio frente a alto, GPT-6.2 Sol por ser el caso de uso y GPT-6.3 Astra como referencia. Si la distancia en la primera vuelta es de dos aciertos o menos sobre 24, se compara una segunda vuelta completa de ambos esfuerzos. Se reutilizan las repeticiones ya disponibles. La comparación principal siempre usa la primera vuelta, sin sustituirla por el mejor resultado ni por la media. Dos puntos es un umbral operativo para dedicar sesiones, sin interpretación estadística.

Las seis series anteriores son los tres esfuerzos de GPT-6.2 Sol y el esfuerzo alto de GPT-6.3 Astra, GPT-6 Sol y GPT-6 Luna. El [registro de la calibración](reto.md) documenta un corte y la repetición de dos solicitudes sin entrega de GPT-6 Sol alto. Las otras 21 series añadieron 42 sesiones de evaluación. En total se puntuaron 54 entregas, incluidas las vacías, equivalentes a 648 oportunidades sobre **24 casos únicos en 12 familias**. No son 648 pruebas independientes.

Se solicitaron conversaciones nuevas sin historial, rol predeterminado, una lectura del formulario y resolución sin herramientas ni búsquedas. Se transcribió el resultado final de cada sesión. Se alternó qué formulario iba primero entre configuraciones nuevas. El orden, la concurrencia y la reutilización de las seis series anteriores impiden tratarlo como un experimento simultáneo y aleatorizado. Las pruebas automáticas verifican archivos y cálculos, pero no garantizan la fidelidad de una transcripción manual.

Para Sol se recuperó la segunda vuelta ya disponible. La distancia de tres aciertos de Astra 6.3 quedó fuera del umbral. No se hicieron más repeticiones ni se usó la reserva final. No hubo llamadas a una API de pago. Falta verificación independiente del modelo y esfuerzo ejecutados, cuota, tokens, coste y latencia. Los resultados corresponden a Codex y a tareas cerradas en español. Quedan fuera la aplicación ChatGPT y el trabajo con herramientas.

**Sensibilidad a los cortes.** El resultado principal usa las primeras entregas finales disponibles, incluidas las vacías. Si en cambio se exigiera éxito a la primera solicitud y se diera cero a los dos formularios interrumpidos de GPT-6 Sol alto, se descontarían sus 14 aciertos del reintento. Alto quedaría en 134/216 frente a 119/216 en medio. La diferencia bajaría de 29 a 15. Es un supuesto alternativo de fiabilidad operativa. El registro no permite atribuir el corte al modelo ni equipararlo a una respuesta vacía.

**Posición de las preguntas.** Las áreas aparecen en las mismas posiciones de X e Y. Razonamiento ocupa las posiciones 1 y 7, y planificación las 6 y 12. Los efectos de posición y de competencia no se pueden separar en esta muestra. Una réplica debería rotar las áreas entre formularios.

## Reproducción sin conexión

Desde esta carpeta con Python 3.12 y su biblioteca estándar se pueden reconstruir las tablas y comprobar los datos del panel. Para consultar la vista interactiva, abre `index.html` y selecciona «27 configuraciones».

```console
python matriz.py
python evaluar.py reto --comparar ensayos/reto/63_astra_medio ensayos/reto/astra_alto
python evaluar.py reto --comparar ensayos/reto/sol_medio ensayos/reto/sol_alto
python evaluar.py reto --comparar ensayos/reto/sol_medio_02 ensayos/reto/sol_alto_02
python -m unittest -q
```

**Siguiente comprobación propuesta.** Para decidir entre esfuerzos de Sol, emplearía primero tareas nuevas con un criterio de éxito que importe en el trabajo, por ejemplo, si una modificación de código supera pruebas ocultas. Mediría el éxito de la entrega completa y el coste cuando pueda observarse. Mantendría los resultados de esta ronda como referencia histórica.

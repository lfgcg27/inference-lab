# Auditoría técnica de Inference Lab

**17 de diciembre de 2026 · Windows · Python 3.12.6 · Evaluación local**

**Dictamen.** El proyecto está preparado para una demostración técnica de portfolio. Permite reproducir la puntuación de entregas guardadas, detectar incoherencias entre originales y copias, y explicar cómo cambia una comparación según el criterio de corrección. La evidencia disponible deja abierta la elección entre los esfuerzos medio y alto de GPT-6.2 Sol. Ninguna de las correcciones de esta auditoría cambió los aciertos registrados.

## Qué se pudo reproducir

| Estudio | Evidencia comprobada | Lectura |
|---|---|---|
| [Ronda amplia](ronda.md) | 27 configuraciones × 24 problemas. Bajo 81, medio 119 y alto 148 aciertos sobre 216 por esfuerzo. | De los 29 aciertos netos de alto frente a medio, 13 corresponden a pares contestados por ambos y 16 a diferencias de cobertura. |
| [Decisiones](decisiones.md) | En dos vueltas, Sol medio 46/48, Sol alto 47/48 y Astra 6.3 alto 42/48. | En 19 de los 24 problemas acertaron todos en ambas vueltas. |
| [Reto](reto.md) y Decisiones | Sol medio 88/96 y alto 93/96. En las primeras vueltas empataron a 45/48. En las segundas obtuvieron 43 y 48. | La diferencia se concentra en la repetición. Los 96 registros por esfuerzo representan 48 problemas. |
| [Regresión](regresion.md) | Las nueve series de ocho casos obtuvieron el máximo. En la primera vuelta, 56 soluciones válidas de siete configuraciones. | Una única clave lexicográfica habría aceptado solo 34. Según qué óptimo se elija como clave, el total aceptado puede variar de 10 a 40. |
| [Banco general](banco-144.md) | Las 144 claves coinciden en tipo y valor con el control guardado. Las dos series de Quick aciertan 24/24 y el diagnóstico del formulario 12, 12/12. | La comparación de esos esfuerzos abarcó 36 de los 144 problemas generales. |
| [Piloto](estudio.md) y [parejas](comparacion.md) | Dos perfiles aprobaron correctamente 10 de 18 pedidos cada uno. La regla consiguió cinco. En parejas, los perfiles ligero y equilibrado resolvieron 12 y 18 de 18. | Las muestras son pequeñas y entre perfiles cambiaron varios factores a la vez. |

Los cuatro módulos principales suman 200 ejercicios de desarrollo. La ronda amplia se limita a los 24 de Reto. El banco anterior por parejas aporta 12 anclas reutilizadas. Sumar estudios como si todos fueran independientes inflaría la evidencia.

## Incidencias y correcciones

| Prioridad | Prueba del problema | Cambio verificado |
|---|---|---|
| Alta | En una copia de GPT-5.6 Luna alto, cambiar X02 de la respuesta normalizada elevaba el total de 8 a 9. Solo la matriz comprobaba la respuesta original. | El [corrector común](evaluar.py) valida el original al puntuar, comparar, resumir y generar la matriz. Rechaza cambios en respuestas presentes y solo admite null para completar ausencias. |
| Alta | Retirar el original incompleto de esa copia elevaba el resultado estricto de 5 a 8. | Las cinco fichas afectadas registran los ocho originales con SHA-256 del texto UTF-8 normalizado a saltos LF. La falta de un original registrado o una huella distinta bloquea el cálculo. |
| Media | La consola con salida redirigida en CP1252 fallaba al escribir el símbolo ≤. | Las cinco herramientas imprimen en UTF-8 al redirigir. Se contrastaron los textos generados con los cuestionarios, incluidos 20 formularios de desarrollo. |
| Media | En Regresión un ID ausente quedaba confundido con una abstención. Además, permutar las claves podía cambiar el texto sin cambiar la huella. | Se informan los identificadores ausentes y se genera el texto en orden canónico. Las entregas conservan su versión y sus puntos. |
| Media | La interpretación inicial de Astra 6.3 señalaba planificación, donde ambos esfuerzos acertaron 4/4. | La mejora de alto frente a medio se observó en razonamiento y extracción. Se corrigieron el informe y la nota de alcance del banco general. |
| Baja | En P02-F de SQL se descartaban cuotas negativas además del cero. En Q04-F se eliminaban también los ceros al descartar importes negativos. | Se ajustaron los predicados al texto y se probó una cuota negativa. Los 72 escenarios y las 432 decisiones de detección conservan sus resultados. |

También se rechazan comparaciones de una carpeta consigo misma y números JSON que desbordan a infinito. Las pruebas nuevas están en [test_auditoria.py](test_auditoria.py).

## Límites que afectan a la interpretación

- **Interrupciones.** Para GPT-6 Sol alto se recuperaron dos formularios tras un corte antes de recibir respuesta. Las entregas vacías de GPT-6 Luna sí se puntuaron. Si se exigiera éxito a la primera solicitud y se descontaran los 14 aciertos del reintento, la ventaja global de alto bajaría de 29 a 15. Es un análisis de sensibilidad. Se desconoce la causa del corte.
- **Posición y dificultad.** Las áreas de Reto ocupan posiciones fijas. Los resultados por área pueden reflejar omisiones por posición. La saturación en Regresión impide ordenar a los siete participantes.
- **Procedencia.** Las sesiones se identifican por la configuración solicitada. No se verificaron de forma independiente el modelo efectivo, la latencia, el consumo ni el coste. Las huellas incorporadas ahora sirven para detectar cambios posteriores. No acreditan la transcripción original.
- **Alcance de la revisión.** Hubo comprobaciones separadas del método, el código y las claves con asistencia de IA. Se recalcularon por vías alternativas las familias 01, 07, 09 y 11 de Reto y los cinco problemas de Decisiones que registraron errores. El resto de los cotejos con controles existentes no supone una nueva resolución humana de cada pregunta. La reserva externa quedó fuera de la auditoría.

## Cómo verificarlo

Desde la carpeta del proyecto, con Python 3.12 y su biblioteca estándar, ejecuta las siguientes órdenes. No envían solicitudes a modelos.

```console
python -m unittest -q
python matriz.py
python evaluar.py reto --puntuar ensayos/reto/56_luna_alto
python evaluar.py decisiones --resumir ensayos/decisiones
python regresion.py
```

En la revisión pasaron 91 pruebas. El ejemplo de Luna devuelve 8 aciertos por caso y 5 con formato estricto. Sus tres identificadores ausentes son X01, X06 y X07. También se recalcularon los 567 valores del panel histórico con la función JavaScript de la página y se cotejaron con las respuestas disponibles. Esa comprobación se hizo sobre la versión histórica. La [vista actual](explorar.html#modelos) usa los datos de `panel/datos.js`. La prueba `test_matriz.py` contrasta sus 27 configuraciones con los registros de la primera vuelta.

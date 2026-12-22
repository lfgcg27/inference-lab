# Inference Lab · ¿Cuándo compensa aumentar el esfuerzo?

**17 de diciembre de 2026 · Ensayo exploratorio de decisiones en Codex**

Subir el esfuerzo de GPT-6.2 Sol de medio a alto aportó **un acierto adicional en 48 respuestas**. Se concentró en una sola pregunta de la segunda vuelta. Con estos datos dejaría la elección de esfuerzo abierta. Para comparar modelos, dos problemas proporcionaron una pista más concreta. En cobros con reintentos y planificación con retrasos, Sol alto acertó las dos veces y Astra alto falló las dos.

## Resultados por formulario y vuelta

Cada columna M o N contiene 12 preguntas. Hubo 12 sesiones y 144 respuestas en total, todas sin nulos. Se repitieron los mismos 24 problemas. En 19, los tres perfiles acertaron en las dos vueltas.

| Configuración solicitada | M1 | N1 | M2 | N2 | Aciertos | Fallos en ambas vueltas |
|---|---:|---:|---:|---:|---:|---|
| GPT-6.2 Sol medio | 12 | 11 | 12 | 11 | 46/48 | Ninguno |
| GPT-6.2 Sol alto | 12 | 11 | 12 | 12 | 47/48 | Ninguno |
| GPT-6.3 Astra alto | 12 | 9 | 11 | 10 | 42/48 | N06 y N12 |

**Lectura por modelo.** Sol alto superó a Astra alto en N por dos aciertos en cada vuelta. En M empataron primero y Sol alto ganó por uno después. Ninguna de las dos comparaciones cumplió el criterio fijado de ventaja en ambos formularios y en ambas vueltas.

**Lectura por esfuerzo.** Al combinar de forma descriptiva [Reto](reto.md) y Decisiones, Sol alto acumula 93/96 y Sol medio 88/96. En las primeras vueltas empataron a 45/48. Toda la diferencia aparece en las segundas vueltas, con 48/48 frente a 43/48. De los 48 problemas distintos, en ninguno un esfuerzo acertó las dos veces mientras el otro fallaba las dos. Los formularios se resolvieron en bloque, por lo que las 96 respuestas de cada perfil tampoco constituyen 96 observaciones independientes.

**Decisión sobre el banco.** Conservaría Reto para detectar diferencias amplias y Decisiones para examinar errores concretos. Los resultados cercanos al máximo limitan la resolución entre perfiles fuertes. Conviene congelar esta versión y evitar seleccionar a posteriori solo las preguntas que favorecen a un perfil. Antes de ampliar la muestra propondría fijar las comparaciones prioritarias, el presupuesto de sesiones y la mejora mínima que justificaría usar más esfuerzo. La reserva final sigue separada.

## Diseño y criterio de lectura

La prueba tiene 24 casos inéditos en dos formularios de 12. Cada formulario contiene tres problemas por área. M y N plantean problemas distintos dentro de las mismas competencias. Sus preguntas se mantienen fijas para todas las configuraciones.

| Área | Formulario M | Formulario N |
|---|---|---|
| Negocio | Reconstrucción de inventario, enlace de abonos, elección de automatización | Informes incompatibles, reintentos de cobro, conciliación con un dato erróneo |
| Python | Contraejemplo para ventanas, cierre de contextos, pruebas de segmentos de lista | Política de caché, generadores, pruebas de expresiones regulares |
| Datos | Incertidumbre con resultados pendientes, versiones SQL, ventanas | Panel sin identificadores, multiplicidades con NULL, atribución temporal |
| Planificación | Ausencias, diagnóstico adaptativo, cancelaciones | Contratos de respaldo, pérdida de una medición, retraso de un proyecto |

**Comparaciones fijadas antes de puntuar.** Se compara GPT-6.2 Sol medio con alto para aislar el esfuerzo solicitado. Para comparar modelos se mantiene el esfuerzo alto y se cambia GPT-6.2 Sol por GPT-6.3 Astra. El resto de combinaciones queda fuera de esta fase.

Se puntúa un acierto por caso completo con tipo y valor exactos. El criterio exploratorio para hablar de una ventaja consistente exige que el mismo ajuste obtenga más aciertos en M y N y que la ventaja se repita en una segunda vuelta. Un empate en algún bloque, un cambio de sentido o resultados insuficientes dejan el contraste abierto. Si los tres perfiles resuelven todo a la primera, se detiene la prueba por saturación. Este criterio sirve para examinar la estabilidad observada. No equivale a una prueba de significación estadística.

Se guardan tanto las respuestas incorrectas como los nulos. Se mantienen todas las preguntas, incluso si ninguna configuración falla en ellas. Las preguntas de una sesión comparten contexto y los intentos repetidos usan los mismos problemas. Cada comparación sigue teniendo 24 casos únicos.

## Cómo comprobar los errores

- **N01 · Panel sin identificadores.** Los tres perfiles respondieron `[5,13,15]` en la primera vuelta y `[5,13,13]` en la segunda. Hay 15 distribuciones compatibles. Los pares de cambios por sede (2, 5) y (2, 7) aparecen dos veces cada uno. Al contar pares distintos quedan 13. El fallo común desapareció al repetir exactamente el mismo problema.
- **N02 · Contratos de respaldo.** En la segunda vuelta Sol medio propuso contratar 2456 por 13. Si fallan 3 y 5, ningún proveedor contratado cubre B. Añadir 1 eleva el coste a 22. Contratar 56 y escoger el refuerzo después de conocer las bajas garantiza un máximo de 14.
- **N06 · Cobros.** Astra alto contó 7 órdenes compatibles en cada vuelta. Se pueden enumerar 6 que aceptan ACD y 4 que aceptan ABF. Por ejemplo, en ABCDEF queda una unidad de saldo tras A y B. El rechazo de C deja la clave z libre para F. El saldo termina en cero.
- **N12 · Plazos.** Astra alto propuso dos veces un coste de 13. El plan `122010` cuesta 11 y deja duraciones de 3, 3, 4, 4, 4 y 2 días. Termina en 9 días y tolera un día de retraso en cualquiera de A a E. La enumeración de los 729 planes confirma que es el único óptimo.
- **M07 · Diagnóstico adaptativo.** En la segunda vuelta Astra alto estimó un coste de 6. Empezando con A se separan los estados 1–4 y 5–8. En el primer grupo se puede preguntar B y después D. En el segundo se pregunta F y se distinguen 5 y 8 con B o bien 6 y 7 con E. Se puede verificar el mínimo de 5 en el [cálculo de planificación](casos/decisiones_plan.py).

## Reproducción local

El [archivo de ensayos](ensayos/decisiones/) conserva los formularios, las respuestas JSON transcritas y una ficha por configuración y vuelta. Se solicitaron sesiones nuevas de Codex con el mismo rol predeterminado, una lectura del cuestionario y resolución sin herramientas. Se invirtió el orden de los bloques entre vueltas. Los nombres identifican las configuraciones solicitadas. Faltan una verificación independiente del modelo y esfuerzo efectivos y mediciones de consumo, latencia y coste.

Las claves se contrastaron antes del ensayo con [soluciones obtenidas sin ver las claves](control-decisiones.json). En la revisión se detectó una versión incoherente de N09 y se corrigió antes de evaluar a los modelos. El [control automático](test_decisiones.py) vuelve a extraer los tres importes del enunciado y comprueba las tres asignaciones posibles. También comprueba por separado N01, N06 y N12.

Con Python 3.12 y su biblioteca estándar, desde la raíz de Inference Lab, se pueden recalcular los resultados guardados sin consultar modelos.

```console
python evaluar.py decisiones --resumir ensayos/decisiones
python evaluar.py decisiones --comparar ensayos/decisiones/sol_medio_01 ensayos/decisiones/sol_alto_01
python evaluar.py decisiones --comparar ensayos/decisiones/sol_medio_02 ensayos/decisiones/sol_alto_02
python evaluar.py reto --resumir ensayos/reto
python -m unittest -q
```

Para otra medición, usa `python evaluar.py decisiones --preparar nueva_serie` en una carpeta nueva. Completa la ficha con el modelo solicitado, esfuerzo, fecha y número de repetición. Entrega solo M.txt o N.txt en cada sesión aislada y guarda el objeto de respuesta en M.json o N.json. Ejecuta `python evaluar.py decisiones --puntuar nueva_serie`. Conserva las nuevas series aparte de los resultados originales.

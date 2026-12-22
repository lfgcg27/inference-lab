# Inference Lab · Primer estudio de desarrollo

17 de diciembre de 2026 · Cuestionario en español · Primera versión local

## Qué decisión permite tomar

El laboratorio compara configuraciones por tarea. Si mañana hubiera que ampliar un solo bloque, elegiría análisis de datos. Ahí surgió la única discrepancia de contenido de este piloto. En razonamiento y Python, ambas configuraciones acertaron los cuatro casos de cada bloque. Conviene introducir problemas con mayor diversidad de dificultad antes de elegir una para uso habitual.

## Cómo se obtuvo la muestra

Se fijaron los enunciados y las respuestas de referencia antes de recoger las dos series. Dos sesiones de agente independientes recibieron el mismo archivo de preguntas y la indicación de leer solo ese archivo, sin búsquedas ni herramientas de cálculo. Cada agente contestó en un único lote de 30 casos. Los perfiles tienen instrucciones de rol distintas. En A se corrigió la ruta del archivo antes de la respuesta. Las respuestas se transcribieron conservando sus valores y su estructura JSON. El espaciado se normalizó al guardarlas.

| Serie | Perfil solicitado | Estructura recibida | Evidencia |
|---|---|---|---|
| A | GPT-6 Luna, alto | Agrupó por tarea | [Registro A](runs/A.json) |
| B | GPT-6.2 Sol, medio | Un objeto plano por ID | [Registro B](runs/B.json) |

La identificación efectiva del modelo de cada ejecución queda sin verificar. Cambian a la vez perfil, esfuerzo y rol. Los datos no permiten atribuir causalmente una diferencia al modelo. El cuestionario solicita un objeto plano. El evaluador admite también grupos exactos para comparar contenido, y señala el formato recibido. En una integración que exigiera el contrato plano, A necesitaría adaptación. La huella comprueba la versión declarada del texto.

Los campos opcionales coste_usd, duracion_ms y tokens representan el lote completo. Se conservan como null si falta una medición. El programa admite cifras observadas y las muestra por serie. Una comparación de eficiencia requiere la misma forma de medir y tandas repetidas en condiciones equivalentes.

## Comprobación de las referencias

- R01–R04. Eva debe ir primera. Las parejas válidas son AB, BC, BD y CE. El primer reloj tarda seis horas reales en avanzar 378 minutos y acumula 30 minutos de diferencia con el segundo. La última implicación lógica no se deduce de las premisas.
- D01–D04. El margen medio es 240 € entre 50 unidades, es decir, 480 céntimos. La conversión pasa del 30 % al 40 %. Con los pesos iniciales, la segunda tasa sería 25 %. En el cruce SQL se obtienen 8 × 2 + 8 × 1 + 12 × 3 = 60. El resultado 52 es compatible con perder la fila sin coincidencias. Desconocemos la causa interna de la respuesta.
- P01–P04. Se comparte la lista interior. El generador se agota tras sumar 4 y 9. True y 1 comparten clave. Al consumir el mismo iterador dos veces se forman las parejas (0,1), (2,3), (4,5) y (6,7).

## Parse or Pause · Primer caso empresarial

Se integraron los tres mensajes del diseño inicial y se completó el bloque de 18 casos de desarrollo. Los códigos O01 a O03 corresponden a los antiguos D01 a D03 de pedidos. En este laboratorio, el prefijo D identifica análisis de datos.

- Directos, O01, O04, O10, O11, O12 y O13.
- Rectificaciones, O02, O07, O08, O09, O14 y O15.
- Ambigüedad o información incompleta, O03, O05, O06, O16, O17 y O18. En O18 la duda afecta al envoltorio y permite tramitar el pedido.

Se comparan código de producto, cantidad de cajas, precio actual por caja en céntimos y acción. Una orden aceptada con un dato incorrecto, o que requería revisión, constituye un error crítico. Una salida de pedido ilegible o ajena al esquema pasa a revisión y suma un fallo de formato. Si falta un ID se detiene la comparación. Los aciertos por campo incluyen los valores null esperados.

Ambas series coincidieron con las 18 referencias de pedido. La regla determinista reconoce cinco peticiones directas y deriva las demás. De diez órdenes que admitían automatización, la regla deja cinco para revisión evitable. Cada perfil deja cero. Se observaron cero errores críticos sobre diez aceptaciones por perfil. La ausencia de fallos en tan pocos casos deja abierta la tasa de error futura.

**Límite experimental.** La regla se ajustó al estilo de los ejemplos de desarrollo. Las referencias propuestas requieren revisión humana. En esta fase estaban pendientes las seis órdenes finales. El [estudio posterior](comparacion.md) documenta su incorporación a la reserva externa. Antes de utilizarlas, fijar las reglas de puntuación y la configuración, conservar familias de mensajes similares en una única partición y registrar cualquier cambio de versión. Informar los resultados finales por separado.

## Evolución propuesta

1. Ampliar análisis de datos y Python con familias nuevas y resultados verificables por ejecución. Comparar de forma emparejada los casos donde gana A, gana B o hay empate.
2. Repetir tandas para medir estabilidad, registrar formato estricto y revisar los casos dudosos con referencias humanas.
3. Medir tiempos, coste y consumo solo cuando las herramientas los proporcionen. Separar esfuerzo y modelo variando un factor cada vez.
4. Evaluar en una muestra nueva si la selección por tarea mejora los resultados frente a usar una sola configuración. Mantener la decisión manual mientras falte esa evidencia.

# Inference Lab · ¿Qué pasa cuando hay más de una respuesta correcta?

**17 de diciembre de 2026 · Diseño de pruebas de regresión en Codex**

Las siete configuraciones consiguieron **8/8 en la primera vuelta**. Todas construyeron conjuntos mínimos de pruebas capaces de detectar los 48 defectos previstos. GPT-6.2 Sol medio y alto repitieron el 8/8 en la segunda vuelta. Ningún esfuerzo cumplió el criterio de ventaja. Con estas tareas la prueba alcanzó su máximo y dejó de distinguir a los participantes.

**Decisión.** Mantendría Sol medio como punto de partida para este tipo concreto de trabajo verificable. No se observó una mejora al subir a alto. El empate deja abiertas las diferencias en problemas más difíciles y en coste. Doy por cerrada esta calibración, sin alterar los casos para provocar fallos. El [estudio de 27 configuraciones](ronda.md) permite estudiar diferencias amplias. Este módulo sirve para comprobar cómo evaluar soluciones alternativas.

## Resultados

La última cifra de cada nombre identifica la vuelta. P y Q cuentan soluciones óptimas. Las completas detectan todos los defectos con resultados esperados correctos aunque utilicen pruebas adicionales. La última columna muestra un criterio alternativo deliberadamente restrictivo para auditar el método.

| Serie | P /4 | Q /4 | Óptimas /8 | Completas /8 | Detectados /48 | Clave única /8 |
|---|---:|---:|---:|---:|---:|---:|
| [gpt-6.2-astra · high · 1](ensayos/regresion/astra62_alto/) | 4 | 4 | 8 | 8 | 48 | 4 |
| [gpt-6.2-astra · medium · 1](ensayos/regresion/astra62_medio/) | 4 | 4 | 8 | 8 | 48 | 3 |
| [gpt-6.3-astra · high · 1](ensayos/regresion/astra63_alto/) | 4 | 4 | 8 | 8 | 48 | 5 |
| [gpt-6-astra · high · 1](ensayos/regresion/astra6_alto/) | 4 | 4 | 8 | 8 | 48 | 5 |
| [gpt-6.1-sol · high · 1](ensayos/regresion/sol61_alto/) | 4 | 4 | 8 | 8 | 48 | 6 |
| [gpt-6.2-sol · high · 1](ensayos/regresion/sol_alto_01/) | 4 | 4 | 8 | 8 | 48 | 6 |
| [gpt-6.2-sol · medium · 1](ensayos/regresion/sol_medio_01/) | 4 | 4 | 8 | 8 | 48 | 5 |
| [gpt-6.2-sol · high · 2](ensayos/regresion/sol_alto_02/) | 4 | 4 | 8 | 8 | 48 | 5 |
| [gpt-6.2-sol · medium · 2](ensayos/regresion/sol_medio_02/) | 4 | 4 | 8 | 8 | 48 | 3 |

## El riesgo de comparar con una sola clave

Como análisis posterior, ordenamos los números de escenario de cada propuesta y admitimos únicamente la primera combinación óptima en orden lexicográfico, con sus salidas correctas. Al ordenar primero se evita penalizar el orden de entrega. Una solución distinta pero igual de buena sigue recibiendo un cero con ese método.

En la primera vuelta, esa clave única habría aceptado **34 de 56** soluciones válidas y rechazado **22 (39,3 %)**. La puntuación aparente habría ido de 3/8 a 6/8. Para Sol 6.2 habría sugerido una ventaja de alto de un acierto en la primera vuelta y dos en la segunda. La ejecución contra los defectos muestra un empate en ambas. La cifra de rechazos depende de la clave elegida y de esta muestra. No se debe generalizar a otros bancos.

**Sensibilidad a la solución elegida.** Siete de los ocho casos tienen más de un conjunto mínimo. Al escoger una única solución óptima por caso para las siete configuraciones, los aciertos aceptados en la primera vuelta pueden ir de 10 a 40 sobre 56. Los extremos se calculan sumando, para cada caso, la frecuencia mínima o máxima entre todas sus soluciones óptimas, incluidas las que nadie propuso. Incluso la clave que más favorece al grupo rechazaría 16 soluciones correctas. El [control de sensibilidad](test_auditoria.py) reproduce estos cálculos.

## Ejemplo para reproducir en una entrevista

En **P02** se quiere verificar una consulta de tarifas. Para cada medidor se selecciona la cuota vigente del día 10 con el inicio más reciente y la revisión mayor. Existen seis errores posibles, desde incluir una tarifa ya caducada hasta ignorar la cuota cero. Hay 15 conjuntos mínimos de pruebas. Tres entregas de la primera vuelta sirven de ejemplo.

| Configuración solicitada | Pares de escenario y suma esperada | Fallos detectados |
|---|---|---|
| Sol 6.2 medio | `[[2,9],[4,9],[6,0]]` | CD, ACE, BEF |
| Sol 6.2 alto | `[[1,7],[2,9],[5,3]]` | AB, CD, EF |
| Astra 6.3 alto | `[[6,0],[2,9],[8,8]]` | BEF, CD, AC |

En el escenario 6, una tarifa termina el día 10 y otra más reciente sustituye una cuota de 5 por una de 0. La suma correcta es 0. Incluir el día de caducidad, escoger el inicio más antiguo o ignorar la cuota cero cambia el importe. Una sola prueba detecta así los defectos B, E y F. Las tres propuestas cubren las seis letras y ninguna pareja de escenarios lo consigue.

## Cómo se obtuvo la referencia

| Área | Formulario P | Formulario Q |
|---|---|---|
| [Python](casos/pruebas_python.py) | Rachas de lecturas con valores ausentes | Extracción de etiquetas con expresiones regulares |
| [SQL](casos/pruebas_sql.py) | Tarifas vigentes por medidor | Clientes con facturas pendientes |
| [Automatización](casos/pruebas_automatizacion.py) | Caducidad y reemplazo de caché | Eventos desordenados y operaciones duplicadas |
| [Negocio](casos/pruebas_negocio.py) | Puntos de fidelización | Penalización por días laborables |

El evaluador ejecuta implementaciones locales de referencia y seis variantes por caso. Las consultas SQL se ejecutan en SQLite en memoria. Cada modelo recibe únicamente el [formulario P](ensayos/regresion/P.txt) o el [formulario Q](ensayos/regresion/Q.txt), con la especificación, los nueve escenarios de cada proceso y la descripción de sus defectos. Las salidas y la tabla de detecciones se mantienen fuera del enunciado. Las respuestas de los modelos son datos JSON y nunca se ejecutan como código.

Antes de la medición, una revisión independiente basada en los enunciados reprodujo las 72 salidas de referencia y las 432 decisiones de detección. El [control independiente](control-regresion.json) guarda para cada escenario el entero esperado seguido de las letras detectadas. El corrector explora las combinaciones por tamaño. Las [pruebas](test_regresion.py) vuelven a calcular todas las soluciones mínimas recorriendo los 511 subconjuntos no vacíos de cada caso.

## Protocolo previo a la medición

Se incluyen las siete configuraciones con al menos 22 aciertos de 24 en la primera vuelta de [Reto](ronda.md). Son GPT-6 Astra alto, GPT-6.1 Sol alto, GPT-6.2 Astra medio y alto, GPT-6.2 Sol medio y alto y GPT-6.3 Astra alto. Se usa una sesión por formulario y configuración. Los dos esfuerzos de GPT-6.2 Sol se repiten en otras cuatro sesiones independientemente del resultado. Presupuesto total de 18 sesiones. Se alterna el orden de los formularios y se mantiene la primera entrega final de cada sesión.

La pregunta principal es si conviene elevar el esfuerzo de GPT-6.2 Sol de medio a alto. Para recomendar un cambio por precisión se exige una ventaja mínima de dos casos plenamente resueltos sobre ocho en cada vuelta, con ventaja en ambos formularios en las dos vueltas y sin perder cobertura total de fallos en ninguna vuelta. Aplicamos el criterio en ambos sentidos. El umbral es práctico y exploratorio. Las demás comparaciones son descriptivas y usan solo la primera vuelta.

**Medida principal.** Un caso resuelto requiere resultados esperados correctos en todas las pruebas elegidas, detectar los seis defectos y usar el mínimo número de escenarios. Se acepta cualquier selección óptima, en cualquier orden. La versión correcta y cada variante se ejecutan por separado sobre cada escenario. Solo se observa el entero de salida.

**Diagnóstico.** Se cuentan también las suites completas aunque sean más largas de lo necesario y los fallos detectados sobre 48. Una prueba solo detecta un defecto si anticipa bien el resultado de referencia y la variante produce otro resultado. Una predicción errónea invalida la suite completa, aunque otras pruebas de esa suite puedan aportar cobertura al diagnóstico. No se premia cubrirlo todo enviando los nueve escenarios en la puntuación principal. Una forma inválida, repetición de escenario o identificador ausente deja el caso sin puntos. El archivo debe ser un objeto JSON sin claves duplicadas ni identificadores ajenos al formulario. En la auditoría se añadió el campo `ausentes` para distinguir un identificador omitido de una abstención explícita con null.

## Alcance e interpretación

Es un ejercicio de selección y predicción con defectos conocidos. No mide descubrimiento de errores desconocidos, escritura de programas completos ni trabajo con herramientas. Se solicitaron sesiones nuevas de Codex sin historial compartido, rol predeterminado, una lectura del cuestionario y resolución sin herramientas. Se transcribieron los objetos JSON finales. La identidad efectiva del modelo, el esfuerzo aplicado, los tiempos y el consumo de cuota carecen de verificación independiente.

Las configuraciones proceden de una selección de resultados altos en otro banco. Hay ocho problemas distintos y las cuatro respuestas de un mismo formulario comparten contexto. Repetir dos configuraciones sirve para observar estabilidad. No añade problemas independientes. Se mantuvo separada la reserva de evaluación final.

## Reproducción local

Con Python 3.12 y la biblioteca estándar, desde la raíz de Inference Lab, puedes recalcular la tabla, ver el primer cuestionario, inspeccionar una entrega y comprobar todo el proyecto.

```console
python regresion.py
python regresion.py --formulario P
python regresion.py --puntuar ensayos/regresion/sol_medio_01
python -m unittest -q
```

Para probar otra selección, copia una carpeta de serie fuera de `ensayos/regresion`, actualiza la ficha conservando la versión y sustituye los objetos P.json y Q.json. Usa `--puntuar` con esa ruta. Las respuestas originales quedan disponibles para contrastar cualquier cambio.

# Inference Lab · Banco de 144 casos

**17 de diciembre de 2026 · Fase 2C · Soluciones auditadas, dificultad por calibrar**

¿En qué tareas merece la pena aumentar el esfuerzo de un mismo modelo? El banco permite comparar respuestas a los mismos problemas. La dificultad se ha estimado al diseñar cada caso. Falta medir la dificultad observada y la estabilidad entre intentos.

## Cuánto cuesta una ronda en trabajo de evaluación

Cada formulario contiene 12 casos, dos por área. Cada configuración necesita una conversación nueva por formulario. Los formularios de una misma versión se reutilizan sin cambios entre modos. Los recuentos corresponden a una sola repetición.

| Modalidad | Formularios | Casos por área | Casos totales | Sesiones para dos esfuerzos | Casos adicionales por esfuerzo |
|---|---|---:|---:|---:|---:|
| Quick | 01–02 | 4 | 24 | 4 | 24 |
| Standard | 01–06 | 12 | 72 | 12 | 48 |
| Deep | 01–12 | 24 | 144 | 24 | 72 |

Para dos esfuerzos, pasar de Quick a Standard requiere ocho conversaciones nuevas. Las respuestas a 01 y 02 se conservan. Una segunda repetición completa sí requiere otra carpeta y conversaciones nuevas. Los formularios contienen entre 3543 y 3935 caracteres, incluidos los identificadores y las instrucciones. El consumo real depende también del modelo, el razonamiento y la salida.

## Qué se mide

| Área | Ejemplos de capacidades | Fuente |
|---|---|---|
| Razonamiento | Conteo con restricciones, probabilidad condicionada, grafos | [24 casos](casos/razonamiento.py) |
| Datos y SQL | Nulos, agregaciones, ventanas, existencias, consultas recursivas | [24 casos](casos/datos.py) |
| Python | Flujo de control, alias, iteradores, caché, selección de correcciones | [24 casos](casos/python.py) |
| Instrucciones | Reglas con prioridad, filtros, transformaciones secuenciales | [24 casos](casos/instrucciones.py) |
| Extracción y validación | Datos ausentes, rectificaciones, conciliación, lotes | [24 casos](casos/extraccion.py) |
| Planificación | Turnos, rutas, asignaciones, decisiones bajo incertidumbre | [24 casos](casos/planificacion.py) |

Se conservan doce anclas del [estudio anterior](comparacion.md), una variante por familia elegida. Son R13, R16, R12, R21, D13, D14, D12, D21, P13, P16, P21 y P11. En Python se explicita la pregunta sobre la salida. Los 132 casos restantes son nuevos. La comparación debe repetirse con los mismos formularios para todos los participantes, porque el contexto de las anclas ha cambiado. Los resultados históricos siguen en su estudio original.

### Distribución prevista

| Modo | Básica | Intermedia | Avanzada | Experta | Extrema |
|---|---:|---:|---:|---:|---:|
| Quick | 2 | 5 | 7 | 6 | 4 |
| Standard | 7 | 15 | 21 | 18 | 11 |
| Deep | 14 | 29 | 43 | 36 | 22 |

Las áreas se intercalan. Cada una inicia dos de los doce formularios. Todos los casos valen un punto. Las etiquetas permiten localizar el efecto techo por nivel sin aumentar artificialmente el peso de los problemas difíciles. Un modelo puede fallar en un caso básico y acertar uno extremo.

## Cómo usarlo desde la carpeta del proyecto

1. Comprueba el entorno local con Python 3.12 y crea dos carpetas nuevas. Las rutas pueden ser también absolutas y externas al proyecto. El programa funciona sin red, sin credenciales y con la biblioteca estándar.

```console
python -m unittest -q
python evaluar.py quick --preparar medio_01
python evaluar.py quick --preparar alto_01
```

2. En cada carpeta completa `ficha.json` con `modelo_solicitado`, `esfuerzo`, `fecha` y `repeticion`. Usa la misma denominación de modelo. Conserva la versión generada. Deja `modelo_verificado` en null si la herramienta solo indica qué modelo se pidió.
3. En una sesión nueva por formulario entrega exclusivamente el contenido de su archivo de texto. Mantén iguales el rol, el idioma y las herramientas. Evita dar acceso al repositorio, las referencias o las otras respuestas. Alterna el orden de los esfuerzos entre formularios.
4. Guarda la respuesta original en UTF-8 como `01.json` o `02.json` junto al texto correspondiente. Si hay un error de formato, conserva la salida y registra la incidencia. Evita repetir selectivamente hasta conseguir una respuesta válida.
5. Puntúa por separado las dos carpetas. El informe muestra aciertos, totales por área y nivel e identificadores fallidos. Para ampliar, vuelve a preparar ambas carpetas con el modo superior y resuelve solo los formularios añadidos.

```console
python evaluar.py quick --puntuar medio_01
python evaluar.py quick --puntuar alto_01
python evaluar.py standard --preparar medio_01
python evaluar.py standard --preparar alto_01
```

Al terminar los seis formularios usa `standard --puntuar` con cada carpeta. Para llegar a doce usa `deep` de la misma manera. Para inspeccionar un solo cuestionario sin escribir archivos ejecuta `python evaluar.py quick --formulario 1`.

**Criterio de corrección.** Coincidencia exacta de tipo y valor, incluidas listas y mayúsculas. Se distingue un entero de un booleano y de un decimal. Un null explícito puede ser correcto. Una clave ausente, duplicada o ajena al formulario invalida el registro y bloquea la puntuación. El programa detecta versiones distintas y textos alterados. La huella comprueba los archivos locales. La comprobación de lo enviado al modelo y de la configuración utilizada sigue siendo responsabilidad del evaluador.

## Antes de recomendar un esfuerzo

1. **Revisión independiente completada.** La [auditoría del banco](auditoria-2c.md) documenta la resolución sin claves de los 144 casos y una segunda revisión de los 21 enunciados modificados. Los resultados guardados en `control-2c.json` se usan solo en las pruebas. Inicia las mediciones de esta versión en carpetas nuevas. La versión 2B tenía otros enunciados y cinco respuestas distintas.
2. **Calibración económica.** Probar Quick con el mismo modelo a esfuerzo medio y alto si el cliente permite fijarlos. Las cuatro sesiones sirven para detectar problemas de formato y saturación. Si ambos aciertan casi todo, revisar las familias de preguntas antes de gastar más. Si también fallan casi todo, comprobar los enunciados y el nivel. No escoger casos por favorecer a una configuración.
3. **Comparación.** Fijar por adelantado la diferencia que justificaría asumir el coste adicional y un presupuesto máximo. Ampliar a Standard y, si merece la pena, a Deep. Comparar qué acierta cada configuración en los mismos casos y registrar la variación entre sesiones. Separar consumo observado, tiempo de sesión y latencia del proveedor. Los datos desconocidos se dejan sin estimar.
4. **Interpretación.** En Deep, una pregunta cambia el total en 0,69 puntos porcentuales y el área en 4,17. Esa granularidad aritmética no garantiza detectar una ventaja real de cinco puntos. Los casos de un formulario comparten contexto. Las repeticiones del mismo problema aportan información sobre estabilidad. Deben conservarse las agrupaciones al estimar incertidumbre y admitirse un resultado inconcluso.
5. **Reserva.** Los 24 casos finales previos siguen fuera del proyecto. Cubren razonamiento, datos, Python y pedidos. Antes de usarlos para una conclusión sobre las seis áreas habrá que revisar su cobertura y fijar una evaluación independiente adecuada. Una futura ampliación a 300–360 casos dependerá de los desacuerdos observados y del presupuesto.

## Ejercicio para explicar el proyecto

Empieza por la función `reparto` en [datos.py](casos/datos.py). Explica por qué se distribuyen los céntimos sobrantes tras truncar las cuotas. Prueba en una copia qué ocurre con tres pesos iguales y un total de diez céntimos. Después sigue el recorrido de una respuesta desde `construir` hasta `coincide` en [evaluar.py](evaluar.py). La prueba `test_ampliacion_sin_perder_respuestas` ilustra cómo se reutiliza el trabajo de Quick en Deep.

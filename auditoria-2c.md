# Inference Lab · Auditoría de las soluciones

**17 de diciembre de 2026 · Banco de desarrollo · Fase 2C**

**Dictamen.** El banco está listo para un piloto de calibración. Las 144 respuestas de referencia coinciden en tipo y valor con una resolución independiente. Aún se desconoce si el banco distingue de forma estable dos esfuerzos cercanos del mismo modelo.

## Qué se comprobó

Tres revisores de IA, en sesiones sin historial compartido, recibieron cada uno 48 enunciados con sus identificadores. No se les facilitaron las claves, las etiquetas de dificultad ni los resultados del piloto. Se les permitió usar Python 3.12 y SQLite para verificar resultados. Un cuarto revisor volvió a resolver los 21 enunciados modificados con el mismo procedimiento.

| Revisión | Casos | Coincidencias exactas |
|---|---:|---:|
| Razonamiento e instrucciones | 48 | 48 |
| Python y planificación | 48 | 48 |
| Datos y extracción | 48 | 48 |
| Segunda revisión de los enunciados editados | 21 | 21 |

La última fila vuelve a comprobar parte de las anteriores. Hay 144 casos distintos. Los cálculos incluyeron enumeración de opciones factibles, simulación de estados, fracciones exactas, ejecución de los fragmentos de Python revisados y consultas sobre SQLite en memoria. En los ejercicios de código se utilizó el mismo entorno de referencia que en el proyecto. El control demuestra concordancia con ese entorno. No aporta evidencia de rendimiento de un modelo sin herramientas.

## Qué cambió

La revisión de la versión inicial confirmó sus claves bajo la interpretación prevista. Detectamos dos problemas que una comprobación de las cifras por sí sola puede pasar por alto.

- **Una condición admitía dos interpretaciones.** En F02_12, entre 5040 disposiciones con un asiento fijo, hay 320 con distancia exactamente dos y 680 con distancia al menos dos. El nuevo texto exige que el trayecto más corto tenga exactamente dos pasos. En F09_08 se precisa que el giro ocurre al terminar cada ronda, porque esperar a la última produce una lista distinta.
- **Algunas reglas podían omitirse sin perder el punto.** Se ajustaron los datos de cinco ejercicios para distinguir el razonamiento correcto de un atajo. El resto de los cambios aclara las instrucciones, por ejemplo si se espera un texto continuo o una lista.

| Caso | Qué comprueba ahora | Clave anterior | Clave revisada |
|---|---|---:|---:|
| F03_03 · Factura | El descuento deja 310,5 céntimos en A. Redondear el medio céntimo hacia arriba da 311, más 95 de B. | 396 | 406 |
| F05_08 · Reparto | Un solo centro cuesta 47. Dividir la carga permite bajar el transporte a 27, pero activar el segundo centro añade 23. | 36 | 47 |
| F07_06 · Retratos | Siete sesiones de 22 minutos y seis limpiezas de cinco ocupan exactamente los 184 minutos disponibles. | 6 | 7 |
| F08_05 · Proyectos | Sin sustitución gana BD con un mínimo garantizado de 9. Partiendo de BC, se puede cambiar C por A en el mercado alto y garantizar 10. | AC | BC |
| F10_03 · Bonos | Un bono semanal desde el día 1 y otro de tres días desde el 8 cubren la demanda por 65. Con bonos diarios se pagarían 72. | 72 | 65 |

Los otros 16 identificadores editados fueron F01_05, F02_04, F02_12, F03_08, F04_01, F05_01, F05_07, F05_11, F06_01, F06_11, F08_08, F09_08, F10_02, F10_09, F10_10 y F11_07. Se precisó también el formato JSON común de los doce formularios. Se conservaron los identificadores, las áreas, los niveles previstos y el orden de los casos.

## Cómo repetir la comprobación

Desde la carpeta del proyecto, con Python 3.12, ejecuta la suite y consulta la versión.

```console
python -m unittest -q
python evaluar.py deep
```

[El archivo de control](control-2c.json) recoge las respuestas independientes de los 123 casos intactos y las del cuarto revisor para los otros 21. [Las pruebas](test_evaluar.py) contrastan los 144 identificadores con esas respuestas y reproducen los casos límite. El corrector ordinario sigue usando sus propias referencias. Los archivos de control y las soluciones deben permanecer fuera de las sesiones evaluadas.

| Huella SHA-256 del banco y las instrucciones | Versión |
|---|---|
| `ff7d1440d4a3ba6669b19fcd7b0fd89d7dc79d577b769275ae9f545e0be59e74` | 2B inicial |
| `eecf3038626ea298594112eb35ce9a50e56e29c78aa13779a21568aab8972916` | 2C auditada |

Usa carpetas nuevas para 2C. Cambiar manualmente la huella de un ensayo antiguo invalidaría la comparación.

## Qué queda por medir

En Quick hay solo cuatro problemas por área. Algunos son controles sencillos. En el otro extremo, problemas como F01_01 exigen contar muchas combinaciones y F07_08 encadena varias ventanas SQL. Su dificultad sin herramientas puede dominar la de otros casos del mismo formulario. Las preguntas con listas largas también pueden perder el punto por un único elemento. En la calibración conviene revisar los fallos por caso y por formato, además del total.

La siguiente prueba propone dos esfuerzos del mismo modelo, con idéntico rol y acceso a herramientas, en cuatro sesiones nuevas. Antes de ampliar a Standard se revisarán la saturación, los fallos de formato y los desacuerdos en ambos sentidos. La [guía de uso](banco-144.md) explica cómo ampliar sin repetir formularios. La reserva final quedó fuera de esta auditoría.

# Inference Lab · Nivel avanzado 9B.1-v1

Fecha de diseño 22 de diciembre de 2026. **Próxima calibración propuesta, 9B.2.** Este documento fija las reglas antes de recoger respuestas. El material es ficticio, independiente de la demostración y de los cuestionarios básicos. Los controles de 9B.1 son simulaciones locales. No hay puntuaciones de participantes en esta carpeta.

## Pregunta y decisión

¿Aportan estos dos ejercicios diferencias útiles para escoger una configuración en pedidos o conciliación? En la prueba básica alcanzaron el máximo 5 de 6 en pedidos y 5 de 5 entregas completas de SQL. El nivel avanzado tiene otras preguntas y otro corrector. Cada nivel conserva su propia tabla. Separar una versión no es evidencia de que separe mejor los modelos.

## Próxima tanda propuesta

Repetir la muestra y el orden del piloto anterior permite describir ambos niveles con los mismos perfiles solicitados. Cada celda es un envío a una sesión nueva. El segundo formulario se entrega sin historial del primero. Hay seis envíos por módulo, doce en total como máximo. La tanda queda pendiente de autorización, con cuota incluida y sin recurrir a servicios de pago.

| Orden | Modelo solicitado | Esfuerzo | Primero | Segundo |
|---|---|---|---|---|
| 1 | GPT-6 Luna | Alto | Pedidos | SQL |
| 2 | GPT-6.2 Sol | Medio | SQL | Pedidos |
| 3 | GPT-6.3 Astra | Alto | Pedidos | SQL |
| 4 | GPT-6.1 Sol | Bajo | SQL | Pedidos |
| 5 | GPT-6.2 Sol | Alto | Pedidos | SQL |
| 6 | GPT-6.3 Astra | Medio | SQL | Pedidos |

1. En esta carpeta ejecutar `python -B verificar.py` y `python -B -m unittest -v test_avanzado`. Verificar perfiles, canal y límites antes de empezar. Congelar la asignación de códigos anónimos a perfiles y orden.
2. Mantener el canal de 9B, sesiones de Codex sin historial heredado y el mismo rol. Entregar únicamente una copia del TXT correspondiente en un directorio aislado. Usar la misma instrucción de lectura que en 9B con la ruta de esa copia. Sin acceso autorizado al corrector, respuestas, historial o este informe. Resolver sin herramientas después de la lectura. Documentar las limitaciones reales del aislamiento.
3. Guardar la transcripción visible original por código, fecha, orden, canal, módulo, versión, huella del TXT, perfil solicitado y estado. Dejar sin informar modelo y esfuerzo efectivos, coste, tiempo o tokens cuando el canal no los acredite. Sin reintentos, pistas ni reparación manual. Si una configuración falta, registrar la incidencia.
4. Corregir por código antes de unir los perfiles. Usar `python -B corregir.py pedidos respuesta.txt` o `python -B corregir.py sql respuesta.txt`. El comando acepta UTF-8 y muestra el desglose. Un fallo de transporte no recibe puntuación. Un JSON ilegible, objeto vacío, ID ajeno o clave repetida invalida el formulario. El corrector distingue por ID abstención explícita, ausencia, formato inválido y respuesta válida. Separar la cobertura de la calidad. Conservar los aciertos parciales y el denominador observado sin imputar aciertos ni errores de negocio a las omisiones.

## Lectura de resultados

**Pedidos.** El registro exacto exige las tres cantidades finales, mercancía, portes, acción y el conjunto completo de motivos. Informar de los registros exactos sobre los válidos, acciones acertadas y errores por campo. Una tramitación es crítica si se acepta algo que requería revisión o se acepta con cantidades o importes erróneos. Si solo fallan los motivos, cambia la exactitud del registro. Las siete solicitudes tramitables permiten medir las aprobaciones operativamente correctas y las revisiones evitables. La tasa de riesgo divide las críticas entre las aceptaciones válidas emitidas y queda indefinida si no hubo ninguna. P13 y P14 son un contraste deliberado. No tratar los mensajes relacionados como réplicas independientes.

**Conciliación.** Publicar por separado tres resultados.

- Cierres exactos sobre diez. Exigir tanto el total como las facturas pendientes. Mostrar ambos componentes.
- Diagnósticos exactos sobre cuatro. Cada uno exige el conjunto de todas las parejas compatibles. Registrar omisiones y falsas atribuciones.
- Selección de pruebas T. Informar de variantes defectuosas detectadas sobre 21, comparaciones distinguidas sobre 231, cantidad de cierres y mínimo. Una selección mínima distingue las 22 versiones con el menor tamaño posible. Para usarla como prueba de regresión sus totales previstos también deben ser correctos. Las dos propiedades se informan aparte para evitar penalizar dos veces un mismo error. Una selección mayor puede servir sin ser mínima.

El corrector usa únicamente consultas fijas en SQLite. El participante interpreta y diagnostica SQL dentro de los seis cambios descritos. Este banco no evalúa escritura libre de consultas ni todos los posibles defectos de un sistema contable.

## Filtros para decidir si ampliar

Evaluar los módulos por separado. Criterios prácticos del piloto, sin pretensión de significación estadística.

1. **Cobertura.** Se requieren cinco o más entregas válidas del bloque principal entre seis intentos. El bloque principal exige los 14 pedidos, o los 10 cierres y los 4 diagnósticos. Analizar T aparte con su propio denominador para que una pregunta especialmente difícil no descarte datos útiles. Si faltan entregas, revisar formato, longitud y abstenciones antes de ampliar.
2. **Techo o suelo.** Revisar si al menos cuatro de cinco o cinco de seis llegan al máximo del bloque principal, o si esa proporción logra cero aciertos completos. El máximo es 14 pedidos exactos, o diez cierres y cuatro diagnósticos exactos. Comprobar además si un subapartado está saturado aunque el módulo no lo esté.
3. **Utilidad.** En pedidos exigir desacuerdos de exactitud en dos o más mensajes y variación en aprobaciones operativamente correctas o en errores críticos. En SQL exigir una distancia entre extremos de al menos dos cierres exactos o dos diagnósticos exactos. Una diferencia exclusiva en T no basta para justificar 21 envíos más. Revisar los ejemplos concretos por si hay ambigüedad.
4. **Esfuerzo.** Comparar medio y alto dentro de cada modelo por separado. Si solo difieren perfiles alejados, describir ese alcance. Una diferencia puntual entre esfuerzos justifica proponer una repetición independiente con orden invertido. No atribuir una ventaja estable a un esfuerzo con esta única vuelta. No modificar preguntas para forzar un desempate.

Si el módulo supera los filtros y se conserva la versión y el canal, se podrán aprovechar las seis ejecuciones y plantear otras 21. Cualquier cambio de casos, instrucciones sustantivas o corrección inicia una serie distinta. Conservar las incidencias y separar las repeticiones. No mezclar estos datos con el archivo básico ni con las respuestas históricas de 8G.

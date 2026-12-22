# Inference Lab · Piloto de esfuerzo y propuesta de ronda amplia

**17 de diciembre de 2026 · Banco 2C · Calibración inicial en Codex**

**GPT-6.2 Sol obtuvo 24/24 en ambos esfuerzos solicitados.** Los dos registros coinciden en los 24 valores, incluidos los seis casos etiquetados como expertos y los cuatro extremos. En esta ronda, Quick agotó el margen de mejora. Los datos no permiten afirmar que ambos esfuerzos sean equivalentes ni recomendar uno por coste.

| Esfuerzo solicitado | Formulario 01 | Formulario 02 | Aciertos | Aciertos exclusivos |
|---|---:|---:|---:|---:|
| Medio | 12/12 | 12/12 | 24/24 | 0 |
| Alto | 12/12 | 12/12 | 24/24 | 0 |

Cada configuración acertó cuatro preguntas en cada una de las seis áreas. Se recibieron cuatro objetos JSON válidos en el primer intento. Esta observación procede de una sola repetición y dos formularios por configuración. En ese momento quedaban 120 casos por probar en esta comparación.

**Actualización posterior.** El diagnóstico del formulario 12 y el [estudio con las 24 preguntas adicionales](reto.md) ya están disponibles. La [ronda de 27 configuraciones](ronda.md) ya se completó.

### Plan original antes de ampliar

Aplazaría la ronda de 27 configuraciones hasta comprobar si hay margen entre esfuerzos. Propongo usar como diagnóstico el formulario 12 del banco de desarrollo, elegido por su composición previa a la medición. Tiene cuatro casos clasificados como extremos y dos expertos, con dos preguntas por área. Se puede consultar con `python evaluar.py deep --formulario 12`. No forma parte de la reserva final.

1. Probar ese formulario en dos sesiones nuevas, una por esfuerzo. Tratarlo como diagnóstico separado. Una puntuación parcial del formulario 12 no es una puntuación Deep.
2. Si ambos vuelven a lograr el máximo, revisar la dificultad de las familias saturadas antes de ampliar. Si aparecen diferencias, comprobar si se mantienen con otras preguntas y repeticiones. No seleccionar preguntas por favorecer a un modelo o esfuerzo concreto.
3. Fijar una versión y un conjunto común con margen suficiente antes de invertir en la comparación general. Mantener el piloto histórico aunque cambie la versión.

### Cómo se obtuvo la muestra

Se solicitó `gpt-6.2-sol` en cuatro conversaciones de Codex sin historial compartido, con el mismo rol predeterminado. El orden de lanzamiento fue medio y alto en el formulario 01, alto y medio en el 02. Hubo sesiones concurrentes. Cada sesión recibió la ruta de un único archivo de preguntas para su lectura. Se pidió resolverlo sin búsquedas, delegación ni herramientas de cálculo. Los textos de ambos esfuerzos coinciden byte a byte. Se transcribieron los objetos JSON devueltos en la primera respuesta de cada sesión.

Tras responder, los cuatro agentes declararon haber usado únicamente la lectura del archivo. Esa declaración se recoge sin verificación independiente de la ejecución.

Los registros identifican el modelo y el esfuerzo **solicitados**. La identidad efectiva, los tokens, el consumo de cuota, el coste y la latencia del proveedor no se pudieron verificar. La lectura del archivo de entrada forma parte del procedimiento. El resultado corresponde a esta ejecución en Codex y no se extrapola a otros clientes.

| Esfuerzo | Metadatos | Formulario 01 | Formulario 02 |
|---|---|---|---|
| Medio | [Ficha](ensayos/medio_01/ficha.json) | [Respuesta](ensayos/medio_01/01.json) | [Respuesta](ensayos/medio_01/02.json) |
| Alto | [Ficha](ensayos/alto_01/ficha.json) | [Respuesta](ensayos/alto_01/01.json) | [Respuesta](ensayos/alto_01/02.json) |

### Cómo reproducir el cálculo

Desde la carpeta del proyecto, con Python 3.12 y su biblioteca estándar, ejecuta las dos puntuaciones.

```console
python evaluar.py quick --puntuar ensayos/medio_01
python evaluar.py quick --puntuar ensayos/alto_01
```

Estos comandos puntúan los registros locales sin invocar modelos. [Guía del banco](banco-144.md) · [Auditoría de las referencias](auditoria-2c.md)

## Propuesta de ronda amplia

**Actualización.** La [comparación de las 27 configuraciones](ronda.md) se realizó sobre Reto, tras observar que Quick se saturaba. Se aprovecharon seis series previas. La ampliación a Standard queda como propuesta.

**Diseño original.** El 17 de diciembre de 2026 el catálogo de delegación de esta sesión de Codex ofrecía nueve modelos con los tres esfuerzos siguientes. La disponibilidad se comprobará de nuevo antes de empezar. Si la pregunta se refiere a la experiencia dentro de la aplicación ChatGPT, habrá que comprobar allí su selector y registrar una serie separada.

| Modelo solicitado | Bajo | Medio | Alto |
|---|:---:|:---:|:---:|
| GPT-6.3 Astra | ✓ | ✓ | ✓ |
| GPT-6.2 Astra | ✓ | ✓ | ✓ |
| GPT-6.2 Sol | ✓ | ✓ | ✓ |
| GPT-6.1 Terra | ✓ | ✓ | ✓ |
| GPT-6.1 Sol | ✓ | ✓ | ✓ |
| GPT-6 Astra | ✓ | ✓ | ✓ |
| GPT-6 Sol | ✓ | ✓ | ✓ |
| GPT-6 Luna | ✓ | ✓ | ✓ |
| GPT-5.6 Luna | ✓ | ✓ | ✓ |

Las marcas indican combinaciones propuestas. Se usarían `low`, `medium` y `high` como niveles comunes. Dejaría `xhigh` para contrastes concretos si el salto a alto aún aporta mejoras y los recursos lo permiten.

### Presupuesto por etapas

| Etapa | Alcance | Sesiones nuevas | Respuestas nuevas |
|---|---|---:|---:|
| Comparación común | 9 modelos × 3 esfuerzos × 24 casos | 54 | 648 |
| Ampliación a Standard | 3 modelos × 3 esfuerzos × 48 casos adicionales | 36 | 432 |
| Estabilidad en Standard | Los mismos 3 modelos y esfuerzos, otra vez con 72 casos | 54 | 648 |
| Total si se hacen las tres | 27 configuraciones exploradas y 9 repetidas | 144 | 1728 |

Son estimaciones de volumen para una ronda nueva tras la calibración. Quedan fuera las cuatro sesiones del piloto y las dos propuestas para el diagnóstico adicional. Los tokens, el tiempo de razonamiento y la cuota consumida pueden variar incluso entre sesiones con el mismo número de preguntas.

Para la ampliación propongo fijar de antemano GPT-6 Luna, GPT-6.2 Sol y GPT-6.3 Astra. Así se cubren tres familias, se mantiene el modelo de interés y se evita escoger a los ganadores de una muestra pequeña. Si la prioridad cambia, se debe documentar la nueva selección antes de ver las puntuaciones.

### Reglas para interpretar la muestra

- Usar las mismas preguntas, versión, instrucciones, rol y condiciones de herramientas. Abrir una conversación por formulario. Alternar el orden de los esfuerzos y repartir las familias entre bloques de ejecución.
- Mantener separados los resultados de Quick y Standard. Comparar modelos al mismo esfuerzo y esfuerzos dentro del mismo modelo. Contar los aciertos exclusivos en ambos sentidos, los fallos comunes y las respuestas con formato inválido.
- Las 648 respuestas de la primera etapa corresponden a **24 problemas distintos**. Ampliar a 72 añade diversidad. La repetición permite comprobar si los resultados se mantienen. Los casos de una misma sesión comparten contexto.
- Registrar el modelo solicitado y el verificado por separado, con consumo y tiempos solo cuando estén disponibles. Conservar intentos fallidos y sus motivos. No equiparar solicitudes con gasto en créditos.
- Si los resultados son muy próximos, informar de la incertidumbre. Para estudiar una decisión concreta se puede añadir Deep a ambos lados de la comparación, 72 casos adicionales por configuración. Mantener la reserva final separada.

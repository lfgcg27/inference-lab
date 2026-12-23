# Inference Lab

[English walkthrough](https://lfgcg27.github.io/lab/en.html#ejemplo) · [Abrir la demo](https://lfgcg27.github.io/lab/) · [Recorrido en 90 segundos](https://lfgcg27.github.io/lab/index.html#ejemplo) · [Portfolio](https://lfgcg27.github.io/)

## Evaluación reproducible de respuestas de IA

**Para empezar**, abre `index.html` desde la carpeta que has descargado y descomprimido. En «Crear mi estudio», elige dos configuraciones guardadas y pulsa «Generar informe». La demo funciona en el navegador sin cuentas ni pagos.

Esta edición incluye la evaluación local, los casos de negocio y las respuestas archivadas. Puedes importar respuestas de otros chats a mano. El programa no se conecta a tus cuentas. Utiliza datos ficticios. El JSON que guardes puede incluir todas las respuestas.

Inference Lab permite comparar qué acierta cada modelo, qué deja sin responder y qué errores importan al automatizar una tarea. Cada ejemplo ofrece las respuestas guardadas y una referencia que se puede volver a calcular.

- **Comparación de modelos.** Dos ajustes de GPT‑6.2 Sol empataron a 22/24 en la primera ronda de Codex, con cuatro diferencias en las preguntas acertadas. Al repetir las mismas preguntas, las notas fueron 20/24 y 24/24. [Ver las respuestas](explorar.html#empate)
- **Revisión de pedidos.** En 18 mensajes ficticios, aceptar cada mensaje cuyos tres campos había rellenado Sol habría confirmado tres pedidos por error. La reserva condicionada a existencias permite ver por qué. [Probar el caso de pedidos](parse-or-pause.html)
- **Diseño de pruebas de regresión.** En ocho ejercicios de SQL, Python, automatización y negocio, las 56 propuestas iniciales eran óptimas. Aceptar solo la primera combinación mínima por orden numérico habría descartado 22 de 56. En los dos ejercicios SQL habría descartado 4 de 14. [Probar el ejemplo de facturación](explorar.html#laboratorio)

## Inventario y confianza / Inventory and confidence

Dos respuestas afirman estar un 100 % seguras. Una necesita cuatro unidades de inventario que nunca entraron. El caso muestra cómo verificar el balance y por qué pasar ese control no basta para certificar la respuesta.

Two answers claim 100% confidence. One requires four units that never came in. The case shows how to verify the stock balance and why passing it does not establish a correct answer.

[Caso en español](https://lfgcg27.github.io/lab/lab-1.html) · [Case study in English](https://lfgcg27.github.io/lab/lab-1-en.html)

## Tres minutos de margen / Three minutes to spare

Una imprenta puede terminar un pedido más justo a tiempo. Compara los planes de dos modelos en doce jornadas simuladas. Prueba la comprobación que recupera el pedido y observa cómo cambia la conclusión al usar la única repetición disponible.

A print shop can finish one more job just in time. Compare two models’ schedules across twelve simulated days. Try the check that recovers the missed job and see how the conclusion changes when you use the one available repeat.

[Caso en español](https://lfgcg27.github.io/lab/lab-4.html) · [Case study in English](https://lfgcg27.github.io/lab/lab-4-en.html)

## Tres comparaciones con datos guardados

Abre [Crea tu estudio](comparar.html), elige una pareja y pulsa **Generar informe**. En el menú del estudio, abre **Pedidos** o **Laboratorio SQL**. No necesitas cuenta, conexión ni pegar respuestas.

- **Luna alto y Sol 6.2 medio**. Inspecciona el pedido 12. Aprobar el pedido era correcto, pero Luna habría cobrado 1,25 € de menos. En SQL dejó parte de la tarea en blanco.
- **Astra 6.3 medio y alto**. Ambos calcularon bien diez cierres. En SQL cambia el cierre 9 por el 10 para comprobar cómo se distinguen dos causas que parecían iguales.
- **Sol 6.2 medio y alto**. Ambos resolvieron las tareas avanzadas. Esta prueba no permite concluir que el esfuerzo adicional mejore los resultados.

La general tiene 27 configuraciones. El archivo avanzado incluye seis de ellas y conserva una respuesta por tarea y configuración, con datos ficticios. El modelo y el esfuerzo son los solicitados en Codex. Las pruebas corresponden a tandas diferentes. Los resultados avanzados se consultan desde esta aplicación y se mantienen separados de los cuestionarios anteriores y del JSON descargado.

Con Python 3.12, ejecuta `python -B -m unittest test_archivo_avanzado` para comprobar los originales contra la web. El comando `python -B exportar_avanzado.py` regenera la referencia del navegador. La carpeta `avanzado` contiene las preguntas, las capturas, el registro de asignación y el corrector.

**Mi contribución.** Impulsé el proyecto para investigar las diferencias entre modelos y niveles de esfuerzo. Decidí incorporar casos empresariales, conservar los errores por pregunta y presentar los resultados mediante una demostración que cualquiera pudiera explorar. Usé asistencia de IA para desarrollar el código, preparar los casos y verificar los cálculos.

[Demostración en 90 segundos](index.html#ejemplo) · [Método de evaluación](explorar.html#metodo) · [Auditoría técnica](auditoria-tecnica.md) · [Reproducción local](#reproduce-the-results)

**Two model settings scored 22/24. Would they make the same mistakes?**

Inference Lab lets you inspect individual answers, compare reasoning effort and test when an automated decision needs human review. The examples use synthetic tasks in Spanish. The [guided walkthrough](https://lfgcg27.github.io/lab/en.html#ejemplo) and [order exercise](https://lfgcg27.github.io/lab/parse-or-pause-en.html) are available in English. The study builder and detailed reports use Spanish.

## A 90-second walkthrough

Open [the guided example](index.html#ejemplo) in a browser. It works offline and uses archived answers.

- **Model evaluation.** Switch between the two runs. The first tie hides four changes in which questions Sol answered correctly. The second run breaks the tie. Two runs cannot establish a general advantage.
- **Order review.** Decide whether to confirm a conditional order. A policy that accepted whenever Sol extracted all three fields would have accepted three requests incorrectly in 18 synthetic messages.
- **SQL testing.** Change one expected bill from €0 to €5. Two of six seeded defects go undetected. The comparison uses results computed in SQLite.

Follow the links in each step to inspect the answers, the order policies or the SQL test cases. The [technical guide](GUIDE.md) covers local execution, the scoring rules and reproducing the results.

## Try it locally

Extract the entire ZIP first if you received an archive. Open **[index.html](index.html)** in a modern browser with JavaScript enabled. Keep the directory structure intact. Choose **Elegir servicios** to select ChatGPT, Gemini or Claude, or open **Explorar ejemplos** to go straight to the experiments. Preferences tailor the shortcuts in **Crear mi estudio**. Choosing a service never connects an account. The examples work offline, without setup or API calls.

Open **Ver resumen** in your study to review accuracy, errors, time and available usage by task. In **Historial**, open a previous study or import several saved JSON files and use **Comparar con el actual**. Entries stay in the tab by default. **Conservar** is optional on a stable browser address. In temporary sessions download your studies to keep them. See the [history guide](GUIDE.md#study-summary-and-history).

The four points on the animated lines open the following experiments. Generating or opening a saved study brings up its own menu.

1. **[Misma nota, distintos errores](explorar.html#empate)** — GPT-6.2 Sol at medium and high effort tied in the first Codex round. Select a question to compare both answers against the reference. Choose **Segunda prueba**. On the same questions, the scores changed to 20/24 and 24/24.
2. **[Crear mi estudio](comparar.html)** — Choose two or more archived configurations and select **Generar informe**. Compare answers like for like. Six of the 27 configurations also have advanced order and SQL results from a separate session. The study menu indicates coverage. **Guardar estudio** exports your study as JSON.
3. **[¿Tramitar o revisar?](parse-or-pause.html)** — Inspect 18 synthetic customer messages. Start with O06. Product, quantity and price are present, but the customer made the order conditional on stock. See which policies would process it.
4. **[Laboratorio SQL](explorar.html#laboratorio)** — Change the expected bill from €0 to €5 in the example with two meters. Two of six defects escape detection. The browser uses precomputed SQLite results.

## What the comparison measures

The [first-round table](explorar.html#modelos) covers nine requested Codex models at three effort settings. Each received the same two 12-question forms. The [method](explorar.html#metodo) awards one point for an exact match, including type and list order. Omissions score zero. Each of 12 tasks has two versions with different inputs. For example, matching three payments to invoices requires a different combination when the payment amounts change. Repeating them tests consistency on those questions. Generalizing to other tasks requires fresh examples.

The order pilot and SQL experiment have separate scoring rules. The archive records requested settings. Actual model identity was not independently verified. The demo includes no personal account studies.

## Reopen a multi-part study

In [Crear mi estudio](comparar.html), select **Abrir estudio guardado** and open [ejemplo-estudio.json](ejemplo-estudio.json). The study menu shows the available results. Open **Análisis de errores** to see how Sol at low and medium effort scored 20 and 22, with six differences in which questions it answered correctly. Select any two runs for a side-by-side comparison. Orders compares the saved runs and accepts pasted replies to a synthetic questionnaire. [Laboratorio SQL](comparar.html#sql) compares the proposed tests for billing and collections. Select a score to inspect each prediction and the defects it catches. **Guardar estudio** keeps the three sections in the same file. The [technical guide](GUIDE.md#multi-part-study-files) explains how to add historical runs and check the file offline.

## Reproduce the results

From this directory with Python 3.12, run the tests and rebuild the browser data from the included records. Only the standard library is required.

```console
python -m unittest -q
python exportar_panel.py
python -B exportar_avanzado.py
```

See the [technical guide](GUIDE.md) for study files and additional experiments. You can [import answers from another chat](GUIDE.md#comparing-providers). An external chat may consume your own allowance. Keep credentials and personal information out of study files.

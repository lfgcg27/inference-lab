# Inference Lab · Technical guide

[Quick start](README.md) · [Home](index.html)

**Which configuration works best for a given task, and when should a system ask a person to review its answer?**

This small, offline evaluation lab scores saved Spanish responses across reasoning, data analysis, Python and order extraction. It includes a rule-based baseline for orders, per-case disagreements and a task-specific comparison that preserves ties.

[Explore the business case · Parse or Pause](parse-or-pause.html) · [Technical audit and limitations (Spanish)](auditoria-tecnica.md) · [Original study notes (Spanish)](estudio.md)

The four main modules contain **200 development tasks** (144 + 24 + 24 + 8). Coverage varies by experiment. The 27-configuration comparison uses 24 shared questions. The earlier paired study supplied 12 anchors for the 144-task bank, so counts across studies overlap.

## Advanced examples

Open [the comparator](comparar.html). Choose one of three pairs and generate the report. The 14-order and SQL reconciliation examples use six of the 27 archived configurations. Each task has one recorded response per configuration. Requested model and effort are labels from Codex. The actual settings were not independently verified. An abstention, an incorrect answer and a missing run are different outcomes.

The advanced view is a read-only reference from a separate session. The lookup requires a matching general archive ID, metadata, form states and response contents. Manually entered answers and runs from external chats do not inherit results. A downloaded JSON file keeps its existing format. Reopen it with this version to consult the reference again. The earlier order and SQL tasks stay in separate expandable sections.

Run `python -B -m unittest test_archivo_avanzado` to replay the recorded responses and verify the browser data. Run `python -B exportar_avanzado.py` to rebuild that file. No network access or additional packages are needed.

## Start a comparison

[Welcome](index.html) introduces the lab. The [guided example](index.html#ejemplo) uses the frozen evaluation data, the order pilot and the same SQL checker as the detailed views. **Elegir servicios** lets you select zero or more services. The local links carry the selected service names to **Crear mi estudio**. Use **Cambiar servicios** in the comparator to update those shortcuts without leaving the document. Applying or cancelling the selection keeps the active study, tab history and manual inputs open. No password, token or account details are needed for that selection. **Explorar ejemplos** opens the archived examples. **Portada** returns to the welcome screen. From the main study menu it opens a separate tab so the current report stays available. **Mi estudio** returns to the active report. In the method and omissions views, **Resultados** takes you back to the scores with the current area filter. Generate and save your study before leaving the comparator. Generating a report only recalculates the current study. The three worked examples stay unchanged.

Open [comparar.html](comparar.html) in a browser with JavaScript enabled. Keep the `panel/` folder beside it. The file-based comparison works offline, with no server, accounts or API calls. See [comparing providers](#comparing-providers) to try Gemini or import another chat. See [optional live comparison](#optional-live-comparison) to run a new study with your ChatGPT plan. The default example compares GPT-6.2 Sol at medium and high effort in the first Codex round. Select **Generar informe** to inspect the results, differences, omissions and method, or [explore the original study](explorar.html) including its SQLite lab.

1. Choose at least two records. Mix archived Codex settings and manual responses if appropriate. User-supplied names and native effort labels are preserved. An empty effort means unspecified. Different providers' efforts are not calibrated against one another.
2. To use another chat, open **Traer respuestas de ChatGPT, Gemini, Claude u otro chat** and choose your provider. The new row offers two messages. Copy each into its own fresh conversation, with the same model and no tools. Keep this folder and the answer key outside those conversations.
3. Paste each response unchanged or load one or two files. A single JSON object may combine both sets of answers. If one conversation failed, open **¿Falta esta respuesta?** and select the reason. When an entire set is intentionally blank, enter `{}` in that box. Use synthetic data only. Do not enter credentials.
4. Choose **Repetir una prueba con los mismos ajustes** to add another run. Check the copied date under **Datos opcionales de la prueba**. The new row increments the attempt number for those settings on that date and starts with empty responses and measurements.
5. **Generar informe** scores the study. Select **Guardar estudio** or **Guardar estudio** to download the history as JSON. Use **Abrir estudio guardado** to reopen it, then **Editar selección** to add a run. Save a separate copy to keep the previous state. Unsaved changes live only in memory. When opening another study, pending order and SQL inputs stay with the previous entry in this tab. Open that entry again to resume. Drafts are excluded from downloads and browser storage. Submit the responses before saving to keep them across sessions. Review the responses and metadata before sharing.

### Replay an example

Load [ejemplo-vueltas.json](ejemplo-vueltas.json) in the browser or run the commands below with Python 3.12. Replace the second path with the location of your own download. The browser needs JavaScript and Web Crypto for SHA-256. No account is needed.

```console
python comparar.py ejemplo-vueltas.json
python estudio.py estudio.json
```

This example contains three deliberately sparse, fictional runs. The second run of Modelo A times out on Y. Its 12 X questions produce one correct answer, one error and ten omissions. Its other 12 questions remain unscored. X01 is the only question where correctness differs across the available runs. The timings and usage are invented to demonstrate the format.

### Scoring and history

The two boxes accept X and Y in either order. The question IDs identify the forms. You can paste a combined response in either box. If you have only X or only Y, indicate why the other form is missing. Uploading files uses the same checks.

Empty output and empty JSON have different meanings. In new runs, an empty text response is a format failure and leaves that form's 12 questions unscored. An empty object `{}` is usable JSON and counts as 12 omissions. For manual entry, select **La respuesta llegó vacía o ilegible** for unusable text. Codex archives keep their original scoring, including X of GPT-6 Luna low, where empty text counted as 12 omissions. The report flags mixed protocols and forms with no keys. The Python summary exposes `criterio_vacios` and `formularios_sin_claves`. Historical inputs and checksums remain unchanged.

A value outside the accepted types, such as a JSON boolean, triggers a validation warning. If an answer is unusable, clear that part and select the corresponding reason. For partial runs, compare performance on common questions in **Análisis de errores**.

- A run is identified within the study by provider, model, effort, channel, date and positive round number (`vuelta`). Each run is reported separately. Repeating the questionnaire leaves the number of distinct questions at 24.
- For each form, `recibido` contributes 12 questions. Submit one combined JSON object or two objects using X01–X12 and Y01–Y12. Values may be strings, safe integers, null or lists of those values. Unknown and duplicate keys are rejected. A missing key or incorrect null is an omission worth zero. An empty object for two received forms counts as 24 omissions.
- Explicit `proveedor`, `tiempo` and `formato` indicate provider failure, timeout or unusable output. Exclude these forms from the submitted answers. With two failures leave both text boxes empty. The history records the declared reason, excluding the failed form from scores and omissions. A disagreement requires a correct and an incorrect or omitted answer among evaluated runs for that question. The summary suppresses the top score when a form fails. Inspect the denominators and missing forms before comparing.
- `medidas` stores optional totals per run including failed attempts. Duration in milliseconds and input/output tokens are nonnegative integers. USD cost is a decimal string to preserve precision. A missing measure is null. A recorded zero is a measurement. These values and model identities are user declarations.
- `inference-lab/reto-2` embeds the scored input for each archived row, omitting keys absent from the source. It preserves manual JSON texts. The bank fingerprint covers questions, reference answers and instructions. Replay requires the same bank and scoring rules (`exacto-2`). The Python path recalculates without reading historical responses. The browser uses its bundled panel for the bank and configuration picker. The legacy `inference-lab/reto-1` format still needs the original archive for referenced records. On opening a legacy study, the next save embeds the records available at migration time. Previous omissions retain their original classification.
- The SHA-256 checksum covers the UTF-8 compact JSON of the document excluding `sha256`, with sorted object keys. It detects accidental changes. Anyone can recompute it, so it cannot establish authorship or verify that a model ran. Scoring always derives from answers. The file-based report never sends requests to a provider.

## Study summary and history

**Ver resumen** keeps the three scoring rules separate. For general questions, accuracy uses evaluated questions as its denominator. A blank answer on a received form earns zero. An unavailable form stays outside the denominator. Incomplete runs suppress a best-score claim. For orders, compare correct approvals and critical errors against the volume routed to review. SQL reports coverage and whether the submitted calculations are valid. No overall score combines these tasks.

Each row shows the measurements supplied for that run and section. An unavailable measure is shown as a dash or an omitted column. A zero is a measurement. Token counts are provider-specific. Simulated timings describe the local demonstration. The lab never infers a price from a time or token count.

1. Generate or open a study. **Historial** lists snapshots from the current tab. **Añadir archivos JSON** can load several saved studies in one selection without changing the open report. Duplicate documents with the same validated checksum share an entry. Incompatible or damaged files are reported separately.
2. **Abrir** makes an entry the active study. Opening a file or a history entry prompts before replacing unsent edits to the general questionnaire. Cancel to keep editing. Drafts are not saved on reload. **Comparar con el actual** shows both studies side by side in the same sections without joining the files. **Comparar con** changes the selection. Only aligned questionnaire protocols are grouped together. A general setting that appears once in each study with a matching provider, channel, requested model, effort and capture type gets an additional comparison on the questions scored in both. The labels “actual” and “elegido” refer to your selection, not chronological order.
3. **Conservar** writes an explicit copy of the complete study, including responses, to this browser's local storage. Use only synthetic data. **Quitar** removes that copy after confirmation and leaves downloaded files intact. Clearing site data, private browsing, a different browser or moving the app may make stored entries unavailable. Storage for local files varies by browser. Keep a JSON download for durable use.
4. Download the files and import them in the standalone comparator to keep a collection across sessions. History never scans folders, sends prompts or stores account credentials. Scores are recalculated when opening each entry.

## Multi-part study files

The local format `inference-lab/estudio-1` has three optional sections. At least one must contain data. The error analysis is derived from the general answers, so it needs no extra model calls and no stored scores.

| Section | Included evidence | How it is checked |
|---|---|---|
| `general` | A complete Reto v2 file, including its original checksum | The same 24 questions and exact scoring as the comparator |
| `pedidos` | Responses to 18 synthetic orders in a dedicated questionnaire or the historical 30-case pilot | The order reference and decision rules in `lab.py` |
| `sql` | Billing (P02) and collections (Q04) from one SQL questionnaire or the historical P and Q forms | The local SQLite scenarios and alternative minimum solutions in `regresion.py` |

Open [ejemplo-estudio.json](ejemplo-estudio.json) with **Abrir estudio guardado** in [comparar.html](comparar.html). The browser opens a study menu. **Resultados** shows the general scores. **Análisis de errores** compares two runs question by question. It computes the totals from questions both runs could be scored on. The first pair is selected by default. Change either run or filter the results by area and outcome. Orders scores archived and imported answers and shows the Python baseline. SQL compares the model's predicted outputs against SQLite results for billing and collections. Opening a file preserves its contents. When you generate a report, the first archived Codex attempt for each selected setting also loads the matching first attempt from the separate order pilot (2 settings) and regression archive (7 settings). Rebuilding the selection refreshes those catalog rows. Manual runs, later attempts and previously collected responses stay separate. An existing short questionnaire takes precedence over an incompatible historical one. Missing records are listed without a score. **Guardar estudio** exports the current study. With only orders or SQL, the study menu offers **Añadir comparación**. General-only comparisons still download Reto v2 for compatibility with older files.

The sample contains Sol at low and medium effort for the general test, Luna high and Sol medium for orders, and Sol medium and high for SQL. The modules come from different experiments. A requested model name alone cannot establish that two records belong to the same run. Keep each module's coverage and interpretation separate.

Use Python 3.12 from this directory. The following commands need no account, dependencies or network. Choose unused output names.

```console
python estudio.py ejemplo-estudio.json
python estudio.py ejemplo-vueltas.json --historico pedidos --guardar paso1.json
python estudio.py paso1.json --historico sql --guardar paso2.json
python estudio.py paso1.json paso2.json --guardar combinado.json
python estudio.py combinado.json --extraer-general general.json
python comparar.py general.json
```

- `--historico` is explicit. It adds the included demonstration records for the named sections only. All three archives together contain 27 general runs, two order runs and nine SQL runs across seven configurations. Baselines and hypothetical policies are derived separately. No personal study folder is scanned.
- The importer validates Reto v1 against the matching historical catalog before converting it. Reto v2 stays intact. The unified file can be reopened against the same local banks without the historical response directories. `--extraer-general` writes a standalone Reto v2 file for tools that expect it.
- A missing section is `null`. A failed request contributes no evaluated cases for that form. Missing answers within received forms follow the scoring rules of their individual module. The SQL section contains scenario identifiers and predicted outputs. Imported text is never run as SQL.
- Each section fixes its protocol, bank version and scorer. The dedicated order and SQL questionnaires each have their own protocol. Each run retains the provider, requested model, effort, channel, date, round, source and available measurements. Within one section, the first six fields identify a run. Repeated copies are included once. For the same identity, protocol and capture channel, a recorded attempt replaces a completely unattempted automatic row in either import order. That row must have every form marked `no_enviado`, no submissions and all measurements unknown. A measured zero counts as data. Two conflicting attempts still stop the merge. Only archived copies can differ in JSON whitespace or key order inside an answer. Raw manual and connected submissions are preserved exactly.
- The outer checksum covers the sections and format using the same canonical JSON rules as Reto v2. Python checks the inputs and recalculates results with `estudio.revisar`. Checksums detect changes but cannot prove who submitted the data. Use `--guardar` to create a fresh file. The command refuses to overwrite an existing one.

## Evaluate order decisions

Open **¿Tramitar o revisar?** from a study menu or choose **Probar con mi modelo** from the [worked example](parse-or-pause.html). Copy the questionnaire into a fresh chat, paste the JSON response and identify the model. **Evaluar pedidos** scores the response locally. Repeat for another model and use **Guardar estudio** to preserve the results. Clicking a count opens a matching message with the extracted fields, verdict and reference.

New order submissions are evaluated one order at a time. A malformed order goes to review and is counted as invalid. The remaining orders keep their results. Unknown IDs, duplicate keys and unreadable JSON invalidate the whole delivery. For the dedicated questionnaire the original response text is kept, including invalid lines. Archived pilot entries retain their original validation rules. General and SQL data still require the original value types.

A new study uses `pedidos-18`. An existing historical orders section uses `piloto-30` and offers the original questionnaire to preserve the context in which the answers were obtained. The browser extracts the 18 order entries from a flat or grouped pilot reply. Keep the two protocols in separate studies. Even within one protocol, differences in chat, model settings and date can affect results.

The rule remains a baseline on all 18 cases. Missing or invalid responses within a received questionnaire count as referrals for review. A failed submission appears as unscored. Avoidable reviews are included in total referrals. One incorrectly accepted order counts as one critical error, even if several fields are wrong.

## Evaluate SQL test suites

Open [Laboratorio SQL](comparar.html#sql) directly or from your active study. Copy the questionnaire into a fresh chat, paste the reply and choose **Evaluar las pruebas**. A new SQL section uses one message (`sql-2`) with two tasks. Billing (P02) asks for the total meter charge. Collections (Q04) asks for the number of customers with an outstanding balance. Each answer lists pairs of scenario number and predicted integer result. Only the lab's own queries run in SQLite. The browser checks predictions against the exported results.

A historical SQL section (`regresion-pq`) uses the two original four-task prompts. Use a fresh chat for each, keeping model and effort fixed. The importer keeps P02 from the first and Q04 from the second. To try the shorter questionnaire, start a separate study.

Select a score to see which examples catch each defect and which predictions were wrong. A valid suite with full coverage and all correct predictions is complete. It is optimal if its length also matches the smallest valid suite. **Guardar estudio** downloads the study including earlier runs.

## Comparing providers

This edition does not connect to external services. It can read previous study files, including historical measurement and capture labels. Using a different chat outside this application may consume quota.

**With an existing chat.** In [comparar.html](comparar.html), expand **Traer respuestas de ChatGPT, Gemini, Claude u otro chat**. Copy X and Y into separate fresh conversations without tools, if your account permits it. The buttons for Gemini and Claude add a manual row with provider and channel prefilled. Record the displayed model, or mark the version unknown. Paste each JSON answer unchanged. No account is linked. The browser only copies the questions when asked. Download the text files if clipboard access is unavailable.

## Does the difference survive a second run?

Use two study files generated with the same bank, channel, collection method, model names and native efforts. Keep the original order of each study. Run the first pair A then B. For the second run, use B then A and a higher round number.

[The offline analysis](estabilidad.py) accepts two independent v2 files and verifies their checksums. Replace the sample paths below with the saved files. The optional combined JSON and self-contained HTML include the original responses. Existing files are never overwritten.

```console
python estabilidad.py round1.json round2.json --unir paired.json --html report.html
```

Open the HTML report and select **Resultados**. Choose a question under **Gana** or **Pierde** to inspect what changed, including the reference answer. The program measures changes in correctness. Two incorrect answers can differ.

Both reports describe the order declared by the rows and flag conflicting dates. Same-day records do not establish which request came first. The printed report compares scores per form and round. It checks how the gap changes when each related X/Y pair is removed in turn. The pilot calls an advantage consistent only when one configuration scores higher on each form in both rounds and the gap in each round keeps its sign after every removal. Missing forms leave the comparison open. This descriptive rule avoids a conclusion driven solely by one family. It cannot establish statistical significance, verify the order of external runs or generalize beyond these 24 questions.

## Parse or Pause · When should an order go to review?

Open [parse-or-pause.html](parse-or-pause.html) locally. Switch between the fixed rule, the two archived profiles and a simulated policy. Select any message to see the original text, extracted fields, expected action and rationale. The same message remains selected across strategies.

| Strategy | Correctly processed | Sent to review | Avoidable reviews within that total | Critical errors among processed orders |
|---|---:|---:|---:|---:|
| Fixed Python rule | 5 | 13 | 5 | 0/5 |
| GPT-6 Luna, high | 10 | 8 | 0 | 0/10 |
| GPT-6.2 Sol, medium | 10 | 8 | 0 | 0/10 |
| Fields only, simulated from Sol | 10 | 5 | 0 | 3/13 |

Start with O06. A stock condition remains open even though the product, quantity and unit price are present. The simulated policy uses Sol's fields and replaces only its proposed action with a completeness check. It would also process an unconfirmed change (O09) and a quote request (O10). Sol itself sent all three for review. Try O02 to see how a clear correction avoids manual work.

An acceptance reference must specify product, quantity and unit price. An attempted approval with a missing field still counts as critical against a valid reference. All results use the same 18 synthetic development messages from the original pilot. Ten allowed processing. A critical error is an accepted order with incorrect data or one requiring review. A review is avoidable if the reference permits processing. The two requested profiles had different roles and their actual identities were unverified. A small sample with zero observed critical errors cannot establish production safety. Keep human approval while validating on new data. The six reserved examples remain outside this demonstration.

Run `python exportar_panel.py` to rebuild both browser snapshots and `python -m unittest test_pedidos_panel` to check the totals against the Python evaluator. No network calls or dependencies are required.

## Original pilot and historical studies

Open the [Codex study](explorar.html) locally in a browser with JavaScript enabled. Keep the `panel/` folder beside it. The interface is in Spanish and runs offline. No server, API key or package installation is required.

1. Choose **Laboratorio SQL**. In the optional editor you can compare three archived solutions to the same SQL billing problem. They all cover six defects with three tests.
2. Expand **Experimentar con otras soluciones y editar las pruebas**. Select **GPT-6.2 Sol · Medio** and change the expected sum for scenario 6 from 0 to 5. Coverage drops to four defects. Use **Restablecer** to restore the saved answer.
3. Return to **Resumen del estudio** and choose **Resultados**. Select a score and open an individual question to inspect its recorded answer and reference. **Método** explains the scoring rules and limitations.

The browser reads a snapshot of the first Reto round, Sol’s two settings from the second round and the P02 case. Python computes the reference and six variants in SQLite. JavaScript uses those outputs to score edits in memory. To rebuild the snapshot from the included records and verify it, run these commands with Python 3.12 from this directory.

```console
python exportar_panel.py
python -m unittest -q
```

## Model and effort comparison · 27 configurations

Open [the offline interactive dashboard](explorar.html#modelos) locally to explore the first round by task, effort, omissions and strict format compliance. The [Spanish study report](ronda.md) explains why medium and high effort can tie on total accuracy while failing different questions. Run `python matriz.py` to rebuild both tables and the paired breakdown. The 648 question slots come from 24 distinct tasks. Labels identify requested Codex configurations.

## Regression testing · 8 tasks with multiple valid solutions

Seven configurations from the top of the first round designed regression suites for Python, SQLite, service automation and business rules. Each proposed test must predict the correct output. We check whether it detects a known defect by running the local reference and each variant separately. Exhaustive search accepts every minimum suite that detects all six defects per task.

The [Spanish report and worked example](regresion.md) show how scoring against a single valid solution can distort a model comparison. Run `python regresion.py` to reproduce the scores or `python regresion.py --formulario P` to view the first questionnaire. The lab treats responses as data and executes only local implementations.

## Decision tasks · 24 additional cases

The [December calibration report in Spanish](decisiones.md) compares two reasoning efforts and two requested models on business rules, Python, data and planning. Each configuration received the same two forms twice. The summary distinguishes repeated errors from cases whose outcome changed. Each configuration has 48 responses to 24 distinct questions.

```console
python evaluar.py decisiones --resumir ensayos/decisiones
python evaluar.py decisiones --comparar ensayos/decisiones/sol_medio_02 ensayos/decisiones/sol_alto_02
python evaluar.py decisiones --formulario N
```

## Challenge set · 24 additional cases

The [calibration study in Spanish](reto.md) compares requested models and reasoning efforts across two matched forms. Each form contains 12 problems. They cover six skills, including choosing a classifier threshold, reconciling invoices and optimizing a production plan. The standard 144-case benchmark remains unchanged.

```console
python evaluar.py reto --formulario X
python evaluar.py reto --comparar ensayos/reto/sol_medio ensayos/reto/sol_alto
python evaluar.py reto --puntuar ensayos/reto/astra_alto
```

The pairwise report shows correct answers by form, exclusive wins in both directions and common failures. These commands score saved responses offline. Use separate folders for new runs and keep the answer key out of model sessions.

## Progressive benchmark · 144 development cases

This candidate benchmark covers reasoning, SQL and data, Python, instruction following, extraction and planning. It contains 132 new problems and 12 anchors from the paired study below. Difficulty labels are provisional. The earlier scores apply only to the earlier questions.

| Mode | Cases | Forms per configuration | Cases per skill |
|---|---:|---:|---:|
| Quick | 24 | 2 | 4 |
| Standard | 72 | 6 | 12 |
| Deep | 144 | 12 | 24 |

Use Python 3.12 from this directory. The first command shows the design, the second prints a questionnaire and the third runs the offline tests.

```console
python evaluar.py deep
python evaluar.py quick --formulario 1
python -m unittest -q
```

[Spanish operator guide and calibration plan](banco-144.md) · [Blind audit of the answer key](auditoria-2c.md) · [Case sources and reference calculations](casos/)

The tests compare all 144 reference answers against a separate set of solutions obtained without access to the key. Start new run folders for this revision. The CLI prepares and grades saved answers. It makes no model calls. In the [first Quick pilot and proposed wider study](calibracion.md), the requested medium and high effort settings for GPT-6.2 Sol each scored 24/24. This single run did not distinguish the settings. The same two settings later scored 12/12 on form 12. This left 48 of the 72 Standard questions and 108 of the 144 Deep questions outside this comparison.

## Earlier paired challenge · 36 cases including 12 reused anchors

A single change to an input can change the correct answer. This benchmark puts each version in a different session and scores both individual questions and complete pairs. Each configuration received the same two forms.

| Requested profile | Reasoning | Data | Python | Both variants correct |
|---|---:|---:|---:|---:|
| Ligero | 10/12 | 11/12 | 9/12 | 12/18 |
| Equilibrado | 12/12 | 12/12 | 12/12 | 18/18 |

```console
python banco.py banco/ligero banco/equilibrado
python banco.py banco/ligero banco/equilibrado --json
```

This is one development run per profile. Model, effort and role varied together. [Design, individual errors and replication instructions in Spanish](comparacion.md). The separate final set contains 24 unseen evaluation cases and is kept outside this project. The default commands only use development records.

## Reproduce the original pilot

From this folder with Python 3.12 and its standard library, run the following commands.

```console
python lab.py
python lab.py --json
python -m unittest -q
```

The first command scores the included responses. The second returns machine-readable counts, disagreement IDs, order fields, review workload and observed leaders. All scoring runs offline. The included responses were collected separately through two assistant profiles. Running the program again recalculates the scores from those records.

## Development results

| Task | Profile A | Profile B | Rule |
|---|---:|---:|---:|
| Reasoning | 4/4 | 4/4 | — |
| Data analysis | 3/4 | 4/4 | — |
| Python | 4/4 | 4/4 | — |
| Correct automated orders | 10/18 | 10/18 | 5/18 |
| Incorrect approvals among accepted orders | 0/10 | 0/10 | 0/5 |
| Orders sent for review | 8/18 | 8/18 | 13/18 |

One SQL question accounts for the entire observed gap. A left join keeps an €8 sale that has zero matching tags. The expected sum is €60, verified by SQLite in the tests. Profile A returned 52 and profile B returned 60.

This is a development pilot with a single batch per profile. Runtime model identity, token counts, provider latency and price were unavailable. Results describe these records only. The six holdout orders form part of the private final set.

## Try another configuration

1. Give [the complete Spanish prompt](prompt.txt) to a fresh session. Keep the references and prior results out of that session.
2. Save the JSON reply as the value of `respuestas` in a new file following [the example format](runs/B.json). Replace the name, date, profile and measurements. Use a unique label and leave unknown measurements as JSON null. Keep the prompt hash only if you used the exact questionnaire.
3. Run `python lab.py runs/B.json nueva.json`. Explicit filenames select the records to compare. The default scans all JSON files in `runs/`.
4. Inspect the case IDs in `--json` alongside the original answers and [references](referencias.json). The scorer accepts a flat answer map or an exact grouping by task. It rejects missing IDs, duplicate keys and mismatched prompt hashes.

The SHA-256 field is calculated on the UTF-8 prompt text with LF line endings and surrounding whitespace removed. It checks which questionnaire a record declares. A human must still verify how the answers were obtained.

## Decision policy

For general tasks, count exact answers by type, ignoring surrounding whitespace and case for text. For orders, any incorrect approval disqualifies a configuration from the observed shortlist. Among the remaining candidates, maximize correct automated orders and keep ties. When none qualifies with at least one correct approval, retain human review.

The reference answers, study design, code and tests were prepared with AI assistance. The narrow baseline was written with access to the development questions. The pilot measures neither production performance nor expected financial savings.

## Offline interface regression checks

From the project directory serve the included demo on loopback with `python -m http.server 8765 --bind 127.0.0.1 --protocol HTTP/1.1`. Open `http://127.0.0.1:8765/test_interfaz.html` in a browser. The checks use a separate frame with synthetic entries and the included examples. No provider or account is involved. Stop the local test server with Ctrl+C.

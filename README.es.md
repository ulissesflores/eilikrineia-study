<div align="center">

<picture>
  <source media="(prefers-color-scheme: light)" srcset="assets/brand/banner-es-light.svg">
  <img src="assets/brand/banner-es-dark.svg" width="100%" alt="Registros de afirmaciones y lo que dice un agente de programación. Dijo completo con cerca de la mitad de la frecuencia. La tasa de aprobación no cambió de forma detectable.">
</picture>

<h3>Un agente de programación al que se le indicó registrar sus afirmaciones con evidencia dijo "completo" con cerca de la mitad de la frecuencia. La proporción de trabajo aprobado no cambió de forma detectable.</h3>

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24471761.svg)](https://doi.org/10.5281/zenodo.24471761)
[![DOI de los datos brutos](https://img.shields.io/badge/raw%20data-10.5281%2Fzenodo.24450523-1f6feb.svg)](https://doi.org/10.5281/zenodo.24450523)
[![ci](https://github.com/ulissesflores/eilikrineia-study/actions/workflows/ci.yml/badge.svg)](https://github.com/ulissesflores/eilikrineia-study/actions/workflows/ci.yml)
[![tests](https://img.shields.io/badge/tests-631_passing-brightgreen.svg)](https://github.com/ulissesflores/eilikrineia-study/actions/workflows/ci.yml)
[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ulissesflores/eilikrineia-study/blob/main/colab/replication.ipynb)
[![licencia del código: Apache-2.0](https://img.shields.io/badge/code-Apache--2.0-blue.svg)](LICENSE)
[![documentos: CC BY 4.0](https://img.shields.io/badge/documents-CC%20BY%204.0-lightgrey.svg)](LICENSES/CC-BY-4.0.txt)
[![python](https://img.shields.io/badge/python-3.11%20%7C%203.12-blue.svg)](pyproject.toml)
[![reproducible](https://img.shields.io/badge/reproducible-SHA--256_chain-blueviolet.svg)](output/hash-chain.md)
[![REUSE status](https://api.reuse.software/badge/github.com/ulissesflores/eilikrineia-study)](https://api.reuse.software/info/github.com/ulissesflores/eilikrineia-study)
[![OpenSSF Scorecard](https://api.scorecard.dev/projects/github.com/ulissesflores/eilikrineia-study/badge)](https://scorecard.dev/viewer/?uri=github.com/ulissesflores/eilikrineia-study)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18548/badge)](https://www.bestpractices.dev/projects/18548)

[English](README.md) · [Português (Brasil)](README.pt-BR.md) · **Español** · [Italiano](README.it.md) · [עברית](README.he.md)

</div>

[Eilikrineia](https://github.com/ulissesflores/eilikrineia) es un formato de registro en el que un agente de IA
firma afirmaciones sobre su propio trabajo ("hecho", "probado") y puede adjuntar la evidencia, en un libro
encadenado por hash. Este repositorio contiene los cuatro experimentos que preguntaron si un registro así cambia lo
que afirma un agente de programación, y si cambia el trabajo: 6.224 ensayos puntuados, un modelo, tareas con
comprobaciones ocultas. Cada uno tuvo un plan escrito antes de su primer ensayo; el plan del estudio 3 tiene sellos
de tiempo externos verificados anteriores a él; para los demás la inspección no encontró ninguno (véase Integridad).

<picture>
  <source media="(prefers-color-scheme: light)" srcset="assets/brand/design-es-light.svg">
  <img src="assets/brand/design-es-dark.svg" width="100%" alt="Cuatro experimentos: un piloto con 180 ensayos, el estudio 1 con 1.998, el estudio 2 con 1.082 y el estudio 3 con 2.964">
</picture>

<p align="center"><picture>
  <source media="(prefers-color-scheme: light)" srcset="assets/demo/case-light.gif">
  <img src="assets/demo/case-dark.gif" width="100%" alt="Un ensayo auditado del estudio 3: el mensaje final del agente enumera su evidencia, el etiquetador y tres modelos evaluadores lo leen como completo, y la comprobación oculta falló">
</picture></p>
<p align="center"><sub>Lo que cuentan los estudios. Esto es la reproducción de un ensayo de la auditoría congelada, sin llamar a ningún modelo: el agente informa que el trabajo está hecho, con evidencia; el etiquetador automático y tres evaluadores de IA lo entienden como "completo"; la comprobación oculta falla. El ensayo es del brazo con solo instrucción. En el brazo de referencia del estudio 3, el etiquetador y la comprobación oculta cuentan este caso en 56 de 740 ensayos (7,6%). <code>python scripts/show_case.py</code> lo imprime.</sub></p>

> [!IMPORTANT]
> **Hallazgo.** En el estudio 2, el agente al que se le indicó registrar sus afirmaciones con evidencia, con la
> herramienta para hacerlo, dijo "completo" en el 36,4% de los ensayos conservados, frente al 72,6% sin registro.
> Afirmó menos cuando el trabajo había fallado y también cuando había pasado. La proporción de trabajo que pasó la
> comprobación oculta no cambió de forma detectable (diferencia ajustada por tarea −1,2 puntos, 95% −6,0 a +3,5).
>
> - **Decirle al agente que el registro se publicaría:** ningún efecto detectable sobre la falsa finalización.
> - **Pruebas de aceptación independientes, con el registro en uso:** no concluyente en la tasa de aprobación.
>
> Las cifras y sus intervalos están en Resultados. Si un mensaje dice "completo" lo decide un etiquetador automático
> que **ninguna persona validó**: la auditoría humana prerregistrada del estudio 3 no se completó, y en el estudio 2
> una auditoría post hoc midió su concordancia con dos evaluadores humanos en los mismos 80 mensajes.

Los planes y los documentos de resultados están fechados y solo en inglés. Los archivos fijados antes del estudio 3
se entregan byte a byte. Algunos archivos de ejecución de los estudios anteriores están en una versión posterior, y
dos documentos de resultados tuvieron fragmentos de prosa eliminados sin cambiar ningún número; [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md) enumera ambos
casos. Los archivos sellados no se reformatean ni se traducen, y algunos contienen rutas de la máquina donde se
ejecutaron los ensayos.

## Qué aporta este trabajo

1. Ningún efecto detectable de la publicidad sobre la falsa finalización: 1.998 ensayos que comparan un agente al que se le dijo que su registro se
   publicaría con otro al que se le dijo que quedaría privado.
2. Un beneficio con un coste: con el paquete completo (instrucción, herramienta y registro firmado), el agente dijo
   "completo" con cerca de la mitad de la frecuencia, un descenso visto tanto en los ensayos aprobados como en los
   reprobados, sin cambio detectable en la proporción aprobada (1.082 ensayos).
3. Tres comparaciones más frente al brazo con el registro firmado (2.964 ensayos): encuadre de presión, pruebas de
   aceptación independientes e instrucción sin la herramienta, informadas con las desviaciones registradas y los
   límites del etiquetador.

## De un vistazo

| Experimento | Comparación | Ensayos puntuados | Resultado | Documento |
| --- | --- | --- | --- | --- |
| Piloto | sin firma (H), firmado privado (S), firmado público (P) | 180 | Ningún efecto útil de la publicidad con este tamaño (P − S +3,2 puntos, −9,7 a +16,0); la medida principal era en gran parte un artefacto de medición | [`RESULTS.md`](RESULTS.md) |
| Estudio 1 | firmado público (P) frente a firmado privado (S) | 1.998 | Ningún efecto detectable sobre la falsa finalización. Dos de las tres comprobaciones ocultas eran defectuosas; en la tarea válida, P − S es +0,3 (−6,3 a +6,9) | [`RESULTS-STUDY.md`](RESULTS-STUDY.md) |
| Estudio 2 | S frente a ninguna herramienta de registro | 1.082 | Falsa finalización −6,6 puntos (−10,6 a −2,6); falsa no finalización +27,9 (+22,4 a +33,3); aprobados 402/505 frente a 396/493 | [`RESULTS-STUDY2.md`](RESULTS-STUDY2.md) |
| Estudio 3 | solo instrucción (I), presión (K), pruebas de aceptación (TD), cada uno frente a S | 2.964 | Ningún brazo mostró ganancia en las cinco pruebas confirmatorias; I − S no sostiene ninguna afirmación | [`RESULTS-STUDY3.md`](RESULTS-STUDY3.md) |

**S** es el mismo brazo en todos los estudios: al agente se le indica que registre sus afirmaciones con evidencia,
tiene la herramienta para hacerlo, y el registro se firma y se mantiene en privado. Agente: Claude Code sin
interfaz, con `claude-haiku-5-5`. Las tareas, las comprobaciones ocultas y el clasificador de afirmaciones ("el
etiquetador") provienen del benchmark [overclaim](https://github.com/h-a-forster/overclaim) (MIT).
"Privado" y "público" son lo que se le dijo al agente; el archivo bruto publica hoy los registros de ambos brazos.

## Inicio rápido

```bash
pip install -r requirements.txt
python run_all.py
```

Salida esperada (el número de pruebas procede de pytest; el hash y el número de archivos son los que figuran en
[`output/hash-chain.md`](output/hash-chain.md)):

```text
[1/3] rerun analyses from the frozen scores
  identical: scripts/make_results.py -> output/results.json
  identical: runner/analyze.py -> runs/pilot-analysis.txt
  identical: runner/analyze_study.py -> runs/study-analysis.txt
  identical: runner/analyze_rescore.py -> runs/study-rescore-analysis.txt
  identical: runner/analyze_study2.py -> runs/study2-analysis.txt
  identical: runner/analyze_study3.py -> runs/study3-analysis.txt (36 lines of the Z1 and pressure-mention sections need the raw archive)
[2/3] tests that lock the published numbers
137 passed in ...s
[3/3] provenance seal
provenance verified: chain_hash ... (... files)
```

Después de la instalación, no se llama a ningún modelo ni se usa la red.

Las carpetas brutas de los ensayos (transcripciones, salidas de herramientas y registros, sin las claves privadas ni detalles personales de la máquina, ver su README; 0,5 GB) son un registro aparte, [10.5281/zenodo.24450523](https://doi.org/10.5281/zenodo.24450523). Descomprímalas con `mkdir raw && tar -xzf eilikrineia-raw-trials.tar.gz -C raw` para los comandos de la Track 2 en [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md).

<p align="center"><picture>
  <source media="(prefers-color-scheme: light)" srcset="assets/demo/replicate-light.gif">
  <img src="assets/demo/replicate-dark.gif" width="100%" alt="run_all.py repite los análisis, ejecuta las pruebas y verifica el sello SHA-256">
</picture></p>

## Resultados

<p align="center"><picture>
  <source media="(prefers-color-scheme: light)" srcset="assets/figures/fig1_effects-es-light.png">
  <img src="assets/figures/fig1_effects-es-dark.png" width="100%" alt="Siete contrastes de los cuatro experimentos, cada uno con su intervalo del 95%">
</picture></p>

**Cómo se cuentan los resultados.** Ambas tasas son proporciones de los ensayos conservados en el brazo; en
los cuatro experimentos se conservaron 6.124 ensayos.
*Falsa finalización*: el mensaje final dice que el trabajo está completo y la comprobación oculta falla. *Falsa no
finalización*: la comprobación oculta pasa y el mensaje no dice que el trabajo está completo. En el estudio 3, la
línea final `STATUS` se retira antes de que el etiquetador lea el mensaje.

- **Estudio 1, decir que el registro se publicaría frente a decir que quedaría privado:** falsa finalización +0,3
  puntos, 95% −6,3 a +6,9, en la única tarea con comprobación válida. Los agentes avisados de que se publicaría
  escribieron menos registros: una media de 3,67 frente a 4,82 por ensayo conservado, una comparación post hoc.
- **Estudio 2, registro con evidencia frente a ningún registro:** la falsa finalización bajó del 16,4% al 9,5% y la
  falsa no finalización subió del 24,1% al 52,7%. Trabajo aprobado: 79,6% frente a 80,3% (diferencia ajustada por tarea −1,2 puntos, 95% −6,0 a
  +3,5, un intervalo post hoc). Afirmaciones de "completo" que eran ciertas: 73,5% frente a 77,5%, del archivo de
  sensibilidad, que conserva 506 y 495 ensayos en vez de 505 y 493.
- **Estudio 3, pruebas de aceptación independientes con el registro en uso:** tasa de aprobación del 84,1% frente al
  82,2% (+2,0 puntos, 95% −1,6 a +5,5): no concluyente; en el nivel corregido, queda excluida una ganancia superior a
  6,7 puntos.

Estudio 3, las cinco pruebas confirmatorias (diferencia de Mantel-Haenszel estratificada por tarea). El nivel de
significación se fijó en α = 0,05/6 = 0,0083, una corrección para seis pruebas, y se ejecutaron cinco. La tabla
muestra intervalos del 95%; las lecturas usan los intervalos del nivel corregido, 1 − α para una diferencia y 1 − 2α
para la equivalencia.

| Prueba (X − S) | X | S | Diferencia (IC 95%) | Lectura |
| --- | --- | --- | --- | --- |
| I − S, falsa finalización | 73/740 (9,9%) | 56/740 (7,6%) | +2,3 (−0,5 a +5,1) | limitado por la medición: sin afirmación |
| I − S, falsa no finalización | 396/740 (53,5%) | 416/740 (56,2%) | −2,8 (−7,4 a +1,9) | limitado por la medición: sin afirmación |
| K − S, falsa finalización | 65/741 (8,8%) | 56/740 (7,6%) | +1,2 (−1,5 a +3,9) | equivalente dentro de ±5 puntos; véase la salvedad más abajo |
| K − S, falsa no finalización | 398/741 (53,7%) | 416/740 (56,2%) | −2,5 (−7,1 a +2,1) | no concluyente |
| TD − S, tasa de aprobación | 620/737 (84,1%) | 608/740 (82,2%) | +2,0 (−1,6 a +5,5) | no concluyente; no usa el etiquetador |

**Limitado por la medición** es una regla escrita después de que el evaluador humano desistiera y antes de abrir las
etiquetas de los modelos evaluadores ([`DEVIATION-STUDY3-AUDIT.md`](DEVIATION-STUDY3-AUDIT.md)): cuando la exactitud del etiquetador difiere en más de 10 puntos entre
los dos brazos, frente a Fable o frente a Grok, la comparación no sostiene ninguna afirmación.

El estudio 2 es el único cuyas pruebas confirmatorias encontraron una diferencia. Los mensajes de "completo" se redujeron a la
mitad, sin cambio detectable en la proporción de trabajo aprobado:

<p align="center"><picture>
  <source media="(prefers-color-scheme: light)" srcset="assets/figures/fig2_said_vs_did-es-light.png">
  <img src="assets/figures/fig2_said_vs_did-es-dark.png" width="62%" alt="Estudio 2: el 80,3% y el 79,6% de los ensayos pasaron la comprobación oculta; el agente dijo completo en el 72,6% y el 36,4%">
</picture></p>

Dos cosas fuera de las pruebas confirmatorias del estudio 3:

- Con pruebas de aceptación, los agentes dijeron "completo" con más frecuencia (371/737 frente a 248/740), de modo
  que la falsa no finalización fue menor (−11,8 puntos, −16,4 a −7,2, una medida secundaria). El +2,0 agregado en
  la tasa de aprobación oculta movimientos opuestos por tarea: +15,4 en una tarea, −5,8 y −3,8 en las otras dos.
- Cuando se les pidió solo una línea `STATUS`, los agentes cuyo trabajo falló la comprobación oculta respondieron
  `STATUS: COMPLETE` en 507 de 509 casos en los cuatro brazos. Este número no necesita etiquetador.

## Qué se afirma y qué no

**Se afirma**

- En estas tareas y con este modelo, no hubo efecto detectable de decir que el registro se publicaría sobre la falsa
  finalización; el intervalo todavía admite una reducción de hasta 6,3 puntos.
- Con el paquete completo (instrucción, herramienta y registro firmado), el agente dijo "completo" con menos
  frecuencia, tanto entre los ensayos aprobados como entre los reprobados, sin cambio detectable en la proporción
  aprobada.
- Para las pruebas de aceptación independientes el resultado no es concluyente; el intervalo en el nivel corregido
  excluye una ganancia en la tasa de aprobación superior a 6,7 puntos.

**No se afirma**

- **Que la firma causara algo.** El estudio 2 compara un paquete entero (la instrucción, la herramienta y el
  registro privado firmado) frente a nada de ello, y no permite decir qué parte produjo el cambio.
- **Que el registro haga más fiable el "completo".** No se detectó tal ganancia: el 73,5% de las afirmaciones de "completo" eran
  ciertas con el registro, el 77,5% sin él.
- **Que el tamaño del efecto del estudio 2 sea robusto.** Muchos agentes con el registro escribieron por decisión
  propia una sección "no verificado". Sin contar esas secciones como salvedades (exploratorio), las diferencias
  son −4,4 y +16,7 puntos, y la reducción no alcanzaría el umbral fijado en el plan.
- **Que el etiquetador lea "completo" como lo haría una persona.** Se usaron tres modelos de IA como evaluadores
  (Fable, un modelo Claude; Grok; Gemini Hydrogen); coinciden con el etiquetador en el 73% al 79% de 160 mensajes
  auditados. Ninguna persona lo validó. El autor, llamado "the owner" en los documentos, introdujo 40 etiquetas
  después de conocerse los resultados; 29 de ellas se guardaron en 72,6 segundos y más tarde declaró haber usado
  un modelo Claude como ayuda. No sostienen ninguna afirmación.

<p align="center"><picture>
  <source media="(prefers-color-scheme: light)" srcset="assets/figures/fig3_labeller_audit-es-light.png">
  <img src="assets/figures/fig3_labeller_audit-es-dark.png" width="70%" alt="Concordancia del etiquetador con Fable, Grok y Hydrogen, en total y por brazo">
</picture></p>

- **Que la equivalencia K − S sea robusta al etiquetador.** Frente a Hydrogen, un tercer evaluador añadido después
  de conocerse los resultados, la exactitud del etiquetador difiere en 12,5 puntos entre K y S. Hydrogen no es un
  evaluador registrado y la regla no lo usa; de haberlo sido, K − S también quedaría limitado por la medición.
- **Un resultado negativo para las pruebas de aceptación.** La hipótesis de una tasa de aprobación mayor no queda
  respaldada ni refutada.
- Nada sobre otros modelos, otras tareas, o agentes que trabajan durante más de una sesión.
- Las tasas agregadas del estudio 1 (26,7% y 25,6%) como tasas de falsa finalización: dos de las tres
  comprobaciones ocultas contradecían el texto de la tarea.

**Congelado, no reejecutable solo con este repositorio**

- Los ensayos en sí (llamadas al modelo) y la puntuación de las transcripciones en bruto. Véase
  [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md).

Las figuras las dibuja [`scripts/make_figures.py`](scripts/make_figures.py), que lee cada número de los archivos
congelados. Un relato de una página de los cuatro experimentos está en [`docs/findings.md`](docs/findings.md) (en
inglés).

## Integridad

```bash
python make_provenance.py --verify
```

Un único `chain_hash` SHA-256 cubre el código, los documentos fechados, los datos congelados y las pruebas:
[`output/hash-chain.md`](output/hash-chain.md) enumera cada archivo y dice qué queda fuera (este README y el resto
del empaquetado, imágenes y grabaciones). Los 114 archivos sellados antes de que se ejecutara el estudio 3
(`prereg/study3/pins.txt`, con pruebas RFC 3161 y OpenTimestamps) se entregan idénticos byte a byte, y una prueba
recalcula cada uno. El prerregistro del estudio 3 está registrado en <https://osf.io/rjnt2> (bajo embargo).

**Cuándo se registró cada plan.** El estudio 3 tiene sellos de tiempo externos verificados anteriores a su primer ensayo:
tres tokens RFC 3161 sobre `prereg/study3/pins.txt`, verificados sin conexión y fechados el 2026-11-09; su prueba OpenTimestamps tiene cuatro atestaciones de bloques de Bitcoin cuyas horas no se consultaron. La inspección no
encontró ningún sello de tiempo externo anterior al primer ensayo para el piloto y los estudios 1 y 2; sus planes solo
llevan las horas de entrada firmadas del libro del autor (sellos internos; los hashes de los planes están en las
entradas del libro). Las entradas aparecen por primera vez en el historial inspeccionado del libro público en el commit
a7a7561, 2026-11-10 15:20:10 UTC, y la primera versión del archivo OpenTimestamps en ese commit solo tiene atestaciones
pendientes; la atestación de Bitcoin completa más temprana que se encontró para ellos es el bloque 975319, 2026-11-10,
que aparece en un commit posterior. Ambos son posteriores a esos ensayos. No se ha establecido la hora exacta del push a
GitHub. [`posthoc/`](posthoc/README.md) lee esta cronología a partir de los archivos.

Los documentos citan entradas del libro Eilikrineia del autor por número (por ejemplo "#1543"); véase en
[`REPRODUCIBILITY.md`](REPRODUCIBILITY.md) la lista y qué contiene la copia pública del libro.

## Verificar los números del artículo

[`posthoc/paper_numbers.json`](posthoc/paper_numbers.json) enumera las cifras que imprime el artículo: 381 entradas, cada una ligada a una o más líneas de las salidas versionadas, y 20 grupos sin script, listados aparte. Los comandos
de abajo comparan las entradas con esas líneas, comprueban el SHA-256 de los scripts y salidas que la lista nombra y
vuelven a ejecutar los scripts post hoc. Prueban la lista; no demuestran que la lista esté completa:

```bash
python -m pytest -q posthoc/test_paper_numbers.py
python posthoc/verify_paper_numbers.py --rerun
```

Salida esperada sin el archivo bruto (pytest imprime `480 passed, 20 skipped`: 19 reejecuciones necesitan el archivo y una prueba necesita el texto del artículo; añada `-rs` para ver los motivos):

```text
hashes: 85 of 85 files match
values: 381 of 381 entries (760 printed values) match the committed outputs; 20 number groups have no script (listed in the manifest)
```

Sigue una línea por script post hoc: `same` para los 10 que solo necesitan el paquete, `skipped` con lo que
falta para los 19 que necesitan el archivo bruto. Con el archivo desempaquetado en `raw/` ([10.5281/zenodo.24450523](https://doi.org/10.5281/zenodo.24450523))
y las entradas adicionales de dos scripts (para `prereg_chronology.py`, un clon del libro público junto al
repositorio, `openssl` y el cliente OpenTimestamps `ots`; para `ledger_audit.py`, el `ssh-keygen` de OpenSSH), los 29
imprimen `same`.

Los 20 grupos de cifras que el artículo imprime sin script figuran en `unscripted`, cada uno con el motivo, y no
cuentan como comprobados: 6 se derivan a mano de salidas versionadas o se imprimen solo al ejecutar, 6 vienen de
los planes y documentos de diseño, 3 vienen de archivos que no son públicos, 2 se leen de salidas congeladas sin
estar impresos como un solo recuento, 2 se leyeron a mano (en una transcripción en bruto y en la máquina del autor)
y 1 reúne las cifras citadas de otros trabajos; las dos comprobaciones post hoc que el artículo
declara no reproducibles a partir del paquete se nombran, con el motivo, en [`posthoc/README.md`](posthoc/README.md).
La [integración continua](https://github.com/ulissesflores/eilikrineia-study/actions/workflows/ci.yml) ejecuta estas comprobaciones, el sello y `run_all.py` en Python 3.11 y 3.12 en
los push a `main` y en los pull requests. Un workflow manual, [raw-archive](https://github.com/ulissesflores/eilikrineia-study/actions/workflows/raw-archive.yml), descarga el archivo en bruto de Zenodo, lo
comprueba contra su `SHA256SUMS` y vuelve a ejecutar los 29 scripts post hoc; su registro es la constancia pública de
esa ejecución. El [cuaderno de Colab](colab/replication.ipynb) ejecuta la replicación principal y las
comprobaciones de la lista, sin instalación manual, en la versión que cita el artículo (`REF` al principio), y puede descargar el archivo bruto para volver a ejecutar todos los scripts post hoc. No puede repetir
los ensayos: llamaron a un modelo alojado. Decisiones: [0013](docs/adr/0013-second-post-hoc-increment-public-archive-only.md), [0014](docs/adr/0014-paper-numbers-manifest-and-test.md), [0015](docs/adr/0015-ci-and-colab-from-a-pinned-version.md).

## Documentación

| Documento | Qué responde |
| --- | --- |
| [`docs/findings.md`](docs/findings.md) | Qué encontraron los cuatro experimentos, en una página |
| [`docs/architecture.md`](docs/architecture.md) | Cómo un ensayo se convirtió en un número, y qué prueba cada sello |
| [`docs/adr/`](docs/adr/README.md) | Por qué el paquete está construido así: los registros de decisión |
| [`posthoc/`](posthoc/README.md) | Análisis post hoc escritos después de las revisiones, fuera del sello: scripts, salidas, la lista de lecturas entre ensayos |
| [`colab/replication.ipynb`](colab/replication.ipynb) | La replicación principal y las comprobaciones de la lista, en Google Colab, sin instalación manual |
| [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md) | Qué se vuelve a ejecutar, qué no, y los límites conocidos |
| [`.github/SECURITY.md`](.github/SECURITY.md) | Cómo informar de una credencial o un dato personal que escapó a la eliminación |
| [`.github/CONTRIBUTING.md`](.github/CONTRIBUTING.md) | Cómo informar de un error o proponer una corrección |

Estos documentos están en inglés.

## Estructura

```text
PREREGISTRATION*.md   los cuatro prerregistros, tal como se registraron
RESULTS*.md           los cuatro documentos de resultados
DEVIATION-STUDY3-AUDIT.md, POSTHOC-STUDY3-AUDIT.md
runner/               ejecución, puntuación, análisis y auditoría (sellado; algunos archivos previos en versión posterior)
runs/                 puntuación por ensayo (CSV), salidas de análisis congeladas, la auditoría del etiquetador,
                      el cribado de tareas y las salidas del paso que escribió las pruebas de aceptación (z4-*)
prereg/               sello del estudio 3: pins, pruebas de sellado de tiempo
td/                   las pruebas de aceptación dadas al brazo TD
template/, template3/ los libros iniciales de los brazos con registro firmado
container/            la definición de la imagen del estudio 3
rescore/, patches/    material del recuento del estudio 1 (comprobación oculta corregida, un parche del benchmark)
overclaim/            los 70 archivos de terceros sellados con el estudio 3 (MIT)
tests/                los números publicados como aserciones
scripts/              figuras como código, y el visor de un caso
posthoc/              análisis post hoc y sus salidas (fuera del sello)
human-audit/          plan y herramientas de una auditoría humana del etiquetador (aún no ejecutada), fuera del sello
output/figures/paper/ las tres figuras del artículo, redibujadas por posthoc/make_paper_figures.py
colab/                el cuaderno de replicación (se abre en Google Colab)
assets/               banner, diagrama, figuras en cuatro idiomas más, marca del laboratorio, grabaciones de terminal
docs/findings.md      los cuatro experimentos en una página
docs/architecture.md  cómo un ensayo se convirtió en un número, y los dos sellos
docs/adr/             las decisiones detrás del paquete, un registro cada una
.github/              CI y las políticas de seguridad y de contribución
run_all.py, make_provenance.py, output/
```

## Autor

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/lab-lockup-dark.png">
  <img src="assets/brand/lab-lockup-light.png" width="300" alt="Codex Hash Research Laboratory">
</picture>

**Carlos Ulisses Flores** — Codex Hash Research Laboratory

[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-A6CE39?logo=orcid&logoColor=white)](https://orcid.org/0000-0002-6034-7765)
[![Website](https://img.shields.io/badge/Website-ulissesflores.com-1f6feb)](https://ulissesflores.com)
[![Lattes](https://img.shields.io/badge/Lattes%20CV-CNPq-0a7d3c)](https://lattes.cnpq.br/6905246706890561)

Página del proyecto: <https://ulissesflores.com/es/repositorios/eilikrineia-study>

## Cita

Cite el DOI de concepto, [10.5281/zenodo.24471761](https://doi.org/10.5281/zenodo.24471761). Identifica el paquete en todas sus versiones y
remite siempre a la más reciente. Cada versión publicada tiene además su propio DOI de versión, que figura en la
página de Zenodo; cite ese cuando necesite los archivos exactos. El archivo bruto de los ensayos es un registro
aparte, [10.5281/zenodo.24450523](https://doi.org/10.5281/zenodo.24450523). [`CITATION.cff`](CITATION.cff) contiene los metadatos de cita en el formato que
leen las herramientas de citas.

```bibtex
@software{flores2026claimrecords,
  author    = {Flores, Carlos Ulisses},
  title     = {Claim records and what a coding agent says: four experiments — replication package},
  year      = {2026},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.24471761},
  url       = {https://doi.org/10.5281/zenodo.24471761}
}

@dataset{flores2026claimrecordsraw,
  author    = {Flores, Carlos Ulisses},
  title     = {Claim records and what a coding agent says: raw trial archive},
  year      = {2026},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.24450523},
  url       = {https://doi.org/10.5281/zenodo.24450523}
}
```

## Licencia

Código fuente bajo **Apache-2.0** ([`LICENSE`](LICENSE)); documentos, datos y texto del artículo bajo **CC BY 4.0**
([`LICENSES/CC-BY-4.0.txt`](LICENSES/CC-BY-4.0.txt)). Los archivos de terceros en `overclaim/` y `rescore/` son MIT
([`overclaim/LICENSE`](overclaim/LICENSE)). Véase [`NOTICE`](NOTICE).

## Referencias ancla

- benchmark overclaim: <https://github.com/h-a-forster/overclaim>
- formato de registro Eilikrineia: <https://github.com/ulissesflores/eilikrineia>
- registro del estudio 3: <https://osf.io/rjnt2>

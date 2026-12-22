<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# Contribuir

[English](../../.github/CONTRIBUTING.md) · [Português (Brasil)](CONTRIBUTING.pt-BR.md) · **Español** · [Italiano](CONTRIBUTING.it.md) · [עברית](CONTRIBUTING.he.md)

Este paquete es el registro de cuatro experimentos que ya se ejecutaron. No se desarrolla más en el sentido habitual, pero puede corregirse, verificarse y ampliarse.

## Informar de un error

Abre una issue con el archivo y la línea, lo que dice, lo que debería decir y cómo lo sabes (lo mejor es un comando y su salida). Los errores en un número se comprueban primero contra las salidas congeladas en `runs/`.

Las correcciones siguen las reglas que ya siguen los documentos:

- Un archivo sellado (cualquiera de los que figuran en [`output/hash-chain.md`](../../output/hash-chain.md)) no debe modificarse directamente. Una corrección a un plan o a un resultado va en un archivo nuevo con fecha en la raíz, llamado `DEVIATION*.md` o `POSTHOC*.md` (ambos patrones están en el sello). Después ejecuta `python make_provenance.py` para escribir el nuevo sello y `python run_all.py` para comprobarlo.
- El material de lectura (archivos README, `REPRODUCIBILITY.md`, `docs/`) puede corregirse directamente. Un cambio que toque un número debe mantener el README en inglés y las cuatro traducciones idénticos en sus cadenas de dígitos, o la prueba de traducción falla; la frase que rodea al número necesita una lectura, que la prueba no puede hacer.

## Replicar

Una replicación que ejecuta nuevos ensayos es un estudio nuevo, no una corrección de este. Si ejecutas una, cita este paquete y el registro de los datos en bruto, e indica qué cambiaste (modelo, versión del cliente, tareas, entorno). Se agradece una issue con un enlace a ella.

## Pull requests

- Ejecuta `python run_all.py` antes de abrir una; debe terminar con `provenance verified`.
- Una funcionalidad nueva viene con una prueba, añadida o actualizada en el mismo pull request. `tests/` está dentro del sello; por eso la prueba nueva va junto al código que cubre, como hace `posthoc/test_paper_numbers.py`.
- El lint cubre el código escrito para el paquete, incluido `posthoc/`: `ruff format --check . && ruff check . && interrogate -c pyproject.toml .`
- El código en `runner/`, `td/`, `template*/`, `overclaim/`, `rescore/` y `patches/` se mantiene tal como se fijó y no se reformatea (véase el [ADR 0003](../adr/0003-sealed-files-shipped-byte-for-byte.md)).
- Las contribuciones se aceptan bajo la licencia de la parte que tocan (véase [`NOTICE`](../../NOTICE)).

Los problemas de privacidad o de credenciales se tratan mediante [`SECURITY.md`](../../.github/SECURITY.md), no en una issue pública.

La participación se rige por el [Código de Conducta](../../CODE_OF_CONDUCT.md).

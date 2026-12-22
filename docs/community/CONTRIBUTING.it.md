<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# Contribuire

[English](../../.github/CONTRIBUTING.md) · [Português (Brasil)](CONTRIBUTING.pt-BR.md) · [Español](CONTRIBUTING.es.md) · **Italiano** · [עברית](CONTRIBUTING.he.md)

Questo pacchetto è la registrazione di quattro esperimenti che sono già stati eseguiti. Non viene sviluppato ulteriormente nel senso consueto, ma può essere corretto, verificato ed esteso.

## Segnalare un errore

Apri una issue indicando il file e la riga, che cosa dice, che cosa dovrebbe dire e come lo sai (la cosa migliore è un comando con il suo output). Gli errori in un numero vengono controllati prima rispetto agli output congelati in `runs/`.

Le correzioni seguono le regole che i documenti già seguono:

- Un file sigillato (qualsiasi file elencato in [`output/hash-chain.md`](../../output/hash-chain.md)) non deve essere modificato direttamente. Una correzione a un piano o a un risultato va in un nuovo file datato nella radice, chiamato `DEVIATION*.md` o `POSTHOC*.md` (entrambi i pattern dei nomi dei file sono nel sigillo). Poi esegui `python make_provenance.py` per scrivere il nuovo sigillo e `python run_all.py` per verificarlo.
- Il materiale destinato al lettore (file README, `REPRODUCIBILITY.md`, `docs/`) può essere corretto direttamente. Una modifica che tocca un numero deve mantenere il README inglese e le quattro traduzioni identici nelle sequenze di cifre, altrimenti il test di traduzione fallisce; la frase attorno al numero richiede una lettura, che il test non può fare.

## Replicare

Una replica che esegue nuove prove è un nuovo studio, non una correzione di questo. Se ne esegui una, cita questo pacchetto e la registrazione dei dati grezzi, e dì che cosa hai cambiato (modello, versione del client, compiti, ambiente). Una issue con un link a essa è benvenuta.

## Pull request

- Esegui `python run_all.py` prima di aprirne una; deve terminare con `provenance verified`.
- Una funzionalità nuova arriva con un test, aggiunto o aggiornato nella stessa pull request. `tests/` è dentro il sigillo; per questo il test nuovo va accanto al codice che copre, come fa `posthoc/test_paper_numbers.py`.
- Il lint copre il codice scritto per il pacchetto, `posthoc/` incluso: `ruff format --check . && ruff check . && interrogate -c pyproject.toml .`
- Il codice in `runner/`, `td/`, `template*/`, `overclaim/`, `rescore/` e `patches/` viene mantenuto così come è stato fissato e non viene riformattato (vedi [ADR 0003](../adr/0003-sealed-files-shipped-byte-for-byte.md)).
- I contributi sono accettati sotto la licenza della parte che toccano (vedi [`NOTICE`](../../NOTICE)).

I problemi di privacy o di credenziali passano da [`SECURITY.md`](../../.github/SECURITY.md), non da una issue pubblica.

La partecipazione è regolata dal [Codice di Condotta](../../CODE_OF_CONDUCT.md).

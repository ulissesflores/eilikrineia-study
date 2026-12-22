<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# Contribuir

[English](../../.github/CONTRIBUTING.md) · **Português (Brasil)** · [Español](CONTRIBUTING.es.md) · [Italiano](CONTRIBUTING.it.md) · [עברית](CONTRIBUTING.he.md)

Este pacote é o registro de quatro experimentos que já foram executados. Ele não é desenvolvido além disso no sentido usual, mas pode ser corrigido, verificado e estendido.

## Relatar um erro

Abra uma issue com o arquivo e a linha, o que ali está escrito, o que deveria estar escrito e como você sabe (o ideal é um comando e a sua saída). Erros em um número são conferidos primeiro contra as saídas congeladas em `runs/`.

As correções seguem as regras que os documentos já seguem:

- Um arquivo selado (qualquer um listado em [`output/hash-chain.md`](../../output/hash-chain.md)) não deve ser alterado diretamente. Uma correção de um plano ou de um resultado vai em um novo arquivo datado na raiz, chamado `DEVIATION*.md` ou `POSTHOC*.md` (os dois padrões estão no selo). Depois execute `python make_provenance.py` para gravar o novo selo e `python run_all.py` para verificá-lo.
- O material de leitura (arquivos README, `REPRODUCIBILITY.md`, `docs/`) pode ser corrigido diretamente. Uma mudança que toque em um número deve manter o README em inglês e as quatro traduções idênticos nas sequências de dígitos, ou o teste de tradução falha; a frase em torno do número precisa de leitura, o que o teste não consegue fazer.

## Replicar

Uma replicação que executa novas tentativas é um novo estudo, não uma correção deste. Se você executar uma, cite este pacote e o registro dos dados brutos, e diga o que você mudou (modelo, versão do cliente, tarefas, ambiente). Uma issue com um link para ela é bem-vinda.

## Pull requests

- Execute `python run_all.py` antes de abrir uma; ele deve terminar com `provenance verified`.
- Funcionalidade nova vem com um teste, adicionado ou atualizado no mesmo pull request. `tests/` está dentro do selo; por isso o teste novo vai ao lado do código que cobre, como faz `posthoc/test_paper_numbers.py`.
- O lint cobre o código escrito para o pacote, `posthoc/` incluído: `ruff format --check . && ruff check . && interrogate -c pyproject.toml .`
- O código em `runner/`, `td/`, `template*/`, `overclaim/`, `rescore/` e `patches/` é mantido como foi fixado e não é reformatado (veja o [ADR 0003](../adr/0003-sealed-files-shipped-byte-for-byte.md)).
- As contribuições são aceitas sob a licença da parte que elas tocam (veja o [`NOTICE`](../../NOTICE)).

Problemas de privacidade ou de credenciais passam por [`SECURITY.md`](../../.github/SECURITY.md), não por uma issue pública.

A participação é regida pelo [Código de Conduta](../../CODE_OF_CONDUCT.md).

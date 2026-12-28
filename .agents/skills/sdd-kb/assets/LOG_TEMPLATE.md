# Log — {NOME DO DOMÍNIO}

> **Só acréscimo:** cada operação que grava na base acrescenta uma entrada no fim, com a data do dia (menos a linha "Última
> pesquisa" do `index.md`). Nada se apaga ou reescreve aqui; uma correção é uma entrada nova. As últimas 5:
> `grep '^## \[' log.md | tail -5`.

## [{AAAA-MM-DD}] criar | {título curto, numa linha só}

- arquivos: {index.md, quick-reference.md, concepts/…, patterns/…}
- fonte: {de onde veio o conteúdo}

---

> **Formato de cada entrada:** `## [AAAA-MM-DD] <operação> | <título>`, com `<operação>` ∈ `criar`, `adotar`,
> `ingerir`, `arquivar`, `revisar`, `lint`; abaixo, de 1 a 5 linhas: arquivos tocados, fonte, conflitos abertos,
> decisões. O título fica numa linha só, sem quebra de linha e sem `## [` dentro dele, mesmo quando vem do título de uma
> fonte. O `validate_kb.py` confere o formato e que as datas nunca descem.

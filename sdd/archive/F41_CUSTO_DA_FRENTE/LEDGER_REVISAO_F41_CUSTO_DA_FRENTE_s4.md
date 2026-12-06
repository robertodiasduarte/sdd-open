# Ledger da revisão — F41_CUSTO_DA_FRENTE (s4)

> Uma linha por achado decidido, de todas as rodadas da revisão adversarial da s4. Os ledgers da s1 a s3 estão em
> `sdd/archive/F41_CUSTO_DA_FRENTE/`. Conferido por `bash sdd/bin/ledger-revisao-lint.sh`. Critério da coluna `dano`:
> `sdd/review/CRITERIO_DANO.md`.

Engines: revisor `codex` (gpt-6.1-sol), auditor `openrouter:deepseek/deepseek-v4-flash`.

revisor2: dispensado rodada=1 — sem superfície de risco

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1 | MED | REBATIDA_EVIDENCIA | rodada=1 | o `sdd/config.yaml` é o arquivo local desta pasta, não rastreado: `git ls-files sdd/config.yaml` vazio e nenhum commit da branch o toca (`git log origin/main..HEAD -- sdd/config.yaml` vazio); a revisão leu a árvore de trabalho, mas o arquivo nunca sobe na release (a release adiciona arquivos por nome); auditor DISAGREE_CONCERN | nao | EXTERNAL_REVIEW_20261206-081535 |
| N1 | MED | REBATIDA_EVIDENCIA | rodada=1 | o mesmo arquivo local: não entra no pacote nem no repositório, então não tem linha no `MANIFEST.txt` (LM-037 vale para arquivo versionado); o único arquivo novo versionado da s4, `tests/test_f41_s4_fase_reservada.py`, está no `MANIFEST.txt` (commit `0a02242`) | nao | EXTERNAL_REVIEW_20261206-081535 |

revisor2: dispensado rodada=2 — sem superfície de risco

Rodada 2 = revisão do código depois do conserto do raio de impacto da release (`1a70fcc`: o item 16 da `sdd-release` nomeia o custo e as marcas).

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1 | MED | REBATIDA_EVIDENCIA | rodada=2 | o mesmo achado da rodada 1: `sdd/config.yaml` segue não rastreado (`git ls-files sdd/config.yaml` vazio, `git status` `??`, nenhum commit de `origin/main..HEAD` o toca); a ferramenta de revisão monta o diff com os arquivos não rastreados da árvore, e o auditor leu isso como "o diff adiciona"; a release adiciona por nome e nunca o leva (o mesmo aconteceu nas releases da s1 a s3, e a `main` não tem o arquivo); auditor AGREE, sem evidência além do diff montado | nao | EXTERNAL_REVIEW_20261206-092637 |

revisor2: dispensado rodada=3 — sem superfície de risco

Rodada 3 = revisão do código depois do preço do `gpt-6.1-sol` pelo pior caso (`5bd8f7b`, decisão do Roberto na release).

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1 | MED | REBATIDA_EVIDENCIA | rodada=3 | o mesmo das rodadas 1 e 2: `sdd/config.yaml` não rastreado (`git ls-files` vazio, `git status` `??`, nenhum commit de `origin/main..HEAD` o toca, a `main` não tem o arquivo); a ferramenta monta o diff com os não rastreados da árvore; a release adiciona por nome | nao | EXTERNAL_REVIEW_20261206-093929 |
| N1 | MED | REBATIDA_EVIDENCIA | rodada=3 | o `marcas()` da fixture grava o trace inteiro a cada chamada (`self.escreve` ⇒ `write_text`, `tests/apoio.py:244`), então a marca reservada é sempre a linha 3, para os dois nomes; o teste `test_at025_marca_reservada_ignorada` passa com `total` e `arredondamento` (`AT-025.log`, exit 0) e caiu com a sabotagem (`AT-025.sabotagem.log`) | nao | EXTERNAL_REVIEW_20261206-093929 |

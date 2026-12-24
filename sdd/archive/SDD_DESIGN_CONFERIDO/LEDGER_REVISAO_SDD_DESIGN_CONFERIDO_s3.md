# Ledger da revisão — SDD_DESIGN_CONFERIDO_s3

> Uma linha por achado decidido, de todas as rodadas da revisão adversarial desta fatia. Conferido por
> `bash sdd/bin/ledger-revisao-lint.sh`; lido por `bash sdd/bin/sdd-fluxo.sh loop --ledger` (as 4 primeiras células) e
> por `bash sdd/bin/eval-revisores.sh` (todas). Critério da coluna `dano`: `sdd/review/CRITERIO_DANO.md`.

Revisão do DESIGN: revisor `openrouter:openai/gpt-6.1-sol`, auditor `openrouter:deepseek/deepseek-v4-flash` (a conta do
Codex está sem crédito); teto de 3 rodadas. Ledger novo desta fatia: as rodadas começam em D1 (LM-083).

| achado | sev | veredito | rodada | evidência | dano | revisão | classe |
|---|---|---|---|---|---|---|---|
| R1 | HIGH | APLICADA | rodada=D1 | DESIGN v1.1, Decisions 1 e 2, Patterns 1 e 2: `caminhos_da_celula` troca `\` por `/` e normaliza com `posixpath.normpath`, então `.\supabase\migrations\1.sql` cai na regra (caso no AT-002) | nao | EXTERNAL_REVIEW_20261223-185147 | contradiz-contexto |
| N1 | HIGH | APLICADA | rodada=D1 | DESIGN v1.1, a mesma normalização tira o `./` do meio: `./supabase/./migrations/1.sql` cai na regra (caso no AT-002) | nao | EXTERNAL_REVIEW_20261223-185147 | — |
| R1 | HIGH | APLICADA | rodada=D2 | DESIGN v1.2, Decision 1 e Error Handling: `sdd/config.yaml` achado e ilegível reprova com "não consegui ler sdd/config.yaml" em vez de valer como "sem `layers:`" (caso no AT-002: config que é uma pasta) | nao | EXTERNAL_REVIEW_20261223-185618 | contradiz-contexto |
concluída: rodada=D3 design_sha256=27af43b639d34cefafdae04c2f1be0222637403c195f3d175ebc82a03c5aee7b EXTERNAL_REVIEW_20261223-190157

revisor2: dispensado rodada=1 — sem superfície de risco (regra antiga: 27 arquivos (limiar 8))
revisor2: dispensado rodada=2 — sem superfície de risco (regra antiga: 27 arquivos (limiar 8))
revisor2: dispensado rodada=3 — sem superfície de risco (regra antiga: 27 arquivos (limiar 8))
revisor2: dispensado rodada=4 — sem superfície de risco (regra antiga: 28 arquivos (limiar 8))
revisor2: dispensado rodada=5 — sem superfície de risco (regra antiga: 28 arquivos (limiar 8))

| achado | sev | veredito | rodada | evidência | dano | revisão | classe |
|---|---|---|---|---|---|---|---|
| R1 | HIGH | REBATIDA_EVIDENCIA | rodada=1 | `sdd/config.yaml` não está em commit nenhum (`git ls-files sdd/config.yaml` vazio): é o arquivo local da pasta, que nunca recebe `git add`; entrou só no diff congelado, que leva arquivo não rastreado (o mesmo achado da s2) | nao | EXTERNAL_REVIEW_20261223-192045 | — |
| R2 | LOW | APLICADA | rodada=1 | o `Criada em` inválido passa a nomear as camadas tocadas ("o manifest toca N camadas de layers: (…)"), como o AT-004 pede; `evidence/SDD_DESIGN_CONFERIDO_s3/REVISAO-c1-R2.antes.log` vermelho, `REVISAO-c1-R2.log` verde | nao | EXTERNAL_REVIEW_20261223-192045 | — |
| R1 | HIGH | REBATIDA_EVIDENCIA | rodada=2 | o mesmo da rodada 1: `git ls-files sdd/config.yaml` vazio; o arquivo local da pasta não está em commit nem vai ao pacote (o `MANIFEST.txt` não o lista de propósito, e o `publish-gate` G3 confere árvore e manifest nos 2 sentidos sobre o pacote montado do commit) | nao | EXTERNAL_REVIEW_20261223-192547 | — |
| R2 | MED | REBATIDA_EVIDENCIA | rodada=2 | a linha com menos células que a coluna `File` é pulada antes do índice: `design-lint.py:228` (`or c_file >= len(cels): continue`), que já estava na `origin/main` | nao | EXTERNAL_REVIEW_20261223-192547 | — |
| N1 | MED | APLICADA | rodada=2 | `import` que falha no `report-lint.py` dava traceback: o `ImportError` entra no "não consegui carregar"; `evidence/SDD_DESIGN_CONFERIDO_s3/REVISAO-c2-N1.antes.log` vermelho, `REVISAO-c2-N1.log` verde | nao | EXTERNAL_REVIEW_20261223-192547 | — |
| R1 | MED | REBATIDA_EVIDENCIA | rodada=3 | a suíte roda no checkout do repositório, com o histórico inteiro: `fetch-depth: 0` em todos os jobs do `.github/workflows/release.yml` (linhas 75, 95, 204, 261 e 340) e o `unittest discover` no checkout (linha 171), não no pacote; a s1 e a s2 já comparam com um commit fixo (`test_f88_s2_classe_condicionais.py:106` e `:298`) e passaram na CI da v2.71.2 | nao | EXTERNAL_REVIEW_20261223-192933 | — |
| R1 | MED | REBATIDA_ESCOPO | rodada=4 | a leitura do manifest sem pular cerca em `camadas_do_design` já estava na `origin/main` (`report-lint.py:487`, a mesma linha); o AT-005 desta fatia exige que o `report-lint.py` conte as mesmas camadas de antes, e mudar a leitura dele muda quando o avaliador é exigido; fica registrado na ficha da frente como pendência | nao | EXTERNAL_REVIEW_20261223-211851 | — |
| N1 | MED | REBATIDA_EVIDENCIA | rodada=4 | `tem_dados` (`design-lint.py:172`) conta só linha de dados de tabela: um DESIGN com `## Recuperação` e `## Interfaces entre camadas` só com `N.A. — <motivo>` passa no lint (exit 0, conferido sobre `sdd/fixtures/design/DESIGN_VALIDO.md` com as 2 seções em N.A.) | nao | EXTERNAL_REVIEW_20261223-211851 | — |
| R1@claude | LOW | REBATIDA_ESCOPO | rodada=6 | o caminho do DESIGN na mensagem é o `argv[1]` repetido como a pessoa o digitou, igual à v2.71.3 (`design-lint.py:584` da tag, `print(f"🛑 {argv[1]}: {e}")`), em todas as mensagens do lint desde a s1; a regra do DEFINE (linha 267) é a do caminho que a fatia escreve, o do manifest, e o teste confere só esse (`sem_barra_invertida_no_manifest`); mudar o eco alargaria o raio de impacto da release; fica como pendência ✨ na ficha | nao | EXTERNAL_REVIEW_20261224-105918 | — |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=6 | o mesmo das rodadas 1 e 2: `git ls-files sdd/config.yaml` vazio; o arquivo local da pasta não está em commit nem vai ao pacote, só entrou no diff congelado, que leva arquivo fora do git | nao | EXTERNAL_REVIEW_20261224-105918 | — |
sem achados: rodada=5 EXTERNAL_REVIEW_20261224-071650

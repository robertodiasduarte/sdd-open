# BUILD REPORT: ASSINATURA_VERIFICAR, frase da assinatura e comando verificar

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | ASSINATURA_VERIFICAR (F55, 2ª etapa · F55.3) |
| **Date** | 2026-12-12 |
| **DEFINE** | [DEFINE_ASSINATURA_VERIFICAR.md](../features/DEFINE_ASSINATURA_VERIFICAR.md) |
| **DESIGN** | [DESIGN_ASSINATURA_VERIFICAR.md](../features/DESIGN_ASSINATURA_VERIFICAR.md) |
| **Status** | Complete |

---

## Summary

- **Registro:** o `init` e o `upgrade` gravam `gravado: instalação|atualização AAAA-MM-DD` logo abaixo de `assinatura:`.
  Os leitores de hoje (`registro_versao`, `registro_impressoes`, `versao-nova.sh`) não mudaram e leem o registro novo.
- **Frase:** `sdd/bin/assinatura-frase.sh` lê o registro e imprime 🔏 (só com `--inicio`) ou ⚠️ (sempre), com o comando
  pronto quando existe `~/sdd-open/bin/sdd-open.sh`. Só repete valores no formato; sempre sai 0.
- **`verificar`:** baixa e confere a Release da versão do registro (a conferência da F51, com o verbo novo), compara os
  instaláveis do pacote publicado com o projeto (2ª impressão sem `\r`) e, com tudo igual, regrava só `assinatura:` e
  `gravado:` (`registro_marcar`). 0 CONFERIDO · 1 DIFERENTE · 2 REPROVOU · 20 NÃO CONFERIDO.
- **Skills:** as 6 de fase chamam o script logo depois da linha da versão; o brainstorm com `--inicio`, o define com
  `--inicio` sem BRAINSTORM. O `sdd-starter` gerado não leva a linha (troca nova em `scripts/starter/trocas/`).
- **Documentos:** parágrafo "Conferir quando quiser" nos 2 READMEs, uma linha no guia do aluno, ajuda do `sdd-open.sh`.

---

## Landmines lidas no build

| Superfície | LM-nnn | Veredito | Como / onde |
|------------|--------|----------|-------------|
| as do DESIGN (`## Landmines aplicáveis`) | LM-001, LM-002, LM-015, LM-038, LM-043, LM-048, LM-059, LM-062, LM-064 | ✔ tratado | como a tabela do DESIGN diz; a `sdd-release` ficou com 492 linhas |
| versão de skill alterada | LM-061 | mordeu | lido ao contrário no Build: as 6 skills mudaram sem subir a versão, e o `check-versions` reprovaria no CI; o raio de impacto da release pegou, e `3a7e6e2` subiu as versões com os 13 testes que fixam o número |
| suíte rodando com edição na árvore | LM-003 | ✔ tratado | o 2º gate começou antes de um conserto e foi parado; o gate da evidência roda sobre `3117a8e`, sem edição no meio |

---

## Candidatos ao playbook

<<<CANDIDATO_PLAYBOOK
secao: Reviews / harness
sup: `sddtmp` `rm -f` `atalho` `mv`
regra: Temporário de escrita com nome fixo (`arquivo.sddtmp`) segue um atalho deixado com esse nome, e o `rm -f` antes dele pode falhar calado (pasta sem escrita): a escrita atravessa o atalho. **Do instead:** apague o temporário e confira que ele não existe mais (`[ ! -e ] && [ ! -L ]`) antes de escrever; sem isso, não escreva.
evidencia: tests/test_f55_assinatura_verificar.py (test_atalho_no_lugar_do_temporario_nao_leva_a_escrita, test_atalho_que_nao_sai_nao_e_seguido)
ficha: —
mordeu_antes: —
>>>

---

## Seleção de modo

| Item | Valor |
|---|---|
| Sinais | 3 arquivos da linha de comando, 1 script novo, 6 skills, 3 documentos, 1 teste novo |
| Recomendação | default |
| Decisão do usuário | pipeline autônomo até a release, pedido pelo Roberto em 2026-12-12 |
| Refatorar | ligado |

revisão do DESIGN: dispensável (2 arquivo(s) novo(s), sem superfície de segurança no manifest); rodada assim mesmo (D1, sem achados)

---

## Drift detectado

nenhum: o manifest do DESIGN cobre os arquivos, mais 3 que a suíte pediu: `MANIFEST.txt` (o script novo é instalável),
`scripts/starter/trocas/sdd-brainstorm.md` (o starter não tem `sdd/bin/`) e `tests/test_f22_versao.py` (a linha nova no
registro, com asserção mais estrita, não mais frouxa).

---

## Files Created

| File | Verified |
|------|----------|
| `sdd/bin/assinatura-frase.sh` | ✅ |
| `tests/test_f55_assinatura_verificar.py` | ✅ |

---

## Verification Results

lint: slot vazio (o repositório não tem `project.lint_cmd`)
tipos: slot vazio

testes: `python3 -B -m unittest` das suítes do gate (`test_f55_assinatura_verificar`, `test_f55_assinatura_instalacao`,
`test_f51_assinatura`, `test_f22_upgrade`, `test_f22_versao`, `test_sdd_open`, `test_docs`): 29 + 42 + 23 + 20 + 40 + 56 + 23
testes, todos OK (`evidence/ASSINATURA_VERIFICAR/verify_gate.log`).

---

## Qualidade (avisos)

> Só o código novo ou alterado desde `origin/main` (e1909b8). Aviso: não reprova.

### Complexidade

- não medido: lizard ausente (não está no PATH) — para medir, instale com `python3 -m pip install lizard` e rode de novo
- fora da medição de complexidade (linguagem sem suporte): 3 arquivos

### Duplicação

- não medido: jscpd ausente (não está no PATH) — para medir, instale com `npm install -g jscpd` e rode de novo

---

## Contrato de aceite

N.A. (1 camada): linha de comando e texto de skill; o repositório não tem `layers:`.

---

## Acceptance Test Verification

| ID | Critério (EARS, resumo do DEFINE) | Antes | Resultado | Evidência |
|----|-----------------------------------|-------|-----------|-----------|
| AT-001 | `init` e `upgrade` gravam `gravado:` com o tipo e a data; os leitores de hoje leem o registro novo | `evidence/ASSINATURA_VERIFICAR/AT-001.antes.log` (vermelho) | true | `evidence/ASSINATURA_VERIFICAR/AT-001.log` |
| AT-002 | no começo da frente, conferida ⇒ 🔏 com lugar, versão e data; valor fora do formato não é repetido | `evidence/ASSINATURA_VERIFICAR/AT-002.antes.log` (vermelho) | true | `evidence/ASSINATURA_VERIFICAR/AT-002.log` |
| AT-003 | sem `assinatura: conferida` ⇒ ⚠️ em toda fase | `evidence/ASSINATURA_VERIFICAR/AT-003.antes.log` (vermelho) | true | `evidence/ASSINATURA_VERIFICAR/AT-003.log` |
| AT-004 | comando pronto só com `~/sdd-open/bin/sdd-open.sh`; senão, o caminho trocado | `evidence/ASSINATURA_VERIFICAR/AT-004.antes.log` (vermelho) | true | `evidence/ASSINATURA_VERIFICAR/AT-004.log` |
| AT-005 | tudo igual ⇒ CONFERIDO, só 2 linhas regravadas, impressões byte a byte | `evidence/ASSINATURA_VERIFICAR/AT-005.antes.log` (vermelho) | true | `evidence/ASSINATURA_VERIFICAR/AT-005.log` |
| AT-006 | diferença ⇒ lista (10, "e mais N"), lembra a edição do aluno, não escreve | `evidence/ASSINATURA_VERIFICAR/AT-006.antes.log` (vermelho) | true | `evidence/ASSINATURA_VERIFICAR/AT-006.log` |
| AT-007 | não deu para conferir ⇒ motivo, conserto, não escreve, 20 | `evidence/ASSINATURA_VERIFICAR/AT-007.antes.log` (vermelho) | true | `evidence/ASSINATURA_VERIFICAR/AT-007.log` |
| AT-008 | assinatura reprovada ou pacote que não abre ⇒ 2, não escreve | `evidence/ASSINATURA_VERIFICAR/AT-008.antes.log` (vermelho) | true | `evidence/ASSINATURA_VERIFICAR/AT-008.log` |
| AT-009 | as 6 skills chamam o script; nenhum texto novo promete segurança | `evidence/ASSINATURA_VERIFICAR/AT-009.antes.log` (vermelho) | true | `evidence/ASSINATURA_VERIFICAR/AT-009.log` |
| AT-010 | `init`, `upgrade` e `doctor` como antes; suítes sem asserção afrouxada | `evidence/ASSINATURA_VERIFICAR/AT-010.antes.log` (verde na `main` `ca7e2cc`, sem a frente) | true | `evidence/ASSINATURA_VERIFICAR/AT-010.log` |

**Antes:** cada classe do teste final rodada contra a árvore sem o código (`2b4db04` + o arquivo de teste), todas vermelhas
por asserção, não por erro de carga.

**Sabotagens (`sdd/bin/sabotagem.sh`, cópia descartável do último commit):** as quatro do DESIGN deixaram o teste vermelho
pelo motivo certo (exit 0 do script em todas).

| AT | Sabotagem | Teste que acusou | Evidência |
|---|---|---|---|
| AT-005 | regravar o registro inteiro com `registro_escrever` em vez de `registro_marcar` | `test_impressoes_com_marca_do_git_bash_ficam_como_estao` | `evidence/ASSINATURA_VERIFICAR/AT-005.sabotagem.log` |
| AT-006 | `if [ -n "${dif}" ]` virou `if false` | `test_lista_e_nao_escreve`, `test_mais_de_dez` | `evidence/ASSINATURA_VERIFICAR/AT-006.sabotagem.log` |
| AT-008 | `gh attestation verify … \|\| true` | `test_assinatura_reprovada`, `test_pacote_publicado_sem_a_lista_de_instalaveis` | `evidence/ASSINATURA_VERIFICAR/AT-008.sabotagem.log` |
| AT-003 | qualquer linha `assinatura:` conta como conferida | `test_nao_conferida_com_o_lugar`, `test_sem_linha_sem_registro_e_conferida_com_sobra` | `evidence/ASSINATURA_VERIFICAR/AT-003.sabotagem.log` |

Desvio: o trecho do AT-003 no DESIGN (`grep -qx 'assinatura: conferida'`) mudou no Build para a comparação
`[ "$(linha 'assinatura:')" = "assinatura: conferida" ]`; a sabotagem usou o trecho de hoje, com o mesmo efeito.

**Verify Gate (`sdd/bin/verify-gate.sh --strict <DEFINE>`):** GATE VERDE, exit 0, no commit `831ccfe` (o da v2.52.1) (depois do rebase sobre a `main` da v2.51.0 e dos consertos do raio de impacto) (`evidence/ASSINATURA_VERIFICAR/verify_gate.log`).

---

## Veredito do avaliador

avaliador: N.A. (1 camada). No lugar dele, as sabotagens e as rodadas de revisão externa (D1 e 5 válidas do código).

---

## Advisor Ledger

**Ledger da revisão:** `sdd/reviews/LEDGER_REVISAO_ASSINATURA_VERIFICAR.md` (D1 e 6 rodadas do código; a 5 foi rasa e não conta)
**Proveniência:** revisor codex (gpt-6.1-sol), auditor openrouter deepseek-v4-flash; diversidade de vendor.

| # | Nota | Severidade | Veredito | Evidência |
|---|------|-----------|----------|-----------|
| D1 | DEFINE, DESIGN e UX review | — | sem achados | `EXTERNAL_REVIEW_20261212-075446` |
| R1 (rodada 1) | atalho no lugar do temporário levava a escrita para outro arquivo | HIGH | APLICADA | `test_atalho_no_lugar_do_temporario_nao_leva_a_escrita` |
| R2 (rodada 1) | registro sem quebra no fim ganhava um byte | LOW | APLICADA | `test_registro_sem_quebra_no_fim_fica_sem` |
| N1 (rodada 1) | permissões do registro trocadas pelo temporário | MED | REBATIDA_EVIDENCIA | o git só guarda o bit de execução; `init` e `upgrade` já gravam assim desde a v2.17 |
| R1 (rodada 2) | `rm` do temporário que falha deixava a escrita seguir o atalho | HIGH | APLICADA | `test_atalho_que_nao_sai_nao_e_seguido` |
| N1 (rodada 3) | a quebra final sairia sempre | HIGH | REBATIDA_EVIDENCIA | medido: com quebra, `tail -c 1` em `$(…)` é vazio; `test_regrava_so_as_duas_linhas` compara o arquivo inteiro |
| rodada 4 | versão das skills, MANIFEST e textos da CLI (do raio de impacto) | — | sem achados | `EXTERNAL_REVIEW_20261212-085346` |
| N1 (rodada 6) | `grep -m1` não existiria no macOS | HIGH | REBATIDA_EVIDENCIA | medido no macOS 26.7 (BSD grep, rc 0, 1 linha); o AT-002 passa no Mac |
| build | pacote publicado sem a lista de instaláveis viraria "0 arquivos iguais" | — | APLICADA | `test_pacote_publicado_sem_a_lista_de_instalaveis` (achado ao ler as regras de qualidade, Q01) |

---

## Segurança

nenhum: Segurança N.A. no Define; nenhum item recusado ou adiado.

---

## Issues Encountered

| # | Issue | Resolution | Time Impact |
|---|-------|------------|-------------|
| 1 | 1º gate: o teste do registro da F22 esperava as impressões logo depois de `assinatura:`, e o gerador do starter recusou a linha nova do brainstorm (cita `sdd/bin/`) | asserção da F22 trocada por uma mais estrita (`gravado: instalação AAAA-MM-DD`); troca nova no starter | 1 rodada do gate |
| 2 | a 1ª revisão do DESIGN parou sem o auditor: a chave da OpenRouter não estava no ambiente | saldo conferido (US$ 15,17) e a revisão refeita com a chave só no ambiente do processo | 1 rodada |
| 3 | as marcas `fim design` e `inicio build` não foram gravadas na hora; gravadas juntas no fim do Build | o custo do Build sai somado ao do Design no `custo-feature.sh` | — |
| 4 | arquivos editados com o 2º gate rodando (LM-003) | gate parado e refeito no commit final (`dacc153`) | 1 rodada do gate |
| 5 | o raio de impacto da release achou: as 6 skills mudaram sem subir a versão (o LM-061 foi lido ao contrário: ele manda subir e trocar o número nos testes), o teste novo fora do `MANIFEST.txt` (G3 do publish-gate) e a mensagem de verbo desconhecido sem o `verificar` | versões subidas (brainstorm 2.7.0, define 2.13.0, ux-review 2.8.0, design 2.15.0, build 2.21.0, release 2.30.0) com os 13 testes que fixam o número; MANIFEST, mensagem e `docs/cli-conventions.md` corrigidos; rodada 4 da revisão sem achados; gate e evidências refeitos | 1 rodada do gate |
| 6 | a `main` andou 12 commits (v2.51.0, de outra frente) durante o Build | rebase sem conflito; o AT-010 antes roda as suítes na árvore da `main` nova, e o gate final roda sobre o rebase | — |
| 7 | a v2.52.0 reprovou no `release.yml` (Linux, macOS e a fatia 14 do Windows): o teste novo do verbo desconhecido chamava o `subprocess` em modo texto sem `encoding`, e o `test_windows` (LM-014) varre todo arquivo do `MANIFEST.txt`; antes do push só rodaram as suítes do gate, não a suíte inteira | `1ccd8b1` passa `encoding="utf-8", errors="replace"`; a suíte inteira local passou (4.032 testes, `evidence/ASSINATURA_VERIFICAR/suite_inteira.log`); rodada 6 da revisão sobre o diff inteiro da frente; publicado como v2.52.1, e a tag v2.52.0 fica sem Release | 1 ciclo do CI |

---

## Deviations from Design

- AT-001 deixou de ler o `versao.sh` da v2.50.0 por `git show` (o checkout do CI não garante a tag); lê com as funções de hoje, que esta frente não muda, e o `upgrade` seguinte lê o registro novo no teste. DEFINE 1.2.
- `sem_temporario` (novo, `bin/lib/versao.sh`), vindo das rodadas 1 e 2 da revisão, também no `registro_escrever`.
- Fora do manifesto do DESIGN, pelo raio de impacto: a versão das 6 skills e os testes que a fixam, o `MANIFEST.txt` (teste novo), a mensagem de verbo desconhecido do `sdd-open.sh` (com teste) e `docs/cli-conventions.md` (palavras e códigos de saída do `verificar`).

---

## Final Status

### Overall: ✅ COMPLETE

---

## Next Step

**Ready for:** `/sdd-release ASSINATURA_VERIFICAR` (frase da assinatura e comando verificar)

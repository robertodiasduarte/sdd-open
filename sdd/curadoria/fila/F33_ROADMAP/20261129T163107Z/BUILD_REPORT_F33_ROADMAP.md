# BUILD REPORT: F33 — Roadmap, fatia S1 (só leitura)

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | F33_ROADMAP |
| **Date** | 2026-11-29 |
| **DEFINE** | [DEFINE_F33_ROADMAP.md](../features/DEFINE_F33_ROADMAP.md) (1.1) |
| **DESIGN** | [DESIGN_F33_ROADMAP.md](../features/DESIGN_F33_ROADMAP.md) (1.3) |
| **Status** | Complete |

---

## Summary

10 de 10 itens do manifest. `sdd/bin/roadmap.sh` (`estado`, `proximo`, `lint`, mais `--fila` de ensaio), o molde da fila,
41 testes escritos antes do código (32 do plano e 9 da revisão do código), docs EN e pt-BR, contrato e convenções.
Prova real: Open (< 0,6 s por comando, o único aviso é a worktree esquecida da F32) e privado (só leitura, só
contagens). Revisões: DESIGN em 2 rodadas (externa rasa; fresca com 3 altas e 4 médias, todas aplicadas); código em 2
rodadas (externa rasa; fresca com 10 defeitos provados, todos consertados com teste).

---

## Landmines lidas no build

| Superfície | LM-nnn | Veredito | Como / onde |
|------------|--------|----------|-------------|
| testes novos | LM-001, LM-002 | ✔ tratado | executam o script em repositórios git reais; antes vermelho por AT; 4 sabotagens verdes; os 9 testes da revisão vermelhos contra o script anterior (`REVISAO-CODIGO.antes.log`) |
| saída UTF-8 no Windows | LM-014, LM-015, LM-051 | ✔ tratado | bloco `_sdd_c.reconfigure` à letra no heredoc; testes por `Sandbox.roda` |
| caminho do bash | LM-029 | ✔ tratado | `SDD_ROADMAP_BASH="${BASH}"` chama o `trilha.sh` |
| saída do git | LM-033 | ✔ tratado | `-c color.ui=never -c core.quotePath=false` em toda chamada |
| MANIFEST | LM-037 | ✔ tratado | 5 entradas novas no mesmo commit; publish-gate sobre o pacote no gate |
| plataforma nos testes | LM-042 | ✔ tratado | nenhum `os.name` no teste novo |
| `discover` vazio | LM-058 | ✔ tratado | `test -f tests/test_f33_roadmap.py` no gate |
| shell da sessão | — | ✔ tratado | o laço dos logs rodou em bash (o zsh da sessão não parte variável em palavras) |

---

## Candidatos ao playbook

```text
<<<CANDIDATO_PLAYBOOK
secao: Reviews / harness
sup: `adversarial-review.sh` `openrouter` `sem achados` `revisão rasa`
regra: Um revisor de modelo barato pode aprovar um diff grande "sem achados" em segundos, e a revisão sai `REVIEW COMPLETA`: na F33, o mesmo par aprovou o DESIGN (22 s) e o código (0 achados), e a revisão em contexto fresco achou 3+4 no DESIGN e 10 defeitos provados no código. **Do instead:** revisão sem achado nenhum num diff com código novo é tratada como rasa; peça uma segunda leitura que execute casos (contexto fresco ou outro vendor) antes de seguir.
evidencia: sdd/reports/reviews/EXTERNAL_REVIEW_20261129-101258/reviewer.md; sdd/reports/evidence/F33_ROADMAP/REVISAO-CODIGO.antes.log
ficha: —
mordeu_antes: —
>>>
```

```text
<<<CANDIDATO_PLAYBOOK
secao: Reviews / harness
sup: `--before` `rev-list` `corte` `fuso` `TZ`
regra: `git rev-list --before=<data>` interpreta a data no fuso da máquina: o mesmo corte por data resolve num commit no Mac (-0300) e em nenhum no CI (UTC). **Do instead:** compare a data do commit no fuso dele (`git log --format=%H%x09%cs`) e teste com `TZ=UTC` e outro fuso.
evidencia: tests/test_f33_roadmap.py RevisaoDoCodigo.test_c4_corte_por_data_no_fuso_do_commit; sdd/reports/evidence/F33_ROADMAP/REVISAO-CODIGO.antes.log
ficha: —
mordeu_antes: —
>>>
```

---

## Seleção de modo

| Item | Valor |
|---|---|
| Sinais | 10 itens, um script acoplado aos testes e aos docs, um autor |
| Recomendação | default |
| Decisão do usuário | default, pela autorização de seguir as recomendações (Roberto, 2026-11-29) |
| Refatorar | ligado |

---

## Drift detectado

- `CHANGELOG.md` não existe no pacote (a versão vem da tag): o item 11 do manifest saiu (DESIGN 1.2).
- Opção `--fila <arquivo>` (ensaio) acrescentada para provar no Open e no privado sem gravar na padrão, com teste.
- Tela do `estado` em blocos por frente, em vez de colunas fixas; mesmo conteúdo da amostra aceita.
- A amostra do brainstorm mostrava a F23 em Design; ela aparece em Release (C1 do DEFINE).
- Consertos C1 a C10 da revisão do código (DESIGN 1.3, Advisor Ledger).

---

## Files Created

| File | Verified |
|------|----------|
| `sdd/bin/roadmap.sh` | ✅ |
| `sdd/templates/ROADMAP_TEMPLATE.md` | ✅ |
| `tests/test_f33_roadmap.py` | ✅ |
| `docs/fronts-queue.md` | ✅ |
| `docs/pt-BR/fronts-queue.md` | ✅ |

---

## Verification Results

lint: slot vazio

---

## Qualidade (avisos)

> Só o código novo ou alterado desde `origin/main` (ada7db2). Aviso: não reprova.

### Complexidade

- não medido: lizard ausente (não está no PATH) — para medir, instale com `python3 -m pip install lizard` e rode de novo

### Duplicação

- não medido: jscpd ausente (não está no PATH) — para medir, instale com `npm install -g jscpd` e rode de novo

---

## Contrato de aceite

N.A. (1 camada): só `sdd/bin`, testes e textos do método; o repositório não tem `layers:` configurado.

---

## Acceptance Test Verification

| ID | Critério (EARS, verbatim do DEFINE) | Antes | Resultado | Evidência |
|----|-------------------------------------|-------|-----------|-----------|
| AT-001 | **If** a padrão não tem `sdd/ROADMAP.md`, **then** `estado`, `proximo` e `lint` **shall** sair `11` com uma linha `RESULTADO: PULADO` e nenhum aviso, nos dois casos: projeto sem a fila e projeto com a fila só numa worktree | `evidence/F33_ROADMAP/AT-001.antes.log` | true | `evidence/F33_ROADMAP/AT-001.log` · `evidence/F33_ROADMAP/AT-001.sabotagem.log` |
| AT-002 | **When** a pessoa roda `estado`, o script **shall** imprimir, por frente e na ordem da fila, a fase, as fatias publicadas (`slice_id` e versão de cada ledger, com `parcial` marcado), onde está (worktree, branch ou "espera <frente>"), a data do último movimento e a `proxima:`; terminar com "N frentes abertas · M na fila sem começar" e dizer de quando é a cópia da padrão lida | `evidence/F33_ROADMAP/AT-002.antes.log` | true | `evidence/F33_ROADMAP/AT-002.log` |
| AT-003 | **When** a pessoa roda `proximo`, o script **shall** devolver uma frente só — a primeira da fila que não está encerrada e cujas dependências estão encerradas — com a próxima ação (a etapa depois da fase; com o último ledger `parcial`, a `proxima:` ou "decidir a próxima fatia") e o comando que a começa; e `estado` **shall** marcar a mesma frente; sem nenhuma, **shall** sair `10` | `evidence/F33_ROADMAP/AT-003.antes.log` | true | `evidence/F33_ROADMAP/AT-003.log` |
| AT-004 | **While** uma frente tem `decisao: encerrada` ou todos os últimos ledgers `shipado`, mas uma worktree ou branch dela continua aberta, ou um ledger dela está em `pausa`, o script **shall** tratá-la como aberta (vale o estado mais baixo) e o `lint` **shall** avisar o caso da decisão com worktree aberta | `evidence/F33_ROADMAP/AT-004.antes.log` | true | `evidence/F33_ROADMAP/AT-004.log` · `evidence/F33_ROADMAP/AT-004.sabotagem.log` |
| AT-005 | **If** um `depois de:` aponta para frente que não está na fila, ou o `corte:` não resolve num commit (tag inexistente, data antes do 1º commit), **then** `proximo` **shall** sair `20` nomeando a linha, e `lint` **shall** sair `2`; o caso nunca vale como satisfeito | `evidence/F33_ROADMAP/AT-005.antes.log` | true | `evidence/F33_ROADMAP/AT-005.log` · `evidence/F33_ROADMAP/AT-005.sabotagem.log` |
| AT-006 | **If** a fila tem `formato` diferente de `1` ou ausente, chave fora das 6 aceitas, `decisao` fora de `encerrada|descartada AAAA-MM-DD, motivo`, a mesma feature em duas frentes, frente sem `features:`, nome de feature ou de branch fora do molde (`[A-Za-z0-9_./-]`, sem começar por `-`), ou foi alterada numa branch que não é a padrão, **then** `lint` **shall** sair `2` com `sdd/ROADMAP.md, linha N`, o motivo e o conserto | `evidence/F33_ROADMAP/AT-006.antes.log` | true | `evidence/F33_ROADMAP/AT-006.log` |
| AT-007 | **While** há worktree ou branch aberta sem `branch:` correspondente na fila, `lint` **shall** avisar (exit `0`), salvo conserto pequeno; a worktree aberta **shall** contar mesmo anterior ao corte, e a branch sem worktree anterior ao corte **shall** ser ignorada | `evidence/F33_ROADMAP/AT-007.antes.log` | true | `evidence/F33_ROADMAP/AT-007.log` |
| AT-008 | **While** uma feature tem documento ou ledger na padrão, é posterior ao corte e não está em nenhuma frente, ou uma frente tem trabalho começado antes de a dependência estar encerrada, `lint` **shall** avisar (exit `0`); a feature anterior ao corte **shall** ser ignorada, com o corte dado por tag ou por data | `evidence/F33_ROADMAP/AT-008.antes.log` | true | `evidence/F33_ROADMAP/AT-008.log` |
| AT-009 | **When** a pessoa roda `estado`, `proximo` ou `lint`, o script **shall** não gravar nada (a árvore, o `.git` fora de `FETCH_HEAD` e dos índices e os arquivos ficam iguais) nem acessar a rede (nenhum `fetch`, `ls-remote` ou `remote-` no `GIT_TRACE`), e **shall** reproduzir as 4 telas da amostra a partir da fixture do Open de 29/11 | `evidence/F33_ROADMAP/AT-009.antes.log` | true | `evidence/F33_ROADMAP/AT-009.log` · `evidence/F33_ROADMAP/AT-009.sabotagem.log` · `evidence/F33_ROADMAP/REVISAO-CODIGO.log` |
| AT-010 | The system **shall continue to** passar a suíte inteira, o `check-versions.py --base origin/main` e o publish-gate em modo CI sobre o pacote montado; o pacote **shall** conter `sdd/bin/roadmap.sh` e o molde da fila e **shall not** conter `sdd/ROADMAP.md` | `evidence/F33_ROADMAP/AT-010.antes.log` | true | `evidence/F33_ROADMAP/AT-010.log` · `evidence/F33_ROADMAP/GATE.log` |

Rodadas reais: `evidence/F33_ROADMAP/OPEN_estado.log`, `OPEN_proximo.log`, `OPEN_lint.log` (Open, < 0,6 s cada) e
`PRIVADO_contagens.md` (privado: `estado` 0,37 s, `lint` 11,0 s, 95 avisos de uma fila de ensaio sem as frentes de lá;
nada gravado).

**Verify Gate (`sdd/bin/verify-gate.sh <DEFINE>`):** exit 0 com `--strict` no código final (3.091 testes, 6 pulados, 45 min) · `evidence/F33_ROADMAP/GATE.log`

---

## Veredito do avaliador

avaliador: N.A. (1 camada). No lugar dele, a revisão do código em contexto fresco executou casos em repositórios
temporários e achou C1 a C10 (Advisor Ledger).

---

## Advisor Ledger

`sdd/reviews/LEDGER_REVISAO_F33_ROADMAP.md`: rodada D1 (DESIGN) com 1 achado do auditor, aplicado; rodada 1 (código)
sem achados, lida como rasa; rodada 2 (código depois de C1 a C10) com R1 e R2 aplicados, cada um com teste, e N1 rebatido com evidência. Revisões em contexto fresco (subagente sem a conversa, mesmo vendor da sessão;
diversidade nenhuma), sem pasta `EXTERNAL_REVIEW`: D2 do DESIGN (R1 a R8, no Advisor Ledger do DESIGN) e a do código:

| # | Defeito | Sev | Veredito | Evidência |
|---|---|---|---|---|
| C1 | `--raiz` inexistente dava traceback e exit 1 | média | APLICADA | `test_c1_raiz_inexistente_sai_64` |
| C2 | feature listada sem nada no disco deixava a frente sem ação | média | APLICADA | `test_c2_feature_pendente_nao_deixa_a_frente_sem_acao` |
| C3 | remota aberta com a local já na padrão encerrava a frente | média | APLICADA | `test_c3_remota_aberta_com_local_ja_na_padrao` |
| C4 | corte por data dependia do fuso da máquina | média | APLICADA | `test_c4_corte_por_data_no_fuso_do_commit` (UTC, São Paulo, Tóquio) |
| C5 | dependência circular passava no lint e o proximo saía 10 | média | APLICADA | `test_c5_dependencia_circular_bloqueia` |
| C6 | `features: ,` passava | baixa | APLICADA | `test_c6_features_vazia_reprova` |
| C7 | BOM reprovava; chave em maiúscula, tab e espaço antes do `:` passavam | baixa | APLICADA | `test_c7_bom_aceito_e_chave_fora_do_formato_recusada` |
| C8 | corte aceitava tag fora da padrão, `HEAD~1` e nome de branch | baixa | APLICADA | `test_c8_corte_fora_da_padrao_ou_expressao_recusado` |
| C9 | comando sugerido para fechar a branch falhava | baixa | APLICADA | `test_c3_…` confere `git push origin --delete` |
| C10 | `estado` marcava ▶ quando o `proximo` bloqueava | baixa | APLICADA | `test_c10_estado_sem_seta_quando_o_proximo_bloqueia` |
| T1–T3 | asserção que não testava, `trilha.sh` fora da prova de não-escrita, casos sem teste | — | APLICADA | testes acima; `AT-009` agora com worktree de conserto e `merge-base` no traço |

Os 9 testes da revisão falham contra o script de `1e792f8`: `evidence/F33_ROADMAP/REVISAO-CODIGO.antes.log`; passam em
`REVISAO-CODIGO.log`.

---

## Segurança

nenhum

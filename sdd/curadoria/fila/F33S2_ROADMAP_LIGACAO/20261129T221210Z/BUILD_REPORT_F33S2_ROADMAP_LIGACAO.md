# BUILD REPORT: F33 S2 — a fila de frentes ligada ao fluxo

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | F33S2_ROADMAP_LIGACAO |
| **Date** | 2026-11-29 |
| **DEFINE** | [DEFINE_F33S2_ROADMAP_LIGACAO.md](../features/DEFINE_F33S2_ROADMAP_LIGACAO.md) (1.1) |
| **DESIGN** | [DESIGN_F33S2_ROADMAP_LIGACAO.md](../features/DESIGN_F33S2_ROADMAP_LIGACAO.md) (1.1) |
| **Status** | Complete |

---

## Summary

38 de 38 itens do manifest. `sdd/bin/roadmap-gravar.sh` (7 verbos, plumbing do git, push só com `--push`, uma nova
tentativa segura, nunca força), K5 e K6 no `roadmap.sh` (com `lint --so-fila`), a skill `sdd-roadmap` 1.0.0 (25ª),
as ligações condicionais na `sdd-new-session` 1.9.0, `sdd-release` 2.20.0, `sdd-handoff` 2.4.0 e
`sdd-checar-ambiente` 1.9.0 (bloco 4b no `checar.sh`), as trocas do starter, docs EN e pt-BR com "Como usar a fila",
contrato e convenções. 36 testes novos (78 da F33 ao todo; os 42 da S1 continuam verdes), escritos antes do código,
4 sabotagens pegas. Revisões: DESIGN em 2 rodadas (externa rasa; fresca com 11 achados, todos tratados); código em
2 rodadas pagas e 1 fresca que executou casos (8 defeitos provados, todos consertados com teste).

---

## Landmines lidas no build

| Superfície | LM-nnn | Veredito | Como / onde |
|------------|--------|----------|-------------|
| testes novos | LM-001, LM-002 | ✔ tratado | bare e clones reais, dos dois lados; `AT-nnn.antes.log` vermelhos contra a `origin/main`; `REVISAO-CODIGO.antes.log` contra `187015b`; 4 sabotagens |
| push lido de volta | LM-004 | ✔ tratado | os testes leem a fila no bare (`git cat-file`) depois do push |
| saída e subprocess no Windows | LM-014, LM-015, LM-051 | ✔ tratado | bloco `_sdd_c.reconfigure` no gravador; I/O da fila em bytes |
| bash do WSL | LM-029 | ✔ tratado | `SDD_ROADMAP_BASH` chama o `roadmap.sh` |
| starter | LM-035 | ✔ tratado | trocas reescritas; `AT008_Starter` e o diff do starter gerado da `origin/main` × `HEAD` (só versões mudam) |
| MANIFEST | LM-037 | ✔ tratado | 4 entradas no mesmo commit; publish-gate sobre o pacote verde |
| teto de 500 linhas | LM-038 | ✔ tratado | new-session 449, release 463, handoff 198, checar 348, roadmap 175 |
| contagem de perguntas | LM-044 | ✔ tratado | 44 em 33 arquivos; o formato `?**` conferido (uma pergunta fora dele não era contada) |
| linha de identificação do modo | LM-053 | ✔ tratado | `MODO_INICIANTE.md` com `sdd-release v2.20.0` |
| `discover` vazio | LM-058 | ✔ tratado | `test -f tests/test_f33s2_roadmap_ligacao.py` no gate |
| emoji no grep do Windows | LM-059 | ✔ tratado | a `checar` procura trecho ASCII com `LC_ALL=C grep -F` |
| `print` fora do cp1252 | lição da v2.31.0 | ✔ tratado | todos os `print` dos dois módulos da F33 codificados em cp1252 (conferido por script) |
| shell da sessão | — | ✔ tratado | laços e `PIPESTATUS` em scripts bash (o zsh da sessão não os tem) |

---

## Candidatos ao playbook

```text
<<<CANDIDATO_PLAYBOOK
secao: Reviews / harness
sup: `sdd-decisoes-lint` `pergunta(s) em` `?**` `Sua decisão`
regra: Uma pergunta `[Dn · …]` cujo negrito não termina em `?**` (ex.: `**Gravo? (1 commit)**`) não é contada nem conferida pelo `sdd-decisoes-lint --sites`: o `test_decisoes_lint` fica verde com a contagem velha e a pergunta escapa do formato. **Do instead:** termine a pergunta em `?**` e ponha o detalhe no efeito da opção recomendada; depois de acrescentar uma pergunta, confira que a contagem do `--sites` subiu.
evidencia: tests/test_decisoes_lint.py (42 → 44 só depois do conserto); .agents/skills/sdd-roadmap/SKILL.md
ficha: —
mordeu_antes: —
>>>
```

```text
<<<CANDIDATO_PLAYBOOK
secao: Reviews / harness
sup: `subprocess` `encoding=` `CRLF` `hash-object` `git show`
regra: Ler um arquivo versionado com `git show` e regravá-lo com `hash-object` por `subprocess` em modo texto (`encoding="utf-8"`) troca `\r\n` por `\n` na leitura em qualquer sistema e escreve `\r\n` no Windows: a fila CRLF era reescrita inteira (revisão do DESIGN da F33 S2, item 2). **Do instead:** I/O do conteúdo em bytes (`git show` e `hash-object` sem `encoding=`), decodificar UTF-8 estrito e preservar o fim de linha do arquivo; teste com uma fila CRLF lida de volta byte a byte.
evidencia: tests/test_f33s2_roadmap_ligacao.py AT004_Bordas.test_fila_crlf_continua_crlf_e_so_a_linha_tocada_muda
ficha: —
mordeu_antes: —
>>>
```

---

## Seleção de modo

| Item | Valor |
|---|---|
| Sinais | 38 itens, scripts e skills acoplados pelos mesmos textos e testes, um autor |
| Recomendação | default |
| Decisão do usuário | default, pela autorização de seguir as recomendações (Roberto, 2026-11-29, pipeline autônomo) |
| Refatorar | ligado |

---

## Drift detectado

- Gravador por plumbing do git em vez de checkout temporário (DESIGN Decision 2; a garantia do E1 sem pasta).
- O DESIGN passou de 25 para 38 itens (contagens e versões fixadas em testes; revisão D2, item 5).
- DEFINE 1.1: "não sei" na abertura de frente segue o fragmento de pergunta (explica e repete); a S2-D5 virou a
  opção recomendada.
- Consertos da revisão do código (Advisor Ledger): posição no reaplicar, K5 com worktree aberta, UTF-8 estrito,
  validações, starter sem resíduo, ressalva no "NÃO faz" da `sdd-new-session`.

---

## Files Created

| File | Verified |
|------|----------|
| `sdd/bin/roadmap-gravar.sh` | ✅ |
| `.agents/skills/sdd-roadmap/SKILL.md` | ✅ |
| `.agents/skills/sdd-roadmap/references/como-falar.md` | ✅ |
| `tests/test_f33s2_roadmap_ligacao.py` | ✅ |

---

## Verification Results

lint: slot vazio

---

## Qualidade (avisos)

> Só o código novo ou alterado desde `origin/main` (d877d2b). Aviso: não reprova.

### Complexidade

- não medido: lizard ausente (não está no PATH) — para medir, instale com `python3 -m pip install lizard` e rode de novo

### Duplicação

- não medido: jscpd ausente (não está no PATH) — para medir, instale com `npm install -g jscpd` e rode de novo

---

## Contrato de aceite

N.A. (1 camada): só `sdd/bin`, skills, testes e textos do método; o repositório não tem `layers:` configurado.

---

## Acceptance Test Verification

| ID | Critério (EARS, verbatim do DEFINE) | Antes | Resultado | Evidência |
|----|-------------------------------------|-------|-----------|-----------|
| AT-001 | **If** a mudança pedida deixaria a fila malformada ou com referência quebrada (o que o `roadmap.sh lint` reprova pelo texto), nomeia uma frente que não existe, cria frente com id repetido ou põe `decisao` numa frente que já tem, **then** o gravador **shall** sair `2` com o motivo e nenhum push, e a `origin/<padrão>` **shall** ficar igual | `evidence/F33S2_ROADMAP_LIGACAO/AT-001.antes.log` | true | `evidence/F33S2_ROADMAP_LIGACAO/AT-001.log` · `evidence/F33S2_ROADMAP_LIGACAO/AT-001.sabotagem.log` |
| AT-002 | **When** o gravador roda, ele **shall** buscar a padrão, montar um commit de uma linha cujo pai é a `origin/<padrão>` buscada e cuja única diferença é `sdd/ROADMAP.md`, sem mudar arquivo, índice, `HEAD` nem branch local de nenhuma pasta; sem `--push`, **shall** mostrar a mudança e sair `0` sem enviar | `evidence/F33S2_ROADMAP_LIGACAO/AT-002.antes.log` | true | `evidence/F33S2_ROADMAP_LIGACAO/AT-002.log` · `evidence/F33S2_ROADMAP_LIGACAO/AT-002.sabotagem.log` |
| AT-003 | **If** o push é recusado, **then** o gravador **shall** buscar de novo, reaplicar o verbo sobre a fila nova e tentar uma vez mais; na 2ª recusa **shall** sair `20` com a mensagem; nunca usa `--force`. Duas gravações concorrentes (dois clones do mesmo bare) **shall** terminar com as duas mudanças na fila | `evidence/F33S2_ROADMAP_LIGACAO/AT-003.antes.log` | true | `evidence/F33S2_ROADMAP_LIGACAO/AT-003.log` · `evidence/F33S2_ROADMAP_LIGACAO/AT-003.sabotagem.log` |
| AT-004 | **When** cada verbo roda numa fixture, a fila resultante **shall** ser exatamente a esperada (`incluir` sem posição entra no fim; mudança que não altera nada sai `10`); sem fila na padrão, todo verbo menos `criar` **shall** sair `11`; `criar` com fila já existente e projeto sem remoto `origin` **shall** sair `64` | `evidence/F33S2_ROADMAP_LIGACAO/AT-004.antes.log` | true | `evidence/F33S2_ROADMAP_LIGACAO/AT-004.log` |
| AT-005 | **If** uma frente depende (`depois de`) de uma frente com `decisao: descartada`, **then** o `proximo` **shall** não a devolver, o `estado` **shall** mostrar "espera <ID> (descartada)" e o `lint` **shall** avisar (exit `0`); sem nenhuma outra candidata, o `proximo` **shall** sair `20` nomeando a linha do `depois de` (K5, K9 a) | `evidence/F33S2_ROADMAP_LIGACAO/AT-005.antes.log` | true | `evidence/F33S2_ROADMAP_LIGACAO/AT-005.log` · `evidence/F33S2_ROADMAP_LIGACAO/AT-005.sabotagem.log` |
| AT-006 | **While** a primeira candidata da fila não começou e existe candidata aberta abaixo dela, o `proximo` **shall** devolver a primeira candidata aberta, com a linha "há frente aberta abaixo de <ID>: retome-a, ou desça <ID> na fila", e o `estado` **shall** marcar a mesma (K6, K12, K9 b, P7) | `evidence/F33S2_ROADMAP_LIGACAO/AT-006.antes.log` | true | `evidence/F33S2_ROADMAP_LIGACAO/AT-006.log` |
| AT-007 | **Where** o projeto tem `sdd/bin/roadmap.sh`, o `checar.sh` da `sdd-checar-ambiente` **shall** acrescentar um item por frente (worktree) que o `lint` acusa sem linha e um item se o `lint` reprova a fila; com o `lint` saindo `11` (sem fila) ou sem o script, a saída **shall** ser a mesma de antes | `evidence/F33S2_ROADMAP_LIGACAO/AT-007.antes.log` | true | `evidence/F33S2_ROADMAP_LIGACAO/AT-007.log` |
| AT-008 | **If** o projeto não tem `sdd/ROADMAP.md` na padrão, **then** nenhuma das 4 skills ligadas **shall** mostrar frase, pergunta ou parada nova: toda instrução nova nelas é condicional ao script e ao exit (`11` ⇒ nada), e o starter gerado **shall not** citar o roadmap (P11, E8) | `evidence/F33S2_ROADMAP_LIGACAO/AT-008.antes.log` | true | `evidence/F33S2_ROADMAP_LIGACAO/AT-008.log` |
| AT-009 | **When** a fila existe, a `sdd-roadmap` **shall** conduzir os modos onde estou, incluir, reordenar, encerrar, descartar (lembrando quem depende), adoção, revisão semanal e ideia nova, gravando só pelo gravador e com **uma** pergunta de OK antes do `--push`; a `sdd-new-session` **shall** gravar `branch:` na abertura (frente existente ou nova; sem frente da fila a indicar, a recomendada é nova no fim) com uma pergunta; a `sdd-release` **shall** rodar o `lint` no pré-voo (erro vira aviso no bloco do OK, nunca aborta) e terminar com o `PROXIMO:`; a `sdd-handoff` **shall** terminar com o `PROXIMO:`; os docs EN e pt-BR **shall** ter a seção "Como usar a fila" (K10, K11) | `evidence/F33S2_ROADMAP_LIGACAO/AT-009.antes.log` | true | `evidence/F33S2_ROADMAP_LIGACAO/AT-009.log` |
| AT-010 | The system **shall continue to** passar os testes da S1 (`tests/test_f33_roadmap.py`), os cenários K9 c (frente com ledger em pausa e worktree aberta conta como aberta) e d (conserto pequeno sem linha não gera aviso), a suíte inteira, o `test_gerar_starter`, o `check-versions.py --base origin/main` e o publish-gate em modo CI sobre o pacote montado, que **shall** conter `sdd/bin/roadmap-gravar.sh` e a skill `sdd-roadmap` e **shall not** conter `sdd/ROADMAP.md` | `evidence/F33S2_ROADMAP_LIGACAO/AT-010.antes.log` | true | `evidence/F33S2_ROADMAP_LIGACAO/AT-010.log` · `evidence/F33S2_ROADMAP_LIGACAO/GATE.log` |

Os avisos do `report-lint` nos antes de AT-005 a AT-008 são os casos de controle, o lado que não muda e passa antes
por construção ("encerrada continua liberando", "primeira aberta sem nota", "descartada com worktree não é a próxima",
"sem fila, saída igual", "starter sem roadmap"); o caso novo de cada AT está vermelho no mesmo log. Os contadores
`PASS n · FAIL n` contam só os casos que passaram (um `subTest` que falha não para o teste).

K9 c e d são comportamento da S1 travado pelos testes dela (`AT-004` "pausa" e `AT-007` conserto pequeno de
`tests/test_f33_roadmap.py`) e pelo `AT007_Checar` daqui (conserto pequeno sem item).

**Verify Gate (`sdd/bin/verify-gate.sh <DEFINE>`):** exit 0 com `--strict` em `9aa1508` (3.128 testes, 6 pulados, 38 min) ·
`evidence/F33S2_ROADMAP_LIGACAO/GATE.log`. A 1ª passada (`ba226a3`) saiu 1: 2 versões fixadas em testes que a busca
anterior não pegou (consertadas) e `test_checar.TestRemoto` por tempo (12,10 s, teto 12 s, sem o `roadmap.sh` no fixture;
passou isolado 3 vezes) · `evidence/F33S2_ROADMAP_LIGACAO/GATE-1-vermelho.log`.

---

## Veredito do avaliador

avaliador: N.A. (1 camada). No lugar dele, as revisões em contexto fresco executaram casos em bares e clones
temporários (DESIGN: 11 achados; código: 8 defeitos provados).

---

## Advisor Ledger

`sdd/reviews/LEDGER_REVISAO_F33S2_ROADMAP_LIGACAO.md`: rodada D1 (DESIGN) rasa, 1 achado fora de foco; rodada 1
(código) com 1 achado médio rebatido com evidência e travado em teste; rodada 2 com 1 achado rebatido (o item 3 do
manifest do DESIGN virou "Keep"); rodada 3 com o N1 do auditor aplicado (só o `mover` compara a ordem no reaplicar),
com teste; rodada 4 sem resultado (auditor passou do teto); rodada 5 sem achados; depois do 1º gate (2 linhas de teste), rodada 6
sem resultado (o auditor qwen passou do teto de novo) e rodada 7 com o auditor `claude` (diversidade: vendor), sem
achados e conferida (`--conferir`: CONFERE, `EXTERNAL_REVIEW_20261129-183114`). Custo: US$ 0,46 na OpenRouter (saldo de
US$ 0,56 para US$ 0,10) e o auditor `claude` da rodada 7 pela assinatura (US$ 1,20 nominal). Revisões em
contexto fresco (subagente sem a conversa, mesmo vendor da sessão; diversidade nenhuma), sem pasta EXTERNAL_REVIEW:
D2 do DESIGN (11 achados, no Advisor Ledger do DESIGN) e a do código:

| # | Defeito | Sev | Veredito | Evidência |
|---|---|---|---|---|
| C1 | `mover` concorrente apagava a reordenação da outra sessão (o reaplicar comparava só o texto do bloco) | média | APLICADA | `AT003_PushRecusado.test_mover_concorrente_nao_apaga_a_ordem_da_outra_sessao` |
| C2 | K5 não valia com a dependência descartada ainda com worktree aberta | média | APLICADA | `AT005_K5.test_descartada_com_worktree_aberta_continua_bloqueando` |
| C3 | fila fora de UTF-8 era regravada com U+FFFD em linhas não tocadas | média | APLICADA | `AT004_Validacao.test_fila_fora_de_utf8_sai_2_sem_estragar` |
| C4 | `--nome` vazio no `incluir`, feature com vírgula, valor iniciado por `--`, feature repetida na mesma frente | baixa | APLICADA | `AT004_Validacao.test_valores_invalidos` · `test_feature_repetida_na_mesma_frente_o_leitor_reprova` |
| C5 | comentário de rodapé ou entre blocos acompanha o bloco movido | baixa | REBATIDA_ESCOPO | consequência registrada na Decision 4 do DESIGN; nada se perde |
| C6 | resíduo no starter (`FRENTES_LISTA`, comentário, linha em branco) | baixa | APLICADA | trocas reescritas; `AT008_Starter`; diff do starter gerado `origin/main` × `HEAD` só com versões |
| C7 | frases contraditórias ("NÃO faz", "não sei", exit 2/64 na abertura, `64` na tabela, `--data`, a mensagem de fila vazia) | baixa | APLICADA | textos das skills, docs, `roadmap.sh`; DEFINE 1.1 |
| C8 | asserções que não pegavam C1 e C2 | baixa | APLICADA | os testes de C1 e C2 falham contra `187015b` (`REVISAO-CODIGO.antes.log`) |

---

## Segurança

nenhum

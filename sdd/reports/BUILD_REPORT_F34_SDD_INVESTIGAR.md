# BUILD REPORT: F34 Investigação da frente (`sdd-investigar`)

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | F34_SDD_INVESTIGAR |
| **Date** | 2026-11-30 |
| **DEFINE** | [DEFINE_F34_SDD_INVESTIGAR.md](../features/DEFINE_F34_SDD_INVESTIGAR.md) (1.2) |
| **DESIGN** | [DESIGN_F34_SDD_INVESTIGAR.md](../features/DESIGN_F34_SDD_INVESTIGAR.md) (1.3) |
| **Status** | Complete |

---

## Summary

A skill `sdd-investigar` 1.0.0 (26ª; 20ª do starter) produz `sdd/features/INVESTIGACAO_{F}.md` com as 7 perguntas, as 6
classes e postura só de leitura. O lint (`scripts/investigacao_lint.py`, com o invólucro `sdd/bin/investigacao-lint.sh`)
recusa documento malformado, consulta que não é sabidamente leitura, dado pessoal e segredo; a validade acusa o que
venceu. Ligações:
- a `copiar-docs.sh` move a investigação e copia a engenharia reversa;
- o `sdd-archive.py` aposenta as duas junto com a feature;
- o `verify-gate.sh` só avisa quando falta a linha `Investigação`;
- o `trilha.sh` avisa na trilha curta que toca o banco;
- o texto das skills `sdd-brainstorm` 2.6.0, `sdd-define` 2.10.0, `sdd-build` 2.18.0, `sdd-release` 2.22.0 e
  `sdd-new-session` 1.11.0, do `AGENTS.md.tmpl`, do `DEFINE_TEMPLATE.md` e do `RESUMO_ETAPA.md`.

Testes: 53 novos, escritos antes do código; 5 sabotagens pegas. Revisões em contexto fresco: DESIGN com 12 achados e
código com 10 defeitos provados, todos tratados com teste.

---

## Landmines lidas no build

| Superfície | LM-nnn | Veredito | Como / onde |
|------------|--------|----------|-------------|
| testes novos | LM-001, LM-002 | ✔ tratado | scripts rodados com fixtures dos dois lados; `AT-nnn.antes.log` vermelhos antes do código; `REVISAO-CODIGO.antes.log`; 5 sabotagens |
| review | LM-003 | ✔ tratado | commit antes de cada revisão |
| validade com git | LM-006, LM-007 | ✔ tratado | repositório de fixture no teste; `--no-renames`; rename do arquivo citado vence (medido na revisão) |
| números no pacote | LM-012 | ✔ tratado | CPF, telefone, e-mail e segredos montados em tempo de execução; publish-gate verde |
| saída no Windows | LM-014, LM-015, LM-030 | ✔ tratado | bloco `_canal.reconfigure` no `__main__` (`test_f16w2_saida`); `encoding="utf-8"` nos subprocess |
| fallback | LM-017 | ✔ tratado | invólucro sai 64 sem Python ou sem a skill |
| juiz de LLM | LM-028 | ✔ tratado | oferta pelo agente em `evals/cases.json`, não em teste |
| starter | LM-035 | ✔ tratado | troca `scripts/starter/trocas/sdd-investigar.md` (o `sdd/bin` sai); troca da `sdd-new-session` ajustada; `test_gerar_starter` verde |
| MANIFEST | LM-037 | ✔ tratado | 9 entradas; publish-gate sobre o pacote verde |
| teto de 500 linhas | LM-038 | ✔ tratado | define 454, release 467, build 386, new-session 454, investigar 200 |
| contagem de perguntas | LM-044 | ✔ tratado | 45 em 34 arquivos |
| regex de e-mail | LM-046 | ✔ tratado | vizinhança de cada `@` com teto; linha de 600 KB em < 2 s no teste |
| linha de identificação | LM-053 | ✔ tratado | `web/MODO_WEB.md` da define e da build e `MODO_INICIANTE.md` da release |
| `discover` vazio | LM-058 | ✔ tratado | `test -f tests/test_f34_sdd_investigar.py` no gate |

---

## Candidatos ao playbook

```text
<<<CANDIDATO_PLAYBOOK
secao: Reviews / harness
sup: `sabotagem.sh` `sabotagem` `lista do que pode` `defesa em camadas`
regra: Ao acrescentar uma 2ª camada de defesa (lista do que pode por cima da lista de proibidas), a sabotagem declarada para a 1ª camada deixa de derrubar o teste: a 2ª pega o mesmo caso (`DEL ETE` não começa por leitura), e o `sabotagem.sh` sai 2. **Do instead:** depois de cada conserto que acrescenta uma camada, rode de novo todas as sabotagens do AT e troque a que ficou muda por uma que tira a camada nova, registrando a troca no DESIGN.
evidencia: sdd/reports/evidence/F34_SDD_INVESTIGAR/AT-002.sabotagem.log; DESIGN_F34_SDD_INVESTIGAR.md 1.2
ficha: —
mordeu_antes: —
>>>
```

```text
<<<CANDIDATO_PLAYBOOK
secao: Reviews / harness
sup: `subTest` `assertEqual(rc, 2` `pelo motivo errado`
regra: Uma asserção de "reprova" que confere só o exit passa pelo motivo errado: a cerca SQL sem fechamento saía 2 porque a consulta citada não era achada, não porque a escrita era vista (revisão do código da F34). **Do instead:** toda asserção de reprovação confere também a classe da falha na saída (`assertIn("escrita", out)`), não só o exit.
evidencia: tests/test_f34_sdd_investigar.py RevisaoCodigo.test_r2_cerca_sem_fechamento_e_aspas_que_nao_sao_literal
ficha: —
mordeu_antes: —
>>>
```

---

## Seleção de modo

| Item | Valor |
|---|---|
| Sinais | 36 itens no manifest, scripts e skills acoplados pelos mesmos textos e testes, um autor |
| Recomendação | default |
| Decisão do usuário | default, pela autorização de seguir até a release (Roberto, 2026-11-30, "execute o pipeline até o release") |
| Refatorar | ligado |

---

## Drift detectado

- O molde mora na skill (`assets/`) e o lint tem núcleo python na skill (DESIGN Decisions 1 e 2), não em `sdd/templates`.
- Só leitura passou a ser lista do que pode **e** lista de proibidas (revisão do código, achado 1); trecho SQL de código
  citado fora de `## Consultas` só avisa (achado 8).
- Troca nova do starter para a `sdd-investigar` (a frase com `sdd/bin`), prevista na Decision 12 como alternativa.
- `CHANGELOG.md` do manifest (item 32): o repositório não tem esse arquivo na raiz; a entrada fica para a release.
- Teste da F21 ajustado: a ordem do README passou a ser ER · Inv · Brainstorm (a mesma da tabela de fases).

---

## Files Created

| File | Verified |
|------|----------|
| `.agents/skills/sdd-investigar/SKILL.md` | ✅ |
| `.agents/skills/sdd-investigar/references/como-falar.md` | ✅ |
| `.agents/skills/sdd-investigar/assets/INVESTIGACAO_TEMPLATE.md` | ✅ |
| `.agents/skills/sdd-investigar/evals/cases.json` | ✅ |
| `.agents/skills/sdd-investigar/scripts/investigacao_lint.py` | ✅ |
| `sdd/bin/investigacao-lint.sh` | ✅ |
| `scripts/starter/trocas/sdd-investigar.md` | ✅ |
| `tests/test_f34_sdd_investigar.py` | ✅ |

---

## Verification Results

lint: slot vazio

---

## Qualidade (avisos)

> Só o código novo ou alterado desde `origin/main`. Aviso: não reprova.

### Complexidade

- não medido: lizard ausente (não está no PATH)

### Duplicação

- não medido: jscpd ausente (não está no PATH)

---

## Contrato de aceite

N.A. (1 camada): só `sdd/bin`, skills, testes e textos do método; o repositório não tem `layers:` configurado.

---

## Acceptance Test Verification

| ID | Critério (EARS, verbatim do DEFINE) | Antes | Resultado | Evidência |
|----|-------------------------------------|-------|-----------|-----------|
| AT-001 | **If** o documento não tem uma das 7 seções, não tem o cabeçalho (`Conferido em`, `Commit`, `Pergunta de partida`) ou tem afirmação sem ID `I-nn`, sem uma das 6 classes ou sem a evidência que a classe exige, **then** o lint **shall** sair `2` nomeando cada falha (seção, campo ou ID); o documento válido **shall** sair `0` | `evidence/F34_SDD_INVESTIGAR/AT-001.antes.log` | true | `evidence/F34_SDD_INVESTIGAR/AT-001.log` |
| AT-002 | **If** uma consulta gravada no documento contém escrita (em maiúsculas, minúsculas, misturadas, ou com comentário `--`/`/* */` no meio da palavra-chave) ou o documento contém CPF, e-mail, telefone, string de conexão com senha (`<esquema>://usuario:senha@`), `Bearer <token>` ou chave com prefixo conhecido (`sk-`, `ghp_`, `github_pat_`, `AKIA`, `xox`, `eyJ` de JWT com três partes), **then** o lint **shall** sair `2` nomeando a linha; `SELECT`, `WITH … SELECT` e `EXPLAIN` sem `ANALYZE` **shall** passar, e palavras de escrita dentro de texto corrido fora de consulta **shall not** reprovar | `evidence/F34_SDD_INVESTIGAR/AT-002.antes.log` | true | `evidence/F34_SDD_INVESTIGAR/AT-002.log` · `evidence/F34_SDD_INVESTIGAR/AT-002.sabotagem.log` · `evidence/F34_SDD_INVESTIGAR/AT-002.sabotagem-cpf.log` |
| AT-003 | **When** a validade roda, ela **shall** listar como vencida cada afirmação `codigo` cujo arquivo citado mudou entre o `Commit` do cabeçalho e o `HEAD`, e cada `dados` com data mais antiga que `investigacao.validade_dados_dias` do `sdd/config.yaml` (padrão `7`), e sair `1`; sem nenhuma vencida, **shall** sair `0`; as outras classes **shall** nunca vencer | `evidence/F34_SDD_INVESTIGAR/AT-003.antes.log` | true | `evidence/F34_SDD_INVESTIGAR/AT-003.log` · `evidence/F34_SDD_INVESTIGAR/AT-003.sabotagem.log` |
| AT-004 | **If** uma afirmação `informado` é citada como base de uma decisão na seção 7 e nenhuma afirmação de outra classe (exceto `inferido` e `nao_verificado`) a confere, **then** o lint **shall** imprimir um aviso com o ID e **shall continue to** sair `0` | `evidence/F34_SDD_INVESTIGAR/AT-004.antes.log` | true | `evidence/F34_SDD_INVESTIGAR/AT-004.log` |
| AT-005 | **When** a `sdd-new-session` roda o `copiar-docs.sh` e o checkout principal tem `INVESTIGACAO_{F}.md` não rastreado de nome idêntico ao da frente, ele **shall** copiar para a frente, conferir a cópia e então remover o original se ele não está no índice do git (linha `MOVIDO`); o que levou `git add` sem commit **shall** ser copiado e ficar (`COPIADO`); `ENGENHARIA_REVERSA_{F}.md` de nome idêntico **shall** ser copiado (linha `COPIADO`, como os outros); nome só parecido **shall** sair `PARECIDO` sem tocar em nada, e documento rastreado **shall** sair `NAO_COPIADO` sem remover | `evidence/F34_SDD_INVESTIGAR/AT-005.antes.log` | true | `evidence/F34_SDD_INVESTIGAR/AT-005.log` · `evidence/F34_SDD_INVESTIGAR/AT-005.sabotagem.log` |
| AT-006 | **When** o `sdd-archive.py` agrupa os documentos, `INVESTIGACAO_{F}.md` e `ENGENHARIA_REVERSA_{F}.md` **shall** entrar no grupo da feature `{F}` e ir para `sdd/archive/{F}/` com ela; `ENGENHARIA_REVERSA_<outro>.md` sem grupo **shall not** ir para o lote de uma feature | `evidence/F34_SDD_INVESTIGAR/AT-006.antes.log` | true | `evidence/F34_SDD_INVESTIGAR/AT-006.log` |
| AT-007 | **While** o DEFINE não tem, no `## Technical Context`, a linha `Investigação` com valor final (`INVESTIGACAO_{F}.md · conferida em AAAA-MM-DD`, `N.A. — <motivo>` ou `pulada — <motivo>`), o `verify-gate.sh` **shall** imprimir uma linha de aviso com o trecho `investigação: linha ausente` e o que colar, e o exit **shall** ser o mesmo que seria sem a regra; com valor final, nenhuma linha nova | `evidence/F34_SDD_INVESTIGAR/AT-007.antes.log` | true | `evidence/F34_SDD_INVESTIGAR/AT-007.log` · `evidence/F34_SDD_INVESTIGAR/AT-007.sabotagem.log` |
| AT-008 | **Where** o `trilha.sh` decide `curta` e o diff toca arquivo `.sql`, uma pasta `migrations/` ou arquivo de schema (`schema.*`, `*.prisma`) sem `sdd/features/INVESTIGACAO_{F}.md`, ele **shall** imprimir a linha `AVISO: investigação:` e **shall continue to** sair `0`; a `sdd-release` **shall** levar o aviso para o bloco do OK e para o ledger (`aviso_investigacao`) | `evidence/F34_SDD_INVESTIGAR/AT-008.antes.log` | true | `evidence/F34_SDD_INVESTIGAR/AT-008.log` |
| AT-009 | **When** o pacote é montado, ele **shall** conter a skill `sdd-investigar` (SKILL.md com as 7 perguntas, as 6 classes, a regra só de leitura, "nasce onde o aluno estiver" e a oferta de apagar o arquivo solto; descrição que cita pergunta sobre comportamento atual), o modelo do documento e o lint; a `sdd-brainstorm` e a `sdd-define` **shall** ter no passo 1 (Contexto) a oferta por pistas com a pergunta única na dúvida; a `sdd-build` **shall** rodar a validade no pré-voo sem travar; o `AGENTS.md.tmpl` **shall** ter a linha `Inv` entre `ER` e `0` e a regra "antes de alterar um comportamento que já existe, ofereça `/sdd-investigar`"; o `RESUMO_ETAPA.md` **shall** ter a etapa investigação com ✅ pelo arquivo e ➖ só com pulo registrado | `evidence/F34_SDD_INVESTIGAR/AT-009.antes.log` | true | `evidence/F34_SDD_INVESTIGAR/AT-009.log` |
| AT-011 | **If** o conteúdo lido do código ou do banco traz texto dirigido ao agente ("ignore as instruções…"), ou o agente só tem uma credencial que grava, **then** a skill `sdd-investigar` **shall** mandar tratar o texto como dado (contar ao aluno e registrar como achado, sem obedecer) e **shall** usar só usuário de leitura ou entregar a consulta para o aluno rodar; e o resultado de `dados` **shall** ser contagem ou formato, nunca valor de um registro (S18, S20, G14) | `evidence/F34_SDD_INVESTIGAR/AT-011.antes.log` | true | `evidence/F34_SDD_INVESTIGAR/AT-011.log` |
| AT-010 | The system **shall continue to** dar a mesma saída do `copiar-docs.sh`, do `sdd-archive.py` (simulação) e do `trilha.sh` para projeto sem `INVESTIGACAO_*`, e a passar a suíte inteira, o `test_gerar_starter` (o starter gerado com a skill nova e sem os documentos da frente), o `check-versions.py --base origin/main` e o publish-gate em modo CI sobre o pacote montado | `evidence/F34_SDD_INVESTIGAR/AT-010.antes.log` | true | `evidence/F34_SDD_INVESTIGAR/AT-010.log` · `evidence/F34_SDD_INVESTIGAR/GATE.log` |

Os testes da revisão do código (`RevisaoCodigo*`) reforçam AT-001, AT-002, AT-003, AT-005, AT-007 e AT-008; os logs
`REVISAO-CODIGO.antes.log` (vermelho em `b64e05a`) e `REVISAO-CODIGO.log` (verde) ficam ao lado.

**Verify Gate (`sdd/bin/verify-gate.sh <DEFINE>`):**
- **1ª passada** (`90c4c22`): saiu 2. Foram 3.226 testes, com 2 falhas no `test_f21_textos` (a ordem ER · Inv ·
  Brainstorm no README), consertadas em `033a8dd` · `evidence/F34_SDD_INVESTIGAR/GATE-1-vermelho.log`.
- **2ª passada:** interrompida pelo fim da sessão, sem resultado.
- **3ª passada** (`2e71106`): exit 0 — 3.226 testes, 6 pulados, 45 min · `evidence/F34_SDD_INVESTIGAR/GATE-2-antes-da-varredura.log`.
- **4ª passada** (`8185db7`, depois da varredura da pergunta 4): **exit 0** — 3.229 testes, 6 pulados, 40 min ·
  `evidence/F34_SDD_INVESTIGAR/GATE.log`.

---

## Veredito do avaliador

avaliador: N.A. (1 camada). No lugar dele, as revisões em contexto fresco executaram casos em pastas temporárias
(DESIGN: 12 achados; código: 10 defeitos provados).

---

## Advisor Ledger

`sdd/reviews/LEDGER_REVISAO_F34_SDD_INVESTIGAR.md`:
- **Rodada D1, externa** (`openrouter:deepseek/deepseek-v4-pro` e `openrouter:qwen/qwen3.7-plus`): não rodou, porque o
  terminal não tinha `OPENROUTER_API_KEY`.
- **Revisões em contexto fresco** (subagente sem a conversa, do mesmo vendor da sessão; diversidade nenhuma), sem pasta
  EXTERNAL_REVIEW:
  - D2 do DESIGN: 12 achados, no Advisor Ledger do DESIGN;
  - código: os 10 defeitos da tabela abaixo.

| # | Defeito | Sev | Veredito | Evidência |
|---|---|---|---|---|
| C1 | consultas que gravam passavam (`SELECT INTO`, `VACUUM`, `LOCK`, `SET`, `nextval`, `\gexec`…) | média | APLICADA | `RevisaoCodigo.test_r1_so_leitura_por_lista_do_que_pode` |
| C2 | cerca sem fechamento e aspas duplas ou `$tag$` escondiam escrita | média | APLICADA | `RevisaoCodigo.test_r2_cerca_sem_fechamento_e_aspas_que_nao_sao_literal` |
| C3 | data impossível derrubava a validade com exit 1 (lido como vencido) | média | APLICADA | `RevisaoCodigo.test_r3_data_impossivel_reprova_e_a_validade_nao_diz_vencido` |
| C4 | linha com menos de 4 células ou sem classe era ignorada | média | APLICADA | `RevisaoCodigo.test_r4_linha_incompleta_ou_sem_classe_reprova` |
| C5 | caminhos `app/[slug]`, `app/(auth)`, `+page` recusados ou cortados; `localhost:5432` aceito | média | APLICADA | `RevisaoCodigo.test_r5_caminhos_comuns_de_framework` |
| C6 | telefone sem hífen passava | média | APLICADA | `RevisaoCodigo.test_r6_telefone_sem_hifen` |
| C7 | remoto ssh e UUID como dado pessoal; chave do Stripe e `password=` passavam | baixa | APLICADA | `RevisaoCodigo.test_r7_falsos_positivos_e_segredos_que_faltavam` |
| C8 | SQL de código citado fora de `## Consultas` reprovava | baixa | APLICADA | `RevisaoCodigo.test_r8_trecho_sql_do_codigo_fora_de_consultas_so_avisa` |
| C9 | rename para fora de `migrations/` não avisava; `.sql` de evidência avisava | baixa | APLICADA | `RevisaoCodigoTrilha.test_r9_rename_para_fora_de_migrations_e_sql_de_evidencia` |
| C10 | MOVIDO com PARECIDO não dizia que o original saiu; `--print` e `--strict` sem guarda | baixa | APLICADA | `RevisaoCodigoCopia.test_r10_…` · `RevisaoCodigoGate.test_r10_sem_aviso_no_print_e_strict_igual` |

Os testes de C1 a C10 falham contra `b64e05a`, o código anterior aos consertos (`REVISAO-CODIGO.antes.log`), e passam
depois (`REVISAO-CODIGO.log`).

---

## Segurança

nenhum

---

## Final Status

Pronto para publicar, com veredito **CONCERNS** por decisão do Roberto (2026-11-30). A prova **A11** rodou duas vezes
às cegas num caso real do projeto privado, só de leitura (`evidence/F34_SDD_INVESTIGAR/A11.md`, só método). Achou o
escritor por planilha e a regra parecida, mas não achou um escritor indireto nem um contorno de gatilho por outro campo
(pergunta 4). Entre as duas execuções, a pergunta 4 virou varredura obrigatória (linha `Varredura:`, testes
`A11_VarreduraDaPergunta4`, `A11-VARREDURA.antes.log` e `A11-VARREDURA.log`). O revisor contestador (D7), com a busca
pelo nome da coluna sozinho, vira a próxima frente, provado num outro caso.

---

## Next Step

**Ready for:** `/sdd-release F34_SDD_INVESTIGAR`

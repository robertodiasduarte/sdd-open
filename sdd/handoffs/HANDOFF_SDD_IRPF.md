# HANDOFF: Revisor do IRPF no DEFINE (F103, a skill sdd-irpf-review)

> Ficha da feature — **1 arquivo por feature**, slices como subseções (mais recente no topo).

## Ficha

| Attribute | Value |
|-----------|-------|
| **Feature** | SDD_IRPF |
| **Código** | F103 |
| **Objetivo** | o aluno contador ter, no fim do Define, uma revisão dos requisitos contra as regras do imposto de renda da pessoa física e da retenção feita por quem paga a ela, com achados que ele decide um a um |
| **Status** | 🚢 s1 (a base) publicada em 2026-12-29 e s2 (a skill `sdd-irpf-review` 1.0.0) publicada na v2.77.0 em 2026-12-30. A s3, a revisão automática no fim do Define com a trava antes do Design, saiu na v2.78.0 em 2026-12-30. O pacote inicial (`sdd-starter` 1.6.2) leva a skill desde 2026-12-31. A s4 espera a Receita |
| **Última sessão** | 2026-12-31 |
| **Branch / pasta** | `kb-irpf` · worktree `kb-irpf` (livre desde a s3; a s4 pode usá-la) |
| **Artefatos** | `sdd/features/BRAINSTORM_SDD_IRPF.md` · `sdd/kb/irpf-legislacao/` · `tests/test_f103_irpf_base.py` · `sdd/features/DEFINE_SDD_IRPF.md` · `sdd/features/DESIGN_SDD_IRPF.md` · `scripts/kb-frescor.py` · `sdd/reports/BUILD_REPORT_SDD_IRPF.md` · `sdd/reviews/GOVERNANCA_REVIEW_SDD_IRPF.md` · `sdd/reviews/LEDGER_REVISAO_SDD_IRPF.md` · `.agents/skills/sdd-irpf-review/` · `sdd/reports/BUILD_REPORT_SDD_IRPF_s2.md` · `sdd/features/DEFINE_SDD_IRPF_s3.md` |
| **Verify Gate** | s1 verde em 2026-12-29 e s2 em 2026-12-30 (`sdd/reports/evidence/SDD_IRPF_s2/GATE.log`); s3 em 2026-12-30 (`sdd/reports/evidence/SDD_IRPF_s3/GATE.log`). O da s1 volta a reprovar 7 dias depois da última conferência, de propósito |

## Publicado

<!-- publicado:inicio (gerado por sdd/bin/ficha-publicado.py a partir de sdd/releases/; não edite à mão) -->
- 2026-12-30 · s3 · 2.78.0 · parcial · CONCERNS · deploy release automática pelo workflow release.yml (push na main com a tag v2.78.0 no mesmo commit) · trilha completa · 8803f421
- 2026-12-30 · s2 · 2.77.0 · parcial · CONCERNS · deploy release automática pelo workflow release.yml (push na main com a tag v2.77.0 no mesmo commit) · trilha completa · f22bb260
- 2026-12-29 · s1 · parcial · CONCERNS · deploy no-op · trilha completa · ae89de9d
<!-- publicado:fim -->

## Feito

- **Brainstorm (2026-12-27):** uma base só, a da lei (`irpf-legislacao`); leituras do aluno em `irpf-proprio`; escopo por período, residência fiscal e rendimentos; vigência pelo ano-calendário do rendimento; 21 prefixos; 10 itens fora, com o motivo.
- **Base da s1:** 246 regras (235 `confirmado`, 10 `premissa`, 1 `nao-confirmado`), 126 fontes, 58 fichas (38 soluções de consulta, 20 decisões de tribunal, atos da PGFN e súmulas do CARF), 20 tabelas e 13 casos de cálculo. Anos-calendário 2025 e 2026, e 2027 só no publicado. `PENDENTE DE REVISÃO` de propósito. O histórico está no `log.md` da base.
- **Design e Build da s1 (2026-12-28):** `scripts/kb-frescor.py` recusa a publicação sem conferência de até 7 dias, com pessoa, fonte e log; o critério dos centavos está escrito; 70 testes da F103. Oito rodadas de revisão externa até 2026-12-29 (55 achados: 34 aplicados, 21 rebatidos) e uma releitura da base inteira.
- **Define da s2 (2026-12-28):** 14 ATs, governança com 2 lacunas aplicadas, revisões NBC e RTC dispensadas pelo Roberto. Proposta de 10 casos em `sdd/anexos/F103/gabarito-s2.md`.
- **Build da s2 (2026-12-29):** a skill `sdd-irpf-review` 1.0.0, com o motor comum, a semente da base, o filtro por residência e rendimentos, o bloqueio do CPF e os 10 casos do gabarito em 10 de 10. Seis rodadas de revisão externa do código (a última sem achado que proceda) e 24 defeitos plantados, todos acusados. A NBC e a RTC sobem para 1.4.1 com as telas iguais. Desvios do Design no `BUILD_REPORT_SDD_IRPF_s2.md`.
- **Define da s3 (2026-12-30):** 12 ATs, governança com 1 lacuna aplicada, NBC sem alarme e RTC dispensada pelo Roberto. Dois furos de hoje reproduzidos: a trava dá "revisões fechadas" com achado de IRPF sem decisão, e a linha `Revisão IRPF` dispara os alarmes da NBC e da RTC.
- **Design, Build e publicação da s3 (2026-12-30):** a IRPF roda no passo 14 da `sdd-define`, depois da NBC e da RTC; o `revisoes-define.py` lê a linha `Revisão IRPF` e o relatório; a pergunta do CPF vem antes do primeiro revisor e funciona sem a base. A `sdd-rtc-review` 1.5.0 ganhou as recusas que só a IRPF tinha. Cinco rodadas de revisão externa do código, a última sem achado, e 8 defeitos plantados, todos acusados. Desvios do Design no `BUILD_REPORT_SDD_IRPF_s3.md`.
- **Pacote da v2.78.0 conferido (2026-12-30):** soma e atestado válidos; num projeto novo, a linha pendente para na trava (exit 5), a pergunta do CPF funciona sem a base e sem mostrar o número, e os três gabaritos passam.
- **Pacote inicial (2026-12-31):** o `sdd-starter` 1.6.2 saiu da v2.78.2, com 23 skills; as novas são a `sdd-irpf-review` 1.1.0 e a `sdd-rtc-review` 1.5.0. Somas e atestados conferidos nos 23 zips; num projeto fictício, a base foi instalada com 246 regras, o CPF foi barrado sem mostrar o número e os três gabaritos passaram. No starter a revisão não roda sozinha: a `sdd-define` recomenda e o aluno pede.
- **v2.78.1 sem Release:** a tag existe, mas os testes do Windows reprovaram por um defeito que já estava na main (saída fora de UTF-8 em `scripts/prova_revisor.py`). A v2.78.2 a substitui.
- **Fila:** 4 fatias, a dependência da F93 e as decisões da F103 estão na main. Conferir: `bash sdd/bin/roadmap.sh decisoes F103`.

## Falta

1. ✨ **s4: a declaração do exercício 2027**, quando a Receita publicar a instrução.
2. ✨ **Reconferir a liminar dos lucros de 2025 até 2027-03-01**, mesmo sem publicação nova. O site do STF recusa o acesso do agente: quem abre os andamentos é o Roberto.
3. ✨ **Antes de publicar mudança na base:** refazer as 4 conferências de "O que ainda pode mudar", no `index.md`. As atuais, de 2026-12-29, valem até 2027-01-05.
4. ✨ `sdd-build` e `sdd-iterate` explicam o exit 5 do Verify Gate sem citar as três revisões, e o `sdd-archive.py` não conhece os relatórios `NBC_REVIEW`, `RTC_REVIEW` e `IRPF_REVIEW`.
5. ✨ **Próxima geração do `sdd-starter`:** a 1.6.2 leva a `sdd-kb` 2.5.0; a 2.6.0 (F107, v2.79.0) entra quando ele for gerado de novo.
6. 🐛 A tela do `cpf --exigir` mostra a seta repetida ("→ → troque por um número fictício"). Só aparência.
7. ✨ Modelo sem preço em `sdd/precos/`: claude-opus-5-6 e claude-haiku-5-5; o custo sai `n/d`.

Curadoria: na fila (`sdd/curadoria/fila/SDD_IRPF/`, `sdd/curadoria/fila/SDD_IRPF_s2/` e `sdd/curadoria/fila/SDD_IRPF_s3/`).

## Definition of Done

- [x] Base escrita, com fichas, registrada no `_index.yaml` e `validate_kb.py` PASS
- [x] Define, Design e Build da s1, com o Verify Gate verde em 2026-12-28
- [x] Define da s2
- [x] Design da s2 revisado
- [x] Build da s2, com os 10 casos em 10 de 10
- [x] Base passada pelo modo Pesquisar (DEC-7 da F93), em duas rodadas, até 2026-12-29
- [x] s1 publicada em 2026-12-29
- [x] s2 publicada na v2.77.0 em 2026-12-30
- [x] Define da s3
- [x] Design, Build e publicação da s3 na v2.78.0 em 2026-12-30
- [x] `sdd-starter` 1.6.2 publicado com a skill em 2026-12-31
- [ ] s4 publicada

## ⛔ Landmines desta feature

- Antes de enviar uma tag, confira se a main está verde no GitHub. Um defeito que já está nela reprova a sua versão e gasta o número.
- O exercício 2026 é o ano-calendário 2025. Prazo e limite da declaração de 2026 não valem para 2027, que segue como lacuna.
- LCI, LCA, CRI, CRA e LIG passam a pagar 5% desde 2027-01-01 (Lei 15.588/2026). O título emitido e integralizado até 2026-12-31 continua isento.
- Apostas de 2026 (MP 1.394/2026) estão como `premissa`. Conferir se o Congresso votou a MP antes de publicar.
- A ementa engana: a da SC Cosit 213/2019 parece negar o IPTU de anos anteriores, e a da 96/2026 não diz que as parcelas se somam. Leia o PDF do inteiro teor antes de apoiar regra nela. Só a 3033/2026 e a 1006/2026 seguem lidas pela ementa, porque o portal não traz o PDF.
- A liminar das ADIs 7912 e 7914 (lucros de 2025 aprovados até 31/01/2026) pode cair ou ser mantida: reconferir até 2027-03-01 e antes de publicar. O mesmo vale para o novo pedido na ADI 7917 (Simples).
- Ficha com `efeito: afasta` ou `suspende` só lista em `regras_afetadas` a regra que perde força; a que a decisão confirma leva o ato em `apoio`.
- País com tributação favorecida: o limite é 17% (Lei 9.430, art. 24). A Lei 9.779, a IN 208 e o Regulamento ainda dizem 20%; não volte o número por causa delas.
- Edite a base à mão. Ela nasceu de geradores temporários, que não foram guardados.
- Depois de editar, rode o `rule-map` e ajuste `N_REGRAS` no teste, se o número de regras mudar.
- Rode os testes com `python3 -B`, como o CI. Sem o `-B`, um `__pycache__` dentro da skill reprova o `test_f66_abertura.py`.
- Centavos: o Roberto manteve o arredondamento em 2026-12-28, sabendo que a Lei 9.069/1995 e o manual do eSocial apontam para o corte. Se o critério mudar, mudam o `index.md`, `PAG-QUOTAS`, a receita do IRRF e a função `cent` do teste.
- A cópia do `sabotagem.sh` e o pacote não levam `sdd/kb`: teste que precisa da base lê a semente da skill.
- O registro do CPF mantido fica no projeto do próprio DEFINE (a pasta mais próxima com `sdd/`). Base do IRPF na pasta de cima pede `--raiz`.
- Texto que o passo 14 grava no DEFINE não pode conter termo do alarme fora das linhas e do marcador que o motor ignora: o marcador "revisão IRPF não rodou" recusava o "não se aplica" do imposto da empresa.
- Programa que passa a exigir um vizinho em `sdd/bin/` quebra o `--self-test` do `sdd-drive.sh` e as montagens de teste que copiam só alguns scripts.
- No `cmd` do Verify Gate não use aspas duplas escapadas: o gate as lê ao pé da letra.
- O anexo `sdd/anexos/F103/gabarito-s2.md` é lido por um teste e está em `LIDO_POR_TESTE` (`scripts/papel-sem-bateria.py`); mudá-lo roda a bateria inteira no GitHub.
- O Roberto é o curador, não o contador. Nunca grave uma entrada "revisar" no `log.md`.

## Casos e testes em aberto

- 17 conflitos entre fontes, 3 assuntos em discussão no STF e os pontos sem resposta, todos no `index.md` da base.
- `publish-gate`: verde em modo `ci` e no da publicação em 2026-12-30.
- `test_python_resolver` (Limpeza) reprova só na sessão do agente, pela proteção contra apagar arquivos; `test_checar` pode estourar o tempo com a máquina carregada.
- A ação da OAB (ADI 7917, Simples) está em discussão no índice, mas não é um dos 4 assuntos que a trava confere.

## Eventos

- 2026-12-27 — As regras de tribunal esperam a F93 (decisão do Roberto no Brainstorm).
- 2026-12-27 — A s4 deixa de ser a atualização da base do aluno, que entra na s2, e passa a ser a declaração do exercício 2027 (decisão do Roberto).
- 2026-12-27 — Commit local e pausa até a s1 da F93 (decisão do Roberto).
- 2026-12-27 — Main trazida para a branch e 11 regras revistas (OK do Roberto; commit d12d9ce3, enviado ao GitHub no mesmo dia, sem PR).
- 2026-12-27 — Branch `kb-irpf` enviada ao GitHub, sem PR (OK do Roberto).
- 2026-12-28 — Classificação de 25 soluções de consulta decidida pelo Roberto; a de divergência 9/2012 fica sem ficha.
- 2026-12-28 — Lista de 18 decisões e atos da PGFN aprovada pelo Roberto, com a base mantendo a data da lei para os lucros de 2025.
- 2026-12-28 — Main trazida para a branch (sdd-kb 2.5.0) e Define da s1 fechado. Decisões do Roberto: conferência de até 7 dias na publicação, com um registro por assunto; centavos arredondados, com a sobra na primeira quota; revisão NBC dispensada.
- 2026-12-28 — Pipeline autônomo do Design até a publicação (OK do Roberto). Build concluído e branch enviada, sem PR; parou na confirmação das 4 conferências e na s3 da F93.
- 2026-12-28 — Roberto confirmou as 4 conferências e manteve o arredondamento dos centavos. Verify Gate verde.
- 2026-12-28 — Define da s2 fechado. Decisões do Roberto: folha, pró-labore, dividendos e parecidos disparam o alarme; registro de cada decisão e do CPF mantido; revisões NBC e RTC dispensadas.
- 2026-12-28 — Sessão encerrada; frente pausada até a s3 da F93 (Roberto).
- 2026-12-28 — A F93 publicou a v2.75.0; main trazida para a branch. Primeira pesquisa de atos: o Roberto escolheu 9 candidatos e aprovou a parte 1 (Cosit 244/2025, 149, 174 e 192/2026), com a troca de nome de `PAG-DENUNCIA-ESPONTANEA`.
- 2026-12-29 — Revisão da versão final da base, com três rodadas de correção. Decisões do Roberto: limite de 17% para país com tributação favorecida e duas regras novas (criptoativos até junho de 2026; Pronon e Pronas em 2026).
- 2026-12-29 — s1 publicada na main, sem PR e sem versão nova do pacote (OK do Roberto).
- 2026-12-29 — Design da s2 escrito. O Roberto decidiu que `SAIDA-SEM-COMUNICAR` vale também para o projeto só de residente (mudança no `alcance.json`, ainda só na branch) e autorizou a revisão externa do Design.
- 2026-12-29 — O Roberto conferiu os 10 casos e autorizou o Build da s2. No `sintetico-aluguel`, dois revisores deram divergente onde o gabarito pedia incompleto, e ele corrigiu o esperado.
- 2026-12-29 — Rodada 1 da revisão externa do código. O Roberto mandou corrigir os 4 achados que procedem.
- 2026-12-29 — O Roberto autorizou o caminho até a publicação da s2: revisão externa do diff inteiro até US$ 5 e Release só com as quatro travas verdes ao mesmo tempo. A `SD-COSIT-9-2012` continua sem ficha, como ele decidiu em 2026-12-28; nessa parte, a DEC-10 deixa de valer.
- 2026-12-29 — DEC-10 tratada: nenhum dos 7 limites do motor aparece na base, e o trazer funcionou com as 58 fichas reais. Rodada 2 da revisão do código, no diff inteiro: 3 problemas corrigidos.
- 2026-12-29 — Rodada 3 da revisão do código, no diff inteiro: 8 achados, 6 corrigidos e 2 que não procedem. O Roberto subiu o limite da revisão para US$ 8.
- 2026-12-29 — Rodada 4 da revisão do código, no diff inteiro: 3 problemas corrigidos. O Roberto subiu o limite para US$ 9 e dispensou nova leitura do texto inteiro.
- 2026-12-30 — Rodadas 5 e 6, no programa e nos testes: um CPF escrito à mão no registro ia para o relatório; a função que grava agora o recusa em qualquer arquivo. A rodada 6 não trouxe achado que proceda. Custo total da revisão do código: US$ 8,17.
- 2026-12-30 — s2 publicada na v2.77.0, com o OK do Roberto.
- 2026-12-30 — Define da s3 fechado. Decisões do Roberto: as correções da RTC entram na fatia; a pergunta do CPF vem antes da primeira das três revisões que for rodar, com registro completo; revisão RTC dispensada.

## Recomendações

- Para decisão nova de tribunal, comece pela lista de Jurisprudência Vinculante da Receita e pela de dispensa da PGFN: elas dizem desde quando a Receita está obrigada.

---

## Prompt de retomada

```text
Retomar a feature SDD_IRPF (F103, o revisor do IRPF no DEFINE) no SDD Open. Responda em português.

Contexto: a s1 (a base sdd/kb/irpf-legislacao) está na main desde 2026-12-29, a s2 (a skill sdd-irpf-review) saiu na v2.77.0 e a s3 (a revisão roda sozinha no fim da sdd-define, e a trava impede que o DEFINE vá ao Design com achado sem decisão) saiu na v2.78.0, em 2026-12-30. O sdd-starter 1.6.2 leva a skill desde 2026-12-31. Falta a s4: as regras da declaração do exercício 2027, que esperam a instrução da Receita.
Pasta: a worktree kb-irpf · branch kb-irpf. Abra a sessão dentro dela.
Leia primeiro: sdd/handoffs/HANDOFF_SDD_IRPF.md, sdd/kb/irpf-legislacao/index.md (o que falta de 2027) e .agents/skills/sdd-kb/SKILL.md com references/normativo.md.

Setup:
1. git fetch origin && git status -sb
2. Se houver commit novo na main: git merge origin/main

Tarefas:
1. Ver se a Receita publicou a instrução normativa da declaração do exercício 2027 e o Perguntas e Respostas. Se não, parar aqui e dizer.
2. Se sim, seguir a sdd-define da s4: atualizar a base, refazer as 4 conferências do index.md e regerar a semente da skill.
3. Até 2027-03-01, reconferir a liminar dos lucros de 2025 (ADIs 7912 e 7914): o Roberto abre os andamentos no site do STF.

Revisão externa: sdd/bin/adversarial-review.sh sem --reviewer (o padrão do git config já é o codex, com reserva).
Não faça: push, tag, Release ou mudança na fila sem o OK do Roberto; editar as bases NBC e RTC; duplicar o motor (a fonte é scripts/motor_revisao.py); versionar o PROMPT_KB_IRPF.md; usar dado real em exemplo; gravar entrada "revisar" no log da base.
Landmines: exercício 2026 = ano-calendário 2025; toda regra só entra depois de lida na fonte oficial; reconferir a liminar dos lucros de 2025 até 2027-03-01.
```

---

## Histórico de slices

### s3 (a revisão automática) — 2026-12-30

- Publicada no mesmo dia do Define. Um leitor independente achou 4 quebras depois da 3ª rodada da revisão externa, e a suíte completa, um teste antigo: tudo corrigido antes da publicação.
- Define fechado, com 12 ATs.

### s2 (a skill) — 2026-12-28

- Build em 2026-12-29: 44 itens, 24 sabotagens acusadas e 21 desvios do Design, todos no relatório.
- Design escrito em 2026-12-29: 11 decisões e 44 itens no manifest.
- Define fechado, com 14 ATs. As dependências (s3 da F93 e s1 na main) estão atendidas desde 2026-12-29.

### s1 (base) — 2026-12-27

- Brainstorm e cinco lotes de regras, da lei para baixo, com captura dupla das fontes e SHA-256 no catálogo.
- Onze soluções de consulta de 2026 entraram no fim e corrigiram duas regras: o reembolso médico de ano posterior só é tributável se a despesa foi deduzida, e quitar financiamento de construção não dá a isenção dos 180 dias.

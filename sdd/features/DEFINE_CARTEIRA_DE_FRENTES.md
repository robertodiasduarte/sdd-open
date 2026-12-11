# DEFINE: CARTEIRA_DE_FRENTES — fatia 1, a conta da frente

> O aluno abre frentes sem saber se elas se pagam: a prioridade é uma etiqueta que ninguém confere, e nada mede o
> retorno nem o custo de manter. Nesta fatia, ao incluir uma frente, a `sdd-roadmap` faz 4 perguntas, uma por vez,
> calcula por script em quanto tempo ela se paga (já descontado o custo de manter), o ponto de equilíbrio e o custo
> por unidade, e devolve um de 4 vereditos. "Não fazer" fica registrado, com as horas poupadas. A tese do projeto é a
> fatia 2; o orçado × realizado, a fatia 3. Pedido do Roberto, 09/12/2026; escopo e perguntas fechados em 11/12/2026.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | CARTEIRA_DE_FRENTES (frente F53, fatia 1) |
| **Date** | 2026-12-11 |
| **Author** | define-agent, com o Roberto (14 perguntas da ficha fechadas uma por vez) |
| **Status** | Ready for Design |
| **Clarity Score** | 14/15 |

---

## Problem Statement

A `sdd-roadmap` 1.3.0 monta a ficha da frente com objetivo, benefícios, funções, prioridade e esforço
(`.agents/skills/sdd-roadmap/SKILL.md:129`, I-19). A prioridade só serve ao aviso do lint quando uma alta está abaixo
de uma baixa (I-07); a "Ideia nova" pergunta valor sem dizer como medir (I-21). O aluno, contador, não tem como saber
se a frente vale as horas que custa, e a conta de cabeça esquece o custo de todo mês (assinatura, consumo de IA,
revisão, exceções), o que pode mandar fazer agora uma frente que nunca se paga.

O teste em papel da fórmula em 10 frentes encerradas (`sdd/investigacoes/F53.md` §9) bateu em 6; os ajustes (limites
de 12 e 36 meses; obrigatória inclui defeito em algo publicado) foram aceitos pelo Roberto em 11/12.

A investigação (`INVESTIGACAO_CARTEIRA_DE_FRENTES.md`) mostrou as restrições do desenho: a fila e a ficha são fechadas
(I-03, I-05); 6 textos livres saem no quadro publicado, e um valor em reais escrito neles vaza hoje (I-16, I-24); tudo
no repositório vai para o git (I-18).

---

## Target Users

| User | Role | Pain Point |
|------|------|------------|
| Aluno contador | inclui frentes na fila do próprio aplicativo | não sabe se a frente se paga; esquece o custo de manter |
| Aluno iniciante | sem escritório real, aprende construindo | não tem valor da hora nem volume para responder |
| Quem ensina (Roberto) | acompanha os alunos pelo quadro | aluno abre frente que nunca se paga e não termina a primeira |

---

## Goals

| Priority | Goal |
|----------|------|
| **MUST** | Um script calcula, a partir das 4 respostas e do esforço, o ganho líquido por mês, "se paga em N" ou "nunca se paga", o ponto de equilíbrio em vezes por mês para se pagar em 12 meses, o custo por unidade hoje e com a solução, e um de 4 vereditos |
| **MUST** | A fórmula tem uma fonte só: um arquivo de casos (entradas e resultado esperado), contra o qual os testes rodam |
| **MUST** | A conta de cada frente fica em `sdd/contas/<ID>.md`, gravada pelo gravador da fila no mesmo commit da inclusão; o quadro nunca lê esse arquivo |
| **MUST** | "Não fazer" grava o motivo e as horas poupadas, e há uma lista delas; contrariar um veredito grava o motivo |
| **MUST** | Frente obrigatória (lei, segurança ou defeito em algo já publicado, com o defeito descrito) entra sem conta, com o apetite em horas como teto |
| **MUST** | Nenhum valor em reais sai no `quadro --json` |
| **MUST** | O texto para o aluno usa payback e ponto de equilíbrio e diz que a conta é de ordem de grandeza |
| **SHOULD** | O Prompt de início da ficha cita a conta, para o Brainstorm e o Define não perguntarem de novo |

---

## Regras da conta (decididas em 11/12)

Entradas: vezes por mês (V); minutos por vez (M) **ou** reais por vez (R, receita líquida ou multa); valor da hora (H,
opcional); custo de manter por mês em reais (CR) e em horas (CH); horas de implantação (I).

- **I** = o número que o aluno disser para a frente (marcado "informado"); sem número, pelo esforço: formiga 8 h,
  girafa 24 h, elefante 60 h. Multa evitada: R = valor da multa × vezes num ano ÷ 12, com V = 1.
- **Ganho** por mês, em horas: V × M ÷ 60, ou V × R ÷ H. **Manter**: CR ÷ H + CH. **Líquido** = Ganho − Manter.
- **Payback** = I ÷ Líquido. Líquido ≤ 0 ⇒ "nunca se paga".
- **Ponto de equilíbrio** = o menor V inteiro com V × ganho por vez − Manter ≥ I ÷ 12 (custo de manter tratado como
  fixo). Ganho por vez ≤ 0 ou nenhum V resolve ⇒ "nunca".
- **Custo por unidade**: hoje = M × H ÷ 60; com a solução = (CR + CH × H) ÷ V (sem a implantação). Sem H: em minutos
  (hoje = M; com a solução = Manter × 60 ÷ V). Com receita (R), o custo por unidade não se aplica.
- **Veredito**, nesta ordem: obrigatória ⇒ sem conta; Líquido ≤ 0 ⇒ não fazer; Payback > 36 meses ⇒ não fazer;
  elefante (pela etiqueta, ou I > 40 h) ⇒ fatiar; Payback ≤ 12 ⇒ fazer agora; senão estacionar.
- **"Não sei"**: em V, M/R ou H (quando H é preciso) ⇒ sem veredito, "sem conta". H não é preciso quando tudo vem em
  horas. Em CR/CH ⇒ a conta no melhor caso (manter = 0): "estacionar" e "não fazer" valem; "fazer agora" e "fatiar"
  viram sem veredito, com "se paga em N, no melhor caso, sem o custo de manter".
- **Leitura do prazo** (ordem de grandeza): abaixo de 2 meses, em semanas; de 2 a 24, em meses; acima de 24, em anos.
- **Aritmética exata e arredondamento** (G09, aplicado em 11/12): toda entrada decimal (vírgula ou ponto) vira fração
  direto do texto, sem passar por `float`; a conta inteira é em frações. Os vereditos comparam a fração exata antes de
  arredondar (payback de exatamente 12 meses = fazer agora; exatamente 36 = estacionar). O ponto de equilíbrio
  arredonda sempre para cima, ao inteiro. Reais saem com 2 casas, meio para cima (0,005 sobe), só na exibição.
  Semanas = meses × 52 ÷ 12; semanas, meses e anos arredondam ao inteiro, meio para cima.

---

## Success Criteria

- [ ] Os 3 casos da investigação (conciliação 24 h, painel 60 h, conciliação com IA) e um caso por ramo do veredito e
      do "não sei" estão no arquivo de casos e passam
- [ ] 0 ocorrência de `R$` seguido de número no `quadro --json` de uma fila com contas gravadas, e o conjunto de
      chaves de cada frente no JSON não muda
- [ ] Os casos de fronteira do AT-012 passam e ao menos um deles reprova uma conta feita em `float`
- [ ] 0 regressões na suíte inteira (F33, F38, F40 em especial)
- [ ] A inclusão de frente na `sdd-roadmap` faz as 4 perguntas da conta uma por vez, sem perguntar de novo o esforço

---

## Acceptance Tests

| ID | Padrão | Critério (EARS) | Gate (`kind`) |
|----|--------|-----------------|---------------|
| AT-001 | Event-driven | **When** a skill `sdd-roadmap` inclui uma frente não obrigatória, the system **shall** fazer as 4 perguntas da conta (quem faz hoje e como; quantas vezes por mês e quanto tempo; quanto vale a hora; quanto custa por mês para manter, com a dica de ferramenta, IA, revisão e exceções), uma por vez, e devolver "se paga em N" já descontado o custo de manter, o ponto de equilíbrio em vezes por mês, o custo por unidade e um dos 4 vereditos, todos vindos do script | test |
| AT-002 | Event-driven | **When** o script recebe o caso da conciliação (40 × 30 min, hora R$ 80, manter 0, 24 h) e o do painel (1 × 10 min, hora R$ 80, manter 0, 60 h), the system **shall** devolver "cerca de 5 semanas" e "cerca de 30 anos" | test |
| AT-003 | Event-driven | **When** o script recebe 600 × 2 min, hora R$ 50, manter R$ 300 + 6 h e 40 h de implantação, the system **shall** devolver 8 h líquidas por mês, payback de 5 meses, ponto de equilíbrio de 460 vezes por mês em 12 meses, custo por unidade de R$ 1,67 hoje e R$ 1,00 com a solução, e "fazer agora" | test |
| AT-004 | Unwanted | **If** o ganho por mês é menor ou igual ao custo de manter, **then** the system **shall** devolver "não fazer" com "nunca se paga", sem payback | test |
| AT-005 | Event-driven | **When** o aluno aceita "não fazer", the system **shall** gravar a conta e a frente com `decisao: descartada <data>, não fazer: <motivo>; poupa <N> h` num commit só, e o comando de lista **shall** mostrar cada frente "não fazer" com as horas poupadas e o total | test |
| AT-006 | Event-driven | **When** o aluno escolhe outro caminho que não o veredito, the system **shall** gravar na conta o veredito, a escolha e o motivo; o gravador **shall** recusar a conta contrariada sem motivo | test |
| AT-007 | Where | **Where** a frente é obrigatória (lei, segurança ou defeito em algo já publicado), the system **shall** gravar a conta só com o tipo e a descrição, sem as 4 perguntas e sem veredito, e recusar obrigatória sem descrição | test |
| AT-008 | Unwanted | **If** um texto que sai no quadro (objetivo, benefícios, principais funções, por que, próxima, motivo da decisão) traz `R$` seguido de número, **then** o gravador **shall** recusar a gravação com o conserto, e o `quadro --json` **shall** sair sem nenhum valor em reais e com o mesmo conjunto de chaves por frente | test |
| AT-009 | Ubiquitous | The system **shall** ter um arquivo de casos (entradas e resultado esperado) como fonte única da fórmula, e os testes **shall** rodar o script contra cada caso dele, incluindo os ramos de "não sei", receita, multa e sem valor da hora | test |
| AT-010 | Ubiquitous | The system **shall** ter, no texto da `sdd-roadmap` para o aluno, as palavras payback e ponto de equilíbrio, a frase de que a conta é de ordem de grandeza, e o aviso de repositório público antes de gravar valor da hora ou reais | test |
| AT-011 | Ubiquitous | The system **shall continue to** ler e gravar a fila, a ficha, a prioridade, o esforço, o apetite e o quadro como antes, para frentes sem conta e para filas antigas | test |
| AT-012 | Unwanted | **If** o caso cai numa fronteira (payback de exatamente 12 ou 36 meses, centavo terminado em 5, ponto de equilíbrio já inteiro, entrada decimal como "0,1"), **then** the system **shall** devolver o resultado da regra de aritmética exata, e o arquivo de casos **shall** ter um caso de cada fronteira que uma conta em `float` erra ou arredonda diferente | test |
| AT-013 | Unwanted | **If** um valor da conta ou um motivo (não fazer, contrariar, obrigatória) traz quebra de linha, **then** o gravador **shall** recusar a gravação com o conserto, sem gravar a conta nem a fila; e a 1ª pergunta **shall** orientar a responder com o cargo de quem faz, não com o nome da pessoa | test |

N.A. considerados: **While** — nenhum estado contínuo; a revisão semanal só lembra das frentes "sem conta" (texto da
skill, coberto pelo AT-010).

---

## Clarifications

### Session 2026-12-11

- [x] (dados) Onde a conta mora → arquivo próprio por frente, `sdd/contas/<ID>.md`, gravado no mesmo commit da inclusão (Roberto)
- [x] (dados) Valor da hora e reais → no arquivo da conta, com aviso de repositório público antes de gravar e a saída de responder em horas (Roberto)
- [x] (restrições) Horas por esforço → formiga 8, girafa 24, elefante 60; o número do aluno vale para aquela frente, marcado "informado" (Roberto)
- [x] (restrições) Limites → fixos: fazer agora até 12 meses, estacionar de 12 a 36, não fazer acima de 36; ponto de equilíbrio em 12 meses (Roberto)
- [x] (edge cases) "Não sei" → nas 3 primeiras, sem veredito; na 4ª, a conta no melhor caso, valendo só "estacionar" e "não fazer" (Roberto)
- [x] (escopo) Receita e multa → a 2ª pergunta aceita reais por mês, convertidos em horas pelo valor da hora; multa = valor × vezes num ano ÷ 12 (Roberto)
- [x] (dados) Consumo de IA → um número por mês, no volume de hoje, com a dica; o ponto de equilíbrio trata o custo como fixo (Roberto)
- [x] (escopo) Aluno iniciante → sem hora de referência inventada; com tudo em horas, "não sei" na hora não impede o veredito; aprendizado contraria com motivo e usa o apetite (Roberto)
- [x] (integrações) Brainstorm e Define → o Prompt de início da ficha cita a conta; nenhuma outra skill muda (Roberto)
- [x] (sinal de conclusão) Teste com 5 alunos → em paralelo, por um prompt pronto depois do UX review; não segura o Build (Roberto)
- [x] (dados) Reais no quadro → o gravador recusa `R$` com número nos textos públicos, e o `quadro --json` mascara o que já estiver gravado (decisão do agente: a recusa sozinha não alcança fichas antigas, I-24)
- [x] (terminologia) "Elefante" na conta → a etiqueta elefante, ou implantação informada acima de 40 h (o topo da girafa, 5 dias × 8 h) (decisão do agente)
- [x] (UX) Ordem da inclusão (U-01 do UX review) → o esforço e as 4 perguntas da conta primeiro; "não fazer" aceito termina ali, sem ficha; senão a ficha pergunta só Objetivo e Principais funções, e Benefícios (da 1ª resposta) e Prioridade (do veredito: fazer agora ou fatiar ⇒ alta; estacionar ⇒ baixa) vêm rascunhados no resumo antes do OK; de 10 para 8 perguntas (Roberto)
- [x] (escopo) Fatia 2 (tese) → decidida nesta sessão (arquivo `sdd/TESE.md`, na primeira inclusão, uma seção por aplicativo) e especificada no DEFINE dela

### Session 2026-12-11 (governança)

- [x] (governança) G09 aplicado → regra de aritmética exata em "Regras da conta" e AT-012 (Roberto)
- [x] (governança) G11 na 2ª camada: guardar as entradas e a versão da fórmula fica para a fatia 3 (orçado × realizado)

### Segurança

- [x] (segurança) gatilhos: dado-de-terceiros
- [x] (segurança) S17 aplicado → AT-013 (texto livre com quebra de linha recusado; cargo no lugar do nome) (Roberto)
- [x] (segurança) S10 não se aplica: a conta não guarda senha nem segredo

### Desempenho

- [x] (desempenho) N.A. — sem tabela, migration, consulta nem função de banco

---

## Verify Gate

```yaml
verify_gate:
  kind: test
  cmd: "test -f tests/test_f53_carteira_de_frentes.py && /usr/bin/python3 scripts/check-versions.py --base origin/main && P=$(bash scripts/montar-pacote.sh) && PUBLISH_GATE_MODE=ci bash scripts/publish-gate.sh $P && test -f $P/sdd/bin/carteira.sh && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_f53_*.py' && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_*.py'"
  pass_when: "exit 0"
  threshold: "—"
  manual_fallback: "—"
```

**Rastreabilidade:** cada AT tem um método `test_at0NN_*` em `tests/test_f53_carteira_de_frentes.py`. Os AT-002, AT-003,
AT-004, AT-009 e AT-012 rodam o script contra o arquivo de casos; o AT-001 e o AT-010 conferem o texto da skill; o AT-005 a
AT-008 e o AT-013 rodam o gravador sobre um repositório temporário com remoto local, como os testes da F33S2; o AT-011 é guardado
também pelas suítes da F33, F38 e F40.

**Baseline vermelho:** antes do Build, `tests/test_f53_carteira_de_frentes.py` e `sdd/bin/carteira.sh` não existem, e
o `cmd` sai ≠ 0 no primeiro termo.

---

## Out of Scope

- A tese do projeto (fatia 2) e o orçado × realizado (fatia 3)
- Categoria aposta, horas empatadas, campos novos no quadro, a tela da plataforma e uma calculadora no navegador
- Mudar a prioridade, o esforço, o apetite ou a ordem da fila: o veredito é recomendação e não reordena
- Mudar a `sdd-brainstorm`, a `sdd-define` ou a `sdd-new-session`
- O teste com 5 alunos (corre em paralelo, fora do Build)

---

## Constraints

| Type | Constraint | Impact |
|------|------------|--------|
| Compatibilidade | Nenhuma chave nova na fila e nenhuma seção nova na ficha: quem está na versão anterior continua lendo (I-03, I-05, I-25) | a conta vai para `sdd/contas/` |
| Privacidade | O quadro nunca lê `sdd/contas/`; nenhum `R$` com número no JSON (I-16, I-24) | AT-008 |
| Precisão | Conta em frações exatas (o ponto de equilíbrio de 460 não pode virar 461 por arredondamento) | `fractions` do Python |
| Technical | bash 3.2 + Python 3.9 stdlib; Windows pela `sdd/bin/lib/python.sh`; saída UTF-8 (LM-014, LM-015) | sem dependência nova |
| Fonte | Edita-se em `.agents/skills/` e `sdd/bin/`; `bin/sdd-open.sh sync` replica; arquivo novo entra no MANIFEST.txt | Design lista o raio |
| Versão | versão nova da `sdd-roadmap` e do Open; `check-versions.py` no gate | Design lista as versões |

---

## Technical Context

| Aspect | Value | Notes |
|--------|-------|-------|
| **Deployment Location** | `sdd/bin/carteira.sh` (novo: conta, conferir, lista); arquivo de casos da fórmula (caminho no Design); `sdd/bin/roadmap-gravar.sh` (verbo da conta, `--conta` no incluir, recusa de `R$`); `sdd/bin/roadmap.sh` (máscara de reais no quadro, recusa na ficha); `sdd/templates/` (molde da conta e da ficha); `.agents/skills/sdd-roadmap/SKILL.md` e `references/como-falar.md`; `docs/fronts-queue.md` e `docs/pt-BR/fronts-queue.md`; `tests/test_f53_carteira_de_frentes.py`; `MANIFEST.txt` | — |
| **KB Domains** | nenhum | o repositório não tem `sdd/kb/` |
| **IaC Impact** | None | — |
| **LLM Prompts** | false | texto de skill para o agente; o script não chama modelo |
| **CONTEXTO de domínio** | nenhum (pulado: sem `sdd/patterns/dominio.md`) | `contexto-lint.sh --sugerir` = PULAR |
| **Investigação** | INVESTIGACAO_CARTEIRA_DE_FRENTES.md · conferida em 2026-12-11 | I-01 a I-32 |
| **Governança** | GOVERNANCA_REVIEW_CARTEIRA_DE_FRENTES.md · 1 aplicada · 0 recusadas · 0 adiadas | 2026-12-11 |
| **Segurança** | 1 aplicado (S17) · 0 recusados · 0 adiados | 2026-12-11 — gatilho dado-de-terceiros |
| **Desempenho** | N.A. — sem banco | 2026-12-11 |

---

## Assumptions

| ID | Assumption | If Wrong, Impact | Validated? |
|----|------------|------------------|------------|
| A-001 | O aluno responde com números (vezes, minutos, reais) quando a pergunta dá um exemplo | o veredito sai "sem conta" na maioria; o teste com 5 alunos mostra | [ ] |
| A-002 | Nenhuma ficha pública de aluno depende de `R$` com número nas 3 seções públicas | o quadro passa a mostrar a máscara no lugar do valor; é o efeito desejado | [ ] |

---

## Clarity Score Breakdown

| Element | Score (0-3) | Notes |
|---------|-------------|-------|
| Problem | 3 | causa com linha e teste em papel |
| Users | 3 | contador, iniciante, quem ensina |
| Goals | 3 | MUST fechados pelas 14 perguntas |
| Success | 3 | casos e zeros verificáveis |
| Scope | 2 | a fatia 2 foi decidida aqui e fica para o DEFINE dela |
| **Total** | **14/15** | |

---

## Open Questions

None - ready for Design.

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.3 | 2026-12-11 | define-agent | U-01 aceito: nova ordem da inclusão; Ready for Design |
| 1.2 | 2026-12-11 | define-agent | S17 aplicado: AT-013 |
| 1.1 | 2026-12-11 | define-agent | G09 aplicado: aritmética exata e AT-012 |
| 1.0 | 2026-12-11 | define-agent | AT-001 a AT-011, fatia 1 |

---

## Next Step

**Ready for:** `/sdd-design sdd/features/DEFINE_CARTEIRA_DE_FRENTES.md` (UX review em
`sdd/reviews/UX_REVIEW_CARTEIRA_DE_FRENTES.md`, Ready for Design).

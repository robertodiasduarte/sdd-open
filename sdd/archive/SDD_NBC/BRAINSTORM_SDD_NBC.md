# BRAINSTORM: Revisor das Normas Brasileiras de Contabilidade (sdd-nbc-review)

> Sessão exploratória da F79 (o revisor das NBC): esclarecer a intenção e a abordagem antes do Define.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | SDD_NBC |
| **Date** | 2026-12-18 |
| **Author** | brainstorm-agent |
| **Status** | Ready for Define |

---

## Initial Idea

**Raw Input:** "Investigue como funciona a sdd-governança. O objetivo é criar uma skill sdd-nbc-review para analisar
os requisitos do Define de um SDD de alunos que tenham relação com contabilidade. Como os alunos são contadores, a
decisão será sempre deles, mas é importante que a sdd-nbc-review use a base de conhecimento para recomendar,
aprimorar ou sugerir correções de requisitos no Define dos alunos."

**Context Gathered:**
- A `sdd-governanca` (v2.5.5) é o molde mais próximo: revisor em agente fresco (`references/revisor.md`), triagem com
  N.A. em uma linha, catálogo fixo de 20 itens, um veredito por item, uma decisão por lacuna (aplicar · recusar com
  motivo · adiar), relatório em `sdd/reviews/`, linha fixa "a skill recomenda; o profissional decide e responde".
  O `sdd-define` a despacha no passo 11, com `governanca-fronteira.sh` e `governanca-bloco.py` conferindo a fronteira.
- Nesta branch existem 9 bases normativas em `sdd/kb/nbc-*` (379 regras), todas `PENDENTE DE REVISÃO`. Cada regra
  tem `regra`, `vigencia de/ate`, `fonte id/localizador`, `status` (confirmado · premissa) e `conflito_com` no
  frontmatter, e cada base tem um `RULE_MAP.md` gerado.
- A `sdd-kb` diz que skill que consome base roda `validate_kb.py --strict`, que reprova base pendente. Esta frente
  muda o dono da base: ela é do aluno (D3), então o aviso de base não revisada vai para o relatório, em vez de travar.
- Skill nova no pacote mexe em `MANIFEST.txt`, `README*.md`, `AGENTS.md.tmpl`, `docs/pt-BR/guia-do-aluno.md`,
  `scripts/starter/lista.txt` e `scripts/starter/openai.tsv` (padrão da F63, `sdd-seguranca-plataforma`).

**Technical Context Observed (for Define):**

| Aspect | Observation | Implication |
|--------|-------------|-------------|
| Likely Location | `.agents/skills/sdd-nbc-review/` (SKILL.md, references/, assets/, scripts/, evals/) | Skill nova; as 9 bases vão como semente dentro dela |
| Relevant KB Domains | `sdd/kb/nbc-*` (9 bases) | São o conteúdo da semente e a fonte de toda citação |
| IaC Patterns | N/A | Sem banco, sem rede; só arquivos do projeto do aluno |

---

## Discovery Questions & Answers

| # | Question | Answer | Impact |
|---|----------|--------|--------|
| 1 (D1) | Quando a skill roda? | Separada, chamada pelo aluno depois do Define | Não mexe no `sdd-define` nem no contrato do fluxo |
| 2 (D2) | Como a base chega ao aluno? | Junto com a skill | A skill leva a semente das 9 bases |
| 3 (D3) | A skill sai antes da revisão das bases? | Sim: quem responde pela base é o aluno; ele herda a base bruta e a atualiza como julgar necessário | Na 1ª vez a semente é copiada para `sdd/kb` do aluno e daí em diante a skill lê a cópia dele; o relatório avisa o que ele ainda não revisou |
| 4 (D4) | Também aponta requisito que falta? | Sim, só nos temas que o DEFINE já trata | Sem sugestão fora do assunto da feature |
| 5 (D5) | Como decide revisar ou N.A.? | Pelo sentido, com a lista de temas das bases; em dúvida, revisa | DEFINE que só movimenta dinheiro sem decidir contabilização é N.A. |
| 6 (D6) | Como sabe porte, setor e data? | Pergunta uma vez por projeto e guarda; o aluno pode mudar o escopo | Arquivo de escopo do projeto; confirmação em 1 linha a cada revisão; "mudou" vale da próxima em diante |
| 7 (D7) | Que exemplos usar? | 5 DEFINEs reais anonimizados + 5 escritos com erros plantados | Gabarito de 10 casos (ver Sample Data Inventory) |
| 8 (D8) | Qual abordagem? | A reforçada, com os 5 reforços | Ver Selected Approach |

---

## Perfil de risco

| Pergunta | Resposta |
|---|---|
| Quem pode ver? | O aluno, na pasta do projeto (DEFINE e base dele); o provedor da IA que o aluno já usa; nenhum outro serviço. O relatório não copia dado de cliente além do trecho citado |
| Quem pode mudar? | A base: só o aluno (a skill nunca a sobrescreve). O DEFINE: só com a decisão do aluno, achado por achado |
| Quanto alguém pode pedir? | Uma revisão por chamada; sem login, rota pública nem envio de arquivo; o único custo é a IA do próprio aluno |

---

## Sample Data Inventory

| Type | Location | Count | Notes |
|------|----------|-------|-------|
| Input files (reais) | Biblioteca da plataforma do curso, pacotes SDD públicos | 4 | Lidos em 2026-12-18; nomes de alunos e clientes viram fictícios antes de entrar no repositório |
| Input files (reais) | Projeto de aula do autor (Conciliador Contábil NBC TG 1002, v3) | 1 | DEFINE rico em regra contábil; delega a regra a uma skill de conciliação |
| Related code | Skills de aula do autor: contabilização de extrato de microentidade; verificação das demonstrações (termos do CRC) | 2 | Fonte de 2 dos 5 DEFINEs com erro plantado |
| Ground truth | A escrever no Build: gabarito por exemplo | 10 | Ver tabela abaixo |

**Gabarito (o que a skill tem de produzir):**

| Exemplo | Resultado esperado |
|---|---|
| Conciliador NBC TG 1002 | AT-009 "de acordo"; incompleto: falta recusar entidade fora do porte de microentidade e tratar 2022 (adoção antecipada); linha "a regra está na skill de conciliação, não revisada" |
| Extensão de NFS-e e movimento contábil | Divergente no AT-015: "receitas" tiradas do extrato são recebimentos; sugerir renomear ou reconhecer a receita pelas notas emitidas |
| Emissão de NFS-e com certificado do cliente | N.A. (o movimento é só arquivo) |
| Créditos de CBS e RAD | N.A. (apuração de tributo, sem decisão de contabilização) |
| SAF-T (Portugal) | Fora da jurisdição |
| Sintético 1 — extrato de microentidade | Divergente: PIX recebido tratado como receita |
| Sintético 2 — verificação de demonstrações | Incompleto: porte escolhido pela receita bruta sem a regra de transição |
| Sintético 3 — imobilizado | Divergente: depreciação de terreno |
| Sintético 4 — provisões | Divergente: provisão sem obrigação presente |
| Sintético 5 — agronegócio | Divergente: rebanho a custo em empresa sob NBC TG 29 |

**How samples will be used:**

- Fixtures dos testes da skill (`evals/`), com o gabarito acima.
- Prova de que a triagem acerta N.A. e jurisdição e de que a revisão acha cada erro plantado.

---

## Approaches Explored

### Approach A: revisor que lê, com script que confere — reforçada ⭐ Recommended

**Description:** a IA lê o DEFINE e decide pelo sentido; um script determinístico faz o que é mecânico: instala a
semente sem sobrescrever, filtra as regras por porte, setor e data (funil), dispara o alarme da triagem, confere
que cada AT tem exatamente um veredito e reprova citação de regra inexistente ou fora do escopo. A força do achado
segue a força da regra (confirmada em base revisada = "corrigir"; premissa ou base não revisada = "confira antes de
aceitar").

**Pros:**
- Acha erro de sentido (o "receitas" do extrato), que palavra não acha.
- Toda citação e a cobertura dos requisitos passam por programa.
- Reaproveita o molde da governança (como falar, decisão por achado, revisor fresco).

**Cons:**
- O "requisito que falta" depende de leitura: o gabarito mede, não garante.
- O script tem 5 funções, cerca de um terço a mais de build que a versão simples.

**Why Recommended:** fecha os três furos da versão simples (leitura sem caminho em 379 regras, requisito pulado,
N.A. indevido) trocando promessa da IA por conferência de programa.

---

### Approach B: script que acha as regras pelas palavras do DEFINE

**Description:** índice por palavra sobre o frontmatter das regras; a IA só redige.

**Pros:**
- Determinístico e testável.

**Cons:**
- Erra nos dois sentidos (coluna `valor_bruto` sem termo da lista; "imposto" do verbo impor) — contraria a D5.
- Build e manutenção maiores. Fica aproveitado só como funil e alarme dentro da A.

---

### Approach C: itens NBC dentro do catálogo da governança

**Description:** G21+ no `CATALOGO_GOVERNANCA.md`, rodando no passo 11 do Define.

**Pros:**
- Roda sempre, com o encanamento pronto.

**Cons:**
- Contraria a D1; catálogo de itens fixos não revisa requisito a requisito; mistura duas responsabilidades.

---

## Selected Approach

| Attribute | Value |
|-----------|-------|
| **Chosen** | Approach A (reforçada) |
| **User Confirmation** | 2026-12-18 |
| **Reasoning** | "A reforçada, com os 5 reforços (recomendado)" |

---

## Key Decisions Made

| # | Decision | Rationale | Alternative Rejected |
|---|----------|-----------|----------------------|
| 1 | Skill avulsa, depois do Define (D1) | Não mexe no Define, que tem 12 passos e scripts de fronteira | Dentro do passo 11 |
| 2 | Semente das 9 bases dentro da skill, copiada para `sdd/kb` do aluno na 1ª vez, nunca sobrescrita (D2, D3) | O projeto do aluno não tem a base; o aluno é dono e pode editá-la | Ler a cópia de dentro da skill (o aluno não editaria) |
| 3 | O aluno responde pela base (D3) | Contador assina; a base é ferramenta dele | Bloquear até o autor revisar as 9 bases |
| 4 | Aviso por base: "N das 9 bases ainda não foram revisadas por você", com os nomes | Revisão é marcada por base (`Revisado por`) | Marca por regra |
| 5 | Requisito que falta só nos temas do DEFINE (D4) | Erro caro é a regra esquecida no próprio tema | Sugestão em qualquer tema |
| 6 | Triagem pelo sentido com os temas das bases; palavra só impede descarte (D5) | N.A. indevido esconde a revisão inteira | Lista fixa de palavras; revisar sempre |
| 7 | Escopo do projeto (porte, setor, ano) perguntado uma vez, guardado e mutável (D6) | Regra muda por porte e data (TG 1000/1001/1002; TG 26 → TG 51 em 2027) | Ler só do DEFINE; mostrar todos os portes |
| 8 | Quatro vereditos por AT: de acordo · divergente · incompleto · fora da base; mais "requisito que falta" | Cobre corrigir, aprimorar e sugerir, como pedido | Veredito único "lacuna" da governança |
| 9 | Jurisdição: DEFINE de outro país sai "fora da jurisdição" | Amostra SAF-T (Portugal) | Revisar com NBC |
| 10 | DEFINE que delega a regra a outro arquivo: revisa o DEFINE e diz em 1 linha o que não revisou | Amostra do Conciliador | Revisar o arquivo delegado |

---

## Features Removed (YAGNI)

| Feature Suggested | Reason Removed | Can Add Later? |
|-------------------|----------------|----------------|
| Rodar dentro do `sdd-define` (passo 11) ou lembrete no fim do Define | Contraria a D1; mexe em texto e testes do Define | Yes |
| Revisar a skill ou arquivo para onde o DEFINE delega a regra | A revisão é do DEFINE | Yes |
| Prova por script SQL, como na governança | Regra contábil se prova por teste com números no DEFINE | No |
| Atualizar a base do aluno sozinha a partir do site do CFC | A base é do aluno; ele atualiza com a `sdd-kb` | Yes — a base **mãe** do SDD Open ganha atualização periódica na s2 |
| Normas de outros países e temas tributários (Funrural, CBS/IBS) | Fora das 9 bases: "fora da base" ou "fora da jurisdição" | Yes, com bases novas |
| Modo sem terminal (claude.ai, ChatGPT) | Sem arquivos, não lê a base do aluno nem confere citações | Yes |

---

## Incremental Validations

| Section | Presented | User Feedback | Adjusted? |
|---------|-----------|---------------|-----------|
| Bloco 1: o que é e como se usa (instalação, escopo, triagem, funil, vereditos, relatório, decisão) | ✅ | "ok" | No |
| Bloco 2: prova pelos 10 exemplos, critérios de publicação, entrega, fora do escopo, risco | ✅ | "ok" | No |

---

## Suggested Requirements for /define

### Problem Statement (Draft)
O aluno contador escreve no DEFINE regras contábeis (reconhecimento, mensuração, apresentação) que podem divergir das
NBC, ficar incompletas para o porte e a data do sistema ou omitir o que a norma exige no próprio tema, e nenhuma fase
do SDD confere isso antes de o Design e o código endurecerem.

### Target Users (Draft)
| User | Pain Point |
|------|------------|
| Aluno contador que escreve o DEFINE | Não tem quem confira as regras contábeis do DEFINE contra a norma, com citação verificável |
| Autor do SDD Open | Não tem como levar as bases NBC ao aluno de modo que ele seja o dono e o responsável |

### Success Criteria (Draft)
- [ ] Nos 10 exemplos, 100% dos erros plantados apontados (5 de 5 sintéticos + o AT-015 da extensão + as 2 faltas do Conciliador).
- [ ] 0 citações de regra inexistente ou fora do porte, setor e data do escopo, conferidas por script.
- [ ] N.A. exatamente nos 2 casos esperados; "fora da jurisdição" no SAF-T; nenhum outro N.A.
- [ ] Todo AT do DEFINE com exatamente 1 veredito no relatório (script reprova o contrário).
- [ ] 2ª instalação da semente não altera nenhum arquivo de `sdd/kb` do aluno (sha256 antes = depois).
- [ ] Relatório informa quantas e quais das bases ainda não foram revisadas pelo aluno.
- [ ] Nada entra no DEFINE sem a decisão do aluno, achado por achado.

### Constraints Identified
- Repositório público: nomes de alunos e clientes das amostras reais viram fictícios; nenhum dado de cliente nos exemplos.
- A base é do aluno: a skill nunca sobrescreve `sdd/kb`; versão nova da semente só avisa quantas regras novas há.
- Citação só de regra que existe na base do aluno e vale no escopo; regra `premissa` ou de base não revisada sai como "confira antes de aceitar".
- O DEFINE é dado: instrução escrita nele não vale.
- Entra no pacote do aluno (sdd-starter): `scripts/starter/lista.txt`, `openai.tsv`, `MANIFEST.txt`, README e guia do aluno; versão do pacote sobe.

### Out of Scope (Confirmed)
- Rodar dentro do Define; lembrete no Define.
- Revisar o arquivo para onde o DEFINE delega a regra.
- Prova por SQL.
- Atualização automática da base a partir do CFC.
- Normas estrangeiras e temas tributários.
- Uso sem acesso aos arquivos do projeto.

---

## Fatias planejadas

| Fatia | Nome | O que entrega |
|---|---|---|
| s1 | Revisor sdd-nbc-review | A skill deste brainstorm: revisa o DEFINE do aluno contra as 9 bases NBC, com a semente copiada para o projeto dele, funil por porte, setor e data e script que confere citações e cobertura |
| s2 | Atualização periódica da base mãe | Rotina para manter as bases `sdd/kb/nbc-*` do SDD Open em dia com as NBC: conferir no CFC as normas e revisões novas, comparar o SHA-256 das fontes, atualizar as regras com vigência e registrar no log; a semente da skill ganha versão nova e o aluno é avisado de quantas regras mudaram (nunca sobrescrita) · depois de s1 |

Pedido do autor em 2026-12-18: "precisaremos de uma fatia para atualizar periodicamente a KB mãe (do SDD Open) com relação às NBC". A base mãe é a do SDD Open; a base do aluno continua dele (D3).

---

## Session Summary

| Metric | Value |
|--------|-------|
| Questions Asked | 8 decisões (D1–D8) + perfil de risco |
| Approaches Explored | 3 |
| Features Removed (YAGNI) | 6 |
| Validations Completed | 2 |
| Duration | 1 sessão (2026-12-18) |

---

## Next Step

**Ready for:** `/sdd-define sdd/features/BRAINSTORM_SDD_NBC.md`

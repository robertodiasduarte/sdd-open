# BRAINSTORM: Segurança da plataforma (Vercel e Cloudflare) no SDD Open

> Sessão de exploração antes do Define. Frente F63 (fila: commit 2075617). Insumo:
> `sdd/features/INSUMO_F63_SEGURANCA_PLATAFORMA.md`.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | SEGURANCA_PLATAFORMA |
| **Date** | 2026-12-13 |
| **Author** | brainstorm-agent (sessão com o Roberto) |
| **Status** | Ready for Define |

---

## Initial Idea

**Raw Input:** D-1 do Roberto (13/12/2026), que não se reabre: a skill `seguranca-plataforma`, diagnóstico de segurança
da Vercel e da Cloudflare publicado na RDD (S1 e S3), passa a fazer parte do SDD Open. A decisão substitui a anterior,
que deixava a skill só na Biblioteca da RDD.

**Context Gathered:**
- Fonte lida por `git show origin/main:` no repositório da RDD (`skills-aluno/seguranca-plataforma/`, e7d51dad0): 19
  arquivos fora de `tests/` (SKILL.md, `agents/openai.yaml`, 4 references com 2 catálogos JSON, 13 scripts `.mjs`) e
  23 arquivos de teste (21 `at*.test.mjs` e 2 de apoio) com 47 fixtures.
- **Código, catálogos e references estão limpos** de dado da conta da RDD (varredura por nome de zona, time, projeto,
  id, e-mail e IP): as ocorrências de "Next" são o framework Next.js.
- **Os testes não estão limpos:** 15 arquivos de teste citam a zona, o time ou os projetos reais, e as fixtures da
  Vercel (não só as da Cloudflare) trazem o id e o slug do time real. Nenhuma fixture nem nenhum teste vem como está.
- Os IPs usados nos testes já são das faixas de documentação (203.0.113.0/24, 198.51.100.0/24).
- A skill roda em **Node** (`.mjs`, `node --test`); o Open hoje não tem nenhum `.mjs` (é bash 3.2 e Python 3.9). A
  Vercel CLI, que a skill usa, já exige Node.
- A `sdd-release` já roda `seguranca-app.sh` depois do deploy e grava uma linha em `## Falta` da ficha, sem bloquear:
  é o padrão para o aviso desta frente.
- A `sdd-seguranca` (v1.7.1) tem 6 modos e dá a "Nota de segurança do app"; a skill da RDD já se apresenta como a
  "Nota de segurança da plataforma" e manda o código do app para a `sdd-seguranca`.

**Technical Context Observed (for Define):**

| Aspect | Observation | Implication |
|--------|-------------|-------------|
| Likely Location | `.agents/skills/sdd-seguranca-plataforma/` (fonte); provas em `tests/` do repositório | Cópias geradas por `sdd-open.sh sync`, nunca editadas |
| Relevant KB Domains | N/A | — |
| IaC Patterns | N/A | Só leitura de conta; nada provisionado |

---

## Discovery Questions & Answers

| # | Question | Answer | Impact |
|---|----------|--------|--------|
| 1 | Nome e forma: skill nova ou modo da `sdd-seguranca`? | Skill nova `sdd-seguranca-plataforma` | Uma nota por skill; Node isolado; a `sdd-seguranca` segue bash e Python |
| 2 | Onde entra no fluxo? | A pedido + aviso no fim da release | Linha "nota da plataforma" em `## Falta`, sem rede e sem token; Ronda fica fora |
| 3 | Cópia da RDD e .zip da Biblioteca? | Sem cópia na Biblioteca: a skill é avançada demais para o aluno do Next | O .zip pendente não é enviado; `skills-aluno/seguranca-plataforma/` sai da RDD numa sessão de lá; a RDD recebe a skill pelo pacote |
| 4 | Gabarito sintético? | 3 projetos Vercel (interno, cliente, público) + 1 zona Cloudflare | Nomes `.example`, estados misturados de propósito, 4 notas calculadas à mão e conferidas pelo Roberto |
| 5 | Ordem das fatias que restam? | S6 Ronda → S7 Contas e chaves viram frentes do Open; S2 fica na RDD; S5 sai | Roadmap do Open ganha 2 frentes; F61 passa a vir depois da F63 |

---

## Perfil de risco

| Pergunta | Resposta |
|---|---|
| Quem pode ver? | Só quem roda a skill, na própria máquina: o relatório fica numa pasta local do projeto. Valor de variável, token, IP e e-mail nunca são gravados (o programa para com o código 1). O repositório público só recebe fixtures fictícias. |
| Quem pode mudar? | Ninguém pela skill: ela só lê (lista fechada de comandos da Vercel CLI; só GET na Cloudflare com token só de leitura, criado e guardado pelo próprio dono em `SEGURANCA_CF_TOKEN`; token com escrita é recusado, código 4). O aviso da release só olha se existe um relatório local e a data dele. |
| Quanto alguém pode pedir? | Um punhado de leituras por rodada nas APIs da Vercel e da Cloudflare, na conta e no limite do próprio dono, sem custo; sem IA paga, sem envio de arquivo, sem login próprio. O aviso da release não faz chamada. |

Confirmado pelo Roberto em 13/12/2026.

---

## Sample Data Inventory

| Type | Location | Count | Notes |
|------|----------|-------|-------|
| Input files | Fixtures da RDD | 47 | **Não vêm**: dados da conta real. Servem só de molde de formato, lido pelo agente, nunca copiado |
| Output examples | `relatorio.md` e `relatorio.json` gerados pelas provas da RDD | — | Formato do relatório a manter |
| Ground truth | A escrever: tabela das 4 notas fictícias, item por item | 4 notas | Conferida pelo Roberto antes do Build. O gabarito real fica só no repositório privado |
| Related code | `skills-aluno/seguranca-plataforma/` na RDD | 19 arquivos + 23 de teste | Base do porte (abordagem A) |

**How samples will be used:**

- O código e os catálogos da RDD são a base do porte; os testes são reescritos sobre o time e a zona fictícios.
- As fixtures fictícias são escritas a partir do formato documentado das APIs, nunca por troca automática de nomes.
- Antes do release, o Roberto pode rodar a versão do Open contra a conta real; o resultado fica só no repositório da
  RDD, sem número no Open (regra: dado do privado fora do Open).

---

## Approaches Explored

### Approach A: porte fiel, em Node ⭐ Recommended

**Description:** os 19 arquivos vão para `.agents/skills/sdd-seguranca-plataforma/` com o nome e o texto de abertura
ajustados; as provas ficam em `tests/` do repositório (fora do pacote) e são puladas com aviso sem Node; o aviso da
release é um script pequeno em bash ou Python, sem rede.

**Pros:**
- Reaproveita código que passou por 9 rodadas de revisão externa e 165 provas.
- Quem diagnostica a Vercel já tem Node (a CLI exige).

**Cons:**
- Primeiro runtime novo do pacote: `compatibility` declara Node ≥ 18 e a `sdd-checar-ambiente` passa a citá-lo.

**Why Recommended:** menor trabalho e menor risco; o custo é um requisito declarado só desta skill.

---

### Approach B: reescrever os scripts em Python

**Description:** porte para Python 3.9, o runtime do Open.

**Pros:**
- Um runtime só no Open.

**Cons:**
- Cerca de 2 mil linhas reescritas e todas as provas refeitas; os defeitos que a revisão achou (IPv6 no token, tipos
  fora do esperado vindos da API) voltam a ser possíveis.

---

### Approach C: código num pacote npm à parte

**Description:** a skill no Open só com instruções; os scripts num pacote npm.

**Pros:**
- Skill enxuta no pacote.

**Cons:**
- Duas fontes, duas versões, duas assinaturas: contraria "o ajuste nasce num lugar só".

---

## Selected Approach

| Attribute | Value |
|-----------|-------|
| **Chosen** | Approach A |
| **User Confirmation** | 2026-12-13, Roberto ("porte fiel em Node") |
| **Reasoning** | Reaproveita o código revisado; o Node já vem com a Vercel CLI |

---

## Key Decisions Made

| # | Decision | Rationale | Alternative Rejected |
|---|----------|-----------|----------------------|
| 1 | Skill nova `sdd-seguranca-plataforma` | Uma nota por skill; descrição que o agente distingue | 7º modo da `sdd-seguranca` |
| 2 | A pedido + linha em `## Falta` na release, sem rede | Padrão do `seguranca-app.sh`; não muda gate | Ronda já agora; só a pedido |
| 3 | Sem cópia na Biblioteca; o Open é a fonte e a RDD recebe pelo pacote | Skill avançada demais para o aluno do Next | Enviar o .zip antigo; manter duas cópias |
| 4 | Gabarito fictício: `time-exemplo` (`app-interno`, `portal-cliente`, `site-publico`) + `escritorio-modelo.example` | Cobre os 3 tipos de app e a Cloudflare sem dado real | 1 projeto; troca automática de nomes |
| 5 | S6 → S7 viram frentes do Open; S2 fica na RDD (aluno do Next autodidata e Bravo); S5 sai | Público da skill mudou | Guardar S2 e S5 sem data |
| 6 | Código e catálogos da RDD como base; gabarito real só no privado | Dado do privado fora do Open | Reescrever do zero; sem conferência real |
| 7 | Porte fiel em Node | Ver Selected Approach | Python; pacote npm |
| 8 | Ressalva do AC-08 (push protection em repositório privado depende do plano do GitHub) entra já na F63, nos dois catálogos | Não publicar no Open uma orientação sabidamente incompleta | Deixar para a S7 |
| 9 | Público no Open: quem já publica na Vercel ou na Cloudflare, não o iniciante; o texto "você conduz um contador" muda | Decisão 3 | Manter o tom da Biblioteca |

---

## Features Removed (YAGNI)

| Feature Suggested | Reason Removed | Can Add Later? |
|-------------------|----------------|----------------|
| Ronda de segurança na `sdd-new-session` (S6) | Frente própria do Open, a próxima | Yes |
| Contas e chaves (S7): MFA das contas, chave-isca, troca de chave por serviço, chaves novas do Supabase | Frente própria, depois da S6 (só a ressalva do AC-08 vem antes) | Yes |
| VC-24 contar vulnerabilidades só do projeto | Backlog da revisão da S1; não bloqueia | Yes |
| Página no grupo Governança e segurança (S2) | Fica na RDD | Na RDD |
| Notas no ranking (S5) | Descartada pelo Roberto | Só se a skill chegar ao aluno do Next |
| Cópia e .zip na Biblioteca | Decisão 3 | No |

---

## Incremental Validations

| Section | Presented | User Feedback | Adjusted? |
|---------|-----------|---------------|-----------|
| Perfil de risco (3 respostas) | ✅ | "concordo" | No |
| O que entra e o que sai (YAGNI) | ✅ | "confirmo, com a ressalva do AC-08 já na F63" | Yes (AC-08 entrou) |
| Critérios de pronto (abaixo) | ✅ | Aceito por delegação: "execute o pipeline autônomo até o release; me pergunte somente questões críticas" | No |

---

## Suggested Requirements for /define

### Problem Statement (Draft)
Quem usa o SDD Open e publica na Vercel ou na Cloudflare não tem, dentro do método, como medir e subir a segurança da
plataforma onde o app roda; a skill que faz isso existe só no repositório privado da RDD, com fixtures da conta real.

### Target Users (Draft)
| User | Pain Point |
|------|------------|
| Quem publica o app na Vercel, a zona na Cloudflare ou os dois | Não sabe que configuração da conta falta nem em que ordem ligar |
| Mantenedor do SDD Open | Precisa provar a skill num repositório público, sem dado de conta real |

### Success Criteria (Draft)
- [ ] `.agents/skills/sdd-seguranca-plataforma/` existe, gerada nas cópias por `sdd-open.sh sync`, com assinatura e na lista do pacote.
- [ ] As provas portadas passam com Node ≥ 18 sobre fixtures fictícias, e são puladas com aviso sem Node.
- [ ] As 4 notas fictícias (3 projetos + 1 zona) batem com a tabela calculada à mão e conferida pelo Roberto.
- [ ] Nenhum dado da conta da RDD no repositório: varredura por nomes reais (lista fora do repositório) sai 0 e `docs-varredura.sh` sai 0.
- [ ] A skill continua só de leitura: lista fechada de comandos e rotas, token com escrita recusado, valor de segredo nunca na saída.
- [ ] A release grava a linha "nota da plataforma" em `## Falta` (nunca medida / medida há N dias), sem rede e sem bloquear.
- [ ] A `sdd-seguranca` aponta para a skill nova; a `sdd-checar-ambiente` cita o Node como requisito desta skill.
- [ ] AC-08 com a ressalva do plano nos dois catálogos.

### Constraints Identified
- Repositório público: nenhum IP, e-mail, id de conta ou de zona, token ou nome DNS real, nem em documento.
- Skill nova nasce em `.agents/skills/`; cópias só por `sdd-open.sh sync`.
- A skill orienta e nunca aplica; leitura real de conta só com GET.
- bash 3.2 nos scripts de shell; Python 3.9 nos validadores; Node ≥ 18 só nesta skill.
- Pacote com assinatura e lista conferida (F51, F54, F58).

### Out of Scope (Confirmed)
- Ronda (S6), Contas e chaves (S7, exceto o AC-08), VC-24, página S2, ranking S5, cópia na Biblioteca.
- Mudanças no repositório da RDD (remover `skills-aluno/seguranca-plataforma/`): sessão de lá, depois do release.

---

## Session Summary

| Metric | Value |
|--------|-------|
| Questions Asked | 5 de descoberta + perfil de risco + amostras |
| Approaches Explored | 3 |
| Features Removed (YAGNI) | 6 |
| Validations Completed | 3 |
| Duration | ~1 h |

---

## Next Step

**Ready for:** `/sdd-define sdd/features/BRAINSTORM_SEGURANCA_PLATAFORMA.md`

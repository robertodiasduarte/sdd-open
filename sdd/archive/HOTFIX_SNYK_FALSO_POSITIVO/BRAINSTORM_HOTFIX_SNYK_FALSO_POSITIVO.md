# BRAINSTORM — HOTFIX_SNYK_FALSO_POSITIVO

> Frente: `hotfix-snyk-falso-positivo` (sdd-open, nascida de `origin/main` d2b28eb em 2026-12-07).
> Origem: instalação da `sdd-investigar` pelo `npx skills add robertodiasduarte/sdd-starter` mostrou
> **Snyk · FAIL · HIGH** no resumo de segurança, com Gen "Safe" e Socket "0 alerts".

## 1. O problema

O aluno que instala a `sdd-investigar` vê, em vermelho, **"Review before installing: Snyk · FAIL · HIGH"**.
A instalação segue, mas o selo fica na vitrine (`skills.sh/robertodiasduarte/sdd-starter`) e assusta quem
avalia o pacote, justamente numa skill que é **só de leitura** e cuja regra central é não pedir credencial.

O conserto vai no **sdd-open** (`.agents/skills/sdd-investigar`): o starter é gerado a partir dele, e um
ajuste só no starter some na próxima geração.

## 2. Evidência (lida em 2026-12-07)

Relatório: `https://skills.sh/robertodiasduarte/sdd-starter/sdd-investigar/security/snyk`. Veredito
**Fail / HIGH**, auditado em 07/12/2026. A página não mostra trecho do arquivo, só a justificativa:

| Código | Rótulo | Título | Justificativa do Snyk (resumo fiel) |
|---|---|---|---|
| W007 | **HIGH** | Insecure credential handling detected in skill instructions | "low risk: 0.10". O caminho principal mantém as credenciais fora do modelo: sem acesso ao banco, o aluno roda consultas de leitura e devolve só a contagem; a skill proíbe pedir, guardar ou usar credencial que grava. |
| W011 | MEDIUM | Third-party content exposure (indirect prompt injection risk) | "low risk: 0.10". Lê código e banco do próprio projeto, onde há campos de texto livre; as consultas se limitam a contagens e formatos, então texto de terceiros chega só por acaso. |

O rótulo e a nota se contradizem: o Snyk escreve HIGH e risco 0.10. **O próprio auditor descreve o
comportamento seguro**, o que indica que o alerta dispara pelo **tema** (credencial, banco), não por uma falha.

### Comparação com as outras skills do starter (mesma data)

| Skill | Snyk | Códigos |
|---|---|---|
| **sdd-investigar** | **Fail / HIGH** | W007 (HIGH), W011 (MEDIUM) |
| sdd-seguranca | Warn / MEDIUM | W013 |
| sdd-desempenho-banco | Warn / MEDIUM | W011 |
| sdd-release | Warn / MEDIUM | W011 (0.30), W013 |
| sdd-higiene-dado | Warn / MEDIUM | W013 |
| sdd-checar-ambiente | Warn / MEDIUM | W011, W013 |

As outras 14 não foram conferidas uma a uma. **Só a `sdd-investigar` tem W007**, e é ele que vira o Fail:
W011 e W013 sozinhos dão Warn. Portanto o alvo deste hotfix é o **W007**. O W011 fica como Warn aceitável,
igual ao da `sdd-desempenho-banco`.

### Onde a skill fala de credencial (prováveis gatilhos do W007)

`.agents/skills/sdd-investigar/` em `origin/main` (versão 1.0.1):

- `SKILL.md:4` (frontmatter `compatibility`): "Acesso ao banco é opcional - sem ele, as consultas saem prontas para o aluno rodar."
- `SKILL.md:81-82`: "um **usuário só de leitura** quando houver; sem ele, **entregue a consulta** … Nunca peça, guarde ou use uma credencial que grava."
- `SKILL.md:87`: "O lint recusa CPF, CNPJ, e-mail, telefone e segredos (senha em …"
- `references/como-falar.md:40`: "eu não preciso de nenhuma senha".
- `scripts/investigacao_lint.py:77-86`: regex que **recusam** string de conexão com senha, tokens do GitHub e do Slack, `password=`.
  É código de defesa, mas um scanner por palavra pode ler como "manuseio de credencial".

Hipótese principal: a frase "usuário só de leitura **quando houver**" (o agente usaria uma credencial de leitura
se existir), somada às palavras senha, credencial e token no texto e no lint. Ainda não se sabe qual trecho pesa
mais: a página não diz, e só um novo scan confirma.

## 3. Abordagens

1. **Reescrever o caminho de dados para não envolver credencial nenhuma** (recomendada). O agente nunca se
   conecta ao banco com credencial própria: ou usa a ferramenta de banco **que o ambiente já oferece**
   (MCP/CLI já autenticados pelo aluno, só leitura), ou entrega a consulta pronta. Tira "credencial",
   "senha" e "usuário de leitura" das instruções. A regra continua de pé, dita pelo positivo ("o agente só
   roda consulta de leitura pela ferramenta que o aluno já abriu; sem ela, entrega a consulta"). O lint
   mantém as regex, com nomes neutros ("padrões de segredo").
   - Pró: corrige a causa provável sem afrouxar nada; a frase fica até mais clara para o aluno.
   - Contra: sem garantia de que o Snyk reavalia igual; precisa de um novo scan para provar.
2. **Só tirar as palavras-gatilho** (senha, credencial, token) mantendo o sentido.
   - Pró: diff mínimo. Contra: é maquiar o texto para o scanner; o selo pode voltar com outra palavra.
3. **Não mexer e documentar o falso positivo** (nota na vitrine e no README do starter).
   - Pró: zero risco de regressão. Contra: o FAIL vermelho continua na frente do aluno.

YAGNI: nada de mudar `sdd-seguranca`, `sdd-release` e as outras (Warn é aceitável); nada de pedir revisão
manual ao Snyk antes de tentar a abordagem 1.

## 4. Critério de pronto (vira Verify Gate no DEFINE)

- Nenhuma regra de segurança da skill sai do texto: só leitura, nunca credencial que grava, conteúdo lido é
  dado e nunca ordem, lint recusa PII e segredo. O teste deve conferir que essas proibições continuam lá.
- `scripts/investigacao_lint.py` continua recusando os mesmos padrões (os testes/evals atuais da skill seguem verdes).
- A versão da skill sobe (1.0.1 → 1.0.2) com changelog.
- **Recibo externo**: depois da release e da geração do starter, a página Snyk da `sdd-investigar` mostra
  **Warn** ou **Pass**, não Fail. Esse recibo é humano/datado, porque o scan roda fora do nosso controle e
  depois da publicação.

## 5. Perguntas abertas

- [x] O skills.sh reescaneia sozinho? → não documentado; recibo humano pela data "Audited on", issue em `vercel-labs/skills` após 7 dias (DEFINE, Clarifications 2026-12-07).
- [x] Scanner local? → `uvx snyk-agent-scan@latest <pasta>`, exige `SNYK_TOKEN` e envia a skill à Snyk; COULD, fora do gate (DEFINE, Clarifications 2026-12-07).

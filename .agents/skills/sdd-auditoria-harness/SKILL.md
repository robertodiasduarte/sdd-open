---
name: sdd-auditoria-harness
description: "Audita read-only o harness SDD de um repositório para FAXINA E DERIVA: inventaria comandos, agentes, skills, hooks, settings e scripts, mede referências, recência, duplicação e deriva entre docs e código, e gera um único relatório AUDITORIA_SDD_<data>.md sem alterar nada. Invocar quando alguém disser \"o harness cresceu demais\", \"o que aqui ninguém usa\", \"os docs ainda batem com o código?\", ou pedir uma faxina do .claude/, do .agents/ ou do .codex/. ⚠️ Fronteira: esta skill pergunta O QUE SOBRA E O QUE DERIVOU (higiene). Ela não procura ameaça — easter egg, código malicioso, backdoor, exfiltração, unicode invisível em material de terceiro que você vai instalar pedem uma auditoria de segurança própria. Excesso não é ameaça; as duas se complementam."
license: MIT
metadata:
  author: Roberto Dias Duarte
  version: "1.2.7"
  updated: "2026-12"
  source: "https://github.com/robertodiasduarte/sdd-open/releases/latest"
---

# Auditoria Read-Only do Harness SDD

Na primeira resposta desta skill, informe a versão numa linha, uma vez só, antes do Status:
`sdd-auditoria-harness v1.2.7 · dez/2026`

**Abertura.** Rode `bash sdd/bin/abertura.sh --skill sdd-auditoria-harness --versao 1.2.7` e repita, logo depois da versão, as linhas que ele imprimir, como estão. Sem esse arquivo no projeto: se houver `sdd/bin/versao-nova.sh`, rode-o e repita a linha dele só quando sair 10; sem os dois, nada.

## Como falar com o aluno

Leia `references/como-falar.md` antes da primeira resposta: o glossário desta skill, o Status preenchido
e um exemplo completo. Pergunta e parada seguem `sdd/templates/fragments/PERGUNTA_DECISAO.md`.
Quem usa esta skill, em geral, nunca usou git nem terminal.

| Etapa | Nome para o aluno | Passos desta skill |
|---|---|---|
| 1 | Segurança | 0 |
| 2 | SDD principal | 1 |
| 3 | Inventário | 2 e 3 |
| 4 | Achados | 4 e 5 |
| 5 | Relatório | 6 e 7 |

Toda resposta, nesta ordem (pule a parte sem conteúdo):

1. **Status** — uma linha que começa pelo nome da fase: `Auditoria: ✅ 1 Segurança · ✅ 2 SDD principal · ▶️ 3 Inventário · ⬜ 4 Achados · ⬜ 5 Relatório`
   (✅ concluída, não só visitada · ▶️ a de agora · ⬜ por fazer · ⏸️ parada · ➖ pulada). Ao voltar a uma
   etapa, o motivo vai em Agora.
2. **O que foi feito** — frases curtas, sem saída de comando; registra em 1 linha a escolha do aluno.
3. **Agora: etapa N — nome** — 2 a 4 frases. Antes de algo demorado, diga o que vai rodar e que o aluno
   não precisa responder.
4. **Sua decisão** — autorização: a pergunta em negrito e as opções com o efeito de cada uma, a
   recomendada primeiro e com o porquê, sempre **não sei**, nunca **Outro**. Pergunta aberta: a pergunta
   em negrito e como responder, com a saída "não sei". Várias de uma vez: numeradas.
5. **Próximo passo** — uma linha, até 100 caracteres: o que acontece depois da resposta.

- Uma etapa por resposta: termine na decisão e pare.
- Termo técnico só com a explicação junto, na primeira vez, inclusive os do Status.
- Código de frente, fatia, tarefa ou decisão (F62, s2, AT-005, D-4) sempre com uma frase curta do que é, toda vez que aparece, não só na primeira: "a F62 (a fila que não perde detalhe)", "a s2 (o verbo `decisao`)". Nas opções de uma pergunta, o código vai no fim, entre parênteses (item 5 do `PERGUNTA_DECISAO.md`).
- Saída de comando nunca crua: quantos, quais, o que preocupa; nomes até 10, com "e mais N". Comando só
  quando o aluno precisa rodá-lo, um por passo numerado, com o que esperar na tela.
- Explique o porquê com o motivo do aluno, em vez de mencionar passos da skill ("conforme o passo N").
- Resposta que não casa com nenhuma opção ⇒ responda a dúvida e repita as opções.
- Parada: Status com ⏸️, o motivo em uma frase, onde a ação acontece, passos numerados com o resultado
  esperado, o que **não** foi feito e, se o aluno tem algo a fazer, "Quando terminar, me peça de novo,
  eu continuo daqui."
- No fecho da fase, o resumo de etapa vem depois do Status; a pergunta dele segue o mesmo formato.

## Quick start

1. Defina `REPO_ROOT` como a raiz do repositório auditado.
2. Execute primeiro o **Safety Gate** desta Skill.
3. Leia as fontes de verdade do SDD: `CLAUDE.md` e `AGENTS.md` relevantes, índice/readme do SDD e a configuração do motor (`.claude/settings.json` / `.claude/settings.local.json`, `.codex/config.toml`).
4. Opcionalmente, gere evidência estruturada somente em stdout:
   `python scripts/collect_evidence.py "$REPO_ROOT"`.
5. Faça a análise seguindo [references/AUDIT_PROTOCOL.md](references/AUDIT_PROTOCOL.md).
6. Crie somente o novo relatório `AUDITORIA_SDD_<AAAA-MM-DD>.md`, usando [references/REPORT_TEMPLATE.md](references/REPORT_TEMPLATE.md).
7. Termine no chat com o sumário executivo, o caminho do relatório e a frase:
   `nenhuma alteração foi feita — a faxina em si é decisão humana.`

## Quando usar / Quando não usar

### Quando usar

Use esta Skill para auditar o harness SDD de um repositório, em especial:
- `CLAUDE.md` e `AGENTS.md` (o arquivo de instruções que Codex, Cursor, Gemini CLI e outros leem);
- Claude Code: `.claude/commands/**/*.md`, `.claude/agents/**/*.md`, `.claude/skills/*/SKILL.md`,
  `.claude/settings.json` e `.claude/settings.local.json`;
- Codex, Kimi e outros: `.agents/skills/*/SKILL.md`, `.agents/agents/**/*.md`, `.agents/scripts/`,
  `.codex/skills/*/SKILL.md`, `.codex/prompts/**/*.md` e `.codex/config.toml`;
- hooks, permissões e scripts referenciados pelo harness;
- docs de processo, playbooks, notas de memória e diretórios de specs;
- divergências entre o fluxo SDD oficial e itens legados, duplicados ou sem evidência de uso.

### Quando não usar

Não use esta Skill para:
- apagar, editar, renomear, mover, formatar ou reorganizar arquivos existentes;
- corrigir automaticamente achados;
- fazer `git add`, `commit`, `push`, `pull`, `fetch`, `checkout`, `restore`, `reset`, `clean`, `rm` ou `mv`;
- instalar dependências, executar deploys ou comandos com efeito colateral;
- auditar fora da raiz informada do repositório;
- concluir que algo é “NÃO UTILIZADO” apenas porque parece antigo ou raro.

## Dados necessários

### Obrigatórios
- `REPO_ROOT`: raiz do repositório que contém o harness a auditar.
- Acesso de leitura ao repositório e, quando disponível, ao histórico Git.

### Derivados automaticamente
- `REPORT_DATE`: data local da execução, no formato `AAAA-MM-DD`.
- `REPORT_DIR`: pasta de relatórios do SDD, se houver uma claramente estabelecida; caso contrário, a raiz do repo.
- `REPORT_PATH`: `REPORT_DIR/AUDITORIA_SDD_<REPORT_DATE>.md`.

Se `REPO_ROOT` não estiver claro, pergunte apenas:
`Qual é a raiz do repositório SDD que devo auditar?`

## Procedimento passo a passo

### 0. Safety Gate bloqueante

Antes de executar qualquer comando:

1. Confirme que a ação é somente leitura.
2. Recuse qualquer comando que possa escrever, apagar, mover, renomear, instalar, sincronizar ou alterar Git/estado do projeto.
3. Prefira comandos de inspeção como `git log`, `git status`, `git diff`, `git ls-files`, `git grep`, `rg`, `grep`, `find` sem ações destrutivas, `cat`, `sed` sem `-i`, `awk`, `head`, `tail`, `wc` e leitura via ferramentas nativas.
4. Não use `find -delete`, `find -exec` com comandos mutantes, `sed -i`, redirecionamentos `>`/`>>`, `tee`, `touch`, `mkdir`, `cp`, `rsync` ou scripts que escrevam durante a auditoria.
5. A única escrita permitida é a criação do relatório final novo, no caminho calculado.
6. Se `REPORT_PATH` já existir, **não sobrescreva**. Pare a escrita, entregue o sumário no chat e peça um novo nome explicitamente autorizado.

### 1. Estabelecer o SDD principal

Leia, nesta ordem:
1. o arquivo de instruções do projeto na raiz — `CLAUDE.md` **ou** `AGENTS.md`, o que existir (podem coexistir);
2. o mesmo, em subdiretórios relevantes ao harness;
3. índice/readme do diretório SDD, como `sdd/_index.md`, `.claude/sdd/_index.md` ou equivalente;
4. a configuração do motor: `.claude/settings.json` e `.claude/settings.local.json`, e/ou `.codex/config.toml`,
   incluindo hooks e permissões.

⚠️ **Só `AGENTS.md`, sem `CLAUDE.md`**, não é lacuna: Codex, Cursor, Gemini CLI e outros leem o `AGENTS.md`. Não
classifique a ausência de `CLAUDE.md` como achado.

⚠️ **Os dois existem:** registre a precedência real. O Claude Code lê o `CLAUDE.md`; o `AGENTS.md` só vale para ele
se o `CLAUDE.md` o importar com `@AGENTS.md`. Instrução que a pessoa acha que vale e o agente não lê é
**CONFLITANTE**, e é dos achados mais úteis desta auditoria.

Produza um resumo de 5–10 linhas contendo:
- fases oficiais;
- comandos que invocam cada fase;
- caminho dos artefatos produzidos;
- regras de precedência/fonte de verdade, se declaradas.

Esse resumo é a régua para classificar **AMBÍGUO** e **CONFLITANTE**.

### 2. Inventário completo do harness

Inclua um item por linha para:
- comandos/slash commands;
- agentes;
- skills;
- hooks e permissões;
- scripts de apoio;
- docs de processo e diretórios de specs;
- scripts externos às pastas do motor (`.claude/`, `.agents/`, `.codex/`) que sejam referenciados pelo harness.

Para cada item registre:
`caminho | tipo | propósito declarado | idioma/origem aparente`.

Não marque “copiado de template” sem indício concreto. Se a origem não puder ser provada, use `indeterminada`.

### 3. Medir uso e vitalidade

Para cada item, colete:
1. **Referências cruzadas**: referências de entrada no restante do harness.
2. **Recência**: `git log -1 --format=%cs -- <arquivo>`.
3. **Sinal de execução**: menções em relatórios/logs do SDD, quando existirem.
4. **Duplicação**: sobreposição objetiva de propósito/saída com outro item.
5. **Deriva**: referências a arquivos, fases, modelos, comandos ou paths inexistentes.

O helper `scripts/collect_evidence.py` pode acelerar os itens 1–3 e apontar candidatos do item 5. Ele só lê arquivos e escreve JSON em stdout.

Zero referências de entrada **e** nenhum sinal de execução é apenas a condição mínima para considerar `NÃO UTILIZADO`. Se o item puder ser raro por design, classifique como dúvida e não como certeza.

### 4. Classificar achados

Use somente estes rótulos, exatamente:
- **EXCESSO**
- **OBSOLETO**
- **SUPÉRFLUO**
- **NÃO UTILIZADO**
- **AMBÍGUO**
- **CONFLITANTE**

Um item pode receber mais de um rótulo.

Todo achado precisa conter:
- arquivo;
- linha, quando a evidência estiver em conteúdo textual;
- evidência concreta;
- recomendação.

Achado sem evidência verificável não entra na tabela de achados; vai para “Dúvidas para o dono do repo”.

Critérios detalhados e cautelas estão em [references/AUDIT_PROTOCOL.md](references/AUDIT_PROTOCOL.md).

### 5. Recomendar, sem executar

Para cada achado, escolha exatamente uma ação sugerida:
- `MANTER`
- `APOSENTAR` — com tombstone/ponteiro; nunca recomendar delete seco;
- `FUNDIR com <item>`
- `ESCLARECER`
- `ARQUIVAR`
- `REDUZIR`

A recomendação descreve o que o dono poderia fazer depois; não faça a alteração.

### 6. Criar o relatório final

Use [references/REPORT_TEMPLATE.md](references/REPORT_TEMPLATE.md).

Local:
1. pasta de relatórios do SDD, se existir e for claramente a casa de relatórios;
2. senão, raiz do repositório.

Nome:
`AUDITORIA_SDD_<AAAA-MM-DD>.md`

Crie esse arquivo somente depois de toda a análise estar pronta e somente se ele ainda não existir.

### 7. Verificação final

Antes de concluir:
1. confirme que nenhum arquivo existente foi alterado;
2. confirme que somente o relatório final novo foi criado;
3. confirme que cada achado contém evidência;
4. confirme que rótulos e ações usam apenas os valores permitidos;
5. confirme que dúvidas não comprovadas ficaram fora da tabela de achados;
6. mostre no chat o sumário executivo e o caminho do relatório;
7. repita: `nenhuma alteração foi feita — a faxina em si é decisão humana.`

## Validações e checklist de qualidade

- [ ] O SDD principal foi resumido antes dos achados.
- [ ] Todos os itens do harness entraram no inventário.
- [ ] Cada item tem caminho, tipo, propósito e idioma/origem aparente.
- [ ] Referências cruzadas foram medidas por evidência objetiva.
- [ ] A última mudança Git foi coletada quando o histórico está disponível.
- [ ] Paths citados foram verificados antes de acusar deriva.
- [ ] Itens raros por design foram tratados como dúvida quando necessário.
- [ ] Cada achado usa somente rótulos permitidos.
- [ ] Cada achado cita evidência concreta e, quando útil, linha.
- [ ] Cada recomendação usa somente ações permitidas.
- [ ] O relatório tem as seis seções obrigatórias.
- [ ] O sumário executivo tem no máximo 10 linhas.
- [ ] Nenhum arquivo existente foi alterado.
- [ ] O relatório final não sobrescreveu arquivo pré-existente.
- [ ] A mensagem final afirma explicitamente que a faxina depende de decisão humana.

## Tratamento de exceções

- **Sem Git disponível** → marque recência como `não verificável`; não invente data.
- **Sem diretório de relatórios/logs** → não trate ausência de sinal como prova isolada de desuso.
- **Item sem referências, mas aparentemente sazonal/release-only** → mover para “Dúvidas”.
- **Dois documentos parecem duplicados, mas não há evidência suficiente de precedência** → `AMBÍGUO` somente se disputarem objetivamente o mesmo papel; caso contrário, “Dúvidas”.
- **Path citado contém variável/glob** → resolva somente se houver contexto inequívoco; caso contrário, “Dúvidas”.
- **Arquivo muito grande/binário** → inventarie, mas registre limitação de leitura.
- **Repositório com milhares de artefatos de processo** → o cruzamento de referências do
  `collect_evidence.py` é quadrático: cada item é procurado no corpo de todos os outros.
  Medido: ~0,5 s para 27 itens; acima de ~5.000 arquivos em pastas como `sdd/` ou `reports/`
  ele deixa de terminar em tempo útil. Nesse caso **não espere o script**: rode-o apontando
  para um subdiretório por vez (por exemplo só `.claude/commands` e `.claude/agents`), ou
  faça o inventário com `git ls-files` e meça referências com `git grep -c`. O script é um
  acelerador opcional — a auditoria não depende dele.
- **`REPORT_PATH` já existe** → não sobrescreva e não escolha silenciosamente outro nome.
- **Comando necessário teria efeito colateral** → não execute; registre a limitação em “Dúvidas”.

## Examples

### Exemplo de achado válido

| Item | Rótulo(s) | Evidência | Recomendação |
|---|---|---|---|
| `.claude/commands/old-release.md` | OBSOLETO, CONFLITANTE | Linha 18 grava specs em `docs/specs/`, enquanto o SDD principal define `.claude/sdd/specs/`; o path antigo não existe; último commit: `2025-11-03`. | APOSENTAR |

### Exemplo que deve virar dúvida

Um agente tem zero referências de entrada e nenhuma menção recente em logs, mas sua descrição diz que só é usado no release anual. Não classifique como `NÃO UTILIZADO` com certeza; registre em “Dúvidas para o dono do repo”.

---

Parte do SDD Open by RDD — https://github.com/robertodiasduarte/sdd-open

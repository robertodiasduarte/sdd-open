---
name: sdd-ux-review
description: Gate de UX/CX do SDD Open, entre o Define e o Design — mapeia a jornada do usuário, acha atrito, estados faltantes e ambiguidade, aplica os dois princípios inegociáveis (premium e "se tem que explicar, está errado") e grava sdd/reviews/UX_REVIEW_{FEATURE}.md com requisitos concretos para o Design. Use em toda feature com interface (tela, CLI, documento gerado), ou quando o usuário disser /sdd-ux-review.
compatibility: Requer bash >= 3.2 e git >= 2.20. Independe de stack visual; usa o design system do projeto quando houver.
license: MIT
metadata:
  author: Roberto Dias Duarte
  version: "2.10.0"
  updated: "2026-12"
  source: "https://github.com/robertodiasduarte/sdd-open/releases/latest"
  fase: "UX"
---

# sdd-ux-review — gate de UX/CX

Na primeira resposta desta skill, informe a versão numa linha, uma vez só, antes do Status:
`sdd-ux-review v2.10.0 · dez/2026`

**Abertura.** Rode `bash sdd/bin/abertura.sh --skill sdd-ux-review --versao 2.10.0` e repita, logo depois da versão, as linhas que ele imprimir, como estão. Sem esse arquivo no projeto: se houver `sdd/bin/versao-nova.sh`, rode-o e repita a linha dele só quando sair 10; sem os dois, nada.

Traduzir requisitos em experiência **antes** que arquitetura e código endureçam. "Interface"
inclui tela, linha de comando, arquivo gerado, e-mail: qualquer coisa que uma pessoa lê e
precisa entender sem ajuda.

## Como falar com o aluno

Leia `references/como-falar.md` antes da primeira resposta: o glossário desta skill, o Status preenchido
e um exemplo completo. Pergunta e parada seguem `sdd/templates/fragments/PERGUNTA_DECISAO.md`.
Quem usa esta skill, em geral, nunca usou git nem terminal.

| Etapa | Nome para o aluno | Passos desta skill |
|---|---|---|
| 1 | Contexto | 1 |
| 2 | Jornada | 2 |
| 3 | Qualidade | 3 a 5 |
| 4 | Prioridades | 6 |
| 5 | Gravar | 7 e 8 |

Toda resposta, nesta ordem (pule a parte sem conteúdo):

1. **Status** — uma linha que começa pelo nome da fase: `UX review: ✅ 1 Contexto · ▶️ 2 Jornada · ⬜ 3 Qualidade · ⬜ 4 Prioridades · ⬜ 5 Gravar`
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

## Entrada

`/sdd-ux-review sdd/features/DEFINE_{FEATURE}.md`

## Os 2 princípios inegociáveis

Qualquer recomendação que viole um deles é promovida a **MUST de bloqueio**.

**1. Premium.** Qualidade percebida de produto pronto, não "MVP a polir": hierarquia óbvia
em 200 ms; densidade que respira; tipografia com propósito (≤3 tamanhos por surface);
movimento curto (150–250 ms, ease-out, zero bounce decorativo); hover/focus/active/disabled
todos pensados; estados vazios como oportunidade, não vergonha. Em CLI: um símbolo por
significado, sempre com palavra; erro com causa **e** conserto.

**2. Se tem que explicar, está errado.** Tooltip-muleta, helper text do óbvio, tour
obrigatório e "está na documentação" são sintomas. Estado ambíguo ("foi salvo? foi
enviado?") é defeito. Cor que conflita com semântica (rascunho em verde com ✅) é defeito.

**Teste do estranho:** alguém que nunca viu a feature completa a tarefa em silêncio?
**Teste do suporte:** você consegue imaginar um usuário mandando print perguntando "isso é
bug?" ou "como faço X?" — essa pergunta **é** o bug; resolve-se na interface.

## Processo

**Custo da fase.** Ao começar, rode `bash sdd/bin/marca-fase.sh inicio ux-review <FEATURE>`; no encerramento,
antes do resumo de etapa, `bash sdd/bin/marca-fase.sh fim ux-review <FEATURE>`. Sem terminal, ou sem o script no
projeto, siga sem a marca (o porquê está em `sdd/templates/fragments/MARCA_FASE.md`).

1. **Contexto.** **Antes de tudo, o DEFINE pode seguir?** Rode `bash sdd/bin/verify-gate.sh --checar <DEFINE>`, antes de escrever
   qualquer documento:
   - **0** ⇒ siga; repasse em 1 frase o aviso de revisão sem linha, se vier.
   - **5** ⇒ pare e diga o motivo em palavras (dúvida aberta, revisão NBC, RTC ou IRPF sem terminar, achado sem decisão) e o
     comando que o script indicou. Exceção: se o motivo é só `GOVERNANÇA NÃO REVISADA` e o DEFINE **não tem** a linha
     `Governança` (é de versão anterior), avise que o build vai parar nela e siga.
   - **64** ⇒ o DEFINE não tem Verify Gate válido: volte ao Define.
   - **Sem `sdd/bin/`**, ou com programas antigos nele (`grep -c revisoes-define sdd/bin/verify-gate.sh` **ou**
     `grep -c IRPF sdd/bin/revisoes-define.py` dá 0 ou não acha o arquivo) ⇒ confira lendo a tabela do
     `## Technical Context` (linhas `Revisão NBC`, `Revisão RTC` e `Revisão IRPF`) e, em `sdd/reviews/`, os relatórios
     `NBC_REVIEW_<F>.md`, `RTC_REVIEW_<F>.md` e `IRPF_REVIEW_<F>.md`. É a mesma conferência do script; pare se:
     - a linha diz `pendente`, `falhou` ou outra coisa que não é `N.A. — <motivo>`, `dispensada — <motivo>` ou o nome
       do relatório;
     - a linha é `N.A.` sem motivo, ou dispensa sem motivo, sem nome ou sem data válida na nota;
     - a linha cita um relatório que não é o deste DEFINE (`NBC_REVIEW_<F>.md`, `RTC_REVIEW_<F>.md`,
       `IRPF_REVIEW_<F>.md`) ou que falta em `sdd/reviews/`;
     - um relatório da feature, citado ou não (vale também com a linha `N.A.` ou `dispensada`), não se lê, ou, fora
       de bloco de código: não tem `**Resultado:**` com `REVISADO`, `NAO_SE_APLICA` ou `FORA_DA_JURISDICAO`; não tem
       a seção `## Achados`; em `REVISADO`, não tem a seção `## Vereditos por AT` (relatório cortado); tem título de
       achado fora de `### A<n> · <AT-nnn|novo> · <veredito> · <tipo> · <força>` (sem o tipo, só no relatório NBC
       antigo); ou tem linha `**Decisão:**` fora de um achado, ou duas no mesmo;
     - um achado está sem decisão (`aplicar`, `recusar` ou `adiar`), sem quem decidiu, sem data e hora em UTC que
       existam (`AAAA-MM-DDTHH:MMZ`), recusado sem motivo, adiado sem motivo (exceto no relatório NBC antigo, de
       títulos sem o tipo), ou aplicado num conflito (com `Leitura A`/`Leitura B`) sem a `Leitura escolhida`.
     DEFINE sem as linhas ⇒ só avise.

   Depois, leia o DEFINE, `sdd/templates/UX_REVIEW_TEMPLATE.md`, `AGENTS.md` e, se
   existir, o design system do projeto. Extraia usuário, objetivo, dor, critérios, restrições e
   fora de escopo.
   Leia também os `sdd/reviews/UX_REVIEW_*.md` anteriores: o que já foi decidido de copy, estados e
   símbolos vale aqui, salvo motivo registrado.
   Se existir `sdd/UX_STANDARD.md` (o padrão de UX do projeto, feito pela skill `ux-review-builder`), ele é
   a régua desta revisão: leia antes e aplique as regras dele; um achado que contraria o padrão vira
   pergunta à pessoa, nunca troca silenciosa do padrão.
   Se o DEFINE não diz quem usa e em que contexto, ou se o aluno pedir, conduza antes a entrevista
   de `references/entrevista-publico.md` e grave o resultado em `## User and Context`.
2. **Jornada.** Antes → Entrada → Ação central → Feedback → Recuperação →
   (Interrupção → Retomada) → Conclusão → Follow-up. Para cada passo: intenção, emoção/risco, atrito, o que o sistema precisa
   confirmar, o que acontece quando falha.
3. **Qualidade UX/CX.** Clareza · Eficiência · Confiança · Acessibilidade · Responsividade ·
   Estados (loading, vazio, erro, sucesso, parcial, sem permissão, desabilitado) ·
   Continuidade (e-mail, suporte, expectativa) · Premium · Autoexplicativo · Gamificação
   (só quando serve ao usuário; senão, diga por que não).
4. **60/30/10.** Fundo dominante, surfaces secundárias (destaque × operacional ×
   sobreposição) e acento que aponta a próxima ação. Cite os tokens do design system do
   projeto; sem design system, proponha os papéis e registre como candidato. Contraste
   **medido** nos pares reais com `bash sdd/bin/contraste.sh` (≥4.5:1 texto, ≥3:1 não-texto).
   Significado nunca só por cor.
4.5. **WCAG 2.2 AA.** Sem superfície visual: `N.A. — <motivo>` em 1 linha. Com tela, as 7 linhas da tabela de
   `## Accessibility and Responsiveness` do template, cada uma com evidência: 1.4.3, 1.4.11, 1.4.1, 2.4.7 e 4.1.2
   com `PASSA`, `REPROVA` ou `N.A.` (com motivo); 2.1.1 e 2.5.8 herdados, que só se provam na tela pronta e vão
   para as Acceptance notes. Par medido por tema do projeto: `bash sdd/bin/contraste.sh '<fg>' '<bg>' [alpha]
   [--piso 3]`; a saída é truncada, e 4.49 reprova o piso 4.5. Todo `REPROVA` vira **1 MUST** em UX/CX Findings,
   com o critério e o par medido.
5. **Lentes cognitivas (não bloqueiam).** Lente nunca gera MUST, não entra no cálculo do
   status (`Ready for Design`) e nunca rebaixa uma regra: se o achado já viola a regra da última
   coluna, o MUST vem dela, citado à parte. Todo status diferente de `N.A.` exige evidência.
   Status: `OK` · `RECOMENDAÇÃO` (SHOULD ou COULD; vai ao handoff como `(lente Lx)`) · `ALERTA`
   (aplicar a lente ao pé da letra pioraria esta tela) · `N.A.` (com motivo; podem ir juntas numa linha).

   | Lente | Pergunta | Alerta embutido | Regra que manda |
   |---|---|---|---|
   | L1 Alcance (Fitts) | Ação principal perto da decisão? Linha/card inteiro clicável? 44 px recomendado | — | SC 2.5.8 do passo 4.5 (alvo < 24×24 px, fora das exceções da norma) |
   | L2 Escolhas por passo (Hick-Hyman) | Quantas opções competem por decisão? Revelação progressiva cabe? | uso diário: densidade é recurso | 60/30/10 (acento aponta a próxima ação) |
   | L3 Retomada (Zeigarnik) | Sair no meio preserva o preenchido? A volta mostra o que falta? | sem lembrete que culpe | princípio 2, "Se tem que explicar, está errado" (estado ambíguo) |
   | L4 Convenção (Jakob) | Padrão fora da convenção de mercado tem justificativa? | não reaprender ação básica | — |
   | L5 Progresso real (Gradiente de meta) | Progresso vem do estado real e mostra o que falta? | progresso inflado é dark pattern | princípio 2 + gamificação honesta (passo 3) |
   | L6 Destaque único (Von Restorff) | Só o que importa se destaca? | `ALERTA` só com destaques concorrentes | 60/30/10 (passo 4) |
   | L7 Agrupamento (Miller) | Campos e dados em grupos com nome? | 7±2 não é regra de contagem | — |
   | S Sinal de validação real | Que número, depois da entrega, diz se funcionou? | recomendação, nunca critério de aceite | — |
6. **Priorizar.** MUST (quebra o sucesso do usuário) · SHOULD · COULD · WONT (ideia boa,
   excluída — diga por quê). Lente nunca é MUST.
7. **Handoff para o Design.** Requisitos de interação, componentes, estados obrigatórios,
   guia de copy (CTA com verbo, erro humano e acionável, confirmação com próximo passo),
   guia visual, gamificação (ou por que não), recomendações `(lente Lx)`, "Como medir
   depois" (sinal S), notas de aceite.
8. **Gravar** `sdd/reviews/UX_REVIEW_{FEATURE}.md`.

Se a feature **não tem** interface de nenhum tipo, escreva isso no DEFINE (Constraints) e o
kanban marca ➖. Não rode a revisão por cerimônia — mas antes pergunte: existe terminal,
arquivo ou mensagem que alguém vai ler? Então existe UX.

## Quality Gate

```text
[ ] Jornada mapeada · riscos explícitos · 7 estados considerados
[ ] Acessibilidade e responsividade tratadas · contraste com números medidos
[ ] Tabela WCAG preenchida com evidência, ou N.A. justificado; cada REPROVA virou 1 MUST com o critério e o par
[ ] 60/30/10 aplicado com papéis claros (ou N.A. justificado para não-visual)
[ ] Gamificação recomendada ou explicitamente dispensada
[ ] Premium e Autoexplicativo verificados; teste do estranho e do suporte aplicados
[ ] Cores nunca conflitam com semântica
[ ] Recomendações em MUST/SHOULD/COULD/WONT; violação de princípio = MUST
[ ] Lentes cognitivas com evidência; nenhuma vira MUST nem muda o status
[ ] Handoff concreto para o Design
[ ] Resposta fechada com o resumo de etapa (fragments/RESUMO_ETAPA.md)
```

## Por que cada regra existe

- **Interface inclui linha de comando, arquivo gerado e e-mail** — tudo que uma pessoa lê e precisa
  entender sem ajuda pode confundir, e o suporte paga por cada confusão.
- **Violação de princípio vira MUST** — "premium" e "se tem que explicar, está errado" deixados como
  sugestão são os primeiros cortados quando o prazo aperta.
- **Contraste medido, nunca estimado** — o olho de quem desenhou se acostuma com a tela; o número
  (4.5:1, 3:1) não.
- **Tabela WCAG com o texto da norma** — um REPROVA afirma uma violação; exigir mais que a norma ali cria defeito
  que não existe. Rigor maior do projeto mora no playbook dele.
- **Lente cognitiva nunca vira MUST nem muda o status** — as lentes são heurísticas com exceções
  conhecidas; promovê-las a regra bloqueia telas que estão certas.
- **Entrevista de público só quando o DEFINE não diz quem usa, ou quando o aluno pede** — perguntar o que
  já está escrito gasta a paciência que a pessoa vai precisar nas decisões que importam.
- **Sem interface de nenhum tipo, ➖ registrado; nunca revisão por cerimônia** — revisão sem objeto
  produz recomendações genéricas que o Design ignora, e ensina a ignorar as próximas.

## Encerramento (obrigatório)

Feche com o **resumo de etapa** (`sdd/templates/fragments/RESUMO_ETAPA.md`); o 🏃 é
`/sdd-ux-review`.

**Próximo passo:** `/sdd-design sdd/features/DEFINE_{FEATURE}.md`

### Fluxo encadeado

Ao fechar, rode `bash sdd/bin/sdd-fluxo.sh seguir <fase> <DEFINE> <próxima>` só quando a linha
"Nesta skill" abaixo nomeia o `seguir` (contrato em `sdd/templates/fragments/FLUXO_ENCADEADO.md`).
Exit 0: escreva a linha de transição que o script imprimiu, o recibo **Decidi sozinho** (se houver) e
chame a próxima fase nesta sessão. Exit 1 com `encadeamento desligado`: só o Próximo passo acima, sem
repassar a linha. Exit 1 por outro motivo: diga o motivo em 1 frase e mostre o Próximo passo. Exit 64:
repasse a saída e trate como desligado. A pergunta `[auto · de rotina]` com o encadeamento ligado
vira a opção recomendada e uma linha do recibo; as marcadas D1 a D5 continuam perguntadas. "Pare"
desliga nesta chamada (`--parar`).

Nesta skill: `seguir ux-review sdd/features/DEFINE_{FEATURE}.md design`.

---

Parte do SDD Open by RDD — https://github.com/robertodiasduarte/sdd-open

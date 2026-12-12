# UX REVIEW: CARTEIRA_DE_FRENTES_s2 — fatia 2, a tese do projeto

> UX/CX review for `CARTEIRA_DE_FRENTES_s2` after DEFINE and before DESIGN. A interface é a conversa da `sdd-roadmap`
> com o aluno (as 3 perguntas da tese, o alerta de contradição, o lembrete da revisão semanal) e as mensagens do
> `carteira.sh` e do gravador no terminal. Herda as decisões de copy e símbolos do
> [UX review da fatia 1](UX_REVIEW_CARTEIRA_DE_FRENTES.md) (U-02, U-04, U-07, U-09), salvo onde esta revisão diz.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | CARTEIRA_DE_FRENTES_s2 |
| **Date** | 2026-12-12 |
| **Author** | ux-review-command (pipeline delegado pelo Roberto; achados decididos pelo agente pela recomendação) |
| **DEFINE** | [DEFINE_CARTEIRA_DE_FRENTES_s2.md](../features/DEFINE_CARTEIRA_DE_FRENTES_s2.md) |
| **Status** | Ready for Design |
| **Lentes** | 1 recomendação · 0 alertas — não mudam o Status |

---

## UX Summary

O aluno quer pôr a primeira frente na fila e, nessa hora, ouve 3 perguntas sobre o aplicativo antes das 5 da conta.
O maior risco é a primeira inclusão virar formulário de 10 perguntas; o segundo, o alerta de contradição soar como
bronca ("você está errado") ou como erro do sistema. As recomendações mais fortes: anunciar as 3 perguntas como
"uma vez só", com o "depois" visível desde a primeira; nunca perder o que já foi respondido; e dar ao alerta a mesma
hierarquia do bloco da conta (o veredito primeiro, o trecho da tese citado, a decisão do aluno no fim).

---

## User and Context

| Field | Value |
|-------|-------|
| **Primary User** | Aluno contador, sem experiência de programação, incluindo a primeira frente do aplicativo |
| **User Goal** | Pôr a ideia na fila sem perder tempo; saber se ela combina com o que o aplicativo quer ser |
| **Primary Pain** | Mais perguntas antes de começar; não sabe responder "como quer ser conhecido" de primeira |
| **Business/CX Goal** | O aluno pensa no problema antes da solução, uma vez, e não constrói o que contraria a própria proposta |
| **Device/Context** | Conversa com o agente no terminal ou no app de janela; momento de planejamento; a tese uma vez por aplicativo |

---

## Journey Map

| Passo | Intenção | Emoção / risco | Atrito | O sistema confirma | Quando falha |
|---|---|---|---|---|---|
| Antes | ter a 1ª ideia e querer pô-la na fila | entusiasmo | — | — | — |
| Entrada | "põe isso na fila" | receio de formulário | 3 perguntas a mais, antes da conta | que são 3, sobre o aplicativo, uma vez só, e que dá para deixar para depois (U-01) | o aluno desiste ou chuta |
| Ação central | responder a tese | insegurança ("como quero ser conhecido?") | pergunta abstrata | exemplo do escritório em cada pergunta (U-02) | "não sei" numa resposta: segue, sem culpa (U-05) |
| Interrupção | "depois" no meio das 3 | perder o que respondeu | recomeçar | o que foi respondido fica, o que falta vira "não sei" (U-05, lente L3) | — |
| Feedback | rever a tese antes de gravar | dúvida se ficou bom | — | o resumo das 3 respostas, o aviso de repositório público, o OK de sempre (U-06) | — |
| Ação central 2 | a conta e o veredito, com o alerta | sentir-se julgado | alerta que parece bronca | o veredito com teto, o trecho citado e "a decisão é sua" (U-03) | — |
| Recuperação | discordar do alerta | — | ter de justificar | uma frase de motivo, como na fatia 1 (U-07 da fatia 1) | gravador recusa motivo vazio |
| Conclusão | ver a frente na fila e a tese gravada | satisfação | — | "a tese ficou gravada; não pergunto de novo" (U-06) | gravador recusa tese fora do molde com causa e conserto (U-04) |
| Follow-up | revisão semanal | — | tese esquecida | o `lista` diz que falta a tese, ou qual resposta ficou "não sei" (U-08) | — |

---

## UX/CX Findings

| ID | Prioridade | Achado | Recomendação |
|---|---|---|---|
| U-01 | MUST | A 1ª inclusão sobe de 7–8 para 10–11 perguntas. Sem aviso, o aluno não sabe que as 3 primeiras são uma vez só, nem que pode adiar; viola "se tem que explicar, está errado". | Antes da 1ª pergunta da tese, uma frase: "Antes da conta, 3 perguntas sobre o aplicativo. É uma vez só: depois, as frentes novas vão direto para a conta. Se preferir, responda 'depois' e eu pergunto na revisão semanal." A contagem total da inclusão diz "3 sobre o aplicativo (uma vez), 5 até o veredito". |
| U-02 | MUST | "Como o escritório quer ser conhecido?" é abstrata; sem exemplo vira "um bom escritório", que nada contradiz. | Cada pergunta com um exemplo de escritório e "pergunta N de 3": (1) "Que problema este aplicativo resolve, e para quem? Diga o tipo de cliente ou de equipe, não nomes (ex.: o fechamento atrasa para os clientes do Simples, porque a conciliação é manual)." (2) "O que muda para a equipe ou para o cliente quando ele estiver funcionando? (ex.: o cliente recebe o fechamento até o dia 5; a equipe para de digitar extrato)." (3) "Como o escritório quer ser conhecido? (ex.: o escritório que responde no mesmo dia e explica os números em português claro)." |
| U-03 | MUST | O alerta concorre com o bloco da conta; sem hierarquia, o aluno não sabe se a frente entrou, saiu ou deu erro. | O veredito com teto continua na 1ª linha, em negrito, com a origem: "**⏸️ Estacionar** (pela tese; sem ela, ✅ fazer agora)." Logo abaixo: "⚠️ Contradiz a tese: "<trecho>" — <porquê>." Depois os números da fatia 1 e, por último, "A decisão é sua: seguir com a frente pede o motivo em uma frase." Um símbolo por significado, sempre com palavra. |
| U-04 | MUST | Recusas novas (trecho que não está na tese, tese fora do molde, valor com quebra de linha, nome de aplicativo repetido) precisam de causa e conserto, como o U-09 da fatia 1. | Duas linhas: 🛑 a causa em palavras, → o conserto. Ex.: "🛑 O trecho citado não está na tese ("atendimento só por WhatsApp")." / "→ copie a frase da tese palavra por palavra (bash sdd/bin/carteira.sh tese mostra a tese) ou tire o alerta." |
| U-05 | SHOULD | "Depois" no meio das 3 perguntas joga fora o que o aluno já respondeu (lente L3). | O que foi respondido fica; o que falta vira "nao sei" e aparece no resumo antes do OK. "Depois" logo na 1ª pergunta ⇒ nada é gravado e a frente segue só com a conta. |
| U-06 | SHOULD | O aluno não sabe se a tese foi gravada nem se vai ouvir as perguntas de novo. | No resumo antes do OK: as 3 respostas, o aviso de repositório público (uma vez, junto do aviso dos reais) e "Fica em sdd/TESE.md; não sai no quadro publicado e não pergunto de novo." |
| U-07 | SHOULD | O "não sei" numa resposta pode parecer reprovação. | Aceito sem comentário; o `lista` diz qual resposta falta, nunca "tese inválida". |
| U-08 | SHOULD | Sem a tese, a revisão semanal não lembra; com "depois", a pergunta some. | 1ª linha do `carteira.sh lista`: "📝 Falta a tese do projeto (3 perguntas sobre o aplicativo, uma vez só)." Com "nao sei": "📝 Tese do projeto: falta <qual> em <aplicativo>." Com a tese completa, a linha "Tese do projeto: gravada." |
| U-09 | COULD | O aluno pode querer reler a tese. | `carteira.sh tese` mostra as respostas; a skill oferece mostrar quando o alerta aparece. |
| U-10 | WONT | Nota de alinhamento com a tese (0 a 10) a cada frente. | Fora do escopo (DEFINE): a tese muda o veredito por regra, nunca por nota; o aluno inventaria o número. |

---

## North Star Checks (Premium + Self-Evident)

### Premium (padrão de qualidade percebida)

- Símbolos da fatia 1 mantidos; dois novos, sempre com palavra: ⚠️ "Contradiz a tese" e 📝 "Falta a tese".
- O trecho citado entre aspas, exatamente como está na tese: o aluno reconhece as próprias palavras.
- Erro com causa e conserto (U-04).

### Self-Evident / Zero-Explanation

- Teste do estranho: um contador lê "⏸️ Estacionar (pela tese; sem ela, ✅ fazer agora)" e entende que a conta fecha
  mas a frente bate na tese? Sim, porque a linha seguinte cita a frase dele.
- Teste do suporte: a pergunta previsível é "por que estacionar, se se paga em 3 meses?". A resposta está na tela: a
  origem do veredito na 1ª linha e o trecho citado na 2ª.

---

## Gamification Strategy

N.A. — a tese é respondida uma vez; nenhum número a premiar. As horas poupadas da fatia 1 continuam no `lista`.

---

## 60/30/10 Visual Strategy

N.A. — sem superfície visual: conversa e terminal.

---

## Surface Assignment

N.A. — sem superfície visual.

---

## Accessibility and Responsiveness

N.A. — sem superfície visual (terminal e conversa); significado nunca só por símbolo: todo símbolo vem com palavra.

---

## Lentes cognitivas

| Lente | Status | Evidência |
|---|---|---|
| L2 Escolhas por passo | OK | uma pergunta por vez, com "depois" e "não sei" |
| L3 Retomada | RECOMENDAÇÃO | U-05: o respondido não se perde no "depois" |
| L1, L4, L6, L7 | N.A. | sem tela |
| L5 Progresso real | OK | "pergunta N de 3" vem do estado real |
| S Sinal de validação real | OK | quantas frentes de alunos receberam o alerta e quantas o aluno contrariou (lido nas contas, `tese_trecho` e `motivo`) |

---

## Interaction Requirements

- A tese é pedida pela saída do `carteira.sh tese` (10 = falta), nunca pela memória do agente.
- Uma pergunta por vez, "pergunta N de 3", sempre com "não sei" e "depois".
- O alerta só com o trecho copiado da tese, palavra por palavra; sem trecho, sem alerta.
- Nenhuma gravação sem o OK de sempre da fila; a tese só muda quando o aluno pede.

---

## Required States

| State | Required UX |
|-------|-------------|
| Loading | N.A. — leitura instantânea |
| Empty | Sem tese: "📝 Falta a tese do projeto" (U-08); na inclusão, U-01 |
| Error | U-04: causa e conserto, sem gravar nada |
| Success | "A tese ficou gravada em sdd/TESE.md" no resumo do envio (U-06) |
| Partial Data | resposta "nao sei" numa das 3 (U-07, U-08) |
| Permission Denied | N.A. |
| Disabled | Frente obrigatória: a tese não se aplica, sem alerta |

---

## Content and Copy Guidance

| Surface | Guidance |
|---------|----------|
| Primary CTA | O veredito como verbo (fatia 1); "depois" como saída explícita da tese |
| Helper Text | Exemplo de escritório em cada pergunta (U-02) |
| Error Copy | U-04 |
| Confirmation | U-06 |
| Empty State | U-08 |

---

## Handoff para o Design

1. A 1ª pergunta da inclusão é a situação da tese (`carteira.sh tese`); a frase do U-01 antes da 1ª pergunta.
2. Textos das 3 perguntas (U-02), na skill e em `references/como-falar.md`.
3. O bloco do resultado com teto (U-03): 1ª linha com a origem, 2ª o alerta, os números, "A decisão é sua".
4. As recusas novas do `carteira.sh` e do gravador no formato do U-04.
5. O "depois" parcial (U-05) e o resumo antes do OK (U-06).
6. A 1ª linha do `carteira.sh lista` (U-08).

## Como medir depois

- Sinal S: nas contas gravadas, quantas trazem `tese_trecho` e, dessas, quantas têm escolha diferente do veredito
  (o aluno discordou do alerta). Muitas discordâncias ⇒ o agente alerta demais.

## Acceptance notes

- Herdadas: nenhuma (sem tela).

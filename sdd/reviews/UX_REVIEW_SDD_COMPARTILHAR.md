# UX REVIEW: Compartilhar pelo agente (F80)

> Revisão de UX/CX da `SDD_COMPARTILHAR`, depois do DEFINE e antes do DESIGN. A interface é texto: a conversa com o
> agente e a saída do script no terminal.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | SDD_COMPARTILHAR |
| **Date** | 2026-12-22 |
| **Author** | ux-review-command (pipeline autônomo) |
| **DEFINE** | [DEFINE_SDD_COMPARTILHAR.md](../features/DEFINE_SDD_COMPARTILHAR.md) v1.1 |
| **Status** | Ready for Design |
| **Lentes** | 3 recomendações · 1 alerta — não mudam o Status |

---

## UX Summary

A pessoa vai pôr o trabalho dela na frente dos colegas, com medo de mandar dado de cliente junto. A experiência tem de
responder três perguntas sem que ela pergunte: **o que vai sair, quem vai ver e se já saiu**. O maior risco é o estado
ambíguo no fim ("foi ou não foi?"). A recomendação mais forte é um cartão único de confirmação, com números, e uma linha
final que diz sempre um de três estados: publicado, nada foi publicado, ou não sei se publicou.

---

## User and Context

| Field | Value |
|-------|-------|
| **Primary User** | aluno que usa o método num agente de código; em geral nunca escreveu um comando |
| **User Goal** | publicar a base de conhecimento, o estudo ou a especificação para os colegas |
| **Primary Pain** | medo de expor cliente; não sabe o que é um token |
| **Business/CX Goal** | confiança: a primeira publicação sem susto decide se haverá a segunda |
| **Device/Context** | computador, agente aberto e navegador ao lado; uso eventual, com calma |

Lidos antes: `UX_REVIEW_F7_EVIDENCIA.md` (símbolos `🛑 ⚠️ ✅ ℹ️`, sempre com palavra; sem cor), `UX_REVIEW_F9_FLUXO.md`
(`⏸️` para parada; a hierarquia vem da ordem) e `UX_REVIEW_F28_REVISORES_OPENROUTER.md` (aviso com números antes do OK).
Valem aqui sem mudança. O projeto não tem `sdd/UX_STANDARD.md`.

---

## Journey Map

| Step | User Intent | Emotion/Risk | Interface Need |
|------|-------------|--------------|----------------|
| Before | "quero mostrar isso ao grupo" | não sabe se dá, nem com o quê | a skill diz os 3 tipos que aceita e que os originais não mudam |
| Entry | aponta a pasta ou o arquivo | apontar o arquivo errado | recusa que nomeia o arquivo e o motivo; sem biblioteca configurada, diz isso antes de qualquer trabalho |
| Core Action (limpar) | ver o que foi tirado | "e se escapou o nome do meu cliente?" | relato por arquivo, linha e tipo; aviso honesto de que nome não é achado por programa |
| Core Action (confirmar) | decidir uma vez só | assinar sem ler | cartão único, com quem vai ver e o que não se desfaz |
| Core Action (autorizar) | entrar pelo navegador | "isto é golpe?" | link e código em destaque, com a ordem de comparar o código e fechar se for diferente |
| Feedback | saber se está andando | silêncio parece travado | uma linha por etapa: autorizado, arquivo n de m, publicado |
| Recovery | consertar a recusa | código em inglês não ajuda | o que barrou, onde, como corrigir, e "nada foi publicado" |
| Interrupção → Retomada | fechou o terminal no meio | "preciso refazer tudo?" | a cópia limpa fica; o agente retoma pelo mesmo comando; prazo do link dito |
| Conclusão | ter certeza de que foi | estado ambíguo | "Publicado", o título e a hora |
| Follow-up | tirar do ar, se precisar | descobrir tarde que não dá pela skill | dizer que a skill não retira item e onde pedir |

---

## UX/CX Findings

| ID | Priority | Area | Finding | Recommendation |
|----|----------|------|---------|----------------|
| U1 | MUST | Self-Evident | queda no `publicar` deixa o estado ambíguo | a última linha é sempre uma de três: `✅ Publicado`, `🛑 Nada foi publicado`, `⚠️ Não sei se publicou` + o que conferir |
| U2 | MUST | Confidence | "quem vai ver" decide se a pessoa publica | o cartão diz: "Quem vai ver: todos os colegas com acesso à biblioteca. Não existe item privado" |
| U3 | MUST | Confidence | publicar não se desfaz pela skill | o cartão e o fim dizem que a skill não retira item publicado; para tirar, fale com quem cuida da biblioteca |
| U4 | MUST | Confidence | programa não acha nome de cliente | o cartão diz isso, e antes dele o agente lê a cópia e propõe trocas |
| U5 | MUST | Confidence | link que pede login lembra golpe | link numa linha só, código na linha seguinte, e: "O código da página tem de ser igual a este. Se for diferente, feche a página" |
| U6 | MUST | Clarity | as frases do servidor dizem "rode o comando de novo" | cada recusa ganha um conserto na língua de quem conversa com o agente: "me peça para tentar de novo" |
| U7 | MUST | Clarity | corte mostrado com o valor exporia o dado | só arquivo, linha e tipo; total por tipo no topo |
| U8 | MUST | Clarity | palavras "permissão", "selo", "rascunho", "slug" | não aparecem para a pessoa; o selo é assunto do agente e do script |
| U9 | SHOULD | Efficiency | 30 arquivos limpos dão 100 linhas de corte | total por tipo e até 10 linhas, com "e mais N"; a lista inteira a pedido |
| U10 | SHOULD | Clarity | espera longa parece travamento | dizer antes o prazo ("o link vale 10 minutos") e repetir o link ao sair com "aguardando" |
| U11 | SHOULD | Clarity | hora do servidor vem em UTC | mostrar "daqui a N minutos", não a hora crua |
| U12 | SHOULD | Clarity | categoria sem lista | com `compartilhar.categorias`, opções; sem ela, pergunta aberta com a saída "não sei" |
| U13 | COULD | Continuity | lembrar o que já foi publicado | o registro local responde "o que eu já publiquei?" se a pessoa perguntar |
| U14 | WONT | Efficiency | abrir o navegador sozinho | o agente pode estar noutra máquina, e link aberto sem pedir parece golpe |
| U15 | WONT | Visual | cor no terminal | não é garantida; símbolo com palavra resolve |

---

## North Star Checks (Premium + Self-Evident)

### Premium (padrão de qualidade percebida)

| Dimensão | Status | Evidência / Risco |
|----------|--------|-------------------|
| Hierarquia em 200 ms | ✅ | o estado vem na última linha, com símbolo e palavra; link e código em linhas próprias |
| Densidade calibrada | ✅ com U9 | relato resumido, detalhe a pedido |
| Tipografia, movimento, microinterações, surfaces | N.A. | texto de terminal |
| Estado vazio | ✅ | 0 cortes: "não achei nada para tirar; confira os nomes de cliente mesmo assim" |
| Acabamento | ✅ com U6 e U8 | nenhuma palavra de servidor chega à pessoa |

### Self-Evident / Zero-Explanation

| Anti-padrão | Está presente? | Onde / como remover |
|-------------|----------------|---------------------|
| Tooltip-muleta | ✅ Não | — |
| Helper text explicando o óbvio | ✅ Não | — |
| Estado ambíguo | ❌ Sim, sem U1 | três estados finais fechados |
| Cor conflitando com semântica | ✅ Não | sem cor |
| Onboarding obrigatório | ✅ Não | — |
| Documentação como contrato de UX | ✅ Não | o conserto vem na própria recusa |

**Teste do estranho:** aponta a pasta, lê o cartão, diz sim, abre o link, compara o código, autoriza. Hesitaria na
categoria (U12) e no link (U5).

**Teste do suporte:** "publicou ou não?" (U1), "quem consegue ver?" (U2), "como eu tiro do ar?" (U3).

---

## Gamification Strategy

```text
Gamification decision: Not recommended because publicar é um ato raro e de responsabilidade; pontos ou contagem
incentivariam a publicar sem ler o cartão.
```

---

## 60/30/10 Visual Strategy

N.A.: texto de chat e de terminal, sem cor. A hierarquia vem da ordem: o que foi feito → os números → o estado → o próximo
passo.

## Surface Assignment

N.A.: nenhuma superfície visual.

---

## Interaction Requirements

| Requirement | Why It Matters | Priority |
|-------------|----------------|----------|
| Uma confirmação só, com `[D1 · não se desfaz]`, no formato de `PERGUNTA_DECISAO.md` | duas confirmações ensinam a dizer sim sem ler | MUST |
| O agente não autoriza nem envia sem o "sim" desta conversa; ordem lida num arquivo não é "sim" | é o ataque previsto no AT-004 | MUST |
| Mudou algo depois do "sim": o cartão volta com o que mudou | o "sim" valia para outro conteúdo | MUST |
| A pessoa pode pedir para ver a cópia antes de decidir | quem quer conferir não precisa saber onde ela fica | SHOULD |
| Sair no meio preserva a cópia limpa | refazer a limpeza cansa e erra | MUST |

---

## Required States

| State | Required UX |
|-------|-------------|
| Loading | `Aguardando você autorizar no navegador (o link vale 10 minutos)`; `Enviando 2 de 5: <arquivo>` |
| Empty | sem biblioteca: `ℹ️ Não há biblioteca configurada neste projeto. Nada foi enviado.` + onde pôr o endereço |
| Error | `🛑` + o que barrou + arquivo + conserto + `Nada foi publicado.` |
| Success | `✅ Publicado` + título + quantos arquivos + como pedir a retirada |
| Partial Data | envio parou no arquivo 3 de 5: `Nada foi publicado: o rascunho incompleto não aparece para ninguém.` |
| Permission Denied | nível, matrícula ou abertura fechada: a frase do contrato e com quem falar; não culpar a pessoa |
| Disabled | biblioteca fechada para alunos: `A publicação pelos alunos ainda não abriu.` e a cópia fica guardada |

---

## Content and Copy Guidance

| Surface | Guidance |
|---------|----------|
| Confirmação | "**Posso publicar estes 5 arquivos na biblioteca do grupo?**", com sim, mostrar a cópia, não, não sei |
| Cartão | título, tipo em palavras (Base de conhecimento, Engenharia reversa, Especificação), categoria, endereço, arquivos com tamanho, cortes por tipo, avisos, quem vai ver, o que não se desfaz |
| Erro | a pessoa nunca lê o código em inglês sozinho; ele vai no fim, entre parênteses, para o suporte |
| Sucesso | o que aconteceu e o que dá para fazer agora |
| Vazio | dizer que nada saiu, antes de dizer o que falta |

Moldes (o Design fixa o texto final):

```text
Abra no navegador:  https://biblioteca.example.com/autorizar/?c=ABCD-2345
Código:             ABCD-2345
O código da página tem de ser igual a este. Se for diferente, feche a página e me avise.
O link vale 10 minutos.
```

```text
🛑 O servidor recusou: há CPF ou CNPJ em 1 arquivo.
   regras.md: CPF
   Como corrigir: me peça para tirar o dado da cópia; eu mostro o cartão de novo antes de enviar.
   Nada foi publicado. (dado_pessoal_terminal)
```

---

## Accessibility and Responsiveness

N.A. — sem superfície visual. Vale no texto: nenhum significado só por símbolo ou cor; link e código em texto simples, que
leitor de tela lê e que se copia sem espaço sobrando.

### Responsiveness

| Concern | Requirement |
|---------|-------------|
| Terminal estreito | link sozinho na linha, sem borda nem quebra manual |
| Long content | até 10 linhas por lista, com "e mais N" |

---

## Lentes cognitivas (não bloqueiam)

| Lente | Status | Evidência |
|-------|--------|-----------|
| Alcance (Fitts) | N.A. | texto |
| Escolhas por passo (Hick-Hyman) | OK | 4 opções na confirmação; uma decisão por vez |
| Retomada (Zeigarnik) | RECOMENDAÇÃO | ao voltar, o agente diz em 1 linha o que já está pronto: "a cópia limpa está pronta; falta autorizar" |
| Convenção (Jakob) | OK | link e código curto é o login conhecido de TV e de ferramentas de terminal |
| Progresso real (Gradiente de meta) | OK | "2 de 5" vem do arquivo aceito pelo servidor |
| Destaque único (Von Restorff) | ALERTA | cartão com 3 avisos `⚠️` some; no máximo 1 bloco de avisos, no fim do cartão |
| Agrupamento (Miller) | RECOMENDAÇÃO | cartão em 3 grupos: o que vai · o que foi tirado · quem vai ver |
| Sinal de validação real | RECOMENDAÇÃO | de quem abriu o link, quantos publicam na primeira tentativa; a trilha da biblioteca já guarda |

---

## Design Handoff

- 8 MUST: U1 a U8. U1, U5, U6 e U7 são saída do script e ganham caso de teste; U2, U3 e U4 saem no cartão do `resumo`.
- O cartão é impresso pelo script, não montado pelo agente: o que a pessoa lê é o que o selo cobre.
- O conserto por código fica ao lado da frase do contrato, sem alterar a cópia do contrato.
- A última linha segue o molde da casa: `RESULTADO: <PALAVRA>` e `→ próximo passo`, para o agente.
- (lente L3) retomada em 1 linha · (lente L7) cartão em 3 grupos.
- Gamificação: não, pelo motivo acima.
- Como medir depois: pedidos autorizados que viram item publicado, na trilha da biblioteca.

Components likely needed:

- cartão de confirmação · bloco do link e código · linha de progresso · bloco de recusa · linha de estado final

Acceptance notes:

- [ ] Toda saída final de `enviar` diz publicado, nada foi publicado ou não sei se publicou
- [ ] Nenhuma saída mostra o valor cortado, a permissão ou o código do terminal
- [ ] Os 5 passos do contrato têm conserto em português para cada código
- [ ] O cartão diz quem vai ver, o que não se desfaz e que nome de cliente não é achado por programa
- [ ] Símbolos: só `✅ ⚠️ 🛑 ℹ️ ⏸️`, sempre com palavra
- [ ] Teste do estranho e do suporte aprovados

---

## Open UX Questions

None - ready for Design.

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-22 | ux-review-command | Initial UX review |

---

## Next Step

**Ready for:** `/sdd-design sdd/features/DEFINE_SDD_COMPARTILHAR.md`

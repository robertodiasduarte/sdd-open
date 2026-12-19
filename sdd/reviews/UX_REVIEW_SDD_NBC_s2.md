# UX REVIEW: Atualização periódica da base mãe das NBC — s2

> UX/CX review for `SDD_NBC_s2` after DEFINE and before DESIGN

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | SDD_NBC_s2 |
| **Date** | 2026-12-19 |
| **Author** | ux-review-command (sdd-ux-review 2.8.2) |
| **DEFINE** | [DEFINE_SDD_NBC_s2.md](../features/DEFINE_SDD_NBC_s2.md) |
| **Status** | Ready for Design |
| **Lentes** | 2 recomendações · 0 alertas. Não mudam o Status |

Lidos antes: `UX_REVIEW_SDD_NBC.md` (s1: veredito em palavra, `RESULTADO:` + `→`, símbolo sempre com palavra, sem cor,
uma pergunta por item, recusa com motivo, linha fixa de responsabilidade) e `UX_REVIEW_F9_FLUXO.md`. O que já foi
decidido ali vale aqui. A U11 da s1 (aviso de semente que mandava à `/sdd-kb`) é substituída pela U5 abaixo.

---

## UX Summary

A interface é texto, em 7 superfícies:
- (1) **o aviso mensal** (issue no GitHub), lido pelo Roberto;
- (2) **a saída do `nbc_cfc.py`**, lida pelo Roberto ou pelo agente dele;
- (3) **a linha de semente nova** no começo da revisão das NBC, lida pelo aluno;
- (4) **a ficha da regra**, uma por vez, com a pergunta trazer · recusar · adiar;
- (5) **o registro `sdd/NBC_SEMENTE.md`**, a trilha das decisões do aluno;
- (6) **a triagem "fora da jurisdição"** com o trecho do DEFINE;
- (7) **a parada da fronteira** quando a pasta da skill muda.

---

## User and Context

| Quem | Contexto | O que precisa entender sem ajuda |
|---|---|---|
| Roberto (autor, contador) | Recebe a notificação do GitHub no celular ou no e-mail, 1 vez por mês no máximo | O que mudou, em que norma, que bases e regras isso toca, e qual frase pedir ao agente |
| Aluno contador | No meio de uma revisão das NBC do DEFINE dele, no Claude Code ou no Codex | Que há regras novas, que a base dele não mudou, e o que acontece em cada escolha |

---

## Journey Map

| Passo | Intenção | Risco | O sistema confirma | Se falha |
|---|---|---|---|---|
| Antes | O CFC publica revisão | Ninguém percebe | — | — |
| Entrada | Roberto abre o aviso do mês | Aviso com jargão de script | Título com o número de cada bloco | — |
| Ação central | Roberto pede "atualize as NBC a partir do aviso 2027-01" | Não saber o que pedir | Frase pronta no fim do aviso | — |
| Feedback | Mudou · é nova · não conferida | "Não conferida" lido como "mudou" | Bloco separado, com motivo em palavras | Site fora: o mesmo aviso é atualizado no mês seguinte |
| Follow-up (aluno) | Atualiza o pacote e roda a revisão | Achar que a base dele foi trocada | "a sua base não foi alterada" na 1ª linha | — |
| Ação central (aluno) | Ver e decidir regra a regra | Perder uma edição própria | Aviso "você mudou esta regra" antes da pergunta | Recusa sem motivo ⇒ só a pergunta do motivo de novo |
| Interrupção → Retomada | Para no meio das regras | Repetir pergunta já respondida | `NBC_SEMENTE.md` gravado a cada decisão | Já decidida ⇒ aviso com a data, nada gravado |
| Conclusão | — | — | `✅ 3 trazidas · 1 recusada · 1 adiada` | — |

---

## UX/CX Findings

| # | Severidade | Achado | Evidência | Recomendação |
|---|---|---|---|---|
| U1 | MUST | O título do aviso precisa dizer se vale abrir | Teste do suporte ("o que é isso no meu GitHub?") | Título: `NBC: conferência de 2027-01 — 2 mudaram · 1 nova · 3 não conferidas` (bloco com zero sai do título) |
| U2 | MUST | Item do aviso só com id de catálogo não diz o que fazer | Princípio 2 | Cada item: id · documento (como no catálogo) · bases e regras que o citam (até 10, "e mais N") · endereço. "É nova": código como o CFC escreve e, quando casa, `revisão de NBCTG16R2 (citada por nbc-ativos)` |
| U3 | MUST | "Não conferida" confundida com mudança | AT-003 | Bloco próprio, por último, com motivo em palavras fixas: `o site respondeu "serviço indisponível"` · `passou de 30 s` · `arquivo acima de 30 MB` · `origem sem arquivo estável (LegisWeb, CPC, pasta local)` · `a lista não trouxe nenhum código` |
| U4 | MUST | Sem a frase de pedido, o aviso para no "e agora?" | Teste do estranho | Fim do aviso: `Para atualizar: peça ao agente "atualize as NBC a partir do aviso 2027-01". O robô só lê o CFC; nada foi gravado na base.` |
| U5 | MUST | O aluno precisa saber, na 1ª linha, que nada foi trocado | Landmine da s1; AT-006 | No começo da revisão, 1 linha sem pergunta: `ℹ️ a versão 1.1.0 da skill traz 3 regras novas e 2 mudadas (Ativos: 2 · Receitas e passivos: 3); a sua base não foi alterada.` A oferta de ver vem no fim da revisão, depois das decisões dos achados, para não atrasar a revisão |
| U6 | MUST | Mostrar frontmatter ou diff cru ao aluno | Princípio 2; vocabulário do contador | Ficha: `regra 2 de 5 · Ativos · TG06-49-JUROS-2027 — <título>` · `Norma: <documento · localizador>` · `Vale: de 01/01/2027, sem data final` · **Hoje a sua base diz** (seção "O que a regra diz", ou "não tem esta regra") · **A versão nova diz** (mesma seção). Data em DD/MM/AAAA |
| U7 | MUST | Trazer por cima de edição do aluno sem aviso | G04; AT-006 | Antes da pergunta: `⚠️ você mudou esta regra na sua base. Trazer troca o seu texto; ele fica guardado em sdd/NBC_SEMENTE.md.` Nesse caso a recomendada é **adiar** (comparar com calma); sem edição, **trazer** |
| U8 | MUST | Par antigo × novo decidido separado gera duas regras na mesma data | G11; AT-007 | Regra com `substitui`: uma ficha só — `esta regra substitui <id> a partir de <data>; trazer traz as duas (a antiga ganha data final em <véspera>)` |
| U9 | MUST | Recusa sem motivo barrada sem aviso irrita | U6 da s1; AT-008 | Opção já diz `recusar — com o motivo; ele fica em sdd/NBC_SEMENTE.md`; "recusar" sem motivo ⇒ só a pergunta do motivo |
| U10 | MUST | "Fora da jurisdição" sem prova | AT-009 | Mensagem: `Revisão NBC: fora da jurisdição — o sistema é de <país>; o DEFINE diz: "<trecho>". As bases são das NBC brasileiras.` Reprovação do `conferir`: `fora da jurisdição sem o trecho do DEFINE que nomeia o país; achei termos contábeis: <termos>` + `→ revise o DEFINE ou cite o trecho na linha Jurisdição` |
| U11 | MUST | Parada da fronteira sem dizer que a skill foi mexida | AT-010 | `🛑 a revisão mexeu na própria skill (<pasta>): <arquivos>. Nada foi apagado; a revisão foi descartada. Reinstale a skill antes de revisar de novo.` |
| U12 | SHOULD | Repetir decisão: mensagem de erro assusta | AT-012 | `ℹ️ esta versão de <id> já foi decidida em <DD/MM/AAAA> (<decisão>); nada foi gravado.` Saída 0, não erro |
| U13 | SHOULD | `NBC_SEMENTE.md` ilegível depois de 1 ano | Teste do estranho | Cabeçalho com o que é o arquivo; 1 linha por decisão em tabela (quando UTC · regra · base · decisão · quem · motivo · sha antes → depois); texto que saiu em bloco abaixo, com o título da regra |
| U14 | SHOULD | Saída do `nbc_cfc.py` | U8 da s1 | `RESULTADO: AVISO` / `RESULTADO: NADA A AVISAR` / `RESULTADO: VIGENCIAS OK` + `→ <conserto>`; contagem por bloco numa linha |
| U15 | COULD | Fechar o aviso do mês depois da atualização | Continuidade | A atualização pedida comenta no aviso "atualizado em <data>: <regras>"; fechar fica com o Roberto |
| U16 | WONT | Notificação por e-mail/WhatsApp; selo "base atualizada" | Gamificação; YAGNI do Brainstorm | Dispensados: o GitHub já notifica; selo vira argumento de conformidade |

---

## North Star Checks (Premium + Self-Evident)

| Check | Status | Note |
|---|---|---|
| Hierarquia em 200 ms | OK com U1, U5 | Números no título; "a sua base não foi alterada" na 1ª linha |
| Estado ambíguo | MUST U3, U7, U12 | "Não conferida", "você mudou", "já decidida" ditos no lugar |
| Erro com causa e conserto | MUST U9, U10, U11 | Motivo em palavras + `→` |
| Um símbolo por significado | OK | `✅ ⚠️ 🛑 ℹ️`, sempre com palavra |
| Teste do estranho | OK com U2, U4, U6 | Aviso e ficha se explicam sem a conversa |
| Teste do suporte | OK com U3, U5, U8 | "o site caiu ou mudou?", "minha base mudou?", "por que duas regras?" respondidos |

---

## Gamification Strategy

Dispensada (U16).

---

## 60/30/10 Visual Strategy

N.A.: issue em Markdown, terminal e chat, sem cor. A hierarquia vem da ordem dos blocos (mudou → nova → não
conferida) e dos títulos.

---

## Surface Assignment

| Surface | Quem lê | Papel |
|---|---|---|
| Aviso mensal | Roberto | O que mudou no CFC e a frase para atualizar |
| Saída do `nbc_cfc.py` | Roberto, agente, workflow | Exit + `RESULTADO:` + `→` |
| Linha de semente nova | aluno | Há regras novas; a base dele não mudou |
| Ficha da regra + pergunta | aluno | Antes, depois, norma, vigência; trazer · recusar · adiar |
| `sdd/NBC_SEMENTE.md` | aluno, auditor | Trilha de cada decisão |
| Triagem fora da jurisdição | aluno | Com o trecho do DEFINE |
| Parada da fronteira | aluno, via agente | A skill foi mexida; revisão descartada |

---

## Interaction Requirements

- Uma ficha por regra, na ordem: base, depois id; nunca "trazer todas" (mesma regra da s1 para os achados).
- Cada decisão é gravada na hora em `NBC_SEMENTE.md`, para a retomada mostrar só as pendentes.
- A oferta de ver as regras vem no fim da revisão das NBC, com 3 opções: **ver agora** · **na próxima revisão** · **não sei**.
- Adiada volta na próxima revisão; recusada não volta com o mesmo texto.

---

## Required States

| Estado | Superfície | O que aparece |
|---|---|---|
| Nada mudou | aviso | nenhum aviso; workflow verde |
| Com mudança | aviso | U1–U4 |
| Site fora do ar | aviso | só o bloco "não conferida" (U3) |
| Aviso do mês já aberto | aviso | o mesmo é atualizado; sem duplicata |
| Semente igual à base | revisão | nada |
| Semente nova | revisão | U5; oferta no fim |
| Ficha | novidades | U6, U7, U8 |
| Decidida agora | decidir | `✅ TG06-49-JUROS-2027 trazida para nbc-ativos; log e índice anotados.` |
| Já decidida | decidir | U12 |
| Erro de entrada | decidir | causa + `→`; nada gravado |
| Parcial | retomada | `↻ 2 de 5 regras já decididas; faltam 3.` |

---

## Content and Copy Guidance

- Vocabulário do contador: norma, revisão, vigência, "vale de … até …"; nunca "SHA", "frontmatter", "exit" na fala ao aluno. No aviso ao Roberto, "impressão digital (SHA-256)" na primeira vez.
- CTA com verbo: "Trazer para a minha base", "Recusar (com o motivo)", "Adiar".
- Datas ao aluno em DD/MM/AAAA; no registro, UTC `AAAA-MM-DDTHH:MMZ`.
- Linha fixa no fim da ficha: `A skill recomenda; o contador decide e responde.`

---

## Accessibility and Responsiveness

N.A. — sem superfície visual: texto em chat, terminal, Markdown e issue; significado nunca só por cor.

### Responsiveness

N.A. — texto; o aviso é lido no celular, então itens em lista curta, sem tabela larga.

---

## Lentes cognitivas (não bloqueiam)

| Lente | Status | Evidência |
|---|---|---|
| L1, L4, L6 | N.A. | Sem tela |
| L2 Escolhas por passo | OK | 3 opções + "não sei" por regra |
| L3 Retomada | RECOMENDAÇÃO | A retomada mostra só as pendentes (Required States, Parcial) |
| L5 Progresso real | RECOMENDAÇÃO | "regra 2 de 5" na ficha, contado da lista do `novidades` |
| L7 Agrupamento | OK | Aviso em 3 blocos; fichas por base |
| S Sinal de validação | — | Avisos abertos por ano × atualizações feitas; regras trazidas × recusadas pelos alunos (quando houver relato) |

---

## Design Handoff

- **Aviso:** o `nbc_cfc.py conferir --aviso` gera o corpo (U1–U4) e o título; o workflow só procura a issue do mês pelo título e cria ou edita.
- **Ficha e pergunta:** a saída do `novidades` traz os campos da U6–U8 por regra; a skill monta a ficha e a pergunta no formato do `PERGUNTA_DECISAO.md`, marca `[D2 · muda o produto]`.
- **Registro:** template `assets/NBC_SEMENTE_TEMPLATE.md` (U13).
- **Mensagens fixas:** as de Required States e U5, U10, U11, U12.
- **Como medir depois (S):** avisos abertos por ano e quanto tempo até a atualização.
- **Notas de aceite:** os testes conferem as âncoras (título, blocos, campos da ficha), não frases inteiras.

---

## Open UX Questions

Nenhuma.

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-19 | ux-review-command | Primeira versão |

---

## Next Step

**Ready for:** `/sdd-design sdd/features/DEFINE_SDD_NBC_s2.md`

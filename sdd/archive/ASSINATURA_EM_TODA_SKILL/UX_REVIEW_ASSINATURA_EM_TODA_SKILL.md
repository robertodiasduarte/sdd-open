# UX REVIEW: Assinatura e versão à vista em toda skill (F66)

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | ASSINATURA_EM_TODA_SKILL |
| **Date** | 2026-12-13 |
| **Author** | ux-review-agent (sessão autônoma) |
| **DEFINE** | `sdd/features/DEFINE_ASSINATURA_EM_TODA_SKILL.md` |
| **Status** | Ready for Design |

---

## UX Summary

A interface é texto: as linhas que o agente repete no começo de toda skill. O risco central é o ruído (uma linha que
aparece sempre deixa de ser lida) e a promessa falsa (a linha parecer prova de segurança). A revisão fixa o texto de
cada estado, mantém a F55 onde ela já decidiu e acrescenta o comando pronto em todo aviso.

---

## User and Context

| Aspect | Value |
|--------|-------|
| Quem | aluno que nunca usou terminal; o Roberto, como mentor |
| Onde | na resposta do agente, logo depois da linha da versão da skill e antes do Status |
| Quando | em toda chamada de skill, muitas vezes no meio da frente |
| O que já sabe | a 🔏 e a ⚠️ da F55, no começo da frente (guia do aluno) |

---

## Journey Map

| Passo | Intenção | Risco | O que o sistema confirma | Quando falha |
|---|---|---|---|---|
| Antes | chamar uma skill | nenhum | — | — |
| Entrada | ler a 1ª linha | ignorar por hábito | 1 linha curta no normal | — |
| Ação central | saber se está tudo certo | linha longa demais no normal | 🔏, versão, "em dia" | sem rede: "não deu para conferir agora" |
| Feedback | ver um aviso | não saber o que fazer | o comando pronto, numa linha | — |
| Recuperação | atualizar ou regenerar a cópia | colar comando que não funciona | caminho `~/sdd-open` só quando existe | sem clone: a Release e a pasta entre `< >` |
| Conclusão | o aviso some depois de resolver | aviso que não some | o aviso depende do estado, não de uma marca | — |

---

## UX/CX Findings

| Priority | Área | Achado | Recomendação |
|---|---|---|---|
| MUST | Eficiência | Três linhas em toda chamada viram ruído | estado normal = 1 linha de até 120 caracteres; aviso só com algo a fazer |
| MUST | Confiança | "conferida" sem lugar e data soa como selo (decisão da F55) | a linha curta mantém "Assinatura RDD conferida na instalação em 13/12/2026"; nenhuma palavra "segur*" nem "prova" |
| MUST | CLI | Aviso de atraso sem o comando obriga a procurar o guia | o comando inteiro na linha, colável, com `&&`; e o que o `upgrade` faz antes de gravar ("mostra o que muda e pergunta") |
| MUST | CLI | Fora de `~/sdd-open`, o comando colado falharia | mesma regra da F55: `<a pasta onde você baixou o SDD Open>`, que não dá para colar sem trocar |
| MUST | Self-Evident | "cópia de skill" é jargão | "A sdd-roadmap que o agente carregou é a v1.3.0, mas a deste projeto é a v1.7.1" |
| MUST | Self-Evident | Depois do `sync`, o agente continua com a cópia velha na memória | o aviso diz "e abra uma conversa nova com o agente" |
| SHOULD | Eficiência | A `sdd-new-session` (passo 6) e a `sdd-release` repetiriam o aviso de atraso que a abertura já deu | "se a abertura desta resposta já disse, não repita" |
| SHOULD | Confiança | Consulta desligada some em silêncio | a linha curta diz "aviso de versão desligado" |
| COULD | Self-Evident | Quantas versões de atraso | fora (YAGNI do BRAINSTORM): as duas versões já dizem |
| WONT | Gamificação | selo ou contador de dias em dia | sugeriria segurança que a linha não prova |

---

## North Star Checks (Premium + Self-Evident)

### Premium (padrão de qualidade percebida)

Um símbolo por significado, sempre com palavra: 🔏 tudo certo com a assinatura · ⚠️ algo a fazer. A versão e a data
vêm do registro, em formato fixo. Nada de saída crua de comando.

### Self-Evident / Zero-Explanation

Teste do suporte: "a linha diz desatualizado, o que eu faço?" — o comando está na própria linha. "Por que a skill
está diferente do vídeo?" — o aviso de cópia diz as duas versões e o conserto.

---

## Gamification Strategy

Gamification decision: Not recommended because um selo ou contador sugeriria que a skill é segura, o que a linha não prova.

---

## 60/30/10 Visual Strategy

N.A. — texto no terminal e na resposta do agente, sem superfície visual própria.

---

## Surface Assignment

N.A. — sem tela.

---

## Interaction Requirements

| Requirement | Reason | Priority |
|-------------|--------|----------|
| A skill repete as linhas do script como estão, logo depois da versão, sem comentar | reescrita pelo agente, a linha poderia prometer o que não deve | MUST |
| O script nunca pergunta e sai 0 mesmo com erro | a abertura não pode travar nenhuma skill | MUST |
| Sem resposta do repositório, a abertura não espera mais que a consulta (5 s) e não tenta de novo na mesma hora | o aluno sem internet não paga 5 s em toda skill | MUST |

---

## Required States

| State | Required Behavior |
|-------|-------------------|
| Conferida · em dia | `🔏 SDD Open v2.55.0 · Assinatura RDD conferida na instalação em 13/12/2026 · em dia` |
| Conferida · sem a linha da data (registro anterior à F55) | `🔏 SDD Open v2.55.0 · Assinatura RDD conferida · em dia` |
| Conferida · sem resposta do repositório | `… · versão nova: não deu para conferir agora` |
| Conferida · consulta desligada | `… · aviso de versão desligado` |
| Começo da frente (`--inicio`) e conferida | a 🔏 da F55, como hoje, com o comando verificar |
| Não conferida ou sem registro | a ⚠️ da F55, como hoje, em toda chamada |
| Atrasado | 2ª linha: `⚠️ SDD Open desatualizado: este projeto está na v2.47.2, e a última publicada é a v2.54.2. Para atualizar, na pasta do projeto: <comando>` |
| Cópia diferente da do projeto | linha: `⚠️ A sdd-roadmap que o agente carregou é a v1.3.0, mas a deste projeto é a v1.7.1. Para usar a do projeto: <conserto>` |
| Projeto sem `abertura.sh` | plano B: `versao-nova.sh`; só o exit 10 vira linha |
| Projeto sem nenhum dos dois scripts | nada |

---

## Content and Copy Guidance

- Datas `dd/mm/aaaa` na tela; versões sempre com `v`.
- Comando do atraso com clone: `git -C ~/sdd-open fetch && git -C ~/sdd-open checkout publicada && git -C ~/sdd-open pull && bash ~/sdd-open/bin/sdd-open.sh upgrade (ele mostra o que muda e pergunta antes de gravar)`.
- Sem clone: `baixe a v2.54.2 em https://github.com/robertodiasduarte/sdd-open/releases/tag/v2.54.2 e rode bash <a pasta onde você extraiu o SDD Open>/bin/sdd-open.sh upgrade (ele mostra o que muda e pergunta antes de gravar)`.
- Conserto da cópia: com uma cópia gerada do projeto na versão carregada, `bash ~/sdd-open/bin/sdd-open.sh sync e abra uma conversa nova com o agente`; senão, `peça /sdd-checar-ambiente: ela mostra onde está a outra cópia e como tirá-la`.
- Nenhum texto com "segur*", "garante" ou "prova".

---

## Accessibility and Responsiveness

N.A. — sem superfície visual; o significado nunca está só no símbolo (🔏 e ⚠️ vêm com palavra).

### Responsiveness

N.A. — texto.

---

## Lentes cognitivas (não bloqueiam)

| Lente | Status | Evidência |
|---|---|---|
| L2 Escolhas por passo | OK | cada aviso tem um conserto só |
| L6 Destaque único | OK | normal sem ⚠️; o ⚠️ só aparece com algo a fazer |
| L1, L3, L4, L5, L7 | N.A. | sem tela, sem formulário, sem progresso |
| S Sinal de validação real | RECOMENDAÇÃO | menos dúvidas de "skill diferente" nas mentorias depois da versão |

---

## Design Handoff

- Textos exatos em Required States e Content and Copy Guidance; o teste confere cada um.
- O estado normal tem 1 linha; o teste mede até 120 caracteres com a versão e a data reais.
- A instrução na skill: uma linha, igual em todas, só com nome, versão e `--inicio` variando.
- `sdd-new-session` passo 6 e `sdd-release`: não repetir o aviso de atraso que a abertura já deu.

---

## Open UX Questions

Nenhuma.

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-13 | ux-review-agent | Versão inicial |

---

## Next Step

**Ready for:** `/sdd-design sdd/features/DEFINE_ASSINATURA_EM_TODA_SKILL.md`

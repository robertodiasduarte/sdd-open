# UX REVIEW: Assinatura das skills publicadas (F51)

> UX/CX review for `ASSINATURA_SKILLS` after DEFINE and before DESIGN

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | ASSINATURA_SKILLS |
| **Date** | 2026-12-09 |
| **Author** | ux-review-command |
| **DEFINE** | [DEFINE_ASSINATURA_SKILLS.md](../features/DEFINE_ASSINATURA_SKILLS.md) |
| **Status** | Ready for Design |
| **Lentes** | 2 recomendações · 0 alertas — não mudam o Status |

---

## UX Summary

A interface desta frente é texto: a seção do README que ensina a conferir, a versão curta nas notas de cada Release e as mensagens do `upgrade` no terminal. O maior risco é o aluno que nunca usou terminal desistir no meio (não sabe em que pasta está, não baixou o atestado) ou ler uma reprovação falsa como "a skill está infectada" e mandar print ao suporte. A recomendação mais forte: o texto vira uma receita de 5 passos numerados, cada um com o comando e o que aparece na tela, com uma regra só para ler a resposta ("✓ Verification succeeded! = pode usar; qualquer outra = não use") e uma tabela que transforma cada falso alarme conhecido em uma ação.

---

## User and Context

| Field | Value |
|-------|-------|
| **Primary User** | Aluno do Starter: baixa o zip de uma skill para subir no Claude ou no ChatGPT; em geral nunca abriu um terminal |
| **User Goal** | Saber, sem perguntar a ninguém, se o zip que tem nas mãos é o que o autor publicou |
| **Primary Pain** | O `shasum` que o README ensina hoje não prova origem, e o aluno não sabe disso |
| **Business/CX Goal** | Confiança no material e zero chamado de suporte por falso alarme |
| **Device/Context** | Computador (Mac ou Windows), uma vez por skill baixada, sem pressa; o aluno do SDD Open no terminal, a cada `upgrade` |

Segundo usuário: o aluno do SDD Open, que não confere nada à mão — o `upgrade` confere e só fala quando há algo a fazer.

---

## Journey Map

| Step | User Intent | Emotion/Risk | Interface Need |
|------|-------------|--------------|----------------|
| Before | Baixou o zip pela página da Release, pelo link da plataforma ou de um colega | não sabe que dá para conferir | as notas da Release dizem, no topo, que a versão é assinada e como conferir |
| Entry | Lê a seção do README ou das notas | medo do terminal | passos numerados, cada um com o comando para copiar e o que aparece |
| Core Action | Instala o `gh`, baixa o atestado, entra na pasta, cola o comando | perde-se na pasta (`cd`); esquece o atestado | passo próprio para o atestado e para a pasta, com o comando de Mac e o de Windows |
| Feedback | Lê a saída do `gh`, em inglês e com várias linhas | não sabe qual linha importa; o aviso "A new release of gh is available" parece erro | uma regra só: procure `✓ Verification succeeded!`; o aviso de versão nova do `gh` é citado como inofensivo |
| Recovery | A conferência reprovou | pânico ("estou infectado?") ou desistência | tabela "reprovou e…" → o que fazer, com os 3 falsos alarmes e os 2 erros de preparo; só depois deles, "baixe de novo daqui" |
| Interrupção → Retomada | Fechou o terminal no meio | recomeça do zero | cada passo é independente e repetível; nada fica pela metade |
| Completion | Viu o ✓ | alívio, mas pode achar que "assinado = seguro" | a frase do limite: assinatura prova origem, não segurança |
| Follow-up | Instala a skill | — | nada muda no upload para o Claude ou o ChatGPT: o zip é o mesmo |

`upgrade` (aluno do SDD Open): Core Action = rodar o `upgrade` de sempre; Feedback = 1 linha da assinatura no plano; Recovery = linha de parada com causa e conserto; Completion = a linha `assinatura:` no registro.

---

## UX/CX Findings

| Priority | Area | Finding | Recommendation |
|----------|------|---------|----------------|
| MUST | Self-Evident | O rascunho diz "na pasta onde está o arquivo baixado", e quem nunca usou terminal não sabe chegar lá | passo próprio com `cd ~/Downloads` (Mac) e `cd $HOME\Downloads` (Windows) |
| MUST | Self-Evident | O comando sem login precisa do `atestado.sigstore.json` ao lado do zip; o rascunho não o cita | passo próprio: "baixe também o `atestado.sigstore.json` da mesma página e deixe-o na mesma pasta"; todo comando usa `--bundle atestado.sigstore.json` |
| MUST | Confiança | A mensagem de reprovação muda conforme o caso (`No attestations found`, `verifying with issuer "sigstore.dev"`, `is a directory`), e a saída do `gh` é longa e em inglês | regra única para ler: `✓ Verification succeeded!` = pode usar; qualquer outra resposta = não use; o texto nunca pede para interpretar a mensagem de erro |
| MUST | Confiança | "ninguém consegue refazê-la depois" promete mais do que o atestado prova (quem controla a conta do dono assina uma versão nova) | "ninguém consegue alterar o arquivo sem que a conferência acuse" |
| MUST | Recovery | Teste do suporte: o arquivo que virou pasta, o zip recompactado e o "Source code" reprovam e geram print "isso é vírus?" | tabela "reprovou e…" com os 3 falsos alarmes e os 2 erros de preparo (`gh` ausente, atestado ausente), cada um com a ação; "baixe de novo daqui" só no fim |
| MUST | Confiança | Prometer segurança seria falso | frase fixa do limite em todo texto: "ela não prova que a skill é segura nem que está certa" |
| MUST | CLI | O `upgrade` que para sem dizer o conserto vira chamado | 3 mensagens fixas (abaixo), com símbolo **e** palavra, causa **e** conserto; a parada diz "nada foi escrito no projeto" |
| SHOULD | Feedback | "A new release of gh is available" aparece depois do ✓ e parece erro | uma linha: "se aparecer um aviso de versão nova do `gh`, ignore: vale a linha ✓" |
| SHOULD | Eficiência | Nas notas, digitar o nome de cada zip é erro certo | as notas trazem 1 comando pronto por arquivo daquela versão (AT-009) |
| COULD | Eficiência | Quem já tem `gh` logado não precisa do atestado | não citar: 2 caminhos para a mesma coisa fazem o aluno escolher; o `--bundle` funciona logado ou não |
| WONT | Eficiência | Página web que confere pelo aluno | descartada no Define: o aluno teria de confiar na página |

---

## North Star Checks (Premium + Self-Evident)

### Premium (padrão de qualidade percebida)

| Dimensão | Status | Evidência / Risco |
|----------|--------|-------------------|
| Hierarquia visual em 200ms | ✅ | título com 🔏 e 3 blocos em negrito (O que é · Por que importa · Como conferir); o comando em bloco de código |
| Densidade calibrada (respira) | ✅ | 5 passos curtos; a tabela de falsos alarmes fica depois da regra de leitura |
| Tipografia com propósito (≤3 sizes/surface) | ✅ | Markdown: título, texto, código |
| Movimento curto (150-250ms ease-out) | N.A. | texto estático |
| Microinterações completas (hover/focus/active/disabled) | N.A. | sem controle |
| Surfaces do design system do projeto (quando houver) | N.A. | sem design system; Markdown do GitHub |
| Estados vazios como delight, não placeholder | N.A. | sem estado vazio |
| Acabamento "shipada", não "MVP a polir" | ✅ | comandos provados na seção 10 da investigação; o Build roda o comando do README de verdade (AT-007) |

CLI do `upgrade`: um símbolo por significado, sempre com palavra (✅ conferida · ⚠️ não conferida · 🛑 parou); erro com causa e conserto.

### Self-Evident / Zero-Explanation

| Anti-padrão | Está presente? | Onde / como remover |
|-------------|----------------|---------------------|
| Tooltip-muleta (affordance só funciona com tooltip) | ✅ Não | — |
| Helper text explicando o óbvio | ✅ Não | o "o que é" tem 2 frases e não explica criptografia |
| Estado ambíguo (foi salvo/enviado/pendente?) | ❌ Sim, no rascunho | a saída do `gh` tem 3 formas de reprovar; removido pela regra única de leitura |
| Cor conflitando com semântica (rascunho em verde, etc) | ✅ Não | ✅ só no sucesso; ⚠️ no não conferido (que segue); 🛑 na parada |
| Onboarding/tour obrigatório | ✅ Não | conferir é opcional e nunca bloqueia o download |
| Documentação como contrato de UX | ✅ Não | no `upgrade`, a conferência é automática; o README é só para quem baixa à mão |

**Teste do estranho:** com o texto final, alguém que nunca abriu um terminal: instala o `gh` (passo 1), baixa o atestado (passo 2), entra em Downloads (passo 3), cola o comando trocando o nome (passo 4) e procura o ✓ (passo 5). O ponto de hesitação que restava — trocar o nome do zip no comando — some nas notas da Release, que trazem o comando pronto por arquivo.

**Teste do suporte:** 5 prints prováveis, todos com resposta na tabela: pasta em vez de zip, zip recompactado, "Source code", `gh` não encontrado, atestado não encontrado. O 6º ("apareceu um aviso de versão nova") é a linha SHOULD.

---

## Gamification Strategy

```text
Gamification decision: Not recommended because conferir é uma checagem de 1 minuto, feita uma vez por arquivo; selo, progresso ou contagem fariam parecer obrigatório e dariam falsa sensação de segurança.
```

---

## 60/30/10 Visual Strategy

N.A. — a interface é Markdown renderizado pelo GitHub e texto de terminal; não há fundo, surface nem acento que este projeto controle.

---

## Surface Assignment

N.A. — sem surface visual própria (README e notas no GitHub; mensagens no terminal do aluno).

---

## Interaction Requirements

| Requirement | Why It Matters | Priority |
|-------------|----------------|----------|
| Um comando por passo, em bloco de código, com o que aparece na tela | o aluno copia sem editar e sabe se deu certo | MUST |
| Comando de Mac e de Windows lado a lado nos passos 1 e 3 | metade dos alunos usa Windows | MUST |
| Nas notas, 1 linha de comando pronta por arquivo daquela versão | elimina a troca de nome, a etapa que mais erra | MUST |
| O `upgrade` decide pelo código de saída do `gh`, nunca pelo texto | o `gh` não imprime nada quando a saída não é a tela | MUST |
| Gamificação | ver acima | WONT |

---

## Required States

| State | Required UX |
|-------|-------------|
| Loading | `upgrade`: antes do download, `… assinatura: conferindo o pacote v<X> (baixa 2 MB)`; README: nenhum (o `gh` responde em segundos) |
| Empty | N.A. |
| Error | Reprovou: README → tabela "reprovou e…"; `upgrade` → mensagem 🛑 abaixo, saída de reprovação, nada escrito |
| Success | README → "✓ Verification succeeded! — é o publicado aqui, sem alteração. Pode usar."; `upgrade` → linha ✅ e o plano de sempre |
| Partial Data | N.A. (o resultado é passa ou não passa) |
| Permission Denied | Não ocorre: o `--bundle` dispensa login; README não menciona login |
| Disabled | Não conferida: `upgrade` → linha ⚠️ com o motivo e o conserto; segue |

---

## Content and Copy Guidance

O texto abaixo é o **texto aprovado**. O Build o copia literalmente; o que muda por repositório está entre `<…>`. O AT-008 confere as peças.

### README do Starter (pt-BR) — seção nova, no lugar da seção do `shasum`

````markdown
## 🔏 Conferir a assinatura de uma skill

**O que é.** Toda versão publicada aqui sai com uma assinatura digital, como um lacre de fábrica. Ela é criada pelo próprio GitHub no momento da publicação, e ninguém consegue alterar o arquivo sem que a conferência acuse.

**Por que importa.** Uma skill é uma instrução que a sua IA obedece. Se alguém alterar o arquivo no caminho (num grupo, num e-mail, num site que copia o material), a sua IA passa a obedecer a outra pessoa. A conferência mostra, em 1 minuto, se o arquivo que você tem é exatamente o que foi publicado aqui.

**Como conferir.**

1. Instale o `gh`, o programa do GitHub para o terminal. É uma vez só e não precisa de conta no GitHub.
   - Mac: `brew install gh`
   - Windows: `winget install --id GitHub.cli -e` e, depois, feche e abra o terminal.
2. Na página da versão (Releases), baixe também o arquivo `atestado.sigstore.json` e deixe-o na mesma pasta do zip.
3. No terminal, entre na pasta dos downloads:
   - Mac: `cd ~/Downloads`
   - Windows: `cd $HOME\Downloads`
4. Cole o comando, com o nome do zip da sua skill no lugar de `sdd-define.zip`:
   ```
   gh attestation verify sdd-define.zip --repo robertodiasduarte/sdd-starter --bundle atestado.sigstore.json
   ```
5. Procure esta linha na resposta:
   - ✅ `✓ Verification succeeded!` — o arquivo é o publicado aqui, sem nenhuma alteração. Pode usar. Se aparecer também um aviso de versão nova do `gh`, ignore: vale a linha ✓.
   - ❌ qualquer outra resposta — não use este arquivo. Veja a tabela abaixo.

| Reprovou e… | O que fazer |
|---|---|
| o arquivo virou uma pasta (o Safari descompacta sozinho) | Baixe de novo com o botão direito → "Baixar arquivo vinculado" e confira o `.zip`, não a pasta. |
| você descompactou e compactou de novo | O zip novo é outro arquivo. Confira o zip original, baixado daqui. |
| o arquivo se chama "Source code" | Esse arquivo não é assinado. Baixe o `.zip` com o nome da skill. |
| a resposta diz que o `gh` não existe | Faça o passo 1 e abra o terminal de novo. |
| a resposta diz que não achou o `atestado.sigstore.json` | Faça o passo 2. |
| nenhum desses casos | Baixe o zip de novo desta página e confira outra vez. Se reprovar de novo, não use o arquivo e avise o autor. |

**Sem o `gh`?** No Mac, na pasta dos downloads, com o `SHA256SUMS.txt` da mesma versão: `shasum -a 256 -c SHA256SUMS.txt` — cada arquivo que você tem aparece com `OK`. Isso só mostra que o download não veio corrompido. Não prova quem publicou: quem troca o zip troca a lista junto.

**O que a assinatura não diz.** Ela prova que o arquivo é o que foi publicado aqui, sem alteração. Ela não prova que a skill é segura nem que está certa: para skill de outra pessoa, leia o conteúdo antes de instalar.
````

### READMEs do `sdd-open` (pt-BR e inglês)

A mesma seção, com 3 trocas:

- antes do passo 1, a frase: "Se você atualiza pelo `sdd-open.sh upgrade`, não precisa fazer nada: ele confere sozinho e só fala quando há algo errado. Os passos abaixo são para quem baixa o pacote à mão.";
- o arquivo é `sdd-open-v<X.Y.Z>.tar.gz` e o repositório `robertodiasduarte/sdd-open`;
- a linha do "Source code" diz: "o arquivo se chama "Source code (tar.gz)" | Esse arquivo não é assinado. Baixe o `sdd-open-v<X.Y.Z>.tar.gz`.", e a do Safari sai (o `.tar.gz` não é descompactado pelo navegador; fica a linha "virou uma pasta" com "confira o `.tar.gz`, não a pasta").

O README em inglês traduz o texto inteiro; os comandos e a linha `✓ Verification succeeded!` ficam iguais. O "Sem o `gh`?" do inglês cita o `shasum` igual.

### Notas da Release (geradas a cada publicação, acima das notas automáticas)

````markdown
### 🔏 Conferir esta versão

Baixe também o `atestado.sigstore.json` (abaixo) para a mesma pasta. Com o `gh` instalado, no terminal, nessa pasta, um comando por arquivo:

```
gh attestation verify <arquivo 1> --repo robertodiasduarte/<repo> --bundle atestado.sigstore.json
gh attestation verify <arquivo 2> --repo robertodiasduarte/<repo> --bundle atestado.sigstore.json
```

Resposta esperada: `✓ Verification succeeded!`. Qualquer outra: não use o arquivo.

Falsos alarmes: virou uma pasta (o navegador descompactou: baixe com o botão direito → "Baixar arquivo vinculado") · zip recompactado (confira o original baixado daqui) · "Source code" (não é assinado: baixe o arquivo com o nome da skill).

O que é a assinatura, por que importa e como instalar o `gh`: <link para a seção do README>.
````

Uma linha de comando por arquivo listado no `SHA256SUMS.txt` daquela versão, na mesma ordem; o `SHA256SUMS.txt` também é assinado (ele entra como sujeito do atestado), mas não ganha linha: o aluno não o usa. No `sdd-open`, a linha do Safari diz "virou uma pasta (confira o `.tar.gz`, não a pasta)".

### Mensagens do `upgrade`

| Caso | Mensagem (1 linha, mais a linha `→` quando há conserto) |
|---|---|
| Conferindo | `… assinatura: conferindo o pacote v<X> (baixa 2 MB da Release)` |
| Conferida | `✅ assinatura: o pacote v<X> é o publicado em github.com/robertodiasduarte/sdd-open, sem alteração` |
| Sem `gh` | `⚠️ assinatura: não conferida — o gh não está instalado; o upgrade segue.` / `→ para conferir nas próximas: brew install gh (Mac) ou winget install --id GitHub.cli -e (Windows)` |
| `gh` antigo | `⚠️ assinatura: não conferida — o gh instalado não tem a conferência por arquivo; o upgrade segue.` / `→ atualize: brew upgrade gh (Mac) ou winget upgrade --id GitHub.cli -e (Windows)` |
| Sem rede / download falhou | `⚠️ assinatura: não conferida — não consegui baixar o pacote da Release (sem internet?); o upgrade segue.` |
| Versão sem Release | `⚠️ assinatura: não conferida — a versão v<X>-<N>-g<sha> do clone não tem Release; o upgrade segue.` / `→ para conferir, use uma versão publicada: git -C <pasta> checkout v<X>` |
| Reprovou (assinatura) | `🛑 assinatura: o pacote baixado da Release v<X> não confere com a assinatura. Nada foi escrito no projeto.` / `→ tente de novo em alguns minutos; se repetir, não atualize e avise em github.com/robertodiasduarte/sdd-open/issues` |
| Reprovou (pasta difere) | `🛑 assinatura: <n> arquivo(s) da pasta <pasta> diferem do pacote publicado v<X> (<até 3 nomes>). Nada foi escrito no projeto.` / `→ se você não mexeu nessa pasta, não a use: baixe o pacote de novo em <URL da Release>. Se mexeu de propósito, desfaça: git -C <pasta> status mostra o que mudou.` |

Registro (`sdd/open-instalado.txt`): `assinatura: conferida` ou `assinatura: não conferida (<motivo curto>)`, com os motivos `sem gh`, `gh antigo`, `sem rede`, `versão sem Release`. No `--dry-run`, a linha de conferência aparece no plano e nada é gravado.

---

## Accessibility and Responsiveness

N.A. — sem superfície visual própria: o texto é Markdown renderizado pelo GitHub e mensagens de terminal. Os significados nunca dependem só de cor ou de símbolo: todo ✅ ⚠️ 🛑 ❌ vem com palavra.

### Responsiveness

| Concern | Requirement |
|---------|-------------|
| Mobile | o aluno lê no celular e confere no computador: o comando fica em bloco de código, que o GitHub rola na horizontal sem quebrar |
| Long content | notas com até 25 arquivos: 1 linha por arquivo, num bloco só |

---

## Lentes cognitivas (não bloqueiam)

| Lente | Status | Evidência |
|-------|--------|-----------|
| Escolhas por passo (Hick-Hyman) | RECOMENDAÇÃO | um caminho só (`--bundle`), sem "ou, se você está logado…"; Mac e Windows lado a lado é a única escolha |
| Convenção (Jakob) | OK | `gh attestation verify` é o comando que a documentação do GitHub ensina |
| Destaque único (Von Restorff) | RECOMENDAÇÃO | a linha `✓ Verification succeeded!` é o único destaque do passo 5 |
| Retomada (Zeigarnik) | OK | cada passo pode ser refeito sem efeito colateral |
| Alcance (Fitts), Progresso real, Agrupamento (Miller) | N.A. | texto sem controles, sem progresso, sem formulário |
| Sinal de validação real | OK | depois da entrega: chamados com "a conferência reprovou" cujo motivo não está na tabela (meta: 0 em 30 dias) |

---

## Design Handoff

Concrete requirements for `/design`:

- O texto da seção "Content and Copy Guidance" é literal: o Build o copia; mudança de redação volta para esta revisão.
- O gerador das notas recebe o `SHA256SUMS.txt`, o repositório e o link do README e escreve 1 linha de comando por arquivo, exceto o próprio `SHA256SUMS.txt`.
- O `upgrade` emite as 8 mensagens da tabela, decide pelo código de saída do `gh` e grava a linha `assinatura:`.
- O README do Starter perde a seção atual do `shasum`, que vira o "Sem o `gh`?".
- Gamificação: nenhuma (decisão acima).
- (lente L2) Um caminho só para conferir: `--bundle`.
- (lente L6) A linha ✓ é o único destaque do passo 5.
- Como medir depois: chamados com reprovação fora da tabela (meta 0 em 30 dias).

Components likely needed:

- Seção do README (Starter e `sdd-open`, pt-BR e inglês)
- Gerador das notas da Release
- Mensagens e linha de registro do `upgrade`

Acceptance notes:

- [ ] O comando do README do Starter, rodado de verdade, passa no zip original e reprova nos falsos alarmes (AT-007).
- [ ] As peças do texto estão nos 3 READMEs (AT-008) e nenhuma frase promete segurança.
- [ ] 60/30/10: N.A. (sem superfície visual).
- [ ] Gamificação: dispensada, com motivo.
- [ ] **Premium**: cada mensagem do `upgrade` tem símbolo e palavra, causa e conserto.
- [ ] **Self-Evident**: teste do estranho e do suporte aprovados com o texto final.

---

## Open UX Questions

None - ready for Design.

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-09 | ux-review-command | Revisão do rascunho da seção 8 da investigação com os fatos das provas da seção 10; texto aprovado |

---

## Next Step

**Ready for:** `/sdd-design sdd/features/DEFINE_ASSINATURA_SKILLS.md`

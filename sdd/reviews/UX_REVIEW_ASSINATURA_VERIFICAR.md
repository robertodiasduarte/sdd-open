# UX REVIEW: Frase da assinatura e comando verificar (F55, 2ª etapa)

> UX/CX review for `ASSINATURA_VERIFICAR` after DEFINE and before DESIGN

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | ASSINATURA_VERIFICAR |
| **Date** | 2026-12-12 |
| **Author** | ux-review-command |
| **DEFINE** | [DEFINE_ASSINATURA_VERIFICAR.md](../features/DEFINE_ASSINATURA_VERIFICAR.md) |
| **Status** | Ready for Design |
| **Lentes** | 2 recomendações · 0 alertas — não mudam o Status |

---

## UX Summary

A interface é texto. Há uma frase de uma linha que a skill repete no começo da fase, as mensagens do `verificar`, a ajuda do `sdd-open.sh` e um parágrafo no README e no guia. O maior risco é a frase 🔏 soar como selo de segurança ("conferida" = "pode confiar"). A frase diz só **onde** e **quando** a assinatura foi conferida e aponta o comando que prova. A recomendação mais forte é dar uma ação para cada estado: a ⚠️ sempre traz o comando para sair dela, e o `verificar` sempre termina em `RESULTADO:` e uma linha `→`.

---

## User and Context

| Field | Value |
|-------|-------|
| **Primary User** | Aluno que começa uma frente pelo agente; em geral nunca usou terminal, e quem roda o comando costuma ser o próprio agente |
| **User Goal** | Saber, sem procurar, se o SDD Open do projeto é o publicado, e conferir quando quiser |
| **Primary Pain** | A conferência existe e passou (ou não), mas não aparece em lugar nenhum |
| **Business/CX Goal** | Confiança honesta: a tela mostra o que foi conferido, e nada além disso |
| **Device/Context** | Mac ou Windows (Git Bash), dentro do agente (Claude Code, Codex, Cursor…); a frase é lida no meio da resposta da skill |

---

## Journey Map

| Step | User Intent | Emotion/Risk | Interface Need |
|------|-------------|--------------|----------------|
| Before | Pede `/sdd-brainstorm` ou `/sdd-define` | quer começar a frente, não pensar em assinatura | a frase cabe numa linha e vem antes do Status, sem pergunta |
| Entry | Lê a 🔏 | achar que "conferida" quer dizer "segura" | dizer **onde** ("na instalação", "na atualização", "na verificação"), a versão e a data, e nada sobre segurança |
| Core Action | Pede ao agente: "rode o verificar" | a tela parece parada no download | `… assinatura: conferindo o pacote vX (baixa 2 MB da Release)`, como na F51 |
| Feedback | Lê o resultado | lista longa assusta | até 10 nomes, "e mais N", e a contagem antes da lista |
| Recovery | Diferença ou não conferida | "fui hackeado?" | dizer que a diferença pode ser edição do próprio aluno e o que fazer se não reconhece; na não conferida, o motivo e o conserto |
| Interrupção → Retomada | Fecha a sessão no meio do `verificar` | registro pela metade | o registro só é regravado no fim, por troca de arquivo (molde do `registro_escrever`) |
| Completion | `RESULTADO: CONFERIDO` | — | dizer que a frase das skills passa a mostrar "conferida na verificação" |
| Follow-up | Próxima frente | ⚠️ que não some depois de resolver | a ⚠️ some assim que o registro tem `assinatura: conferida` |

---

## UX/CX Findings

| Priority | Area | Finding | Recommendation |
|----------|------|---------|----------------|
| MUST | Confiança | "Assinatura RDD conferida" sozinho soa como selo de segurança | sempre com o lugar e a data ("na instalação (v2.50.0, 12/12/2026)"); nenhuma palavra "segur*" nos textos novos; o README diz que a frase é um lembrete e que quem prova é o `verificar` |
| MUST | Self-Evident | A ⚠️ da ficha diz "não conferida na instalação", mas o registro pode vir de uma atualização ou nem existir | o tipo vem do registro quando existe; sem ele, "neste projeto" |
| MUST | CLI | Ao ver "diferem do publicado", o aluno pode achar que foi atacado, quando a causa comum é a própria edição (o `playbook.md` cresce com o uso) | lembrar que pode ser edição sua ou do seu agente, e dar o comando para ver o histórico de um arquivo |
| MUST | CLI | Fora de `~/sdd-open`, o comando colado falharia | `<a pasta onde você baixou o SDD Open>` entre sinais de menor e maior, impossível de colar sem trocar |
| MUST | Self-Evident | Data em formato ISO (`2026-12-12`) é estranha para o aluno | na frase, `12/12/2026`; no registro, ISO (fácil de validar) |
| SHOULD | Eficiência | Repetir a 🔏 a cada fase vira ruído e ensina a pular a linha | 🔏 só no começo da frente; ⚠️ em toda fase (decisão da ficha) |
| SHOULD | CLI | O `verificar` fora de um projeto git | a mensagem de sempre do `sdd-open.sh` ("rode dentro do projeto") |
| WONT | Gamificação | selo, contador de dias sem alteração | sugeriria que a skill é segura, o que a assinatura não prova |

---

## North Star Checks (Premium + Self-Evident)

### Premium (padrão de qualidade percebida)

| Check | Status | Evidence / Gap |
|-------|--------|----------------|
| Hierarquia clara (1 ação principal por tela) | OK | a frase tem uma ação só (o comando) |
| Microcopy específica e humana | OK | lugar, versão e data reais, lidos do registro |
| Estados cuidados (erro, vazio, parcial, sucesso) | OK | 4 estados da frase e 4 saídas do `verificar`, abaixo |
| Feedback em <100ms ou indicação de progresso | OK | linha `… conferindo` antes do download |
| Consistência com o resto do produto | OK | símbolos e `RESULTADO:` do `sdd-open.sh`; textos da F51 reaproveitados |

### Self-Evident / Zero-Explanation

| Test | Status | Evidence / Gap |
|------|--------|----------------|
| Teste do estranho | OK | "conferida na instalação (v2.50.0, 12/12/2026)" se lê sem glossário |
| Teste da próxima ação | OK | a frase termina no comando; o `verificar` termina em `→` |
| Teste do estado | OK | 🔏 e ⚠️ com palavra, nunca só o símbolo |
| Teste do erro | OK | toda saída não verde diz o motivo e o conserto |
| Teste do suporte | OK | "diferem" vem com "pode ser edição sua" e o comando do histórico |

---

## Gamification Strategy

Gamification decision: Not recommended because um selo ou contador sugeriria que a skill é segura, o que a assinatura não prova.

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
| A skill repete a linha do script como está, antes do Status, sem comentar | a frase sai do registro; reescrita pelo agente, poderia prometer o que não deve | MUST |
| O script nunca pergunta, nunca usa a rede e sai 0 mesmo com erro | a frase não pode atrasar nem travar o começo da fase | MUST |
| O `verificar` não pede confirmação | só escreve quando tudo passa, e só duas linhas do registro | SHOULD |

---

## Required States

| State | Required Behavior |
|-------|-------------------|
| Conferida, com a linha da data, no começo da frente | 🔏 com o lugar, a versão e a data |
| Conferida, sem a linha da data (projeto anterior), no começo | 🔏 só com a versão |
| Conferida, outras fases | nada |
| Não conferida, sem a linha `assinatura:` ou sem registro | ⚠️ em toda fase |
| Script ausente (projeto antes desta versão) | a skill segue sem a frase |
| `verificar`: tudo igual · diferente · não conferida · reprovou | `CONFERIDO` 0 · `DIFERENTE` 1 · `NÃO CONFERIDO` 20 · `REPROVOU` 2 |

---

## Content and Copy Guidance

Os textos abaixo são literais. `<cmd>` é `bash ~/sdd-open/bin/sdd-open.sh verificar` quando existe
`~/sdd-open/bin/sdd-open.sh`; senão, `bash <a pasta onde você baixou o SDD Open>/bin/sdd-open.sh verificar`.
`<lugar>` é `na instalação`, `na atualização` ou `na verificação`. `<data>` é `DD/MM/AAAA`.

### A frase (script do projeto)

| Estado | Linha |
|---|---|
| conferida, com a data | `🔏 Assinatura RDD conferida <lugar> (<vX.Y.Z>, <data>). Para verificar a integridade agora: <cmd>` |
| conferida, sem a data | `🔏 Assinatura RDD conferida (<vX.Y.Z>). Para verificar a integridade agora: <cmd>` |
| não conferida, com a data | `⚠️ Assinatura RDD não conferida <lugar> (<vX.Y.Z>, <data>). Para conferir agora: <cmd>` |
| não conferida, sem a data, sem a linha ou sem registro | `⚠️ Assinatura RDD não conferida neste projeto. Para conferir agora: <cmd>` |

Valor fora do formato (versão, data ou lugar) é tratado como ausente: a frase cai na linha "sem a data" ou
"neste projeto", sem repetir o valor.

### Instrução nas 6 skills de fase (uma linha, logo depois da linha da versão da skill)

> **Assinatura.** Se o projeto tem `sdd/bin/assinatura-frase.sh`, rode `bash sdd/bin/assinatura-frase.sh` (com
> `--inicio` no começo da frente) e repita a linha que ele imprimir, como está, antes do Status; sem linha, nada.

No `sdd-brainstorm`, sempre com `--inicio`. No `sdd-define`, com `--inicio` só quando a frente não tem
`sdd/features/BRAINSTORM_<FEATURE>.md`. Nas outras 4, sem `--inicio`.

### Mensagens do `verificar`

| Caso | Mensagem |
|---|---|
| Começo | `▶ sdd-open verificar — projeto: <raiz>` |
| Conferindo | o texto da F51: `… assinatura: conferindo o pacote <vX> (baixa 2 MB da Release)` |
| Tudo igual | o `✅ assinatura:` da F51, depois `✅ os <N> arquivos do SDD Open neste projeto são iguais aos da <vX> publicada.` / `RESULTADO: CONFERIDO` / `→ o registro foi atualizado: as skills passam a mostrar "Assinatura RDD conferida na verificação".` |
| Diferente | o `✅ assinatura:` da F51, depois `⚠️  <n> arquivo(s) do SDD Open neste projeto diferem da <vX> publicada:` e uma linha por arquivo, `  mudou: <caminho>` ou `  falta: <caminho>` (até 10, depois `  e mais <N>`) / `RESULTADO: DIFERENTE` / `→ se foi você ou o seu agente que mudou, está tudo certo: o upgrade guarda as suas edições. Se não reconhece a mudança, veja quem mudou e quando: git log -p -- <1º caminho>. Nada foi escrito no projeto.` |
| Não conferida | `⚠️  assinatura: não conferida — <motivo da F51>; nada foi escrito no projeto.` / `RESULTADO: NÃO CONFERIDO` / `→ <conserto da F51>, e rode o verificar de novo` |
| ↳ versão sem Release (projeto da `main`) | motivo `a versão <vX-N-gsha> deste projeto não tem Release`; conserto `atualize pelos comandos de atualizar do README` |
| ↳ sem registro, ou registro sem versão | motivo `este projeto não tem o registro de versão (sdd/open-instalado.txt)`; conserto `rode o doctor: ele diz como fazer o 1º upgrade` |
| Reprovou | o `🛑` da F51 (`… não confere com a assinatura. Nada foi escrito no projeto.`) e o conserto dela / `RESULTADO: REPROVOU` |

### Ajuda do `sdd-open.sh`

```text
  verificar confere se os arquivos do SDD Open neste projeto são iguais aos da versão publicada que ele tem:
          baixa essa versão, confere a assinatura com o gh e compara; não muda nenhum arquivo seu
```

### README (pt-BR), seção "🔏 Conferir a assinatura", depois da lista Conferiu / Faltou / Reprovou

> **Conferir quando quiser.** No começo de cada frente, a skill mostra se a assinatura foi conferida (🔏) ou não
> (⚠️), e quando. Para conferir agora, na pasta do projeto: `bash ~/sdd-open/bin/sdd-open.sh verificar`. Ele baixa a
> versão publicada que o projeto tem, confere a assinatura e compara com ela os arquivos do SDD Open do projeto:
> diz que estão iguais ou lista o que mudou, que pode ser edição sua. A frase é só um lembrete; quem confere é o
> `verificar`.

### README (inglês), no mesmo lugar

> **Check whenever you want.** At the start of each front, the skill shows whether the signature was checked (🔏)
> or not (⚠️), and when. To check now, in the project folder: `bash ~/sdd-open/bin/sdd-open.sh verificar`. It
> downloads the published version the project has, checks the signature and compares the project's SDD Open files
> with it: it says they match or lists what changed, which may be your own edit. The line is only a reminder; the
> check is `verificar`.

### Guia do aluno, depois do passo que instala

> No começo de cada frente, a skill mostra uma linha com 🔏 (a assinatura foi conferida) ou ⚠️ (não foi). Para
> conferir quando quiser, peça ao agente para rodar o comando que aparece nessa linha.

---

## Accessibility and Responsiveness

N.A. — sem superfície visual própria; todo símbolo vem com palavra.

### Responsiveness

| Concern | Requirement |
|---------|-------------|
| Linha longa | a frase com o comando pronto tem até 160 caracteres |
| Long content | até 10 nomes de arquivo, com "e mais N" |

---

## Lentes cognitivas (não bloqueiam)

| Lente | Status | Evidência |
|-------|--------|-----------|
| Destaque único (Von Restorff) | RECOMENDAÇÃO | 🔏 uma vez por frente; repetida a cada fase, deixa de ser lida |
| Retomada (Zeigarnik) | RECOMENDAÇÃO | a ⚠️ volta em toda fase até ser resolvida, sem culpar ("Para conferir agora") |
| Alcance, Escolhas por passo, Convenção, Progresso real, Agrupamento | N.A. | sem controles nem formulário |
| Sinal de validação real | OK | 30 dias depois: chamados "fui hackeado?" depois de um `DIFERENTE` (meta: 0) |

---

## Design Handoff

Concrete requirements for `/design`:

- Os textos acima são literais; mudança de redação volta para esta revisão.
- Script `sdd/bin/assinatura-frase.sh` (nome fixado aqui, porque as skills o citam).
- Códigos do `verificar`: 0 CONFERIDO · 1 DIFERENTE · 2 REPROVOU · 20 NÃO CONFERIDO · 64 uso.
- Gamificação: nenhuma.
- (lente Von Restorff) 🔏 só no começo da frente.
- (lente Zeigarnik) ⚠️ em toda fase, sem culpa.
- Como medir depois: chamados de "fui hackeado?" depois de um `DIFERENTE` (meta 0 em 30 dias).

Acceptance notes:

- [ ] Nenhum texto novo contém "segur" (AT-009).
- [ ] A frase vem do script, nunca escrita pela skill (AT-009).
- [ ] **Premium** e **Self-Evident**: causa e conserto em toda mensagem não verde.

---

## Open UX Questions

Nenhuma.

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-12 | ux-review-command | Versão inicial |

---

## Next Step

**Ready for:** `/sdd-design sdd/features/DEFINE_ASSINATURA_VERIFICAR.md`

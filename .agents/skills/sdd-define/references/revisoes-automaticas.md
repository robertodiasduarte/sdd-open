# Passo 14 — as revisões NBC e RTC no fim do Define

O `SKILL.md` dá a ordem; este arquivo dá as mensagens, o marcador, a retomada, a falha e a dispensa. Os 9 passos de
cada revisão moram na skill dela (`references/procedimento.md` da `sdd-nbc-review` e da `sdd-rtc-review`): siga-os de
lá, sem copiar nada para cá.

**Por que existe:** a revisão avulsa ninguém é obrigado a pedir, e a regra contábil ou tributária errada só aparecia
depois do build. O alarme por termos decide se vale chamar o revisor; na dúvida, chama.

## O que vale para as duas

- **Ordem fixa.** A NBC inteira (alarme, revisor, decisões, `aplicar`, linha final) e só depois a RTC. O alarme da RTC
  lê o DEFINE já atualizado pela NBC: um achado aplicado pode trazer um termo tributário novo.
- **A linha é sempre a da tabela** do `## Technical Context`: `| **Revisão NBC** | <valor> | <nota> |` e
  `| **Revisão RTC** | <valor> | <nota> |`. Se o DEFINE não tem a linha, acrescente-a depois da linha `Desempenho`.
- **Outro marcador de dúvida aberto** no DEFINE ⇒ grave as duas linhas como `pendente — clarificação aberta` e rode o
  passo depois da resposta.
- **Quem decide é a pessoa**, um achado por vez, mesmo com o encadeamento ligado: as perguntas são `[D2 · muda o
  produto]`. `--parar` desliga o encadeamento, nunca este passo.

### 1. O alarme

```bash
python3 <pasta da skill da revisão>/scripts/<nbc|rtc>_review.py alarme sdd/features/DEFINE_<F>.md
```

Leia a **última linha**, não o código de saída:

| Última linha | O que fazer |
|---|---|
| `RESULTADO: SEM ALARME` | nenhum revisor, nenhuma pergunta: grave a linha com `N.A. — sem termo do alarme` e a data, e diga a mensagem de N.A. |
| `RESULTADO: ALARME — <n> termo(s)` | siga para a trava e o aviso |

Uma saída sem uma dessas duas linhas (a skill não está instalada, `RESULTADO: MOTOR ALTERADO`, erro do Python) é
falha, nunca "sem alarme": vá direto a "A falha", sem despachar.

A mensagem de N.A., em 1 linha:
`✅ revisão NBC: N.A. — o DEFINE não tem termo contábil. Se quiser a revisão mesmo assim, peça /sdd-nbc-review.`
(na RTC: `✅ revisão RTC: N.A. — o DEFINE não tem termo da reforma tributária nem de documento fiscal. Se quiser a revisão mesmo assim, peça /sdd-rtc-review.`)

### 2. A trava, antes do despacho

Grave no DEFINE, **antes do despacho** e antes da foto da fronteira:

- a linha com `pendente — tentativa 1 de 2`;
- em `## Clarifications`, numa sessão com a data, fora de cerca, o marcador da revisão:

```text
[NEEDS CLARIFICATION: revisão NBC não rodou — tentativa 1 de 2; rode só o passo 14 do sdd-define numa sessão nova, ou dispense com motivo]
[NEEDS CLARIFICATION: revisão RTC não rodou — tentativa 1 de 2; rode só o passo 14 do sdd-define numa sessão nova, ou dispense com motivo]
```

Só o marcador da revisão que está rodando. Se a sessão parar aqui, o `verify-gate.sh` sai 5 e nada passa ao Design.

### 3. O aviso

Uma mensagem, sem pergunta:

`⚖️ revisão NBC: o DEFINE fala em <até 3 termos>. Uma IA vai ler o DEFINE inteiro, em contexto fresco (alguns minutos); podem rodar até 2 revisores. Para interromper, pare esta sessão: nada se perde e o DEFINE fica marcado. Não precisa responder.`

DEFINE com dado de cliente: diga também, em 1 frase, que ele vai junto na leitura.

### 4. A revisão

Siga a skill da revisão a partir do passo 1 dela, até o `aplicar`. Os passos de base e de escopo podem perguntar
algo na 1ª vez do projeto. Se a skill disser que o relatório anterior foi guardado, repasse isso em 1 frase.

### 5. O fim

Troque a linha e **apague o marcador** desta revisão:

- `| **Revisão NBC** | NBC_REVIEW_<F>.md · <a> aplicados · <r> recusados · <d> adiados | <data> |`
- `| **Revisão RTC** | RTC_REVIEW_<F>.md · <a> aplicados · <r> recusados · <d> adiados | data-base <AAAA-MM-DD>, <data> |`

O revisor concluiu N.A. ou fora da jurisdição ⇒ a mesma linha, com `N.A. — <motivo do relatório>`. Aplicou AT novo ou
reescrito ⇒ rode `verify-gate.sh --print` de novo e confira que o `cmd` do bloco o cobre.

## NBC

- Skill: `/sdd-nbc-review`; script: `nbc_review.py`; relatório: `sdd/reviews/NBC_REVIEW_<F>.md`.
- Confere a regra contábil: reconhecer, mensurar, apresentar, divulgar.

## RTC

- Skill: `/sdd-rtc-review`; script: `rtc_review.py`; relatório: `sdd/reviews/RTC_REVIEW_<F>.md`.
- Confere a reforma tributária do consumo e os documentos fiscais. Cada citação leva a data-base; base com mais de 60
  dias traz o aviso de que pode haver nota técnica nova.

## A falha

Contam como falha: o revisor não gravou o relatório; o `conferir --fase revisor` reprovou; o alarme saiu sem uma das
duas linhas; `ESCRITA FORA DO PERMITIDO` ou estado da fronteira alterado.

**Teto: no máximo 2 por revisão, 4 por DEFINE.** Depois da 2ª falha, não despache um terceiro revisor por conta
própria.

- **1ª falha por relatório ausente ou reprovado** ⇒ troque `tentativa 1 de 2` por `tentativa 2 de 2` na linha e no
  marcador, tire a foto da fronteira de novo e despache mais uma vez, com só os campos do brief.
- **`ESCRITA FORA DO PERMITIDO`** ⇒ encerra a revisão na hora, sem redespacho, porque a pessoa precisa olhar os
  arquivos. Liste cada um, sem apagar nenhum.
- **2ª falha, escrita fora ou alarme sem resposta** ⇒ regrave no DEFINE a linha `falhou — <motivo>` com a data **e** o
  marcador, mesmo que o revisor os tenha apagado. Confira com `bash sdd/bin/verify-gate.sh --checar <DEFINE>`: tem de
  sair 5. Uma revisão que falhou não impede a outra: siga para a RTC.

A mensagem: `🛑 revisão NBC não rodou — <motivo em palavras>. Efeito: o Design, o build e a release param até resolver.`
(ou `🛑 revisão RTC não rodou — …`) e as 2 saídas, numeradas:

1. **Tentar de novo:** abrir uma sessão nova e pedir "rode só o passo 14 do sdd-define sobre <DEFINE>". Não é o Define
   inteiro, que regravaria a spec.
2. **Dispensar:** a pessoa diz o motivo e o nome dela, e a linha vira
   `| **Revisão NBC** | dispensada — <motivo> | <nome>, <data> |`; o marcador sai. Sem motivo, nome ou data, o
   `verify-gate.sh` continua em 5. **A dispensa não vale com relatório que tem achado sem decisão:** decida os achados,
   ou, se a revisão foi descartada, apague antes o relatório descartado (com o OK da pessoa).

## A retomada (rodar só o passo 14)

1. Leia as duas linhas. A que tem valor final (`N.A. — …`, `<TEMA>_REVIEW_… · …` ou `dispensada — …`) não roda de novo.
2. `pendente — tentativa 1 de 2` ou marcador com ela: a sessão parou no meio.
   - Relatório gravado e aprovado no `conferir --fase revisor` ⇒ pergunte só os achados pendentes.
   - Senão, essa tentativa conta: a próxima é a `tentativa 2 de 2`.
3. `pendente — tentativa 2 de 2` sem relatório aprovado ⇒ é a 2ª falha: grave `falhou — <motivo>` e ofereça as 2 saídas.
4. `falhou — <motivo>` e a pessoa pediu o passo 14 ⇒ o pedido dela abre uma contagem nova, da `tentativa 1 de 2`.
5. Linha ausente (DEFINE de versão anterior) ⇒ comece pelo alarme.

O relatório refeito não apaga decisão: a skill da revisão guarda a versão já decidida em `sdd/reviews/historico/`, e o
relatório novo a cita.

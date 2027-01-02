# Passo 14 — as revisões NBC, RTC e IRPF no fim do Define

O `SKILL.md` dá a ordem; este arquivo dá as mensagens, a pergunta do CPF, o marcador, a retomada, a falha e a
dispensa. Os passos de cada revisão moram na skill dela (`references/procedimento.md` de `/sdd-nbc-review`,
`/sdd-rtc-review` e `/sdd-irpf-review`): siga-os de lá, sem copiar nada para cá.

**Por que existe:** a revisão avulsa ninguém é obrigado a pedir, e a regra contábil ou tributária errada só aparecia
depois do build. O alarme por termos decide se vale chamar o revisor; na dúvida, chama.

## O que vale para as três

- **Ordem fixa.** A NBC inteira (alarme, CPF, revisor, decisões, `aplicar`, linha final), depois a RTC, depois a IRPF. Cada
  alarme lê o DEFINE já atualizado pela revisão anterior: um achado aplicado pode trazer um termo tributário novo.
- **A linha é sempre a da tabela** do `## Technical Context`: `| **Revisão NBC** | <valor> | <nota> |`,
  `| **Revisão RTC** | <valor> | <nota> |` e `| **Revisão IRPF** | <valor> | <nota> |`. Se o DEFINE não tem a linha,
  acrescente-a depois da linha `Desempenho`, na ordem das revisões.
- **A trava deste projeto conhece a IRPF?** Uma vez, no começo do passo, com `sdd/bin/` no projeto:
  `grep -c IRPF sdd/bin/revisoes-define.py`. Deu 0 ou não achou o arquivo ⇒ siga o passo e avise em 1 linha:
  `⚠️ a pasta sdd/bin/ deste projeto é de uma versão anterior e não confere a revisão IRPF: atualize-a com o upgrade do pacote antes do Design.`
- **Outro marcador de dúvida aberto** no DEFINE ⇒ grave as três linhas como `pendente — clarificação aberta` e rode o
  passo depois da resposta.
- **Quem decide é a pessoa**, um achado por vez, mesmo com o encadeamento ligado: as perguntas são `[D2 · muda o
  produto]`. `--parar` desliga o encadeamento, nunca este passo.

### 1. O alarme

```bash
python3 <pasta da skill da revisão>/scripts/<nbc|rtc|irpf>_review.py alarme sdd/features/DEFINE_<F>.md
```

Leia a **última linha**, não o código de saída:

| Última linha | O que fazer |
|---|---|
| `RESULTADO: SEM ALARME` | nenhum revisor, nenhuma pergunta: grave a linha com `N.A. — sem termo do alarme` e a data, e diga a mensagem de N.A. |
| `RESULTADO: ALARME — <n> termo(s)` | siga para o CPF |

Uma saída sem uma dessas duas linhas (a skill não está instalada, `RESULTADO: MOTOR ALTERADO`, erro do Python) é
falha, nunca "sem alarme": vá direto a "A falha", sem despachar.

A mensagem de N.A., em 1 linha:
`✅ revisão NBC: N.A. — o DEFINE não tem termo contábil. Se quiser a revisão mesmo assim, peça /sdd-nbc-review.`
(na RTC: `✅ revisão RTC: N.A. — o DEFINE não tem termo da reforma tributária nem de documento fiscal. Se quiser a revisão mesmo assim, peça /sdd-rtc-review.`;
na IRPF: `✅ revisão IRPF: N.A. — o DEFINE não tem termo do imposto de renda da pessoa física. Se quiser a revisão mesmo assim, peça /sdd-irpf-review.`)

### 2. O CPF, antes do primeiro despacho de qualquer das três

O revisor é uma IA que lê o DEFINE inteiro, e só o programa da IRPF sabe procurar CPF. Por isso, com `ALARME`, a mesma
conferência roda nas três revisões, mesmo sem a base da IRPF no projeto:

```bash
python3 <pasta da sdd-irpf-review>/scripts/irpf_review.py cpf sdd/features/DEFINE_<F>.md --exigir
```

| Última linha | O que fazer |
|---|---|
| `RESULTADO: SEM CPF` | siga para a trava |
| `RESULTADO: CPF DECIDIDO — <n>` | quem manteve o número já está registrado: siga, e não pergunte de novo |
| `RESULTADO: CPF SEM DECISÃO — <n>` | não despache: grave a linha e o marcador abaixo, e pergunte |
| `RESULTADO: CPF NO REGISTRO` | alguém escreveu um CPF inteiro à mão em `sdd/IRPF_CPF_MANTIDO.md`: grave a linha e o marcador abaixo, peça a troca por `[CPF]` naquele arquivo e rode de novo |

- A linha: `pendente — CPF sem decisão`. O marcador: o do item 3, com `CPF sem decisão` no lugar de `tentativa 1 de 2`.
  Isso não gasta tentativa: a contagem só começa no despacho.
- A pergunta é uma só, `[D2 · muda o produto]`, com a linha do DEFINE e só os 2 dígitos finais que o programa mostra; nunca
  repita o número inteiro no chat nem num comando. **Trocar por um número fictício** (recomendado) · **manter** · **parar
  aqui** · **não sei**.
  - Trocar ⇒ troque no DEFINE (na dúvida, por `[CPF]`) e rode a conferência de novo.
  - Manter ⇒ quem decide diz o nome e o motivo; grave na hora com `irpf_review.py manter-cpf <DEFINE> --quem "<nome>"
    --quando <AAAA-MM-DDTHH:MMZ> --motivo "<motivo>"` e rode a conferência de novo. Faltou um dos três, nada é gravado:
    repita **só** a pergunta que faltou.
  - Parar ⇒ a linha e o marcador ficam, e o `verify-gate.sh` sai 5 até a decisão.
  - Não sei ⇒ explique o que a IA vai ler e onde o registro fica, e repita a pergunta; enquanto isso, vale o de Parar.
- A resposta vale para as revisões seguintes, só para os números autorizados. A pergunta volta com um CPF novo, mesmo
  de mesmo final, em outro computador, com registro de versão anterior da skill, ou se a linha do registro ou o arquivo
  local da decisão mudou. O programa diz o motivo: repita-o em 1 frase antes de perguntar.
- `DECISÃO NÃO GRAVADA` com `não consegui guardar, fora do projeto` ⇒ o agente não pode gravar na pasta pessoal: peça a
  permissão e rode de novo, ou ofereça a troca por `[CPF]`. Não grave a linha à mão.
- Qualquer outra saída (a `sdd-irpf-review` não está instalada ou é anterior à 1.1.0) ⇒ não despache: linha
  `falhou — a conferência de CPF não respondeu`, marcador, e as saídas de "A falha". Diga para atualizar as skills.

### 3. A trava, antes do despacho

Grave no DEFINE, **antes do despacho** e antes da foto da fronteira:

- a linha com `pendente — tentativa 1 de 2`;
- em `## Clarifications`, numa sessão com a data, fora de cerca, o marcador da revisão:

```text
[NEEDS CLARIFICATION: revisão NBC não rodou — tentativa 1 de 2; rode só o passo 14 do sdd-define numa sessão nova, ou dispense com motivo]
[NEEDS CLARIFICATION: revisão RTC não rodou — tentativa 1 de 2; rode só o passo 14 do sdd-define numa sessão nova, ou dispense com motivo]
[NEEDS CLARIFICATION: revisão IRPF não rodou — tentativa 1 de 2; rode só o passo 14 do sdd-define numa sessão nova, ou dispense com motivo]
```

Só o marcador da revisão que está rodando. Se a sessão parar aqui, o `verify-gate.sh` sai 5 e nada passa ao Design.

### 4. O aviso

Uma mensagem, sem pergunta:

`⚖️ revisão <TEMA>: o DEFINE fala em <até 3 termos>. Uma IA vai ler o DEFINE inteiro, em contexto fresco (alguns minutos); podem rodar até 2 revisores. Para interromper, pare esta sessão: nada se perde e o DEFINE fica marcado. Não precisa responder.`

DEFINE com dado de cliente: diga também, em 1 frase, que ele vai junto na leitura.

### 5. A revisão

Siga a skill da revisão a partir do passo 1 dela, até o `aplicar`. Os passos de base e de escopo podem perguntar
algo na 1ª vez do projeto. Se a skill disser que o relatório anterior foi guardado, repasse isso em 1 frase.

### 6. O fim

Troque a linha e **apague o marcador** desta revisão:

- `| **Revisão NBC** | NBC_REVIEW_<F>.md · <a> aplicados · <r> recusados · <d> adiados | <data> |`
- `| **Revisão RTC** | RTC_REVIEW_<F>.md · <a> aplicados · <r> recusados · <d> adiados | data-base <AAAA-MM-DD>, <data> |`
- `| **Revisão IRPF** | IRPF_REVIEW_<F>.md · <a> aplicados · <r> recusados · <d> adiados | data-base <AAAA-MM-DD>, <data> |`

O revisor concluiu N.A. ou fora da jurisdição ⇒ a mesma linha, com `N.A. — <motivo do relatório>`. Aplicou AT novo ou
reescrito ⇒ rode `verify-gate.sh --print` de novo e confira que o `cmd` do bloco o cobre.

## NBC

- Skill: `/sdd-nbc-review`; script: `nbc_review.py`; relatório: `sdd/reviews/NBC_REVIEW_<F>.md`.
- Confere a regra contábil: reconhecer, mensurar, apresentar, divulgar.

## RTC

- Skill: `/sdd-rtc-review`; script: `rtc_review.py`; relatório: `sdd/reviews/RTC_REVIEW_<F>.md`.
- Confere a reforma tributária do consumo e os documentos fiscais. Cada citação leva a data-base; base com mais de 60
  dias traz o aviso de que pode haver nota técnica nova.

## IRPF

- Skill: `/sdd-irpf-review`; script: `irpf_review.py`; relatório: `sdd/reviews/IRPF_REVIEW_<F>.md`.
- Confere o imposto de renda da pessoa física e a retenção de quem paga pessoa física. Cada citação leva a data-base, e
  ano fora do que a base cobre traz aviso.
- O passo 4 da skill confere o CPF de novo antes da foto: com a decisão já registrada, ele não pergunta outra vez.

## A falha

Contam como falha: o revisor não gravou o relatório; o `conferir --fase revisor` reprovou; o alarme saiu sem uma das
duas linhas; a conferência de CPF não respondeu; `ESCRITA FORA DO PERMITIDO` ou estado da fronteira alterado.

**Teto: no máximo 2 por revisão, 6 por DEFINE.** É o mesmo teto do procedimento de cada skill, não um a mais. Depois da 2ª falha, não despache um terceiro revisor por conta
própria.

- **1ª falha por relatório ausente ou reprovado** ⇒ troque `tentativa 1 de 2` por `tentativa 2 de 2` na linha e no
  marcador, tire a foto da fronteira de novo e despache mais uma vez, com só os campos do brief.
- **`ESCRITA FORA DO PERMITIDO`** ⇒ encerra a revisão na hora, sem redespacho, porque a pessoa precisa olhar os
  arquivos. Liste cada um, sem apagar nenhum.
- **2ª falha, escrita fora, alarme ou CPF sem resposta** ⇒ regrave no DEFINE a linha `falhou — <motivo>` com a data **e** o
  marcador, mesmo que o revisor os tenha apagado. Confira com `bash sdd/bin/verify-gate.sh --checar <DEFINE>`: tem de
  sair 5. Uma revisão que falhou não impede as outras: siga para a próxima da ordem.

A mensagem: `🛑 revisão NBC não rodou — <motivo em palavras>. Efeito: o Design, o build e a release param até resolver.`
(ou `🛑 revisão RTC não rodou — …`, `🛑 revisão IRPF não rodou — …`) e as 2 saídas, numeradas:

1. **Tentar de novo:** abrir uma sessão nova e pedir "rode só o passo 14 do sdd-define sobre <DEFINE>". Não é o Define
   inteiro, que regravaria a spec.
2. **Dispensar:** a pessoa diz o motivo e o nome dela, e a linha vira
   `| **Revisão <TEMA>** | dispensada — <motivo> | <nome>, <data> |`; o marcador sai. Sem motivo, nome ou data, o
   `verify-gate.sh` continua em 5. **A dispensa não vale com relatório que tem achado sem decisão:** decida os achados,
   ou, se a revisão foi descartada, apague antes o relatório descartado (com o OK da pessoa).

## A retomada (rodar só o passo 14)

1. Leia as três linhas. A que tem valor final (`N.A. — …`, `<TEMA>_REVIEW_… · …` ou `dispensada — …`) não roda de novo.
2. `pendente — CPF sem decisão` ⇒ rode a conferência do CPF de novo, a partir dela; nenhuma tentativa foi gasta.
3. `pendente — tentativa 1 de 2` ou marcador com ela: a sessão parou no meio. Com relatório gravado, rode antes a
   conferência do CPF: sem decisão neste computador, pergunte primeiro. Isso não gasta tentativa.
   - Relatório gravado e aprovado no `conferir --fase revisor` ⇒ pergunte só os achados pendentes.
   - Senão, essa tentativa conta: a próxima é a `tentativa 2 de 2`.
4. `pendente — tentativa 2 de 2` sem relatório aprovado ⇒ é a 2ª falha: grave `falhou — <motivo>` e ofereça as 2 saídas.
5. `falhou — <motivo>` e a pessoa pediu o passo 14 ⇒ o pedido dela abre uma contagem nova, da `tentativa 1 de 2`.
6. Linha ausente (DEFINE de versão anterior) ⇒ comece pelo alarme.

O relatório refeito não apaga decisão: a skill da revisão guarda a versão já decidida em `sdd/reviews/historico/`, e o
relatório novo a cita.

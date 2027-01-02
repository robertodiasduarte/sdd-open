# DEFINE: CPF mantido vale só para o número autorizado, e gate que não erra com texto grande (F109)

> Trocado um CPF já mantido por outro de mesmo final, a `sdd-irpf-review` pede uma decisão nova antes de mandar o texto
> para a IA. O `verify-gate.sh` e o `gate-baseline.sh` passam a dar o resultado certo com qualquer tamanho de texto.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | HOTFIX_CPF_MANTIDO |
| **Código** | F109.1 |
| **Date** | 2027-01-02 |
| **Author** | define-agent (com Roberto Dias Duarte) |
| **Status** | Ready for Design |
| **Clarity Score** | 15/15 |
| **Origem** | `sdd/frentes/F109.md`; revisão externa e gates do upgrade v2.76.0 → v2.79.0 num projeto que usa o pacote |

---

## Problem Statement

1. **CPF.** O registro de quem manteve um CPF no DEFINE guarda só os 2 dígitos finais. Trocado o CPF por outro de mesmo
   final no mesmo DEFINE (cerca de 1 em 100 trocas), o programa responde `CPF DECIDIDO` e o número novo vai para a IA sem
   decisão de ninguém. Reproduzido com números fictícios em 2027-01-02.
2. **Gate.** `printf … | grep -q` com `pipefail` falha quando o `grep` acha a palavra cedo e o texto é grande: não falhou
   com 16 KB, falhou sempre com cerca de 300 KB. Reproduzido nos scripts em 2027-01-02, com 339 KB de saída:

| Situação | Devia dar | Deu |
|---|---|---|
| comando declara `RESULTADO: VERMELHO` no começo e termina com código 0 | vermelho (2) | **verde (0)**, 5 de 5 |
| `pass_when: contains: <texto>`, com o texto no começo | verde (0) | vermelho (2), 5 de 5 |
| `gate-baseline.sh`, com a falha do teste no começo | verde (0) | inconclusivo (3), 3 de 3 |
| marcador de revisão que não rodou, com texto longo | 5, com a orientação | 5, sem a orientação (ficha: 400 de 400) |

---

## Target Users

| User | Role | Pain Point |
|------|------|------------|
| Aluno contador do SDD Open | escreve o DEFINE e decide se um CPF fica nele | o CPF de outra pessoa pode ir para a IA sem que ele tenha decidido, e sem aviso |
| Titular do CPF | pessoa citada no DEFINE, fora da conversa | o número dele segue com a autorização dada para outro |
| Quem mantém um projeto com o pacote | confia no resultado do gate | um vermelho declarado vira verde quando a saída é grande; hoje o projeto leva uma marca de exceção local |

---

## Goals

| Priority | Goal |
|----------|------|
| **MUST** | a decisão de manter um CPF vale só para o número autorizado, em `cpf --exigir`, no `conferir` e na fronteira |
| **MUST** | nada calculado do CPF entra no projeto: o que distingue dois números (a impressão digital) fica fora dele, no computador de quem decidiu |
| **MUST** | na falta da impressão digital (registro antigo, outro computador, arquivo perdido), pedir a decisão de novo; nunca aceitar só pelos 2 dígitos |
| **MUST** | a autorização só vale com a linha do registro (quem, quando, motivo) presente e igual à que foi gravada |
| **MUST** | `verify-gate.sh` (10 linhas) e `gate-baseline.sh` (1 linha) com o mesmo resultado para texto pequeno e grande |
| **SHOULD** | os textos da skill deixam de descrever o limite antigo e dizem quando a pergunta volta |

---

## Success Criteria

- [ ] troca por CPF de mesmo final: 3 de 3 pontos (`cpf --exigir`, `conferir`, fronteira) recusam
- [ ] mesmos números, mesmo computador: 0 perguntas a mais
- [ ] 0 CPF inteiro em arquivo ou tela, fora o DEFINE; 0 código calculado do CPF dentro do projeto
- [ ] com 300 KB ou mais de texto, as 4 situações da tabela acima dão o resultado da coluna "Devia dar"
- [ ] 0 ocorrências de `| grep -q` em `verify-gate.sh` e `gate-baseline.sh`
- [ ] os 4 `motor_revisao.py` (a fonte e as 3 skills) idênticos

---

## Acceptance Tests

| ID | Padrão | Critério (EARS) | Gate (`kind`) |
|----|--------|-----------------|---------------|
| AT-001 | Unwanted | **If** um CPF já mantido no DEFINE é trocado por outro CPF válido com os mesmos 2 dígitos finais, **then** `cpf --exigir` **shall** sair 1 com `CPF SEM DECISÃO`, a foto de antes (`fronteira --snapshot`) **shall** ser recusada sem gravar o estado e o `conferir` **shall** reprovar, os três dizendo a linha e só os 2 dígitos finais (fixture negativa por ponto) | test |
| AT-002 | Event-driven | **When** os mesmos CPFs já mantidos são conferidos de novo no mesmo computador, depois de editar outro trecho do DEFINE, de escrever o número com outra pontuação ou de abrir o projeto em outra pasta com o mesmo registro, the system **shall** aceitar a decisão sem nova pergunta | test |
| AT-003 | State-driven | **While** o DEFINE tem dois CPFs diferentes de mesmo final, the system **shall** aceitar os dois depois de mantidos juntos e **shall** pedir decisão nova quando qualquer um deles é trocado por um terceiro de mesmo final, ou quando um passa a aparecer no lugar do outro (duas vezes o mesmo) | test |
| AT-004 | Unwanted | **If** a linha do registro não tem impressão digital neste computador (registro anterior a esta versão, outro computador ou arquivo local perdido), **then** the system **shall** pedir a decisão de novo, dizer esse motivo em 1 frase, manter a linha antiga no registro e, depois de `manter-cpf`, aceitar; os textos da skill e do passo 14 **shall** dizer quando a pergunta volta, e nenhum **shall** dizer que a decisão antiga vale para outro CPF de mesmo final | test |
| AT-005 | Unwanted | **If** o arquivo local não pode ser lido ou gravado, está corrompido ou é um link, **then** `manter-cpf` **shall** sair 1 sem acrescentar linha ao registro, dizendo o que não conseguiu gravar, e `cpf --exigir` **shall** pedir a decisão em vez de aceitar ou de terminar em erro do Python (fixture negativa por caso) | test |
| AT-006 | Ubiquitous | The system **shall** não escrever CPF inteiro em nenhum arquivo nem tela, fora o DEFINE, e **shall** não pôr no projeto nenhum código calculado do CPF; o arquivo local **shall** ficar fora do projeto, legível só pelo dono onde o sistema permite (macOS e Linux), sem o número inteiro e com um valor sorteado por decisão, de modo que o mesmo CPF em duas decisões dê códigos diferentes | test |
| AT-007 | Non-regression | The system **shall continue to** pedir decisão nova para CPF de outro final ou repetido a mais, recusar linha sem quem, quando ou motivo, escrever no registro as mesmas 5 colunas e no relatório a mesma linha `**CPF mantido:**`, e dar as mesmas telas nas revisões NBC e RTC; os 4 `motor_revisao.py` **shall** ser idênticos | test |
| AT-008 | Unwanted | **If** o DEFINE tem o marcador de revisão ou de governança que não rodou seguido de 300 KB ou mais de texto de marcador, **then** o `verify-gate.sh` **shall** sair 5 e mostrar a orientação daquele marcador, igual à do texto pequeno (fixture negativa: 1 de revisão, 1 de governança) | test |
| AT-009 | Unwanted | **If** a saída do comando do gate tem 300 KB ou mais, com o sinal no começo, **then** o `verify-gate.sh` **shall** dar o mesmo código da saída pequena: 2 para vermelho declarado com código 0; 0 para `contains:` satisfeito; 3 para inconclusivo declarado, 403 inesperado em `smoke` e ferramenta ausente; e **shall** dar 2, não 3, quando há ruído de ferramenta ausente junto de vermelho declarado (fixture por caso) | test |
| AT-010 | Unwanted | **If** o gate reprova no código anterior com a falha do teste no começo de uma saída de 300 KB ou mais, **then** o `gate-baseline.sh` **shall** sair 0 com `RESULTADO: VERDE`, e **shall continue to** sair 3 quando a saída grande não tem sinal de asserção | test |
| AT-011 | Unwanted | **If** há impressão digital neste computador, mas a linha da decisão não está mais no registro do projeto ou traz quem, quando ou motivo diferentes dos que foram gravados, **then** `cpf --exigir`, a foto de antes (`fronteira --snapshot`) e o `conferir` **shall** recusar e pedir a decisão de novo, sem gravar nada; e **if** uma decisão nova é gravada para o mesmo DEFINE, **then** the system **shall** manter as linhas anteriores do registro sem nenhuma mudança (fixture negativa: linha apagada, e cada um dos 3 campos trocado) | test |
| AT-012 | Event-driven | **When** `manter-cpf` guarda a impressão digital, the system **shall** calculá-la com a função lenta PBKDF2-SHA256 da biblioteca padrão, com 600 mil repetições ou mais, gravar junto o número de repetições usado e dizer na tela onde o arquivo local está e que apagá-lo é seguro, porque só faz a pergunta voltar; **if** a entrada gravada declara menos repetições que o mínimo, **then** **shall** pedir a decisão de novo (fixture negativa: entrada com 1 repetição) | test |

**Padrões considerados:** While — AT-003. Where — N.A.: nenhuma opção de configuração nova. If/Then — AT-001, AT-004, AT-005,
AT-008 a AT-012. Non-regression — AT-007 e AT-010; os testes que já existem do gate entram no `cmd`.

---

## Clarifications

### Session 2027-01-02

Decididas pelo Roberto ("sigo as recomendações"):

- [x] (modelo de dados) Como ligar a decisão ao número sem gravar o CPF? → impressão digital fora do projeto, no computador
  de quem decidiu. Mantém a regra da F103 s2 (Decision 5: nenhum código calculado do CPF vai para arquivo do projeto).
  Recusadas: código no registro com chave local (fica no histórico do git, e a chave vazada revela os números); prender ao
  texto do DEFINE (cada edição pede decisão nova, e as revisões editam o DEFINE); deixar como está. Integrado em AT-001 a AT-006, AT-011 e AT-012
- [x] (edge) Registro antigo, só com a máscara → pedir a decisão de novo, quando a revisão daquele DEFINE rodar outra vez; o
  `verify-gate.sh` não relê essa decisão, então DEFINE já revisado não volta a parar. Integrado em AT-004
- [x] (escopo) Outras ocorrências de `| grep -q` → o `verify-gate.sh` inteiro e a linha do `gate-baseline.sh` que lê saída de
  comando; os outros scripts ficam fora. Integrado em AT-008 a AT-010

Decididas pelo agente, com como desfazer:

- [x] (edge) Projeto em outra pasta do mesmo computador (cópia, worktree) com o mesmo registro → não pergunta de novo; AT-002.
  Desfazer: tirar o caso do AT-002
- [x] (restrição) Prioridade alta e esforço formiga, como a ficha propõe. Desfazer: `roadmap.sh`
- [x] (integração) O lugar exato do arquivo local é decisão do Design: alguns agentes só gravam no projeto e na pasta
  temporária, e a pasta temporária é limpa pelo sistema. No pior caso a pergunta volta; o número nunca passa (AT-005)

- [x] (etapas) Brainstorm pulado: a ficha da frente já trazia o diagnóstico e as perguntas. UX review pulado: a frente não tem
  tela, só mensagens de terminal

### Governança 2027-01-02

- [x] (governança) G04, a autorização só vale com a linha do registro presente e igual à gravada → aplicada por Roberto Dias
  Duarte em 2027-01-02 como AT-011; nenhum AT anterior o contradizia
- [x] (governança) G14, guarda e descarte do arquivo local → recomendação de 2ª camada do revisor; aplicada na Segurança (AT-012)

### Segurança

- [x] (segurança) gatilhos: dado-de-terceiros
- [x] (segurança) S10, segredo guardado errado → aplicado por Roberto Dias Duarte em 2027-01-02: conta lenta; AT-012. Medido num
  Mac de 12 núcleos: testar os 10 milhões de CPFs de um mesmo final passa de 4 s (SHA-256, 1 núcleo) para cerca de 14 h (12
  núcleos). Atrapalha, não impede: a proteção principal é o arquivo ser legível só pelo dono (AT-006)
- [x] (segurança) guarda do arquivo local → até a pessoa apagar, com aviso na tela; decidido pelo Roberto em 2027-01-02; AT-012.
  Recusado: apagar sozinho depois de 12 meses
- [x] (segurança) já atendido: S17, linha forjada no registro (o `manter-cpf` recusa quebra de linha e barra vertical; AT-007)

### Desempenho

- [x] (desempenho) sem banco de dados: só arquivos de texto, shell e Python

### Revisões NBC, RTC e IRPF

- [x] (NBC e RTC) sem termo do alarme
- [x] (IRPF) dispensada pelo Roberto em 2027-01-02: o alarme disparou só pela palavra que dá nome à revisão

---

## Verify Gate

```yaml
verify_gate:
  kind: test
  cmd: "for n in 01 02 03 04 05 06 07 08 09 10 11 12; do grep -q 'def test_at0'$n'_' tests/test_f109_hotfix_cpf_mantido.py || { echo sem teste: AT-0$n; exit 1; }; done && python3 scripts/gerar-motor-revisao.py --conferir && python3 scripts/check-versions.py --base origin/main && python3 -B scripts/testes-por-modulo.py --paralelo 4 --so test_f109_hotfix_cpf_mantido,test_f103_irpf_review,test_f103_revisao_automatica,test_f87_motor_comum,test_verify_gate,test_verify_gate_trace,test_gate_baseline"
  pass_when: "exit 0"
  threshold: "—"
  manual_fallback: "—"
```

Rastreabilidade: cada AT tem ao menos um teste `test_at0<nn>_…` em `tests/test_f109_hotfix_cpf_mantido.py`, que executa o
programa; AT-001 e AT-008 a AT-010 têm de ficar vermelhos no código de antes. O AT-007 usa também os testes que já existem
da F103 (revisão IRPF) e da F87 (motor comum). A suíte inteira roda à parte, antes da publicação.

---

## Out of Scope

- as ocorrências de `| grep -q` nos outros 10 scripts de `sdd/bin`: em 5 a falha não ocorre, e nos demais os textos são curtos
  (lidos, não medidos um a um)
- levar a decisão de um computador para outro
- perguntar sobre CPF na NBC e na RTC pedidas à mão, ou antes do revisor de governança
- achar CPF partido em duas linhas, CNPJ ou outro dado pessoal
- mudar regra de base normativa, funil ou termos do alarme

---

## Constraints

| Type | Constraint | Impact |
|------|------------|--------|
| Privacidade | nenhum código calculado do CPF em arquivo do projeto (F103 s2, Decision 5); só CPF fictício em teste e documento | o arquivo local fica fora do projeto |
| Technical | Python 3.9+ só com a biblioteca padrão, sem rede; bash 3.2; Windows com cp1252 e CRLF | AT-005 e AT-006 têm de rodar nos 3 sistemas |
| Technical | um motor só: muda `scripts/motor_revisao.py` e o gerador copia para as 3 skills | `gerar-motor-revisao.py --conferir` no gate |
| Technical | a conta lenta leva cerca de 64 ms por CPF (medido num Mac, 600 mil repetições) | o Design compara só com a entrada da linha certa, e não com todas |
| Technical | teste nenhum grava no arquivo local real de quem roda a suíte | o Design prevê um desvio de caminho para teste |
| Publicação | push, tag e release só com autorização nova do Roberto | a frente para antes da `/sdd-release` |

---

## Technical Context

| Aspect | Value | Notes |
|--------|-------|-------|
| **Deployment Location** | `scripts/motor_revisao.py` e as 3 cópias em `.agents/skills/`; `.agents/skills/sdd-irpf-review/` (textos, modelo do registro, manifest); `.agents/skills/sdd-define/references/revisoes-automaticas.md`; `sdd/bin/verify-gate.sh`; `sdd/bin/gate-baseline.sh`; `tests/` | funções `registros_que_cobrem`, `faltas_do_registro`, `conferir_cpf` e `cmd_manter_cpf` |
| **KB Domains** | nenhum | nenhuma regra de base muda |
| **IaC Impact** | None | só texto, shell e Python |
| **LLM Prompts** | false | nenhum prompt muda; nenhum programa chama modelo |
| **CONTEXTO de domínio** | nenhum (pulado: sem `sdd/patterns/dominio.md`) | recomendação do `contexto-lint.sh --sugerir` |
| **Investigação** | pulada — o diagnóstico está em `sdd/frentes/F109.md`, e os defeitos foram reproduzidos em 2027-01-02 | ver Problem Statement |
| **Governança** | GOVERNANCA_REVIEW_HOTFIX_CPF_MANTIDO.md · 1 aplicadas · 0 recusadas · 0 adiadas | 2027-01-02 |
| **Segurança** | 1 aplicados (S10) · 0 recusados · 0 adiados (S17 já atendido) | 2027-01-02 |
| **Desempenho** | N.A. — sem banco de dados | 2027-01-02 |
| **Revisão NBC** | N.A. — sem termo do alarme | 2027-01-02 |
| **Revisão RTC** | N.A. — sem termo do alarme | 2027-01-02 |
| **Revisão IRPF** | dispensada — a frente conserta o registro do CPF e o gate; não cria nem aplica regra de imposto | Roberto Dias Duarte, 2027-01-02 |

---

## Assumptions

| ID | Assumption | If Wrong, Impact | Validated? |
|----|------------|------------------|------------|
| A-001 | há uma pasta fora do projeto em que o programa grava nos 3 sistemas | com agente que só grava no projeto, a pergunta volta a cada vez | [ ] Design |
| A-002 | trocar o pipe por here-string não muda o resultado com texto pequeno | os testes que já existem do gate reprovariam | [ ] Build |
| A-003 | há poucos registros antigos: o registro nasceu em 2026-12-29 | mais perguntas repetidas, uma por DEFINE | [x] data conferida no git |

---

## Clarity Score Breakdown

| Element | Score (0-3) | Notes |
|---------|-------------|-------|
| Problem | 3 | os dois defeitos reproduzidos, com números |
| Users | 3 | quem decide, quem é citado e quem confia no gate |
| Goals | 3 | 5 obrigatórios, ligados aos ATs |
| Success | 3 | contagens |
| Scope | 3 | os 3 pontos em aberto decididos |
| **Total** | **15/15** | |

---

## Open Questions

None - ready for Design.

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2027-01-02 | define-agent | versão inicial |
| 1.1 | 2027-01-02 | define-agent, com decisão do Roberto | governança: AT-011 (G04). Clarity Score 15/15 antes e depois |
| 1.2 | 2027-01-02 | define-agent, com decisão do Roberto | segurança: AT-012 (S10 e guarda do arquivo local) |

---

## Next Step

**Ready for:** `/sdd-design sdd/features/DEFINE_HOTFIX_CPF_MANTIDO.md`

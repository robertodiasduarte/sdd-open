# BUILD REPORT: F36 S5, o relatório do app publicado que o aluno entende

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | F36S5_SEGURANCA_APP_DIDATICO |
| **Date** | 2026-12-02 |
| **DEFINE** | [DEFINE_F36S5_SEGURANCA_APP_DIDATICO.md](../features/DEFINE_F36S5_SEGURANCA_APP_DIDATICO.md) (1.3) |
| **DESIGN** | [DESIGN_F36S5_SEGURANCA_APP_DIDATICO.md](../features/DESIGN_F36S5_SEGURANCA_APP_DIDATICO.md) (1.2) |
| **Status** | Complete |

---

## Summary

`sdd/bin/seguranca-app.sh` 1.3.0 reescreve o relatório `APP_PUBLICADO.md` para quem não é técnico, sempre por regra
fixa: o texto vem do catálogo e a nota vem da mesma escada da 1.2.1. O agente não escreve texto nem decide a nota.
O relatório agora tem:

- **Cada achado em 4 linhas**: O que é, Por que importa, Como confirmar e O que fazer. As duas primeiras saem de 2
  colunas novas da tabela `## Sondas` do catálogo, as duas últimas dos campos `confira` e `evitar` da ficha.
- **"Verde enganoso"**, logo depois da nota: o que ficou sem conferir nesta rodada, a lista fixa do que a conferência
  nunca olha (seção nova `## Limites da conferência` do catálogo) e, quando houver, o achado que um verificador por
  presença aprovaria.
- **"Por que esta nota"**: o degrau da escada que casou e as sondas que contaram. Numa rodada parcial, avisa que a
  nota vale só para o que foi conferido.
- **Comparação com a rodada anterior** da mesma URL, sonda por sonda: novo, resolvido, continua ou sem comparação. O
  anterior é tratado como dado de terceiro (S17, S12): só ids conhecidos, data e commit validados por expressão
  passam. Não vale o anterior que é atalho, que fica sob pasta-atalho dentro do projeto, que está fora do projeto,
  que passa do teto ou que tem data no futuro.
- **"O que sobra à mão"** em passos numerados, da seção nova `## Passos à mão` do catálogo: S07 e S08 sempre, mais a
  ficha de cada sonda sem conferir.

Notas, códigos de saída, número de requisições, métodos e a linha do `--ficha` ficaram iguais aos da 1.2.1 nas 8
fixtures. Um catálogo sem o texto para leigo (célula vazia ou `—`) ou sem as seções novas para o script com saída 64,
antes de qualquer requisição.

Skills: `sdd-seguranca` 1.4.0 (modo app publicado, passos 2 e 3; glossário com "verde enganoso", "rodada anterior"
e "sem comparação") e `sdd-release` 2.24.2 (`references/seguranca.md`). Docs EN e PT, `MANIFEST.txt` e starter
acompanham.

Testes: 22 em `tests/test_f36s5_didatico.py`, escritos antes do código. 9 ATs vermelhos no código anterior; o
AT-009, que confere o que não muda, é verde de propósito. As fixtures são inventadas e servidas em `127.0.0.1`. 5
sabotagens pegas.

---

## Landmines lidas no build

| Superfície | LM-nnn | Veredito | Como / onde |
|------------|--------|----------|-------------|
| teste que não pega o defeito | LM-001 / LM-002 | ✔ tratado | `AT-nnn.antes.log` vermelhos (menos o AT-009, de contrato que fica) e 5 sabotagens; 2 âncoras do DESIGN corrigidas para o trecho real do código |
| versão fixada em teste antigo | LM-061 | ✔ tratado | 7 testes de texto com as versões novas (`sdd-seguranca` 1.4.0, `sdd-release` 2.24.2) |
| linha de versão do modo iniciante | LM-053 | ✔ tratado | `MODO_INICIANTE.md` com a versão nova da `sdd-release` |
| starter | LM-035 | ✔ tratado | `scripts/starter/trocas/sdd-seguranca.md` com o bloco "antes" igual ao texto novo; `test_gerar_starter.py` verde |
| MANIFEST | LM-037 | ✔ tratado | `tests/test_f36s5_didatico.py` no mesmo commit |
| arquivo no gate | LM-058 | ✔ tratado | o Verify Gate começa por `test -f tests/test_f36s5_didatico.py` e confere o script dentro do pacote |
| nada com forma de chave | LM-054 | ✔ tratado | fixtures e relatórios de teste sem valor com forma de chave; varredura de segurança sem achado (`SEGURANCA.log`) |

---

## Candidatos ao playbook

```text
<<<CANDIDATO_PLAYBOOK
secao: Segurança / arquivos lidos de volta
sup: `relatório anterior` `symlink` `commonpath` `fora do projeto`
regra: Um arquivo que o próprio script gravou e depois lê de volta (relatório anterior, cache) é dado de terceiro: na F36S5 a rodada 1 achou leitura por pasta-atalho acima do arquivo e a rodada 2 achou que um `--saida` fora do projeto valia como anterior. **Do instead:** só ler de volta o que está dentro da raiz do projeto, subindo do arquivo até a raiz e recusando qualquer atalho no caminho; fora da raiz, nunca vale.
evidencia: sdd/reports/evidence/F36S5_SEGURANCA_APP_DIDATICO/REVISAO-R1.antes.log; REVISAO-R2.antes.log
ficha: S17
mordeu_antes: —
>>>
```

```text
<<<CANDIDATO_PLAYBOOK
secao: Testes
sup: `assertTrue(x.exists())` `arquivo criado pelo próprio teste`
regra: Conferir que um arquivo existe, quando o próprio teste o criou antes, é sempre verdadeiro e não prova nada (rodada 3 da F36S5). **Do instead:** conferir o código de saída e um trecho que só a gravação nova escreve (a versão do script, a frase nova).
evidencia: tests/test_f36s5_didatico.py (test_r2_rodada2_saida_fora_do_projeto_nao_vale_como_anterior)
ficha: —
mordeu_antes: LM-001
>>>
```

---

## Seleção de modo

| Item | Valor |
|---|---|
| Sinais | 15 itens no manifest; script, catálogo, skills e testes acoplados pelos mesmos ids de sonda |
| Recomendação | default |
| Decisão do usuário | default; "leve o pipeline até a release" (2026-12-02) |
| Refatorar | ligado |

---

## Drift detectado

- **Seta das saídas 0 e 1** (DESIGN Decision 8, rodada 1): cita os rótulos novos; a palavra do `RESULTADO:` não muda.
- **Âncoras das sabotagens** do AT-005 e do AT-007 mudaram com o código; a tabela do DESIGN foi atualizada.
- **Guarda do anterior** (`APP_PUBLICADO.anterior.md`, D1): uma rodada sem nota (INCONCLUSIVO, ERRO, DESLIGADA)
  guarda o relatório com nota antes de sobrescrevê-lo, para a comparação seguinte não perdê-lo.
- **`--saida` fora do projeto** (rodada 2): nunca vale como anterior, porque o caminho acima dele não é conferível;
  DESIGN Decision 5 atualizada.
- **AT-006** reescrito no DEFINE 1.2 (rodada 1): "sem comparação" só quando foi a rodada que não tem a sonda que não a
  conferiu; achada antes e conferida inteira agora sem achado é "resolvido".

---

## Files Created

| File | Verified |
|------|----------|
| `tests/test_f36s5_didatico.py` | ✅ |

Alterados: `sdd/bin/seguranca-app.sh`, `CATALOGO_SEGURANCA.md` (2 colunas e 2 seções novas), as skills
`sdd-seguranca` e `sdd-release`, `como-falar.md`, `evals/cases.json`, docs EN e PT, `MANIFEST.txt`, a troca do
starter e 8 testes antigos (versões e rótulos).

---
## Verification Results

lint: slot vazio

**Verify Gate (`sdd/bin/verify-gate.sh <DEFINE>`):** ver `evidence/F36S5_SEGURANCA_APP_DIDATICO/GATE.log` (rodado
sobre o merge da `origin/main`, depois da rodada 3 da revisão).

**Contratos que ficam** (AT-009): nas 8 fixtures, a mesma nota, o mesmo código de saída, o mesmo número de
requisições e só GET, HEAD e OPTIONS; a mesma linha do `--ficha`.

**Varredura de segurança:** nada achado · `evidence/F36S5_SEGURANCA_APP_DIDATICO/SEGURANCA.log`.

---

## Qualidade (avisos)

> Só o código novo ou alterado desde `origin/main` (647a724). Aviso: não reprova.

### Complexidade

- não medido: lizard ausente (não está no PATH)

### Duplicação

- não medido: jscpd ausente (não está no PATH)

---

## Contrato de aceite

N.A. (1 camada): só `sdd/bin`, skills, catálogo, testes e textos do método; o repositório não tem `layers:` configurado.

---

## Acceptance Test Verification

| ID | Critério (EARS, verbatim do DEFINE) | Antes | Resultado | Evidência |
|----|-------------------------------------|-------|-----------|-----------|
| AT-001 | **When** a rodada tem achado, the system **shall** escrever cada achado com as 4 linhas rotuladas **O que é**, **Por que importa**, **Como confirmar** e **O que fazer**, nesta ordem, com o texto igual ao das colunas novas da sonda e aos campos `confira` e `evitar` da ficha, e o valor lido neste app dentro do "O que é"; nenhum rótulo antigo (`O risco neste app`, `Como consertar`, `Como provar`) sobra | `evidence/F36S5_SEGURANCA_APP_DIDATICO/AT-001.antes.log` | true | `evidence/F36S5_SEGURANCA_APP_DIDATICO/AT-001.log` |
| AT-002 | **If** uma linha de `## Sondas` tem uma das colunas novas vazia ou `—`, ou falta no catálogo a seção do que a conferência nunca olha ou a dos passos à mão (ou o passo de uma ficha que tem sonda), **then** the system **shall** sair 64 (ERRO DE USO) dizendo a linha e o que falta, sem nenhuma requisição ao app | `evidence/F36S5_SEGURANCA_APP_DIDATICO/AT-002.antes.log` | true | `evidence/F36S5_SEGURANCA_APP_DIDATICO/AT-002.log` · `evidence/F36S5_SEGURANCA_APP_DIDATICO/AT-002.sabotagem.log` |
| AT-003 | **When** a rodada termina com nota, the system **shall** escrever, logo depois da nota, a seção "Verde enganoso" com: o que ficou sem conferir nesta rodada (ou "nada ficou sem conferir"), a lista fixa do catálogo do que a conferência nunca olha e, se houver achado com "verde enganoso" na sonda, a linha de hoje (`- Axx: …; aqui é achado.`) | `evidence/F36S5_SEGURANCA_APP_DIDATICO/AT-003.antes.log` | true | `evidence/F36S5_SEGURANCA_APP_DIDATICO/AT-003.log` |
| AT-004 | The system **shall continue to** dar a mesma nota, a mesma linha `nota:` e a mesma escada para os mesmos casos, e **shall** acrescentar a linha "por que esta nota" com o degrau que casou e as sondas que contaram (ou "nenhum achado nem limpeza" no A+); **While** a rodada é parcial, a linha **shall** dizer que a nota vale só para o que foi conferido | `evidence/F36S5_SEGURANCA_APP_DIDATICO/AT-004.antes.log` | true | `evidence/F36S5_SEGURANCA_APP_DIDATICO/AT-004.log` · `evidence/F36S5_SEGURANCA_APP_DIDATICO/AT-004.sabotagem.log` |
| AT-005 | **When** existe relatório anterior válido da mesma URL, the system **shall** escrever "Comparação com a rodada anterior" com a data e o commit dele e cada sonda (achado, limpeza) como **novo**, **resolvido**, **continua** ou **sem comparação**, e uma linha de resumo no terminal; o anterior é o de `data:` mais recente, com resultado `SEM ACHADO`, `ACHADOS` ou `CHAVE EXPOSTA`, entre os `APP_PUBLICADO.md` e `APP_PUBLICADO.anterior.md` de `sdd/reports/evidence/*/` e o destino desta rodada (os desta rodada primeiro, depois os mais novos pelo relógio do arquivo, até 200), com `url:` igual sem diferença de maiúsculas | `evidence/F36S5_SEGURANCA_APP_DIDATICO/AT-005.antes.log` | true | `evidence/F36S5_SEGURANCA_APP_DIDATICO/AT-005.log` · `evidence/F36S5_SEGURANCA_APP_DIDATICO/AT-005.sabotagem.log` |
| AT-006 | **If** a sonda falta numa das rodadas e foi justamente essa rodada que não a conferiu (sumiu agora sem ser conferida agora, ou apareceu agora sem ter sido conferida antes), **then** the system **shall** marcá-la "sem comparação" e nunca "resolvido" nem "novo" (achada antes e conferida inteira agora sem achado é "resolvido"); **If** não há relatório anterior válido da mesma URL, **then** the system **shall** escrever "primeira rodada para este endereço: nada para comparar"; **If** o anterior é do formato antigo (sem a linha legível por máquina), **then** the system **shall** comparar só os títulos dos achados (sem as limpezas) e dizer que o que ficou sem conferir naquela rodada não é conhecido; **If** a rodada atual é INCONCLUSIVO, ERRO DE USO ou DESLIGADA, **then** the system **shall** guardar antes o relatório com nota que ela substituiria em `APP_PUBLICADO.anterior.md`, na mesma pasta, que continua valendo como anterior | `evidence/F36S5_SEGURANCA_APP_DIDATICO/AT-006.antes.log` | true | `evidence/F36S5_SEGURANCA_APP_DIDATICO/AT-006.log` · `evidence/F36S5_SEGURANCA_APP_DIDATICO/AT-006.sabotagem.log` |
| AT-007 | **If** o relatório anterior traz id de sonda que o catálogo não tem, texto com caractere de controle, quebra forjada, HTML ou link, linha enorme, data no futuro (mais de 5 minutos), ou o arquivo passa do teto (256 KiB, 200 arquivos) ou é um atalho (symlink), **then** the system **shall** ignorar o que não casa com o formato e escrever no relatório novo só ids conhecidos, a data e o commit validados por expressão — S17 e S12 | `evidence/F36S5_SEGURANCA_APP_DIDATICO/AT-007.antes.log` | true | `evidence/F36S5_SEGURANCA_APP_DIDATICO/AT-007.log` · `evidence/F36S5_SEGURANCA_APP_DIDATICO/AT-007.sabotagem.log` |
| AT-008 | The system **shall** terminar o relatório com "O que sobra à mão" em passos numerados vindos do catálogo: o passo do S07 e o do S08 sempre, e o passo da ficha de cada sonda sem conferir nesta rodada, uma vez por ficha, cada um com "o que você deve ver"; o script não traz mais texto de passo escrito no código | `evidence/F36S5_SEGURANCA_APP_DIDATICO/AT-008.antes.log` | true | `evidence/F36S5_SEGURANCA_APP_DIDATICO/AT-008.log` |
| AT-009 | The system **shall continue to** sair com os mesmos códigos (0, 1, 2, 3, 64), fazer o mesmo número de requisições em cada caso das fixtures, só com GET, HEAD e OPTIONS, e dar a mesma linha no `--ficha`; a rodada INCONCLUSIVO e a de ERRO DE USO **shall continue to** gravar só o cabeçalho de hoje, sem comparação | `evidence/F36S5_SEGURANCA_APP_DIDATICO/AT-009.antes.log` | true | `evidence/F36S5_SEGURANCA_APP_DIDATICO/AT-009.log` |
| AT-010 | The `sdd-seguranca` (modo app publicado, passos 2 e 3) e a `sdd-release` (`references/seguranca.md`) **shall** descrever o relatório novo (4 linhas, verde enganoso, por que esta nota, comparação, passos à mão); o glossário de `como-falar.md` explica "verde enganoso" e "rodada anterior"; as versões sobem e o pacote da release inclui o catálogo e o script | `evidence/F36S5_SEGURANCA_APP_DIDATICO/AT-010.antes.log` | true | `evidence/F36S5_SEGURANCA_APP_DIDATICO/AT-010.log` |

O "antes" de cada AT roda o arquivo de teste final contra o script e o catálogo de `24ac99f` (DESIGN revisado, antes
do código). O AT-009 é verde também antes, de propósito: ele confere o que não pode mudar. Os testes da revisão do
código reforçam o AT-007; as provas de que falham no código anterior estão em `REVISAO-R1.antes.log` e
`REVISAO-R2.antes.log`.

**Verify Gate (`sdd/bin/verify-gate.sh <DEFINE>`):** `evidence/F36S5_SEGURANCA_APP_DIDATICO/GATE.log`

---

## Veredito do avaliador

avaliador: N.A. (1 camada). No lugar dele: a revisão externa do DESIGN (D1) e do código (4 rodadas: revisor `codex`,
2º revisor `claude`, auditor `openrouter:deepseek/deepseek-v4-flash`) e as 5 sabotagens.

---

## Advisor Ledger

`sdd/reviews/LEDGER_REVISAO_F36S5_SEGURANCA_APP_DIDATICO.md` (lint verde). O loop da revisão saiu **PRONTO** na
rodada 4.

| Rodada | Pasta | Achados | Aplicados | Rebatidos | Custo |
|---|---|---|---|---|---|
| D1 (DESIGN) | EXTERNAL_REVIEW_20261202-155734 | 7 | 7 | 0 | US$ 0,59 |
| 1 | EXTERNAL_REVIEW_20261202-161358 | 7 | 2 | 5 | US$ 0,82 |
| 2 | EXTERNAL_REVIEW_20261202-162125 (com desempate: PROCEDE) | 1 | 1 | 0 | US$ 0,60 |
| 3 | EXTERNAL_REVIEW_20261202-162545 | 2 | 1 | 1 | US$ 0,32 |
| 4 (`--base 0b93e2c`, a da release) | EXTERNAL_REVIEW_20261202-163420 (codex sem achados em 21 s: não conta; valeu o 2º revisor com o auditor) | 3 | 0 | 3 | US$ 0,37 |
| 5 (`--base 0b93e2c`, depois da versão 1.4.0 no teste da S4) | EXTERNAL_REVIEW_20261202-182322 — rasa (os dois revisores em ~20 s): não conta; o Roberto dispensou a revisão deste trecho | 0 | 0 | 0 | US$ 0,37 |

Total: US$ 3,07. Defeitos reais no código: a pasta-atalho acima do relatório anterior (rodada 1) e o `--saida` fora
do projeto valendo como anterior (rodada 2), cada um com teste que falha no código anterior.

---

## Segurança

| Item | Decisão | Motivo |
|---|---|---|
| S17 dado de terceiros | aplicado | AT-007: do relatório anterior só entram ids conhecidos, data e commit validados |
| S12 HTML e link injetados | aplicado | AT-007: nada do anterior é copiado como texto para o relatório, que o GitHub mostra como página |
| S10 segredo guardado | recusado | a fatia não guarda senha nem segredo; os valores lidos do app continuam mascarados e a comparação usa só ids |

---

## Final Status

Pronto para publicar, com o Verify Gate no último commit da frente (`GATE.log`). 22 testes da F36S5, 5 sabotagens e
o loop da revisão em PRONTO. Limite declarado no próprio relatório, em "Verde enganoso": nota boa só diz respeito ao
que foi conferido, e há coisas que a conferência nunca olha.

---

## Next Step

**Ready for:** `/sdd-release F36S5_SEGURANCA_APP_DIDATICO`

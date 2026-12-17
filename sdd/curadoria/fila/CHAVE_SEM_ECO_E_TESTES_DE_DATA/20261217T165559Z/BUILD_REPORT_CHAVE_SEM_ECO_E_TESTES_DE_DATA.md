# BUILD REPORT: CHAVE_SEM_ECO_E_TESTES_DE_DATA (F75, com a F48)

> O segredo não aparece mais na tela nos dois scripts que o pedem, e os testes de data passam com o dia virando.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | CHAVE_SEM_ECO_E_TESTES_DE_DATA |
| **Date** | 2026-12-17 |
| **Author** | build-agent |
| **DEFINE** | [DEFINE_CHAVE_SEM_ECO_E_TESTES_DE_DATA.md](../features/DEFINE_CHAVE_SEM_ECO_E_TESTES_DE_DATA.md) |
| **DESIGN** | [DESIGN_CHAVE_SEM_ECO_E_TESTES_DE_DATA.md](../features/DESIGN_CHAVE_SEM_ECO_E_TESTES_DE_DATA.md) |
| **Status** | Complete |

---

## Summary

| Metric | Value |
|--------|-------|
| **Tasks Completed** | 13/13 |
| **Files Created** | 4 |
| **Tests Passing** | suíte inteira: 4.310 testes, 11 pulados, 1 erro do ambiente da sessão (o `rm` substituto do Claude Code no PATH); com o PATH do sistema, o módulo desse teste passa, 27 de 27 (`evidence/CHAVE_SEM_ECO_E_TESTES_DE_DATA/SUITE-python-resolver.log`); o mesmo erro ocorre no código da `main` |
| **Agents Used** | 2 (revisor de governança e avaliador) |

---

## Landmines lidas no build

| Superfície | LM-nnn | Veredito | Como / onde |
|------------|--------|----------|-------------|
| testes e gate | LM-001 | ✔ tratado | os testes executam os scripts num terminal; 6 sabotagens |
| testes e gate | LM-002 | ✔ tratado | log de antes em cada AT; o AT-007 exige 12 testes ou mais |
| revisão externa | LM-003 | ✔ tratado | commit antes de cada rodada |
| `MANIFEST.txt` | LM-012 | ✔ tratado | `publish-gate` verde |
| `MANIFEST.txt` | LM-037 | ✔ tratado | os 4 arquivos novos declarados no mesmo commit |
| logs de evidência | LM-020 | ✔ tratado | segredo falso montado em pedaços e fora das mensagens de falha |

---

## Candidatos ao playbook

```text
<<<CANDIDATO_PLAYBOOK
secao: Reviews / harness
sup: `read -s` `stty` `pty` `bash 3.2`
regra: O `read -s` só desliga a exibição quando começa: a frase mostrada antes abre um intervalo em que o segredo aparece; e no bash 3.2 um sinal no meio dele deixa o terminal sem exibição. **Do instead:** `stty -g`, `trap … EXIT`, `stty -echo`, e só então a frase; no teste, alargue o intervalo com uma função `read` por `BASH_ENV`, em vez de contar com a sorte.
evidencia: sdd/reports/evidence/CHAVE_SEM_ECO_E_TESTES_DE_DATA/AT-001.antes.log
ficha: —
mordeu_antes: —
>>>
```

```text
<<<CANDIDATO_PLAYBOOK
secao: Reviews / harness
sup: `date.today` `HOJE` `meia-noite` `PYTHONPATH`
regra: Teste que guarda a data do dia na carga do módulo reprova quando a suíte atravessa a meia-noite, e calcular na hora da conferência só encurta o intervalo. **Do instead:** fixe o relógio dos dois lados (`apoio.relogio_fixo`), para o teste e o script verem o mesmo dia.
evidencia: sdd/reports/evidence/CHAVE_SEM_ECO_E_TESTES_DE_DATA/AT-007.antes.log
ficha: —
mordeu_antes: —
>>>
```

---

## Seleção de modo

| Item | Valor |
|---|---|
| Sinais | 13 arquivos pequenos e acoplados |
| Recomendação | default — um autor só, com um ajudante comum nos testes |
| Decisão do usuário | o pedido autorizou conduzir até "pronto para publicar" sem parar; default assumido, 2026-12-17 |
| Refatorar | ligado (padrão) |

Revisão do DESIGN: exigida (4 arquivos novos e superfície de token); feita na rodada D1.

---

## Drift detectado

nenhum

---

## Files Created

| File | Agent | Verified | Notes |
| ---- | ----- | -------- | ----- |
| `tests/test_f75_chave_e_data.py` | (direct) | ✅ | AT-001 a AT-009 |
| `tests/fixtures/terminal/lider.py` | (direct) | ✅ | segura o terminal de teste |
| `tests/fixtures/relogio/sitecustomize.py` | (direct) | ✅ | data fixa |
| `tests/fixtures/relogio/virada.py` | (direct) | ✅ | a virada do dia |

Alterados: `guardar-chave.sh`, `quadro-token.sh`, `sdd-configurar-revisores/SKILL.md` (1.0.4), `tests/apoio.py`, `test_f28_revisores.py`,
`test_f42_quadro_token_arquivo.py`, `test_f62_decisao.py`, `test_f62_fatia.py` e `MANIFEST.txt`.

---

## Verification Results

### Lint e tipos

lint: slot vazio

### Testes

- Suíte inteira no macOS: 4.310 testes, 11 pulados, 1 erro do ambiente da sessão (o `rm` substituto do Claude Code no PATH); com o PATH do sistema, o módulo desse teste passa, 27 de 27 (`evidence/CHAVE_SEM_ECO_E_TESTES_DE_DATA/SUITE-python-resolver.log`); o mesmo erro ocorre no código da `main` (`evidence/CHAVE_SEM_ECO_E_TESTES_DE_DATA/SUITE.log`)
- Linux, bash 5.2, em contêiner sem rede: F75, F28, F42 e F62 (`evidence/CHAVE_SEM_ECO_E_TESTES_DE_DATA/LINUX.log`), antes do ajuste do PID. Uma falha, da cópia usada no contêiner: ela não leva os documentos de amostra da F62
- Os dois testes do segredo, 20 vezes seguidas no Mac com 6 processos ocupando a CPU: 20 de 20 (contagem na sessão, sem log)

---

## Qualidade (avisos)

### Complexidade

- não medido: lizard ausente

### Duplicação

- não medido: jscpd ausente

---

## Advisor Ledger

**Ledger da revisão:** `sdd/reviews/LEDGER_REVISAO_CHAVE_SEM_ECO_E_TESTES_DE_DATA.md`
**Proveniência:** o Codex configurado parou por cota; revisor `openrouter:z-ai/glm-5.3`, 2º revisor `claude`, auditor `openrouter:deepseek/deepseek-v4-flash`. Custo das 3 revisões completas: US$ 1,58

| # | Nota | Severidade | Veredito | Evidência |
|---|------|-----------|----------|-----------|
| D1-R1 | o diff do DESIGN não traz código | HIGH | REBATIDA_ESCOPO | a revisão era só dos documentos |
| 1-R1 | a virada só roda os testes que citam a data | LOW | REBATIDA_EVIDENCIA | `evidence/CHAVE_SEM_ECO_E_TESTES_DE_DATA/VIRADA-82.log`: os 82 passam |
| 1-R2 | o ajudante lia o PID sem esperar | LOW | APLICADA | `test_o_sinal_espera_o_pid_do_script` |
| 2-N1 | a simulação da virada seria anulada | HIGH | REBATIDA_EVIDENCIA | `evidence/CHAVE_SEM_ECO_E_TESTES_DE_DATA/AT-007.antes.log`: 12 reprovados no código antigo |
| 2-R1 | a varredura não vê `from time import strftime` | LOW | REBATIDA_ESCOPO | nenhum módulo importa assim; fica em Falta |
| 2-R2 | um `assertNotIn` poderia sair sem aviso | LOW | REBATIDA_EVIDENCIA | 0 removidos no diff |

---

## Segurança

nenhum

---

## Issues Encountered

| # | Issue | Resolution |
|---|-------|------------|
| 1 | no bash 3.2, um Ctrl-C no pedido já deixava o terminal sem exibição (não estava na ficha) | coberto pelo `trap … EXIT` e pelo AT-003 |

---

## Falta

- Ctrl-\ (SIGQUIT) no pedido ainda deixa a exibição desligada, como antes; `stty sane` recupera (avaliador, achado 1). O comentário dos scripts diz "qualquer saída" e não vale para esse sinal
- Um Ctrl-C nos primeiros milissegundos pode ser ignorado (3 em 920 tentativas, 0 em 600 antes); o segundo funciona (avaliador, achado 2)
- A varredura do AT-008 não reconhece o relógio importado pelo nome (`from time import strftime`)
- `test_desempenho_diagnostico.py` calcula a data segundos antes de usá-la: ainda pode cair se a meia-noite passar bem nesse intervalo
- Windows não foi testado aqui: os testes de terminal são pulados lá; os da F62 rodam no GitHub

---

## Contrato de aceite (C2) e avaliador de contexto fresco (C1)

**Camadas do manifest:** contagem impossível (`layers:` não preenchido neste repositório); por isso o avaliador rodou
**Contrato de aceite (passo 1.5 da `sdd-build`):** N.A. (1 camada)
**Veredito do avaliador (C1):** PASS · ciclos: 1 · achados: 2, de severidade baixa · `AVALIACAO_CHAVE_SEM_ECO_E_TESTES_DE_DATA_20261217-1058.md`

---

## Acceptance Test Verification

| ID | Critério (EARS, verbatim do DEFINE) | Antes | Resultado | Evidência |
|----|-------------------------------------|-------|-----------|-----------|
| AT-001 | **When** a chave do OpenRouter é digitada assim que a frase "Cole a chave" aparece, mesmo com 1 s entre a frase e a leitura, `guardar-chave.sh` **shall** já estar com a exibição desligada, não mostrar a chave em nenhum ponto da saída e gravá-la | `evidence/CHAVE_SEM_ECO_E_TESTES_DE_DATA/AT-001.antes.log` | true | `evidence/CHAVE_SEM_ECO_E_TESTES_DE_DATA/AT-001.log` · `evidence/CHAVE_SEM_ECO_E_TESTES_DE_DATA/AT-001.sabotagem.log` |
| AT-002 | **When** o token do quadro é digitado assim que a frase "Cole o token" aparece, mesmo com 1 s entre a frase e a leitura, `quadro-token.sh` **shall** já estar com a exibição desligada, não mostrar o token em nenhum ponto da saída e gravá-lo | `evidence/CHAVE_SEM_ECO_E_TESTES_DE_DATA/AT-002.antes.log` | true | `evidence/CHAVE_SEM_ECO_E_TESTES_DE_DATA/AT-002.log` · `evidence/CHAVE_SEM_ECO_E_TESTES_DE_DATA/AT-002.sabotagem.log` |
| AT-003 | **If** o pedido é interrompido por Ctrl-C, SIGTERM ou SIGHUP, **then** cada um dos dois scripts **shall** terminar pelo sinal, deixar a exibição ligada e não gravar nada | `evidence/CHAVE_SEM_ECO_E_TESTES_DE_DATA/AT-003.antes.log` | true | `evidence/CHAVE_SEM_ECO_E_TESTES_DE_DATA/AT-003.log` · `evidence/CHAVE_SEM_ECO_E_TESTES_DE_DATA/AT-003.sabotagem.log` |
| AT-004 | Depois de um valor aceito, vazio ou recusado, cada um dos dois scripts **shall continue to** deixar a exibição ligada e sair com o código de hoje (0, 1 e 1) | `evidence/CHAVE_SEM_ECO_E_TESTES_DE_DATA/AT-004.antes.log` | true | `evidence/CHAVE_SEM_ECO_E_TESTES_DE_DATA/AT-004.log` · `evidence/CHAVE_SEM_ECO_E_TESTES_DE_DATA/AT-004.sabotagem.log` |
| AT-005 | **If** o terminal não deixa ler o estado ou desligar a exibição (`stty` falha), **then** cada um dos dois scripts **shall** sair 1, dizer "Nada foi gravado" e não pedir o segredo | `evidence/CHAVE_SEM_ECO_E_TESTES_DE_DATA/AT-005.antes.log` | true | `evidence/CHAVE_SEM_ECO_E_TESTES_DE_DATA/AT-005.log` · `evidence/CHAVE_SEM_ECO_E_TESTES_DE_DATA/AT-005.sabotagem.log` |
| AT-006 | **While** a exibição do terminal está ligada, o ajudante de terminal dos testes **shall** esperar antes de digitar, e reprovar com o motivo se ela não desligar no prazo | `evidence/CHAVE_SEM_ECO_E_TESTES_DE_DATA/AT-006.antes.log` | true | `evidence/CHAVE_SEM_ECO_E_TESTES_DE_DATA/AT-006.log` |
| AT-007 | **While** o dia vira entre a carga do módulo e a execução, os testes de `test_f62_decisao.py` e `test_f62_fatia.py` que usam a data **shall** passar | `evidence/CHAVE_SEM_ECO_E_TESTES_DE_DATA/AT-007.antes.log` | true | `evidence/CHAVE_SEM_ECO_E_TESTES_DE_DATA/AT-007.log` · `evidence/CHAVE_SEM_ECO_E_TESTES_DE_DATA/AT-007.sabotagem.log` · `evidence/CHAVE_SEM_ECO_E_TESTES_DE_DATA/VIRADA-82.log` |
| AT-008 | Nenhum módulo de `tests/` **shall** calcular a data do dia na carga | `evidence/CHAVE_SEM_ECO_E_TESTES_DE_DATA/AT-008.antes.log` | true | `evidence/CHAVE_SEM_ECO_E_TESTES_DE_DATA/AT-008.log` |
| AT-009 | As suítes da F28, da F42 e da F62 **shall continue to** passar no bash 3.2, com os `assertNotIn` do segredo presentes | `evidence/CHAVE_SEM_ECO_E_TESTES_DE_DATA/AT-009.antes.log` | true | `evidence/CHAVE_SEM_ECO_E_TESTES_DE_DATA/AT-009.log` · `evidence/CHAVE_SEM_ECO_E_TESTES_DE_DATA/GATE.log` |
| AT-010 | O pacote **shall** ter os arquivos novos no `MANIFEST.txt` e a skill alterada com versão nova | `evidence/CHAVE_SEM_ECO_E_TESTES_DE_DATA/AT-010.antes.log` | true | `evidence/CHAVE_SEM_ECO_E_TESTES_DE_DATA/AT-010.log` · `evidence/CHAVE_SEM_ECO_E_TESTES_DE_DATA/GATE.log` |

**Verify Gate (`sdd/bin/verify-gate.sh <DEFINE>`):** exit 0 · `evidence/CHAVE_SEM_ECO_E_TESTES_DE_DATA/GATE.log`

---

## Final Status

### Overall: ✅ COMPLETE

Pronto para a `sdd-release`. Na release, a F48 é encerrada junto com a F75 (Roberto, 2026-12-17).

---

## Next Step

`sdd-release` (chave e token fora da tela; testes de data que passam na virada do dia)

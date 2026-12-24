# BUILD REPORT: SDD_DESIGN_CONFERIDO_s3, fatia 3 da F88 (DESIGN conferido)

> A fatia tem quatro partes.
> - **Recuperação por efeito (D5).** O template do DESIGN ganha `## Recuperação` (`| # | Efeito | Como desfazer |
>   Reversível? |`), logo depois do manifest e ligada a ele pelo `#`. O `design-lint.py` reprova a linha do manifest em
>   `supabase/migrations/`, `supabase/functions/` ou no glob `layers: sql:` sem a linha de Recuperação, com qualquer
>   número de camadas, e a linha de Recuperação fora da forma.
> - **Interfaces entre camadas (D5).** `## Interfaces entre camadas` (`| Interface | Assinatura | Formato da resposta |
>   Quem chama | Criada em (# do manifest) |`) é exigida quando o manifest toca 2 ou mais camadas de `layers:`, contadas
>   pela mesma função do `report-lint.py`.
> - **Premissas (D6), só no texto.** Cada decisão lista as premissas com origem (`codigo`, `dados`, `documentado`,
>   `informado`) e estado (`conferida`, `pendente`); a `sdd-design` oferece a sondagem só leitura com as travas da S20.
> - **Os 5 pontos ✨ da s2.** A ação `REVISAO_DESIGN` do drive cita a `classe`; a skill do drive tem o roteiro do
>   BLOQUEADO por DESIGN mudado; o lint do ledger diz qual célula falta; o `loop` diz quando a chave do DESIGN falta no
>   META; a nota do Advisor Ledger do template web não cita o que o starter não tem.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | SDD_DESIGN_CONFERIDO_s3 |
| **Date** | 2026-12-23 |
| **Author** | build-agent (fluxo encadeado) |
| **DEFINE** | [DEFINE_SDD_DESIGN_CONFERIDO_s3.md](../features/DEFINE_SDD_DESIGN_CONFERIDO_s3.md) (1.0) |
| **DESIGN** | [DESIGN_SDD_DESIGN_CONFERIDO_s3.md](../features/DESIGN_SDD_DESIGN_CONFERIDO_s3.md) (1.2) |
| **Status** | Complete |

---

## Summary

| Metric | Value |
|--------|-------|
| **Tasks Completed** | 22/22 (File Manifest) |
| **Files Created** | 6 novos (o teste e as 5 fixtures de `sdd/fixtures/f88s3/`), 16 alterados no manifest e 3 fora dele (ver Deviations) |
| **Lines of Code** | `design-lint.py` 764 (+168 −11); `report-lint.py` 1001 (+21 −10); `sdd-drive.sh` (+6 −3); `sdd-fluxo.sh` (+7 −2); `ledger-revisao-lint.sh` (+5 −2); `test_f88_s3_interfaces_recuperacao.py` 556 (novo) |
| **Build Time** | 1 dia (2026-12-23) |
| **Tests Passing** | 34 testes da s3; módulos vizinhos: ver Verification Results |
| **Agents Used** | (direct): o build-agent na sessão da frente |

---

## Landmines lidas no build

| Superfície | LM-nnn | Veredito | Como / onde |
|------------|--------|----------|-------------|
| `MANIFEST.txt` | LM-037 | ✔ tratado | o teste e as 5 fixtures novas listados; `publish-gate` G3 verde |
| versão das 2 skills | LM-061 | ✔ tratado | `sdd-design` 2.19.0 e `sdd-drive` 1.1.0; 4 testes que fixavam a versão atualizados (linhas 18 a 21) |
| `web/MODO_WEB.md` | LM-053 | ✔ tratado | a variante web ganhou as mesmas regras, e o detalhe da sondagem foi para `web/references/design-protocol.md` |
| `SKILL.md` gerado ≤ 500 linhas | LM-038 | ✔ tratado | o `MODO_WEB.md` foi de 490 para 484 linhas: os rótulos da decisão e as colunas do manifest foram condensados para caber o texto novo; o `test_at007` gera o starter e confere |
| regra nova reprova DESIGN montado à mão | LM-091 | ✔ tratado | as regras só disparam com caminho de migration ou edge, ou com `layers:` preenchido; os DESIGNs de teste e do self-test não têm nenhum dos dois |
| `shall continue to` com o antes verde | LM-092 | ✔ tratado | `AT-005.antes.log` verde (exit 0) |
| caminho no Windows | LM-064 | ✔ tratado | `caminhos_da_celula` troca `\` por `/` e normaliza; o `git show` do teste usa `.as_posix()`; a mensagem do lint não traz caminho de erro do sistema (Issues 5) |
| heredoc no Windows | — | ✔ tratado | `RaioDoHeredocNoWindows` verde nos módulos vizinhos |
| número longo no pacote | — | ✔ tratado | o nome da migration da fixture tinha 14 dígitos e o `publish-gate` barrou (Issues 6) |

---

## Candidatos ao playbook

```text
<<<CANDIDATO_PLAYBOOK
secao: Scripts / testes
sup: `report-lint.py` de mentira `design-lint.py` `exec` `sys.exit`
regra: Script que carrega funções de outro script de `sdd/bin/` não executa o módulo inteiro: os testes e o self-test do drive põem ali um falso que sai 0 no topo, e o `exec` do módulo inteiro faz o chamador sair 0 calado (o lint aprovaria sem conferir nada). **Do instead:** pegar pelo `ast` só os imports e as funções que usa, reprovar com o motivo quando uma falta, e pôr os falsos dos testes como "saída de mentira + o código de verdade depois".
evidencia: sdd/reports/BUILD_REPORT_SDD_DESIGN_CONFERIDO_s3.md (Issues Encountered, item 2)
ficha: —
mordeu_antes: —
>>>
```

---

## Task Execution with Agent Attribution

| # | Task | Agent | Status | Duration | Notes |
|---|------|-------|--------|----------|-------|
| 1–2 | `report-lint.py` (função de camadas compartilhada) e `design-lint.py` (Recuperação, Interfaces, `sem_cerca`) | (direct) | ✅ Complete | - | 11bdf623, 5b5f5e9b |
| 3–4 | os 2 templates do DESIGN | (direct) | ✅ Complete | - | 11bdf623 |
| 5–7 | skill `sdd-design`, `web/MODO_WEB.md` e `web/references/design-protocol.md` | (direct) | ✅ Complete | - | 11bdf623 |
| 8–11 | os 5 pontos ✨ (`sdd-drive.sh`, skill do drive, `ledger-revisao-lint.sh`, `sdd-fluxo.sh`) | (direct) | ✅ Complete | - | 11bdf623 |
| 12–17 | fixtures e o teste da s3 | (direct) | ✅ Complete | - | 11bdf623, 666d8b6e |
| 18–21 | testes que fixam a versão das skills | (direct) | ✅ Complete | - | 11bdf623 |
| 22 | `MANIFEST.txt` | (direct) | ✅ Complete | - | 11bdf623 |

---

## Seleção de modo

| Item | Valor |
|---|---|
| Sinais | 22 itens; o código fica no `design-lint.py`, o resto é texto de template, de skill, fixture e teste |
| Recomendação | default: um agente na sessão da frente; o risco está no contrato entre os leitores do manifest e das camadas, que pede uma visão só |
| Decisão do usuário | o pedido da frente liga o pipeline automático (`flow.autonomous: true` local) |
| Refatorar | ligado (padrão) |

---

## Drift detectado

nenhum

---

## Files Created

| File | Lines | Agent | Verified | Notes |
| ---- | ----- | ----- | -------- | ----- |
| `tests/test_f88_s3_interfaces_recuperacao.py` | 556 | (direct) | ✅ | AT-001 a AT-010, 30 testes |
| `sdd/fixtures/f88s3/DESIGN_MIGRATION_COM_RECUPERACAO.md` e `_SEM_RECUPERACAO.md` | 129 e 120 | (direct) | ✅ | migration e edge com e sem `## Recuperação` |
| `sdd/fixtures/f88s3/projeto/` | 3 arquivos | (direct) | ✅ | `sdd/config.yaml` com `api`, `ui` e `sql`; o DESIGN de 3 camadas com e sem `## Interfaces entre camadas` |
| `sdd/bin/design-lint.py` | 764 | (direct) | ✅ | alterado: `lint_recuperacao_interfaces`, `carregar_report_lint` pelo `ast`, `raiz_do_projeto`, a cópia da `sem_cerca` |
| `sdd/bin/report-lint.py` | 1001 | (direct) | ✅ | alterado: `caminhos_da_celula` e `camadas_dos_caminhos`, as funções dos 2 leitores; o `ler_mapa` com a camada vazia |

---

## Verification Results

### Lint

lint: slot vazio

**Status:** ⏭️ Skipped

### Typecheck

N/A: slot vazio.

**Status:** ⏭️ Skipped

### Testes

| Rodada | Testes | Falhas | Causa |
|---|---|---|---|
| 1 (sessão, a s3 sozinha) | 29 | 8 | 7 do próprio teste (a nota do topo da fixture cita os títulos das seções) e 1 do código: o `ler_mapa` quebrava com a camada vazia (Issues 3) |
| 2 (sessão, 21 módulos vizinhos do lint, do drive, do fluxo, do ledger, do gerador e do report-lint) | 705 | 3 | o `test_fluxo` copiava o `design-lint.py` sem o `report-lint.py` ao lado (Issues 4) |
| 3 (sessão, `test_fluxo.SeguirDoDrive` e o AT-002) | 11 | 0 | commit `11bdf623` |
| 4 (sessão, a s3 depois do R2 e da fixture renomeada) | 29 | 0 | commit `666d8b6e` |
| 5 (sessão, a s3 depois do N1) | 30 | 0 | commit `9773ad8f`; os logs `AT-NNN.log` são desta árvore |
| 6 (sessão, Verify Gate completo sobre `81f4f52c`) | 5017 | 4 (12 pulados) | `test_f17c_textos` (o molde cita `functions/`), `test_f22_versao` (a skill do drive cita um `LM-nnn`), `test_f30_agents_qualidade` (a cópia do `ler_mapa` no `qualidade-regras.sh`) e o `test_python_resolver.Limpeza` (guarda do `rm` da sessão) (Issues 7) |
| 7 (sessão, a s3 e os 5 módulos das 3 falhas) | 110 | 0 | os 3 consertos |
| 8 (sessão, depois do conserto da barra no fim: os 3 da F88, os 3 do report-lint, design-lint, drive, fluxo, agents_qualidade, f17c_gerador, f17c_textos e f22_versao) | 539 | 0 (1 pulado) | `evidence/SDD_DESIGN_CONFERIDO_s3/RELEASE-raio-barra.antes.log` (vermelho) e `RELEASE-raio-barra.log` (verde) |
| 9 (Terminal do Roberto, Verify Gate completo sobre `2b3528de`) | suíte inteira | 0 | `evidence/SDD_DESIGN_CONFERIDO_s3/GATE-terminal.txt` (RESULTADO: VERDE) |
| 10 (sessão, depois do merge da origin/main `9bb0e535`, que mudou o `tests/apoio.py` da F75) | 113 | 0 | os 3 da F88 e o `test_f75_chave_e_data` · `evidence/SDD_DESIGN_CONFERIDO_s3/RELEASE-merge-main.log` |

**Verify Gate (`sdd/bin/verify-gate.sh <DEFINE>`):** exit 0 no Terminal do Roberto sobre `2b3528de`, o código final, depois do conserto da barra no fim (Issue 8) e da rodada 5 da revisão (RESULTADO: VERDE) · `evidence/SDD_DESIGN_CONFERIDO_s3/GATE-terminal.txt`. A rodada anterior dele, sobre `d3bc41a0`, também deu verde. Na sessão, só a `Limpeza` falhava, pela guarda do `rm`. O merge seguinte da origin/main só trouxe o `tests/apoio.py` da F75, com um parâmetro opcional que nenhum teste da F88 usa: os 113 testes da F88 e da F75 passaram sobre a árvore juntada.

**Status:** ✅ Pass

---

## Qualidade (avisos)

### Complexidade

- não medido: lizard ausente (não está no PATH) — para medir, instale com `python3 -m pip install lizard` e rode de novo

### Duplicação

- não medido: jscpd ausente (não está no PATH) — para medir, instale com `npm install -g jscpd` e rode de novo

---

## Advisor Ledger

**Consulta:** delivery-review (passo 5c) · 2026-12-23 · `sdd/bin/adversarial-review.sh`
**VERDICT do advisor:** rodada 1 REPROVADO (1 grave, 1 leve): o grave rebatido com evidência, o leve aplicado; rodada 2 (1 grave, 1 médio e 1 médio novo do auditor): os 2 do revisor rebatidos, o do auditor aplicado; rodada 3 (`9773ad8f`): 1 médio, rebatido; rodada 4, com o OK do Roberto para passar do teto (`[D4]`), sobre o código final depois dos 3 consertos do gate (`90f6020a`): 2 médios, rebatidos; rodada 5, com o OK do Roberto (`[D3]`), sobre o conserto da barra no fim que o raio de impacto da release achou (`c0022753`): sem achados; o loop deu PRONTO nas cinco, e a `--conferir` CONFERE com a rodada 5
**Ledger da revisão:** `sdd/reviews/LEDGER_REVISAO_SDD_DESIGN_CONFERIDO_s3.md` (ledger-revisao-lint verde); a coluna `classe` das linhas do código é `—`
**Proveniência:** revisor openrouter:openai/gpt-6.1-sol (a conta do Codex está sem crédito; é o mesmo modelo), auditor
openrouter:deepseek/deepseek-v4-flash; diversidade de modelo; 2º revisor dispensado pela regra. Custo do código: US$ 0,89 nas 5 rodadas (mais uma rodada 2 parada no meio, quando o `publish-gate` pediu a troca do nome da fixture).

| # | Nota | Severidade | Veredito | Evidência |
|---|------|-----------|----------|-----------|
| 1·R1 | `sdd/config.yaml` versionado com `flow.autonomous: true` | HIGH | REBATIDA_EVIDENCIA | `git ls-files sdd/config.yaml` vazio: é o arquivo local da pasta; entrou só no diff congelado, que leva arquivo não rastreado (o mesmo achado da s2) |
| 1·R2 | o `Criada em` inválido não nomeia as camadas, que o AT-004 pede | LOW | APLICADA | `evidence/SDD_DESIGN_CONFERIDO_s3/REVISAO-c1-R2.antes.log` vermelho, `REVISAO-c1-R2.log` verde |
| 2·R1 | o mesmo `sdd/config.yaml` local | HIGH | REBATIDA_EVIDENCIA | `git ls-files sdd/config.yaml` vazio; o `publish-gate` G3 confere o pacote montado do commit contra o `MANIFEST.txt` |
| 2·R2 | `cels[c_file]` sem guarda numa linha truncada do manifest | MED | REBATIDA_EVIDENCIA | `design-lint.py:228` pula a linha com menos células que a coluna `File` antes do índice (já na `origin/main`) |
| 2·N1 | `import` que falha no `report-lint.py` dava traceback | MED | APLICADA | `evidence/SDD_DESIGN_CONFERIDO_s3/REVISAO-c2-N1.antes.log` vermelho, `REVISAO-c2-N1.log` verde |
| 4·R1 | `camadas_do_design` do `report-lint.py` lê o manifest sem pular cerca e pode divergir do `design-lint.py` | MED | REBATIDA_ESCOPO | já estava na `origin/main` (`report-lint.py:487`); o AT-005 exige a contagem de antes; pendência na ficha da frente |
| 4·N1 | `## Recuperação` só com `N.A. — <motivo>` reprovaria | MED | REBATIDA_EVIDENCIA | `tem_dados` conta só linha de tabela; o DESIGN com as 2 seções em N.A. passa (exit 0) |
| 3·R1 | o teste compara com um commit fixo e quebraria sem o histórico do git | MED | REBATIDA_EVIDENCIA | a CI roda a suíte no checkout com `fetch-depth: 0` (`release.yml:75`, `:171`); a s1 e a s2 fazem o mesmo e passaram na v2.71.2 |

A revisão do DESIGN teve 3 rodadas (D1 a D3), 3 achados graves aplicados no DESIGN (classe `contradiz-contexto` em 2
e `—` no do auditor) e a conclusão `concluída: rodada=D3` com o hash da v1.2. Custo: US$ 0,41.

---

## Segurança

| Item | Decisão | Motivo |
|---|---|---|
| S20 agente com poder demais e sem teto | aplicado | a sondagem só leitura tem as travas escritas nas 2 variantes da skill e conferidas pelo AT-008: a consulta mostrada antes, o OK da pessoa (`[D1 · não se desfaz]`), nenhuma escrita, uma consulta por premissa, só contagem ou formato, a credencial fora do DESIGN, da consulta e do trace |
| S05 texto de usuário montado em SQL | recusado | a fatia não tem campo de usuário nem monta SQL com texto de terceiros; a consulta da sondagem é escrita pelo agente e fica sob a S20 |

---

## Decidi sozinho (recibos do fluxo encadeado)

| Decisão | Como desfazer |
|---|---|
| O `design-lint.py` pega do `report-lint.py` só os imports e as 3 funções, pelo `ast`, em vez de executar o módulo: um falso que sai 0 no topo fazia o lint sair 0 calado; o DESIGN já mandava reprovar o `report-lint.py` "que não carrega" | voltar ao `exec` do arquivo inteiro |
| Os falsos do `report-lint.py` no self-test do drive e em 3 testes passam a ser "saída de mentira + o código de verdade depois" | voltar o falso curto e aceitar o lint vermelho nesses cenários |
| O `ler_mapa` do `report-lint.py` foi consertado (a camada vazia quebrava): o defeito já estava na `origin/main` e o lint novo passou a depender dele | voltar a linha |
| O `sdd/config.yaml` achado e ilegível reprova o DESIGN (o R1 da D2), testado com uma pasta no lugar do arquivo, que falha ao abrir em todo sistema | — |
| A sondagem é uma pergunta `[D1 · não se desfaz]`; a `[D3 · custo ou risco]` do rascunho não existe no catálogo | trocar a marca nas 2 variantes |
| O teste da s2 que fixava a frase antiga do `loop` no caso "outro DESIGN no META" passou a esperar a frase nova da chave ausente (ponto ✨ 5) | voltar a frase no `sdd-fluxo.sh` e no teste |
| Não registrei as linhas `revisor2: dispensado` das rodadas D1 a D3: o `loop` e o lint do ledger aceitaram sem elas | acrescentá-las no ledger |

---

## Issues Encountered

| # | Issue | Resolution | Time Impact |
|---|-------|------------|-------------|
| 1 | Na revisão do DESIGN, 3 graves em 2 rodadas: o caminho escrito com `.\` ou com `./` no meio escapava da regra (D1) e o `sdd/config.yaml` ilegível valia como "sem `layers:`" (D2) | aplicados no DESIGN (v1.1 e v1.2); a D3 veio sem achado | médio |
| 2 | O `design-lint.py` carregava o `report-lint.py` com `exec` do arquivo inteiro: com o falso do self-test do drive e dos testes (`import sys; sys.exit(0)`), o lint saía 0 sem conferir nada, e com o falso do `test_drive` imprimia a saída dele | `carregar_report_lint` pega só imports e as 3 funções pelo `ast` e reprova quando falta uma; os falsos ganharam o código de verdade depois da saída de mentira | médio |
| 3 | O `ler_mapa` do `report-lint.py` quebrava (`IndexError`) com uma camada sem valor (`ui:`), porque `"" in "\"'"` é verdadeiro; já estava na `origin/main` | `if v[:1] and …`; caso "layers: vazio" no `test_at005` | pequeno |
| 4 | 3 testes do `test_fluxo.SeguirDoDrive` copiavam o `design-lint.py` sem o `report-lint.py` ao lado e passaram a parar no lint | o teste copia os dois, como num projeto instalado | pequeno |
| 5 | A mensagem "não consegui carregar" trazia o texto do erro do sistema, com o caminho absoluto (no Windows, com `\`) | a mensagem leva só o motivo (`strerror` ou a mensagem do `SyntaxError`) | pequeno |
| 7 | O Verify Gate na sessão pegou 3 leitores que a s3 não previu: o `test_f17c_textos` barra `functions/` nos moldes do Open (sobra de outro projeto), o `test_f22_versao` barra `LM-nnn` nas skills, e o `test_f30_agents_qualidade` exige o `ler_mapa` do `qualidade-regras.sh` igual ao do `report-lint.py` | os 2 templates citam as pastas sem a barra no fim (`supabase/migrations` e `supabase/functions`); a skill do drive diz a regra pelo texto; a cópia do `qualidade-regras.sh` recebeu a mesma linha | pequeno |
| 8 | O raio de impacto da release achou que a `normpath` do `caminhos_da_celula` tirava a barra do fim de uma pasta (`src/api/` virava `src/api`): o `report-lint` contava menos camadas que antes da s3 (o `src/api/**` não casava mais), e uma linha do manifest só com `supabase/migrations/` escapava da regra da Recuperação | a barra do fim volta depois da `normpath`; 3 testes novos (AT-002 e AT-005) vermelhos antes e verdes depois | pequeno |
| 9 | A CI da tag v2.72.0 reprovou no Windows (fatia 7/16) os 3 casos de `test_at002_caminho_escrito_de_outro_jeito_cai_na_regra_com_barra_normal`: o teste exigia nenhuma `\` na mensagem inteira, e o lint repete o caminho do DESIGN como veio (`D:\a\_temp\...`), igual à v2.71.3; o caminho do manifest saía certo | o teste olha só os caminhos do manifest citados na mensagem, e um caso novo imita no Mac o caminho do DESIGN com `\`; `evidence/SDD_DESIGN_CONFERIDO_s3/RELEASE-windows-barra.antes.log` (vermelho) e `RELEASE-windows-barra.log` (verde); publicado na v2.72.1 (a tag v2.72.0 ficou sem Release) | pequeno |
| 6 | O `publish-gate` barrou o nome da migration das fixtures (`<14 dígitos>_pedidos.sql`), pela regra de números com 11 ou mais dígitos | a fixture usa `0001_pedidos.sql`; a rodada 2 da revisão do código, que já tinha começado, foi parada e rodada de novo sobre `666d8b6e` | pequeno |

---

## Deviations from Design

| Deviation | Reason | Impact |
|-----------|--------|--------|
| `tests/test_drive.py`, `tests/test_fluxo.py` e `tests/test_f88_design_conferido.py` mudaram sem estar no manifest | o falso do `report-lint.py` (ou a falta dele) ao lado do `design-lint.py` (Issues 2 e 4) | 1 a 3 linhas em cada |
| `sdd/bin/qualidade-regras.sh` mudou sem estar no manifest | a cópia do `ler_mapa`, que um teste mantém igual à do `report-lint.py` (Issues 7) | 1 linha |
| `tests/test_f88_s2_classe_condicionais.py` mudou além do falso | a frase nova do `loop` (ponto ✨ 5) | 3 linhas |
| `carregar_report_lint` pelo `ast`, e não pelo `exec` do arquivo | Issues 2; cabe no que o DESIGN escreveu ("sem rodar o `main`"; "que não carrega ⇒ 🛑") | nenhum |

---

## Contrato de aceite (C2) e avaliador de contexto fresco (C1)

**Camadas do manifest:** 1 (o projeto não tem `layers:` no `sdd/config.yaml`; tudo é `sdd/bin/`, skills, moldes e testes)
**Contrato de aceite (passo 1.5 da `sdd-build`):** N.A. (1 camada)
**Veredito do avaliador (C1):** N.A. (1 camada)

avaliador: N.A. (1 camada)

---

## Acceptance Test Verification

O "Antes" de cada AT é o mesmo comando rodado numa árvore no commit e2f9fa35 (o DESIGN concluído, sem o código do
Build), com o teste e as fixtures novos copiados. O AT-005 (`shall continue to`) saiu verde; os outros 9 saíram
vermelhos por falta do comportamento novo. As 4 sabotagens da tabela do DESIGN foram pegas:
`evidence/SDD_DESIGN_CONFERIDO_s3/AT-002.sabotagem.log`, `AT-003.sabotagem.log`, `AT-004.sabotagem.log` e
`AT-006.sabotagem.log`.

| ID | Critério (EARS, verbatim do DEFINE) | Antes | Resultado | Evidência |
|----|-------------------------------------|-------|-----------|-----------|
| AT-001 | The system **shall** trazer, em `sdd/templates/DESIGN_TEMPLATE.md` e em `.agents/skills/sdd-design/web/assets/DESIGN_TEMPLATE.md`, a seção `## Interfaces entre camadas` com a tabela `\| Interface \| Assinatura \| Formato da resposta \| Quem chama \| Criada em (# do manifest) \|`, a seção `## Recuperação` com a tabela `\| # \| Efeito \| Como desfazer \| Reversível? \|`, cada uma com a regra de quando é exigida e o `N.A. — <motivo>` (na Recuperação, com o backup como estratégia, a restauração conferida), e a lista `**Premissas:**` no bloco da decisão, com as 4 origens e os 2 estados; e **shall continue to** trazer o manifest com as mesmas colunas de hoje | `evidence/SDD_DESIGN_CONFERIDO_s3/AT-001.antes.log` | true | `evidence/SDD_DESIGN_CONFERIDO_s3/AT-001.log` |
| AT-002 | **If** uma linha do manifest tem o arquivo em `supabase/migrations/`, em `supabase/functions/` ou casando o glob `layers: sql:`, e `## Recuperação` não tem linha com o mesmo `#`, **then** o `design-lint.py` **shall** sair 1 com o `#` e o caminho de cada linha sem recuperação, com qualquer número de camadas (inclusive sem `sdd/config.yaml`) | `evidence/SDD_DESIGN_CONFERIDO_s3/AT-002.antes.log` | true | `evidence/SDD_DESIGN_CONFERIDO_s3/AT-002.log` |
| AT-003 | **If** uma linha de `## Recuperação` cita um `#` que não existe no manifest, tem `Reversível?` diferente de `sim` e de `não`, ou tem `Como desfazer` vazio, só traço ou com chaves de molde (também na operação irreversível, que precisa da estratégia escrita), **then** o `design-lint.py` **shall** sair 1 com o `#` e o motivo | `evidence/SDD_DESIGN_CONFERIDO_s3/AT-003.antes.log` | true | `evidence/SDD_DESIGN_CONFERIDO_s3/AT-003.log` |
| AT-004 | **If** o manifest toca 2 ou mais camadas de `layers:` do `sdd/config.yaml` do projeto do DESIGN e `## Interfaces entre camadas` falta, não tem linha de dados ou tem `Criada em` que não é `#` do manifest nem `existente`, **then** o `design-lint.py` **shall** sair 1 nomeando as camadas tocadas | `evidence/SDD_DESIGN_CONFERIDO_s3/AT-004.antes.log` | true | `evidence/SDD_DESIGN_CONFERIDO_s3/AT-004.log` |
| AT-005 | The system **shall continue to** aprovar no `design-lint.py` o DESIGN de 1 camada sem efeito persistente sem nenhuma das 2 seções, e o de 2 camadas quando o projeto não tem `layers:` preenchido; dar a cada um dos 91 DESIGNs do repositório o exit de antes, com a lista de exceções do teste de acervo sem crescer; e, com as tabelas novas (que também têm `#`) logo depois do manifest, o `sdd-drive.sh` **shall continue to** semear o número do `**Total Files:**` e o `report-lint.py` a contar as mesmas camadas | `evidence/SDD_DESIGN_CONFERIDO_s3/AT-005.antes.log` | true | `evidence/SDD_DESIGN_CONFERIDO_s3/AT-005.log` |
| AT-006 | **If** `## Recuperação`, `## Interfaces entre camadas` ou a linha de migration aparecem só dentro de bloco cercado (cerca de 4 ou mais crases com uma linha de 3 crases dentro, cerca com rótulo, ou cerca de tis), **then** o `design-lint.py` **shall** ignorá-los como a `sem_cerca` do `sdd-fluxo.sh` ignora: a seção cercada não atende a regra, e a migration cercada não a dispara | `evidence/SDD_DESIGN_CONFERIDO_s3/AT-006.antes.log` | true | `evidence/SDD_DESIGN_CONFERIDO_s3/AT-006.log` |
| AT-007 | The system **shall** fazer a `sdd-design` (passos e checklist do `SKILL.md`, `web/MODO_WEB.md` e o que de `web/references/` trata das seções) pedir as 2 seções novas com as regras de quando são exigidas e as premissas com origem e estado, com o vocabulário da `sdd-investigar`; e **shall continue to** gerar o `SKILL.md` da `sdd-design` com até 500 linhas, sem citar `sdd/patterns/` na variante web | `evidence/SDD_DESIGN_CONFERIDO_s3/AT-007.antes.log` | true | `evidence/SDD_DESIGN_CONFERIDO_s3/AT-007.log` |
| AT-008 | **If** uma premissa `pendente` está numa decisão de superfície de risco, **then** a `sdd-design` (nas 2 variantes) **shall** oferecer, antes de gravar o DESIGN, a sondagem só leitura com: a consulta mostrada antes de rodar, o OK da pessoa, nenhuma escrita (nem grava, nem apaga, nem altera esquema), uma consulta por premissa, resultado só em contagem ou formato (nunca o valor de um registro), a credencial de conexão fora do DESIGN, da consulta mostrada e do trace, e a premissa mantida `pendente` quando a pessoa recusa ou não há acesso (S20) | `evidence/SDD_DESIGN_CONFERIDO_s3/AT-008.antes.log` | true | `evidence/SDD_DESIGN_CONFERIDO_s3/AT-008.log` |
| AT-009 | The system **shall** fazer o texto da ação `REVISAO_DESIGN` do `sdd-drive.sh` e da skill `sdd-drive` dizer que cada nota vai ao ledger da revisão com a `classe` do revisor na 8ª coluna; e a skill `sdd-drive` **shall** trazer o roteiro do BLOQUEADO da revisão do DESIGN por DESIGN mudado, com a pergunta `[D4 · limite de tentativas]` sobre mais uma rodada com `--teto` maior | `evidence/SDD_DESIGN_CONFERIDO_s3/AT-009.antes.log` | true | `evidence/SDD_DESIGN_CONFERIDO_s3/AT-009.log` |
| AT-010 | **If** a linha do ledger tem 7 células sob o cabeçalho de 8, **then** o `ledger-revisao-lint.sh` **shall** dizer "falta a célula `classe`" (e **shall continue to** dizer "falta a célula `dano`" com menos de 7); **if** o META da revisão não tem a chave deste DESIGN, **then** o `loop` **shall** dizer que a chave falta, não "≠ o atual"; e a nota do Advisor Ledger no template web **shall** descrever o registro sem citar `sdd/reviews` nem o `sdd-fluxo.sh` | `evidence/SDD_DESIGN_CONFERIDO_s3/AT-010.antes.log` | true | `evidence/SDD_DESIGN_CONFERIDO_s3/AT-010.log` |

**Sem prova:** os testes mostram que o lint cobra as seções e que a skill pede as premissas e a sondagem com as travas,
mas não que um agente de verdade ofereça a sondagem no momento certo, nem que o cron e a escrita em dado de produção
(que o lint não reconhece pelo caminho) ganhem linha de Recuperação; isso fica com a skill e o revisor do DESIGN. O
eval do Prompt 1 e a cronometragem manual seguem com o mantenedor.

---

## Final Status

### Overall: ✅ COMPLETE

**Completion Checklist:**

- [x] All tasks from manifest completed
- [x] All verification checks pass
- [x] All tests pass
- [x] No blocking issues
- [x] Acceptance tests verified — todo `true` com evidência lida (nenhum "por raciocínio")
- [x] Avaliador de contexto fresco: N.A. (1 camada)
- [x] Pronto para a `sdd-release`

---

## Next Step

**If Complete:** `sdd-release` da F88 s3, a última fatia: interfaces entre camadas, recuperação por efeito, premissas e
os 5 pontos da s2.

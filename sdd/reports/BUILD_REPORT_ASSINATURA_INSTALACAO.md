# BUILD REPORT: ASSINATURA_INSTALACAO, assinatura conferida na instalação e na atualização

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | ASSINATURA_INSTALACAO (F55, 1ª etapa) |
| **Date** | 2026-12-09 |
| **DEFINE** | [DEFINE_ASSINATURA_INSTALACAO.md](../features/DEFINE_ASSINATURA_INSTALACAO.md) |
| **DESIGN** | [DESIGN_ASSINATURA_INSTALACAO.md](../features/DESIGN_ASSINATURA_INSTALACAO.md) |
| **Status** | Complete |

---

## Summary

Quem instala ou atualiza pelos comandos dos documentos fica numa versão publicada, com a assinatura conferida:

- **Branch `publicada`:** o `release.yml` a avança para o commit da versão depois que a Release está no ar
  (`scripts/avancar-publicada.sh`). Ela nunca recua, e um avanço recusado deixa o job vermelho com o comando manual.
- **`init`:** confere a assinatura com as regras do `upgrade`, antes da confirmação, e grava a linha `assinatura:`.
- **Comparação:** cobre todo arquivo do pacote que chega ao projeto ou serve de modelo, no `init` e no `upgrade`.
- **Quem instalou pela `main`:** o `upgrade` aceita a versão publicada quando os arquivos são iguais; diferentes, recusa
  sem escrever e manda esperar a próxima versão.
- **Documentos:** 2 READMEs, guia do aluno, 2 quickstarts e 2 `upgrade.md` com os comandos novos e o limite da conferência.
- **Aviso de versão nova:** o `versao-nova.sh` só anuncia a versão que está na ponta da `publicada`.
- **Windows, pasta com apóstrofo:** a versão do clone, o `upgrade --de vX.Y.Z` e os comandos mostrados funcionam com
  `C:\Users\Ana d'Ávila`. Achado no envio da v2.47.0, que não saiu por isso.
- **Job do Mac:** limite de 75 para 120 minutos, provisório até a F56.

---

## Landmines lidas no build

| Superfície | LM-nnn | Veredito | Como / onde |
|------------|--------|----------|-------------|
| as do DESIGN (`## Landmines aplicáveis`) | LM-001, LM-002, LM-006, LM-009, LM-012, LM-013, LM-031, LM-037, LM-042, LM-050, LM-065, LM-068, LM-070, LM-073 | ✔ tratado | como a tabela do DESIGN diz; suíte inteira no checkout, sem edição com suíte rodando |

---

## Candidatos ao playbook

- **Teste que executa bloco de documento escreve onde o bloco manda:** um bloco antigo criou `/tmp/sdd-open` fora da
  área do teste. O executor de blocos recusa caminho absoluto antes de rodar.
- **Falha ao ler não é "não deu para conferir":** depois que a assinatura foi aprovada, pasta sem permissão, entrada
  apagada ou pacote que não abre têm de reprovar; tratadas como aviso, desligavam a conferência.

---

## Seleção de modo

| Item | Valor |
|---|---|
| Sinais | 2 workflows, 1 script novo, 3 arquivos da linha de comando, 8 documentos, 1 teste novo |
| Recomendação | default |
| Decisão do usuário | pipeline autônomo até a Release; release e push autorizados com tudo ok (Roberto, 09/12/2026) |
| Refatorar | ligado |

---

## Drift detectado

nenhum: o DESIGN v1.3 já traz os achados das revisões, os do raio de impacto, o conserto do Windows e os 22 arquivos.

---

## Files Created

| File | Verified |
|------|----------|
| `scripts/avancar-publicada.sh` | ✅ |
| `tests/test_f55_assinatura_instalacao.py` | ✅ |

---

## Verification Results

lint: slot vazio (o repositório não tem `project.lint_cmd`)
tipos: slot vazio

**Suíte inteira:** 3.896 testes, exit 0, 10 pulados, em `782c2a9` · `evidence/ASSINATURA_INSTALACAO/SUITE.log`
**Depois dos 2 consertos do raio de impacto (`2b2a95a`):** a suíte inteira não foi repetida na máquina; rodaram o Verify
Gate e mais 10 suítes ligadas aos arquivos alterados, todas exit 0 · `evidence/ASSINATURA_INSTALACAO/SUITES_2b2a95a.log`. O `release.yml` roda a suíte inteira
antes de publicar.
**Depois do conserto do Windows (`85c99c7`):** Verify Gate `--strict` 0, mais 13 suítes ligadas ao que mudou, todas exit 0 ·
`evidence/ASSINATURA_INSTALACAO/SUITES_85c99c7.log`. No windows-latest, os 3 módulos ligados ao conserto: 102 testes, 0 falhas · `evidence/ASSINATURA_INSTALACAO/WINDOWS_APOSTROFO.log`.
**publish-gate (modo ci, sobre o pacote montado):** exit 0 · `evidence/ASSINATURA_INSTALACAO/PUBLISH_GATE.log`

---

## Qualidade (avisos)

> Só o código novo ou alterado desde `origin/main` (30d51e2). Aviso: não reprova.

### Complexidade

- não medido: lizard ausente (não está no PATH) — para medir, instale com `python3 -m pip install lizard` e rode de novo
- fora da medição de complexidade (linguagem sem suporte): 4 arquivos

### Duplicação

- não medido: jscpd ausente (não está no PATH) — para medir, instale com `npm install -g jscpd` e rode de novo

---

## Contrato de aceite

N.A. (1 camada): linha de comando, publicação e texto; o repositório não tem `layers:`.

---

## Acceptance Test Verification

| ID | Critério (EARS, resumo do DEFINE) | Antes | Resultado | Evidência |
|----|-----------------------------------|-------|-----------|-----------|
| AT-001 | os comandos de instalar dos documentos, como estão, deixam o pacote na última versão publicada e gravam a versão exata | `evidence/ASSINATURA_INSTALACAO/AT-001.antes.log` (vermelho) | true | `evidence/ASSINATURA_INSTALACAO/AT-001.log` |
| AT-002 | os comandos de atualizar, como estão, levam o pacote e o projeto à versão nova | `evidence/ASSINATURA_INSTALACAO/AT-002.antes.log` (vermelho) | true | `evidence/ASSINATURA_INSTALACAO/AT-002.log` |
| AT-003 | com a Release no ar, o `release.yml` avança a `publicada` para o commit da tag; repetir o job completa o avanço | `evidence/ASSINATURA_INSTALACAO/AT-003.antes.log` (vermelho) | true | `evidence/ASSINATURA_INSTALACAO/AT-003.log` |
| AT-004 | Release que falhou ou versão anterior não move a `publicada`; avanço recusado deixa o job vermelho, com o comando | `evidence/ASSINATURA_INSTALACAO/AT-004.antes.log` (vermelho) | true | `evidence/ASSINATURA_INSTALACAO/AT-004.log` |
| AT-005 | o `init` confere a assinatura antes da confirmação e grava `assinatura: conferida`; com `--dry-run`, nada escreve | `evidence/ASSINATURA_INSTALACAO/AT-005.antes.log` (vermelho) | true | `evidence/ASSINATURA_INSTALACAO/AT-005.log` |
| AT-006 | assinatura reprovada ou arquivo diferente: o `init` e o `upgrade` param antes de escrever, código 2 | `evidence/ASSINATURA_INSTALACAO/AT-006.antes.log` (vermelho) | true | `evidence/ASSINATURA_INSTALACAO/AT-006.log` |
| AT-007 | não dá para conferir: o `init` avisa, segue e grava o motivo; o conserto mostrado para a `main` funciona | `evidence/ASSINATURA_INSTALACAO/AT-007.antes.log` (vermelho) | true | `evidence/ASSINATURA_INSTALACAO/AT-007.log` |
| AT-008 | projeto instalado pela `main` com arquivos iguais aos da versão: o `upgrade` aceita e o `doctor` o indica | `evidence/ASSINATURA_INSTALACAO/AT-008.antes.log` (vermelho) | true | `evidence/ASSINATURA_INSTALACAO/AT-008.log` |
| AT-009 | projeto instalado pela `main` com arquivos não publicados: código 64, nada escrito | `evidence/ASSINATURA_INSTALACAO/AT-009.antes.log` (vermelho) | true | `evidence/ASSINATURA_INSTALACAO/AT-009.log` |
| AT-010 | os 2 READMEs dizem quando a conferência é automática e quando não | `evidence/ASSINATURA_INSTALACAO/AT-010.antes.log` (vermelho) | true | `evidence/ASSINATURA_INSTALACAO/AT-010.log` |
| AT-011 | o `upgrade` continua recusando pacote mais velho, e o `init` não sobrescreve arquivo do aluno | `evidence/ASSINATURA_INSTALACAO/AT-011.antes.log` (verde, shall continue to) | true | `evidence/ASSINATURA_INSTALACAO/AT-011.log` |

**Como os logs foram gravados:** `evidence/ASSINATURA_INSTALACAO/evidencia.sh` roda cada classe do teste final numa cópia de `0e52a34` (antes da
frente) e numa cópia de `2b2a95a`.

**Sabotagens em `782c2a9` (as 5 pegas, `RESULTADO: VERDE`):** AT-001, AT-002, AT-004, AT-006 e AT-009. Logs `AT-nnn.sabotagem.log`.

**Verify Gate (`sdd/bin/verify-gate.sh <DEFINE>`):** exit 0 · `evidence/ASSINATURA_INSTALACAO/verify_gate.log`

**Desempenho:** conferência com `gh` e Release reais (v2.46.1, 610 arquivos): 9,1 s (meta 30 s) ·
`evidence/ASSINATURA_INSTALACAO/CONFERENCIA_REAL.log`

---

## Veredito do avaliador

avaliador: N.A. (1 camada). No lugar dele, as sabotagens, a conferência real e as revisões.

---

## Advisor Ledger

**Ledger da revisão:** `sdd/reviews/LEDGER_REVISAO_ASSINATURA_INSTALACAO.md` (D1 e 6 rodadas do código)
**Proveniência:** revisor codex (gpt-6.1-sol), auditor openrouter deepseek-v4-flash; diversidade de vendor.
**Rodada 5 (pedida pelo Roberto, 09/12/2026):** sobre `2b2a95a`, o código publicado; nenhum achado.
**Rodada 6:** sobre `f7fb733`, só o conserto do Windows; aprovado pelo revisor, 1 achado do auditor rebatido.

| # | Nota | Severidade | Veredito | Evidência |
|---|------|-----------|----------|-----------|
| N1 (D1), F1 a F8 | revisão do DESIGN e revisão fresca com execução | HIGH a LOW | APLICADA | Advisor Ledger do DESIGN |
| R1 (rodada 1) | pasta sem permissão passava | HIGH | APLICADA | `test_pasta_a_mais_sem_permissao_reprova_sozinha` |
| R1 (rodada 2) | nome com quebra de linha passava | HIGH | APLICADA | `test_nome_com_quebra_de_linha_reprova` |
| R2 (rodada 2) | no cenário, a `main` era igual à `publicada` | MED | APLICADA | `AT-002.sabotagem.log` |
| R1 (rodada 3) | corrida entre 2 versões no avanço | HIGH | APLICADA | `test_versao_maior_chega_entre_a_leitura_e_o_envio` |
| N1 (rodada 3) | pasta que não abre ficaria fora da lista | HIGH | REBATIDA_EVIDENCIA | ela entra na lista e reprova; testes no ledger |
| R1 (rodada 4) | pacote assinado que não abre instalava | HIGH | APLICADA | `test_pacote_assinado_que_nao_abre_para` |
| R2 (rodada 4) | comando com apóstrofo no PowerShell | MED | REBATIDA_EVIDENCIA | o `sdd-open.sh` só roda em bash; a evidência citava um teste que, no Windows, falhou com apóstrofo (corrigido em `f7fb733`) |
| N1 (rodada 6) | `raiz_de_clone` compararia texto com quebra de linha | HIGH | REBATIDA_EVIDENCIA | o `$(...)` remove a quebra do fim; teste verde no Mac e no Windows |
| raio de impacto | o aviso de versão nova anunciava tag sem Release | — | APLICADA | `test_o_aviso_so_anuncia_a_versao_que_os_comandos_entregam` |
| raio de impacto | a instalação de teste do `publish-gate`, repetida depois da Release, reprovaria | — | APLICADA | `test_smoke_do_publish_gate_repetido_depois_da_release` |

---

## Segurança

N.A. no Define (linha de comando, sem login, rota ou banco). O `release.yml` usa o token do próprio job; nenhuma
credencial nova.

---

## Issues Encountered

| # | Issue | Resolution | Time Impact |
|---|-------|------------|-------------|
| 1 | 3 falhas na suíte da F51 depois do `init` conferir | log do `gh` limpo no `setUp`; trecho de volta ao README, sem afrouxar asserção | — |
| 3 | a v2.47.0 não saiu: no Windows, a fatia 13 (pasta com apóstrofo) e a fatia 4 (teste acima de 120 s) | `5f2f3f0` e `f7fb733`, provados no windows-latest; publicado como v2.47.1 | 1 envio e 1 dia |
| 2 | a 1ª rodada do Verify Gate saiu 2: o AT-007 da F51 baixa um arquivo real, e o nome do servidor não resolveu | rede de volta, a suíte passou sem mudar código; o gate inteiro foi refeito | 1 rodada do gate |

---

## Deviations from Design

nenhum.

---

## Final Status

### Overall: ✅ COMPLETE

---

## Next Step

**Ready for:** `/sdd-release ASSINATURA_INSTALACAO` (assinatura conferida na instalação e na atualização)

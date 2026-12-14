# BUILD REPORT: ASSINATURA_EM_TODA_SKILL, linha de abertura em toda skill

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | ASSINATURA_EM_TODA_SKILL (F66) |
| **Date** | 2026-12-13 |
| **DEFINE** | [DEFINE_ASSINATURA_EM_TODA_SKILL.md](../features/DEFINE_ASSINATURA_EM_TODA_SKILL.md) |
| **DESIGN** | [DESIGN_ASSINATURA_EM_TODA_SKILL.md](../features/DESIGN_ASSINATURA_EM_TODA_SKILL.md) |
| **Status** | Complete |

---

## Summary

- **Script novo:** `sdd/bin/abertura.sh` junta o `assinatura-frase.sh` (F55) e o `versao-nova.sh` (F22) numa linha curta
  logo depois da versão da skill: `🔏 SDD Open vX.Y.Z · Assinatura RDD conferida <lugar> em <data> · em dia`. Por
  problema, no máximo 3 linhas: ⚠️ assinatura não conferida (a da F55, sem mudança), ⚠️ SDD Open desatualizado (versão do
  projeto, última publicada e o comando), ⚠️ a skill carregada é de outra versão que a do projeto (com o conserto).
  Nunca bloqueia, nunca pergunta, sai 0 sempre; a consulta de versão continua a da F22 (anônima, desligável) e o
  resultado fica guardado fora do projeto até o fim do dia (falha: 1 hora).
- **`assinatura-frase.sh`:** opção nova `--curto`; sem ela, a saída é a mesma de antes.
- **Skills:** as 27 do pacote ganham a instrução `**Abertura.**` (a "Assinatura." das 7 de fase foi trocada por ela),
  com plano B pelo `versao-nova.sh` para projeto sem o script; versão patch em todas. O starter gerado não leva a linha.
- **Sem repetição:** a `sdd-new-session` (passo 6) e a `sdd-release` não repetem o aviso de atraso que a abertura já deu.
- **Documentos:** guia do aluno, os 2 READMEs e os 2 guias de atualização.

---

## Landmines lidas no build

| Superfície | LM-nnn | Veredito | Como / onde |
|------------|--------|----------|-------------|
| as do DESIGN (`## Landmines aplicáveis`) | LM-001, LM-002, LM-035, LM-037, LM-038, LM-052, LM-053, LM-059, LM-061 | ✔ tratado | como a tabela do DESIGN diz; a `sdd-release` ficou com 493 linhas |
| suíte rodando com edição na árvore | LM-003 | ✔ tratado | o relatório foi escrito fora da árvore enquanto a suíte inteira rodava; os commits do meio não mudam arquivo |
| teste com caminho POSIX no Windows | LM-014 | ✔ tratado | o git falso do teste usa `caminho_bash()` do `tests/apoio.py` para o log e o git real |

---

## Candidatos ao playbook

nenhum candidato

---

## Seleção de modo

| Item | Valor |
|---|---|
| Sinais | 1 script novo, 1 script alterado, 27 skills, 5 documentos, gerador do starter, 1 teste novo |
| Recomendação | default |
| Decisão do usuário | pipeline autônomo até a release, pedido pelo Roberto em 2026-12-13 |
| Refatorar | ligado |

revisão do DESIGN: dispensável (2 arquivo(s) novo(s), sem superfície de segurança no manifest); rodada assim mesmo (D1)

---

## Drift detectado

nenhum: o diff cabe nas 12 linhas do manifest do DESIGN. Fora dos testes que fixam versão, `tests/test_f55_assinatura_verificar.py`
(AT009) passou a conferir a linha nova da abertura nas skills, com asserção mais estrita, não mais frouxa.

---

## Files Created

| File | Verified |
|------|----------|
| `sdd/bin/abertura.sh` | ✅ |
| `tests/test_f66_abertura.py` | ✅ |

---

## Verification Results

lint: slot vazio (o repositório não tem `project.lint_cmd`)
tipos: slot vazio

testes: as suítes do gate (`test_f66_abertura` 33, `test_f55_assinatura_verificar`, `test_f22_versao`, `test_conversa`,
`test_check_versions`, `test_docs`, `test_f36s4_auditar_skills`, `test_gerar_starter` 34), todas OK
(`evidence/ASSINATURA_EM_TODA_SKILL/verify-gate-2.log`); suíte inteira: 4.137 testes, OK (11 pulados), em `baa067c` (`evidence/ASSINATURA_EM_TODA_SKILL/suite_inteira.log`).

---

## Qualidade (avisos)

> Só o código novo ou alterado desde `origin/main` (57f54ae). Aviso: não reprova.

### Complexidade

- não medido: lizard ausente (não está no PATH) — para medir, instale com `python3 -m pip install lizard` e rode de novo

### Duplicação

- não medido: jscpd ausente (não está no PATH) — para medir, instale com `npm install -g jscpd` e rode de novo

---

## Contrato de aceite

N.A. (1 camada): linha de comando e texto de skill; o repositório não tem `layers:`.

---

## Acceptance Test Verification

| ID | Critério (EARS, resumo do DEFINE) | Antes | Resultado | Evidência |
|----|-----------------------------------|-------|-----------|-----------|
| AT-001 | toda skill da lista de pastas tem a instrução de abertura com o próprio nome e versão, e o plano B | `evidence/ASSINATURA_EM_TODA_SKILL/AT-001.antes.log` (vermelho) | true | `evidence/ASSINATURA_EM_TODA_SKILL/AT-001.log` |
| AT-002 | conferida e em dia ⇒ linha 🔏 curta com "em dia"; com `--inicio`, a linha da F55 | `evidence/ASSINATURA_EM_TODA_SKILL/AT-002.antes.log` (vermelho) | true | `evidence/ASSINATURA_EM_TODA_SKILL/AT-002.log` |
| AT-003 | não conferida ⇒ a linha ⚠️ da F55, sem mudança | `evidence/ASSINATURA_EM_TODA_SKILL/AT-003.antes.log` (vermelho) | true | `evidence/ASSINATURA_EM_TODA_SKILL/AT-003.log` |
| AT-004 | publicada maior ⇒ ⚠️ com as duas versões e o comando | `evidence/ASSINATURA_EM_TODA_SKILL/AT-004.antes.log` (vermelho) | true | `evidence/ASSINATURA_EM_TODA_SKILL/AT-004.log` |
| AT-005 | skill carregada de outra versão ⇒ ⚠️ com as duas e o conserto | `evidence/ASSINATURA_EM_TODA_SKILL/AT-005.antes.log` (vermelho) | true | `evidence/ASSINATURA_EM_TODA_SKILL/AT-005.log` |
| AT-006 | consulta desligada ⇒ sem rede nem cache, "aviso de versão desligado" | `evidence/ASSINATURA_EM_TODA_SKILL/AT-006.antes.log` (vermelho) | true | `evidence/ASSINATURA_EM_TODA_SKILL/AT-006.log` |
| AT-007 | mesmo dia ⇒ resultado guardado; falha vale 1 hora; cache fora do formato ignorado | `evidence/ASSINATURA_EM_TODA_SKILL/AT-007.antes.log` (vermelho) | true | `evidence/ASSINATURA_EM_TODA_SKILL/AT-007.log` |
| AT-008 | sem rede, cache que não grava, registro corrompido, argumento errado ⇒ sai 0 em até 7 s, sem escrever no projeto | `evidence/ASSINATURA_EM_TODA_SKILL/AT-008.antes.log` (vermelho) | true | `evidence/ASSINATURA_EM_TODA_SKILL/AT-008.log` |
| AT-009 | guia, READMEs e guias de atualização descrevem a linha; nenhum texto novo diz que ela prova | `evidence/ASSINATURA_EM_TODA_SKILL/AT-009.antes.log` (vermelho) | true | `evidence/ASSINATURA_EM_TODA_SKILL/AT-009.log` |
| AT-010 | F55, F22, doctor, new-session e release como na v2.54.2; auditor sem piora | `evidence/ASSINATURA_EM_TODA_SKILL/AT-010.antes.log` (verde em `57f54ae`, sem a frente) | true | `evidence/ASSINATURA_EM_TODA_SKILL/AT-010.log` |

**Antes:** AT-001 a AT-009, cada classe do teste final rodada na árvore de `57f54ae` (sem a frente, por `git archive`)
com o arquivo de teste final, todas vermelhas (exit 1); o depois roda o mesmo comando na árvore da frente. AT-010
(`shall continue to`): as 7 suítes de regressão do gate, verdes em `57f54ae` e verdes na frente; a classe `Regressao` do
teste novo (auditor de skills sem piora) roda no Verify Gate.

**Sabotagens (`sdd/bin/sabotagem.sh`, cópia descartável do último commit):** as três do DESIGN deixaram o teste vermelho
(exit 0 do script em todas).

| AT | Sabotagem | Evidência |
|---|---|---|
| AT-007 | `if [ "${d}" = "${hoje}" ]` virou `if false` (nunca usa o guardado) | `evidence/ASSINATURA_EM_TODA_SKILL/AT-007.sabotagem.log` |
| AT-006 | `DESLIGADA=1; fi` virou `DESLIGADA=""; fi` (o desligado é ignorado) | `evidence/ASSINATURA_EM_TODA_SKILL/AT-006.sabotagem.log` |
| AT-004 | a comparação de versões virou `false` (nunca avisa o atraso) | `evidence/ASSINATURA_EM_TODA_SKILL/AT-004.sabotagem.log` |

**Verify Gate (`sdd/bin/verify-gate.sh --strict <DEFINE>`):** GATE VERDE, exit 0, no commit `baa067c`, o da versão final
(`evidence/ASSINATURA_EM_TODA_SKILL/verify-gate-2.log`; o 1º, no `ae0c3b8`, em `verify-gate-1.log`). Depois do conserto do Windows, GATE VERDE de novo (`evidence/ASSINATURA_EM_TODA_SKILL/verify-gate-v2.55.1.log`).

---

## Veredito do avaliador

avaliador: N.A. (1 camada). No lugar dele, as sabotagens e as rodadas de revisão externa (D1 e as do código).

---

## Advisor Ledger

**Ledger da revisão:** `sdd/reviews/LEDGER_REVISAO_ASSINATURA_EM_TODA_SKILL.md`
**Proveniência:** revisor codex, 2º revisor claude, auditor openrouter deepseek-v4-flash; diversidade de vendor.

| # | Nota | Severidade | Veredito | Evidência |
|---|------|-----------|----------|-----------|
| D1 | R1@claude: Decision 7 fora do escopo escrito | LOW | APLICADA | DEFINE 1.4 (Out of Scope e AT-010) |
| D1 | R2@claude: validar o `version:` lido | LOW | REBATIDA_EVIDENCIA | `versao_de` só devolve X.Y.Z |
| D1 | N1 (auditor): skill ausente no projeto | HIGH | REBATIDA_EVIDENCIA | `test_skill_fora_do_projeto_nao_avisa` |
| R1@codex · R1@claude (rodada 1) | a checar-ambiente mandava a abertura "logo depois da versão", que nela só sai no fim do relatório | MED | APLICADA | `test_lista_completa_de_pastas` |
| R2@codex (rodada 1) | `SDD_OPEN_CACHE` apontando para dentro do projeto gravava nele | MED | APLICADA | `test_cache_dentro_do_projeto_nao_e_gravado` |
| R3@codex · R5@claude (rodada 1) | epoch `08` no cache abortava o script (octal) antes da assinatura | MED | APLICADA | `test_epoch_com_zero_a_esquerda_nao_derruba_a_linha` |
| R2@claude (rodada 1) | sobra da instrução antiga na sdd-seguranca-plataforma | LOW | APLICADA | `test_lista_completa_de_pastas` |
| R3@claude (rodada 1) | matriz dos 24 estados e o pior caso de 3 linhas sem teste | LOW | APLICADA | `test_matriz_dos_24_estados` |
| R4@claude (rodada 1) | leitura de `open.check_updates` divergente | LOW | REBATIDA_EVIDENCIA | mesma leitura de `versao-nova.sh:51-58` |
| N1 (rodada 1) | o `trap` de saída esconderia falha antes da assinatura | HIGH | REBATIDA_EVIDENCIA | sair 0 é o contrato; o único caminho achado era o octal (aplicado); `test_matriz_dos_24_estados` |
| N2 (rodada 1) | opção sem valor engolia a seguinte | MED | APLICADA | `test_opcao_sem_valor_nao_engole_a_seguinte` |
| R1@codex · R3@claude (rodada 2) | destino do cache que é atalho ou pasta levava o `mv` para dentro dele | HIGH | APLICADA | `test_destino_do_cache_que_e_atalho_ou_pasta` |
| R2@codex (rodada 2) | caminho do cache com `..` terminando no projeto | HIGH | APLICADA | `test_cache_com_ponto_ponto_que_cai_no_projeto` |
| R3@codex (rodada 2) | duas aberturas ao mesmo tempo consultam duas vezes | MED | REBATIDA_ESCOPO | no máximo uma consulta anônima a mais; trava entre processos pode ficar presa |
| R4@codex · R1@claude (rodada 2) | a regra da resposta saudável da checar-ambiente ainda dizia "Status e ✅" | MED | APLICADA | `test_lista_completa_de_pastas` |
| R2@claude (rodada 2) | pacote baixado em `~/sdd-open` sem `.git` recebia a pasta genérica | LOW | APLICADA | `test_pacote_baixado_em_sdd_open_sem_git` (DEFINE 1.5) |
| R1@claude (rodada 3) | `abertura.sh` sem bit de execução | LOW | REBATIDA_EVIDENCIA | toda chamada é por `bash`; o `versao-nova.sh` também é 100644 |
| R1@claude (rodada 4) | no Git Bash, `C:/...` e `/c/...` não casariam | MED | REBATIDA_EVIDENCIA | os dois lados passam por `cd … && pwd -P`; `test_cache_dentro_do_projeto_nao_e_gravado` roda no CI do Windows |

Rodadas do código: `EXTERNAL_REVIEW_20261213-213947`, `EXTERNAL_REVIEW_20261213-215752` e `EXTERNAL_REVIEW_20261213-221202`
(a 3ª é a da versão final: `adversarial-review.sh --conferir` CONFERE). Cada conserto tem teste que fica vermelho no
código de antes dele.

---

## Segurança

nenhum: Segurança N.A. no Define; nenhum item recusado ou adiado.

---

## Issues Encountered

| # | Issue | Resolution | Time Impact |
|---|-------|------------|-------------|
| 1 | a 1ª revisão do DESIGN parou sem o auditor: a chave da OpenRouter não estava no ambiente | refeita com a chave só no ambiente do processo (D1) | 1 rodada |
| 2 | o script que aplicou a instrução nas 27 skills parou no meio (a `sdd-higiene-dado` tinha a data em outro formato) | árvore das skills restaurada pelo git, script corrigido e reaplicado do zero | — |
| 3 | o AT009 da F55 e o teste do hotfix do Snyk fixavam o texto e a versão antigos | atualizados para a linha nova, sem afrouxar asserção | — |
| 4 | a varredura local do Snyk (`uvx snyk-agent-scan`) foi recusada pelo modo automático desta sessão | não medida localmente; o auditor de skills do gate (`test_f36s4_auditar_skills`) não piora nenhuma nota (AT-010) | — |
| 5 | o revisor codex respondeu vazio em segundos na revisão do DESIGN | não conta como revisão; o 2º revisor e o auditor cobriram | — |
| 6 | a suíte inteira foi parada duas vezes porque a árvore mudou no meio (consertos das rodadas 1 e 2; LM-003) | refeita no commit final, sem edição durante a rodada | 2 rodadas da suíte |
| 7 | os 5 changelogs próprios de skill (engenharia-reversa, higiene-dado, investigar, kb, ux-review-builder) não tinham a entrada da versão nova | entrada da F66 em cada um, na versão do SKILL.md | — |
| 8 | o CI da v2.55.0 reprovou 2 das 16 fatias do Windows (6 testes do cache): com o caminho `C:\...\cache`, a conferência de "cache dentro do projeto" da rodada 1 cortava por `/`, caía na pasta atual (o projeto) e não gravava; a tag v2.55.0 ficou sem Release | `4ff285e` troca `\` por `/` antes da conferência, com `test_caminho_com_barra_invertida_grava_o_cache` (vermelho sem o conserto, no Mac); rodada 4 da revisão; publicado como v2.55.1 (decisão do Roberto, opção A) | 1 ciclo do CI |

---

## Deviations from Design

- O `sdd-checar-ambiente` recebeu a instrução depois do parágrafo de abertura (a versão dela só sai no fim da linha ✅
  do relatório), e o contrato da resposta dela passou a dizer que as linhas da abertura vêm logo abaixo da ✅ (revisão,
  rodadas 1 e 2).
- `abertura.sh`, pela revisão: epoch do cache em base 10, opção sem valor não engole a seguinte, cache que cairia dentro
  do projeto (direto, por `..` ou por atalho) não é gravado, e o pacote baixado em `~/sdd-open` sem `.git` recebe o
  `upgrade` dessa pasta (DEFINE 1.5, AT-004).

---

## Final Status

### Overall: ✅ COMPLETE

---

## Next Step

**Ready for:** `/sdd-release ASSINATURA_EM_TODA_SKILL` (linha de abertura em toda skill)

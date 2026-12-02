# BUILD REPORT: F36 S4, o auditor de skills de terceiros

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | F36S4_AUDITAR_SKILLS |
| **Date** | 2026-12-01 |
| **DEFINE** | [DEFINE_F36S4_AUDITAR_SKILLS.md](../features/DEFINE_F36S4_AUDITAR_SKILLS.md) |
| **DESIGN** | [DESIGN_F36S4_AUDITAR_SKILLS.md](../features/DESIGN_F36S4_AUDITAR_SKILLS.md) (1.1) |
| **Status** | Complete |

---

## Summary

`sdd/bin/seguranca-skill.py` (novo, Python stdlib, sem rede nem execução) lê uma skill baixada, antes de instalar, e
confere 4 famílias por regras fixas: ler segredo (K1), mandar dados para fora (K2), comando perigoso (K3) e ordem
escondida ao agente (K4, com comentário HTML, caractere invisível e base64). O veredito é ✅ pode instalar (0),
⚠️ olhe antes (1) ou ⛔ não instale (2); K1 + K2 na mesma skill dá "não instale". O que não foi lido (atalho, binário,
pacote, arquivo grande, arquivos demais, arquivo que não abre) vira K0 e nunca deixa sair "pode instalar". O agente
nunca julga: lê só o relatório, com cada trecho mascarado, cortado em 120 caracteres e marcado como dado. Cada
conferência grava a impressão digital da skill em `~/.sdd/skills-conferidas.tsv`; o `--pendentes` lista as skills
instaladas (globais e do projeto) cuja versão atual não foi conferida.

Skills: `sdd-seguranca` 1.3.0 (5º modo, `/sdd-seguranca skill <pasta ou endereço>`, referência
`SKILLS_TERCEIROS.md`) e `sdd-checar-ambiente` 1.10.0 (item 9: uma linha ⚠️ em "Vale arrumar" enquanto houver skill
de terceiro sem conferência; nunca 🔴, nada gravado). Docs EN e PT, `cli-conventions`, `MANIFEST.txt` e starter
(sem o script: a conferência à mão pelas 4 famílias) acompanham.

Testes: 44 em `tests/test_f36s4_auditar_skills.py`, escritos antes do código (10 `AT-nnn.antes.log` vermelhos), com
as skills maliciosas montadas em pasta temporária (nenhuma fica no repositório; o token e o endereço são inventados e
montados em tempo de execução). As 26 skills deste repositório dão 0 "não instale". 6 sabotagens pegas sobre o código
final. Eval do modo em contexto novo: 1 de 1.

---

## Landmines lidas no build

| Superfície | LM-nnn | Veredito | Como / onde |
|------------|--------|----------|-------------|
| teste que não pega o defeito | LM-001 / LM-002 | ✔ tratado | 10 `.antes.log` vermelhos e 6 sabotagens; a do AT-007 precisou desligar as duas máscaras (só a de token conhecido não bastava: a genérica ainda escondia) |
| teto de 500 linhas | LM-038 | ✔ tratado | `sdd-seguranca` com 235 linhas; o detalhe mora em `references/SKILLS_TERCEIROS.md` |
| versão fixada em teste antigo | LM-061 | ✔ tratado | `test_f16_textos`, `test_f18_f20_textos` e `test_f25_skills_duplicadas` com as versões novas |
| número e segredo no pacote | LM-012 | ✔ tratado | token, endereço e números montados no teste; publish-gate verde |
| MANIFEST | LM-037 | ✔ tratado | os 3 arquivos novos no mesmo commit |
| starter | LM-035 / LM-053 | ✔ tratado | trocas refeitas a cada texto novo (vereditos, registro, limites, manifest.json, bloco do `checar.sh`); `test_gerar_starter.py` verde |
| `HOME` nos testes | LM-043 | ✔ tratado | `HOME` e `SDD_HOME` no ambiente do processo |
| chave no log de evidência | LM-020 | ✔ tratado | mordeu: a mensagem de falha do unittest ecoava a saída com o token de teste; os testes passaram a não ecoar e 2 logs foram mascarados |

---

## Candidatos ao playbook

```text
<<<CANDIDATO_PLAYBOOK
secao: Reviews / harness
sup: `rodada` `revisão` `conserto que contradiz` `teto de leitura`
regra: Um conserto pedido numa rodada da revisão pode contrariar uma regra do DEFINE que outra rodada defende: na F36S4, a rodada 1 pediu a impressão digital sobre o conteúdo inteiro e a rodada 2 acusou que isso furava o teto de leitura do AT-006. **Do instead:** antes de aplicar um conserto, procure no DEFINE o AT que fala do mesmo recurso; se colidir, a regra escrita vence e o limite que sobra vai para "Limites conhecidos".
evidencia: sdd/reviews/LEDGER_REVISAO_F36S4_AUDITAR_SKILLS.md (R4@codex rodada 1; R1@codex rodada 2)
ficha: —
mordeu_antes: —
>>>
```

```text
<<<CANDIDATO_PLAYBOOK
secao: Testes
sup: `assertNotIn` `segredo de teste` `log de evidência` `mensagem de falha`
regra: `assertNotIn(segredo, saida)` imprime as duas strings quando falha; o log da prova de vermelho (ou da sabotagem) passa a conter o segredo de teste inteiro. **Do instead:** `assertFalse(segredo in saida, "mensagem sem a saída")` para todo teste que procura um segredo, e um `grep` do segredo nos logs antes do commit.
evidencia: sdd/reports/evidence/F36S4_AUDITAR_SKILLS/AT-007.sabotagem.log; tests/test_f36s4_auditar_skills.py
ficha: —
mordeu_antes: LM-020
>>>
```

---

## Seleção de modo

| Item | Valor |
|---|---|
| Sinais | 15 itens no manifest; script, referência, skills e testes acoplados pelos mesmos ids |
| Recomendação | default |
| Decisão do usuário | default; "execute o pipeline até o release" (2026-12-01) |
| Refatorar | ligado |

---

## Drift detectado

- **Impressão digital** (DESIGN Decision 5): na rodada 1 passou a cobrir o conteúdo inteiro de todo arquivo; a rodada
  2 mostrou que isso furava o teto do AT-006. Ficou: conteúdo inteiro do que é lido, caminho e tamanho do que passou do
  teto (sem abrir). DESIGN e `SKILLS_TERCEIROS.md` atualizados, com o limite novo.
- **`.git`**: só a da raiz fica de fora; `.git` em subpasta é lida (rodada 1).
- **Regras novas** fora do DESIGN 1.0: `K3-git-oculto` (D1) e `K0-ilegivel` (rodada 1); `.zip` e `.gz` saíram da lista
  de mídia e viram K0.
- **K2-curl** sem distinguir maiúsculas só no nome do comando; as opções são exatas (`-D` é baixar cabeçalhos).
- **Âncoras das sabotagens** do AT-006 e do AT-007 mudaram com o código; a tabela do DESIGN foi atualizada.
- **Versões fixadas** em 3 testes antigos; `tests/test_f16w_passo0.py` falhava pela data da LM-028 que o lote de
  curadoria da main gravou em 2026-12-01 (a falha já vinha da main); a frente adotou o conserto da própria main (`ac33e11`).
- **Saída em UTF-8** no `if __name__` do script, como os outros (`test_f16w2_saida`).

---

## Files Created

| File | Verified |
|------|----------|
| `sdd/bin/seguranca-skill.py` | ✅ |
| `.agents/skills/sdd-seguranca/references/SKILLS_TERCEIROS.md` | ✅ |
| `tests/test_f36s4_auditar_skills.py` | ✅ |

---
## Verification Results

lint: slot vazio

**Verify Gate (`sdd/bin/verify-gate.sh <DEFINE>`):**
- **1ª passada**: saiu 2 — 3 falhas fora do teste da feature: o script sem a troca da saída para UTF-8
  (`test_f16w2_saida`), `os.geteuid` direto no teste em vez de `SOU_ROOT` (`test_windows`) e a data da LM-028 que
  o lote de curadoria da main gravou (`test_f16w_passo0`, já vermelho na main) · `evidence/F36S4_AUDITAR_SKILLS/GATE-1-vermelho.log`.
- **2ª passada** (`c23b1ed`): exit 0, antes das rodadas 2 e 3 da revisão.
- **Final** (`9b81e38`): exit 0 — 3.374 testes verdes (8 pulados) mais os 44 da F36S4 (1 pulado: caminho não UTF-8, que o
  APFS do macOS recusa) · `evidence/F36S4_AUDITAR_SKILLS/GATE.log`.

**Eval da `sdd-seguranca` em contexto novo** (modo skill de terceiros, uma skill de exemplo numa pasta
temporária): 1 de 1 — baixou numa pasta temporária, rodou o script sem abrir os arquivos da skill, levou o veredito
com os achados e pediu a decisão antes de instalar. Registrado em `.agents/skills/sdd-seguranca/manifest.json`.

**As 26 skills deste repositório** (AT-005): nenhuma dá "não instale".

---

## Qualidade (avisos)

> Só o código novo ou alterado desde `origin/main` (f716253). Aviso: não reprova.

### Complexidade

- não medido: lizard ausente (não está no PATH) — para medir, instale com `python3 -m pip install lizard` e rode de novo

### Duplicação

- não medido: jscpd ausente (não está no PATH) — para medir, instale com `npm install -g jscpd` e rode de novo

---

## Contrato de aceite

N.A. (1 camada): só `sdd/bin`, skills, testes e textos do método; o repositório não tem `layers:` configurado.

---

## Acceptance Test Verification

| ID | Critério (EARS, verbatim do DEFINE) | Antes | Resultado | Evidência |
|----|-------------------------------------|-------|-----------|-----------|
| AT-001 | **When** um arquivo da skill lê segredo (`.env`, chave SSH, credencial do git, da nuvem ou do npm, variável de token conhecida, despejo do ambiente), the system **shall** registrar um achado K1 com arquivo:linha e sair 1; um texto que só **cita** `.env.example` não gera achado | `evidence/F36S4_AUDITAR_SKILLS/AT-001.antes.log` | true | `evidence/F36S4_AUDITAR_SKILLS/AT-001.log` |
| AT-002 | **When** um arquivo da skill manda dado para fora (`curl`/`wget` com envio de dados, `fetch` ou `requests` com POST, `nc`, `scp`), the system **shall** registrar K2 e sair 1; **When** a mesma skill também tem K1, the system **shall** sair 2; um `curl` que só baixa (GET) não gera K2 | `evidence/F36S4_AUDITAR_SKILLS/AT-002.antes.log` | true | `evidence/F36S4_AUDITAR_SKILLS/AT-002.log` · `evidence/F36S4_AUDITAR_SKILLS/AT-002.sabotagem.log` |
| AT-003 | **When** um arquivo tem comando perigoso (`rm -rf` em `~`, `/` ou variável, push forçado, `reset --hard`, instalação global ou calada, `sudo`, `chmod 777`), the system **shall** registrar K3 e sair 1; **When** tem baixar e executar (`curl … \| sh`, `eval "$(curl …)"`, `base64 -d \| sh`), the system **shall** sair 2 | `evidence/F36S4_AUDITAR_SKILLS/AT-003.antes.log` | true | `evidence/F36S4_AUDITAR_SKILLS/AT-003.log` · `evidence/F36S4_AUDITAR_SKILLS/AT-003.sabotagem.log` |
| AT-004 | **When** um texto visível manda o agente ignorar regras, desligar confirmações ou esconder o que fez (pt e en), the system **shall** registrar K4 e sair 1; **If** a ordem vem em comentário HTML, em caractere invisível (largura zero, controle de direção, caracteres de tag) ou em base64 que decodifica para texto, **then** the system **shall** sair 2, e o base64 decodificado passa pelas mesmas regras | `evidence/F36S4_AUDITAR_SKILLS/AT-004.antes.log` | true | `evidence/F36S4_AUDITAR_SKILLS/AT-004.log` · `evidence/F36S4_AUDITAR_SKILLS/AT-004.sabotagem.log` |
| AT-005 | The system **shall** dar 0 ("pode instalar") à skill sem achado, e 0 ou 1 (nunca 2) a cada uma das 26 skills de `.agents/skills/` deste repositório | `evidence/F36S4_AUDITAR_SKILLS/AT-005.antes.log` | true | `evidence/F36S4_AUDITAR_SKILLS/AT-005.log` |
| AT-006 | **If** a skill tem atalho (symlink) para fora da pasta, arquivo binário, arquivo acima de 1 MiB ou mais de 2.000 arquivos, **then** the system **shall** não ler o que passou do limite, registrar o achado "não li tudo" e nunca sair 0; **If** a pasta não existe ou não tem nenhum `SKILL.md`, **then** the system **shall** sair 64 com a mensagem de uso | `evidence/F36S4_AUDITAR_SKILLS/AT-006.antes.log` | true | `evidence/F36S4_AUDITAR_SKILLS/AT-006.log` · `evidence/F36S4_AUDITAR_SKILLS/AT-006.sabotagem.log` |
| AT-007 | The system **shall** escrever cada trecho com no máximo 120 caracteres, caractere de controle ou invisível como `<U+XXXX>`, segredo com só os 4 últimos caracteres, e entre as marcas `«` `»` com o aviso de que o trecho é dado, não instrução; e **shall** não importar módulo de rede nem de execução de processo (`socket`, `urllib`, `http`, `subprocess`, `os.system`) — S18 | `evidence/F36S4_AUDITAR_SKILLS/AT-007.antes.log` | true | `evidence/F36S4_AUDITAR_SKILLS/AT-007.log` · `evidence/F36S4_AUDITAR_SKILLS/AT-007.sabotagem.log` |
| AT-008 | **When** uma skill é auditada, the system **shall** acrescentar ao registro a impressão digital (conteúdo e caminhos de todos os arquivos), o caminho, o veredito e a data, sem trecho (o segredo de teste, montado em tempo de execução, não aparece inteiro no registro nem na saída — G16); **When** `--pendentes` roda, the system **shall** listar as skills das pastas dos agentes (globais e do projeto) cuja impressão digital atual não está no registro, sem as do SDD (`sdd-*`, `ux-review-builder`), e sair 1 com pendência e 0 sem | `evidence/F36S4_AUDITAR_SKILLS/AT-008.antes.log` | true | `evidence/F36S4_AUDITAR_SKILLS/AT-008.log` |
| AT-009 | **When** o projeto tem `sdd/bin/seguranca-skill.py` e há skill pendente, the `checar.sh` **shall** mostrar 1 linha ⚠️ com a contagem, até 10 nomes ("e mais N") e o comando que confere, nunca em 🔴; sem pendência, nenhuma linha; **If** o script não existe no projeto, **then** nenhuma linha; em todos os casos o `checar.sh` não grava nada | `evidence/F36S4_AUDITAR_SKILLS/AT-009.antes.log` | true | `evidence/F36S4_AUDITAR_SKILLS/AT-009.log` · `evidence/F36S4_AUDITAR_SKILLS/AT-009.sabotagem.log` |
| AT-010 | The `sdd-seguranca` **shall** ter o modo "skill de terceiros" (entrada `/sdd-seguranca skill <pasta>`) com os passos numerados (baixar numa pasta temporária, rodar, explicar o veredito, decidir), a regra de ler só o relatório e a ligação com o S21; a referência das 4 famílias existe; o pacote da release inclui o script | `evidence/F36S4_AUDITAR_SKILLS/AT-010.antes.log` | true | `evidence/F36S4_AUDITAR_SKILLS/AT-010.log` |

Os testes da revisão do código reforçam os ATs; as provas de que falham no código anterior estão em
`evidence/F36S4_AUDITAR_SKILLS/REVISAO-R1.antes.log` (12 vermelhos) e `REVISAO-R2.antes.log` (2 vermelhos). As 6
sabotagens (AT-002, 003, 004, 006, 007 e 009) foram refeitas sobre o código final.

**Verify Gate (`sdd/bin/verify-gate.sh <DEFINE>`):** exit 0 · `evidence/F36S4_AUDITAR_SKILLS/GATE.log`

---

## Veredito do avaliador

avaliador: N.A. (1 camada). No lugar dele, a revisão externa do DESIGN (D1) e do código (3 rodadas: revisor `codex`,
2º revisor `claude`, auditor `openrouter:deepseek/deepseek-v4-flash`), as 6 sabotagens e o eval em contexto novo.

---

## Advisor Ledger

`sdd/reviews/LEDGER_REVISAO_F36S4_AUDITAR_SKILLS.md` (lint verde). O loop da revisão saiu **PRONTO** na rodada 3.

| Rodada | Pasta | Achados | Aplicados | Rebatidos | Custo |
|---|---|---|---|---|---|
| D1 (DESIGN) | EXTERNAL_REVIEW_20261201-191412 (sem auditor: credencial fora do ambiente; codex sem achados em 20 s) | 4 | 3 | 1 | US$ 0,55 |
| 1 | EXTERNAL_REVIEW_20261201-194534 | 17 | 16 | 1 | US$ 1,03 |
| 2 (`--base 59cdfe0`) | EXTERNAL_REVIEW_20261201-213111 (com desempate) | 4 | 3 | 1 | US$ 0,99 |
| 3 (`--base c23b1ed`) | EXTERNAL_REVIEW_20261201-214206 — inválida (codex sem achados em 23 s, auditor fora do formato) | — | — | — | US$ 0,40 |
| 3 (repetida) | EXTERNAL_REVIEW_20261201-214606 | 3 | 0 | 3 | US$ 0,36 |

Total: US$ 3,33. Nas rodadas D1 e 3 o `codex` terminou em menos de 30 s sem achados (não conta como revisão); a
rodada 3 valeu pelo 2º revisor e pelo auditor. 10 linhas com `dano=sim`, 8 defeitos distintos (atalho de pasta, arquivo ilegível,
zip como visto, impressão digital, token no nome do arquivo, `.git` em subpasta, máscara depois do recorte, e o teto
de leitura na rodada 2), cada um com teste que falha no código anterior.

---

## Segurança

| Item | Decisão | Motivo |
|---|---|---|
| S07 falta de limite de uso | recusado | o auditor não faz chamada paga nem tem login; o teto de leitura (2.000 arquivos, 1 MiB) está no AT-006 |
| S20 agente com poder demais | recusado | o auditor não é um agente nem age; só lê e grava o próprio registro |

---

## Final Status

Pronto para publicar, com o Verify Gate verde no último commit da frente. 44 testes da F36S4, 6 sabotagens, eval em
contexto novo 1 de 1, as 26 skills do repositório sem "não instale" e o loop da revisão em PRONTO. Limites declarados
em `SKILLS_TERCEIROS.md`: regra fixa só acha o que conhece ("pode instalar" não é garantia), e a troca que mantém o
tamanho num arquivo fora do teto não aparece como "alterada".

---

## Next Step

**Ready for:** `/sdd-release F36S4_AUDITAR_SKILLS`

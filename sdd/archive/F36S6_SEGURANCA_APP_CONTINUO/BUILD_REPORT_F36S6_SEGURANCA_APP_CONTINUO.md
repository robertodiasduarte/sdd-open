# BUILD REPORT: F36 S6, a conferência do app publicado que roda sozinha toda semana

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | F36S6_SEGURANCA_APP_CONTINUO |
| **Date** | 2026-12-03 |
| **DEFINE** | [DEFINE_F36S6_SEGURANCA_APP_CONTINUO.md](../features/DEFINE_F36S6_SEGURANCA_APP_CONTINUO.md) (1.1) |
| **DESIGN** | [DESIGN_F36S6_SEGURANCA_APP_CONTINUO.md](../features/DESIGN_F36S6_SEGURANCA_APP_CONTINUO.md) (1.1) |
| **Status** | Complete |

---

## Summary

`sdd/bin/seguranca-semanal.sh` 1.0.0, novo, faz a rodada semanal da conferência do app publicado e avisa só quando
piora. A decisão sai por regra fixa: o agente não escreve o aviso nem decide a nota.

- **`rodada --dir DIR`** roda o `seguranca-app.sh` (sem repassar o que ele imprime) e lê o relatório. Sai 10
  (AVISO) quando:
  - a nota caiu na escada A+ > A > B > C > D > F;
  - apareceu achado novo;
  - é a primeira rodada com achado;
  - o resultado é CHAVE EXPOSTA.

  Nos outros casos sai 0: SEM AVISO, DESLIGADA (slot vazio, nenhum pedido ao app) ou INCONCLUSIVO. Erro de uso sai 64.
- **Texto da issue**: título e corpo curtos, sem nome de tabela, rota, URL do app ou valor lido. Traz a nota
  anterior, a nota atual, os achados novos por gravidade e uma marca `<!-- sdd-seguranca-semanal:<16 hex> -->`.
  Quando já existe issue aberta com a mesma marca, a rodada não pede outra, mas só conta a issue aberta pela conta
  da Action (S17).
- **`--publico`**: o relatório ganha a linha que diz que o repositório é público.
- **`instalar`**: copia o modelo `sdd/templates/workflows/seguranca-semanal.yml` para `.github/workflows/` do
  projeto. Nunca sobrescreve e recusa atalho.

O modelo de Action roda toda segunda-feira e também à mão (`workflow_dispatch`). Ele tem:

- só as permissões `contents: read` e `issues: write`;
- as actions presas por SHA;
- nenhum `${{` dentro de `run:`;
- o relatório anexado à execução por 90 dias.

`seguranca-app.sh` 1.4.0 ganha uma única linha nova, `comparacao: v1 · anterior=… · nota-anterior=… · novos=… ·
novos-gravidade=…`. Ela é escrita a partir da comparação da S5, e o resto do relatório, das saídas e dos pedidos
fica igual.

Skills: `sdd-seguranca` 1.5.0 (passo 4: oferecer a rodada semanal numa linha, com OK; glossário com "rodada
semanal" e "issue") e `sdd-release` 2.24.3 (`references/seguranca.md`). Docs EN e PT explicam a rodada, o aviso e o
limite dos 60 dias sem atividade dos repositórios públicos. `MANIFEST.txt` e o starter acompanham.

Testes: 17 em `tests/test_f36s6_continuo.py`, escritos antes do código. Os 10 ATs ficam vermelhos no código
anterior e 4 sabotagens foram pegas. As fixtures são relatórios sintéticos e um `seguranca-app.sh` falso: nenhum
endereço real.

---

## Landmines lidas no build

| Superfície | LM-nnn | Veredito | Como / onde |
|------------|--------|----------|-------------|
| dado do app no aviso | LM-069 | ✔ tratado | a issue só leva nota, contagens e marca; AT-004 confere que nem o valor da chave achada sai |
| id ou hash no pacote | LM-012 | ✔ tratado | SHAs das actions com 40 hex; publish-gate verde no gate |
| MANIFEST | LM-037 | ✔ tratado | script, modelo e teste no `MANIFEST.txt` no mesmo commit |
| starter e modo iniciante | LM-035 / LM-053 | ✔ tratado | troca do passo 4 em `scripts/starter/trocas/sdd-seguranca.md`; `MODO_INICIANTE.md` com 2.24.3 |
| versão fixada em teste antigo | LM-061 | ✔ tratado | 9 testes com as versões novas; a forma em tupla de `test_f18_f20_textos.py` escapou do grep e a rodada 1 pegou |
| saída em UTF-8 | LM-014 | ✔ tratado | os testes usam o `roda` de `tests/apoio.py` |
| plataforma no teste | LM-042 | ✔ tratado | só `WINDOWS` e `SEM_SYMLINK` de `tests/apoio.py`; ambiente pelo `self.env` |
| pasta pessoal | LM-043 | N.A. | o script não usa `HOME` |

---

## Candidatos ao playbook

```text
<<<CANDIDATO_PLAYBOOK
secao: Sempre
sup: `versão fixada em teste` `tupla` `grep -rnF`
regra: Procurar a versão antiga só como texto corrido (`grep -rnF '1.4.0'`) não pega a versão fixada em tupla ou lista, como `("sdd-seguranca", "1.4.0")` (rodada 1 da F36S6). **Do instead:** procurar também pelo nome da skill (`grep -rn 'sdd-seguranca' tests/`) e rodar a suíte inteira antes da revisão, não só os testes da frente.
evidencia: sdd/reviews/LEDGER_REVISAO_F36S6_SEGURANCA_APP_CONTINUO.md (R1@codex rodada=1)
ficha: —
mordeu_antes: LM-061
>>>
```

```text
<<<CANDIDATO_PLAYBOOK
secao: Reviews / harness
sup: `return` cedo `opção que acrescenta texto`
regra: Uma opção que acrescenta uma linha ao relatório (`--publico`) tem de valer antes de qualquer saída antecipada (desligada, inconclusiva): na F36S6 a primeira versão só a aplicava no caminho do aviso. **Do instead:** aplicar a opção logo depois de ler o resultado e testar com cada saída (0, 10, 64).
evidencia: sdd/reviews/LEDGER_REVISAO_F36S6_SEGURANCA_APP_CONTINUO.md (R2@codex rodada=1)
ficha: —
mordeu_antes: —
>>>
```

---

## Seleção de modo

| Item | Valor |
|---|---|
| Sinais | 13 itens no manifest; script novo, modelo de Action, uma linha nova no `seguranca-app.sh`, skills e docs |
| Recomendação | default |
| Decisão do usuário | default; "execute o pipeline autonomo até o release" (2026-12-03) |
| Refatorar | ligado |

---

## Drift detectado

- **Primeira rodada com contagens** (rodada 1, DEFINE 1.1): sem relatório anterior, a linha `comparacao:` lista
  todo achado como novo, para a issue de primeira rodada trazer as contagens por gravidade.
- **`--publico` antes das saídas antecipadas** (rodada 1): a linha entra também na rodada desligada ou
  inconclusiva.
- **Linha "Problemas novos" sempre presente** (rodada 2): sai também com 0, no aviso de nota que caiu sem achado
  novo e no de chave exposta.
- **Correção do brainstorm** (DEFINE 1.0): o `sdd-starter` é o pacote de skills, não o modelo dos projetos dos
  alunos; o workflow chega ao projeto só pelo `seguranca-semanal.sh instalar`.

---

## Files Created

| File | Verified |
|------|----------|
| `sdd/bin/seguranca-semanal.sh` | ✅ |
| `sdd/templates/workflows/seguranca-semanal.yml` | ✅ |
| `tests/test_f36s6_continuo.py` | ✅ |

Alterados: `sdd/bin/seguranca-app.sh` (linha `comparacao:`), as skills `sdd-seguranca` e `sdd-release`,
`como-falar.md`, docs EN e PT, `MANIFEST.txt`, a troca do starter e 9 testes antigos (versões).

---
## Verification Results

lint: slot vazio

**Verify Gate (`sdd/bin/verify-gate.sh <DEFINE>`):** ver `evidence/F36S6_SEGURANCA_APP_CONTINUO/GATE.log` (rodado
no piso, sobre o último commit da frente, depois da rodada 3 da revisão).

**Contratos que ficam** (AT-009): nas fixtures da F36 e da S5, as mesmas saídas, os mesmos pedidos e a mesma linha
do `--ficha` (fixada inteira por `tests/test_f36s3_consertos.py` e `tests/test_f36_seguranca_app.py`, que o gate
roda).

**Varredura de segurança:** nada achado · `evidence/F36S6_SEGURANCA_APP_CONTINUO/SEGURANCA.log`.

**Desempenho:** sem banco · `evidence/F36S6_SEGURANCA_APP_CONTINUO/DESEMPENHO.log`.

**Falta (C6):** uma execução real da Action no GitHub. Os testes conferem o modelo por texto e a rodada com o
`gh` simulado; a primeira execução de verdade acontece num projeto que instalar o modelo.

---

## Qualidade (avisos)

> Só o código novo ou alterado desde `origin/main`. Aviso: não reprova.

### Complexidade

- não medido: lizard ausente (não está no PATH)

### Duplicação

- não medido: jscpd ausente (não está no PATH)

---

## Contrato de aceite

N.A. (1 camada): só `sdd/bin`, um modelo de workflow, skills, testes e textos do método; o repositório não tem
`layers:` configurado.

---

## Acceptance Test Verification

| ID | Critério (EARS, verbatim do DEFINE) | Antes | Resultado | Evidência |
|----|-------------------------------------|-------|-----------|-----------|
| AT-001 | **When** a rodada termina com nota e há relatório anterior da mesma URL, the system **shall** sair 10 (AVISO) se a nota atual é pior que a anterior na escada A+ > A > B > C > D > F (o "(parcial)" não conta) ou se há pelo menos um achado **novo** na comparação; senão, **shall** sair 0 (SEM AVISO); "sem comparação" e limpeza nunca contam como novo | `evidence/F36S6_SEGURANCA_APP_CONTINUO/AT-001.antes.log` | true | `evidence/F36S6_SEGURANCA_APP_CONTINUO/AT-001.log` · `evidence/F36S6_SEGURANCA_APP_CONTINUO/AT-001.sabotagem.log` |
| AT-002 | **If** não há relatório anterior válido da mesma URL, **then** the system **shall** sair 10 com o título de "primeira rodada" quando houver pelo menos um achado, e 0 sem achado; **If** o resultado é CHAVE EXPOSTA, **then** the system **shall** sair 10 com o título de incidente, mesmo sem nada novo | `evidence/F36S6_SEGURANCA_APP_CONTINUO/AT-002.antes.log` | true | `evidence/F36S6_SEGURANCA_APP_CONTINUO/AT-002.log` |
| AT-003 | **If** o slot `security.app_url` está vazio, **then** the system **shall** sair 0 com "desligada" sem nenhum pedido ao app; **If** a conferência sai 3 (INCONCLUSIVO), **then** the system **shall** sair 0 sem aviso, dizendo "inconclusivo"; **If** a conferência sai 64 com o slot preenchido, ou o `seguranca-app.sh` não existe, **then** the system **shall** sair 64 (ERRO) com o motivo | `evidence/F36S6_SEGURANCA_APP_CONTINUO/AT-003.antes.log` | true | `evidence/F36S6_SEGURANCA_APP_CONTINUO/AT-003.log` |
| AT-004 | **When** sai 10, the system **shall** gravar o título e o corpo da issue com: a nota anterior (ou "primeira rodada"), a nota atual, os achados novos contados por gravidade (alta, média, baixa), o link da execução (só se casar com `https://github.com/<dono>/<repo>/actions/runs/<n>`) e a marca `<!-- sdd-seguranca-semanal:<16 hex> -->`, calculada do resultado, da nota e dos ids de achado; título, corpo e saída do script **shall** não conter nome de tabela, função, bucket, rota, a URL do app nem valor lido (nem o valor de uma chave achada, no resultado CHAVE EXPOSTA, também fora do relatório anexado), e o que o `seguranca-app.sh` imprime **shall** não ser repassado | `evidence/F36S6_SEGURANCA_APP_CONTINUO/AT-004.antes.log` | true | `evidence/F36S6_SEGURANCA_APP_CONTINUO/AT-004.log` · `evidence/F36S6_SEGURANCA_APP_CONTINUO/AT-004.sabotagem.log` |
| AT-005 | **If** a lista de issues abertas (JSON do `gh issue list`) traz uma issue com a mesma marca, aberta pela conta da Action (`github-actions[bot]` / `app/github-actions`), **then** the system **shall** sair 0 sem pedir issue nova, dizendo o número dela; issue com a marca aberta por outra conta, JSON ilegível ou maior que 1 MiB **shall** não contar (JSON ilegível: aviso numa linha, segue como sem issue) — S17 | `evidence/F36S6_SEGURANCA_APP_CONTINUO/AT-005.antes.log` | true | `evidence/F36S6_SEGURANCA_APP_CONTINUO/AT-005.log` · `evidence/F36S6_SEGURANCA_APP_CONTINUO/AT-005.sabotagem.log` |
| AT-006 | **Where** a rodada recebe `--publico`, the system **shall** acrescentar ao relatório a linha "Este relatório é visível a qualquer pessoa: o repositório é público."; sem a opção, nenhuma linha muda | `evidence/F36S6_SEGURANCA_APP_CONTINUO/AT-006.antes.log` | true | `evidence/F36S6_SEGURANCA_APP_CONTINUO/AT-006.log` |
| AT-007 | The modelo `sdd/templates/workflows/seguranca-semanal.yml` **shall** ter só `permissions: contents: read, issues: write`; só os gatilhos `schedule` (uma vez por semana) e `workflow_dispatch`; toda linha `uses:` presa por SHA de 40 caracteres; nenhum `${{` dentro de um `run:` (valores do evento só por `env:`); o relatório anexado à execução; e chamar `bash sdd/bin/seguranca-semanal.sh rodada`, saindo verde quando o script não existe no projeto — S16, S19, S20 | `evidence/F36S6_SEGURANCA_APP_CONTINUO/AT-007.antes.log` | true | `evidence/F36S6_SEGURANCA_APP_CONTINUO/AT-007.log` · `evidence/F36S6_SEGURANCA_APP_CONTINUO/AT-007.sabotagem.log` |
| AT-008 | **When** roda `seguranca-semanal.sh instalar`, the system **shall** copiar o modelo para `.github/workflows/seguranca-semanal.yml` e sair 0 (INSTALADO); **If** o arquivo já existe (igual ou diferente) ou é um atalho, **then** the system **shall** sair 10 (NADA A FAZER) sem tocar nele; **If** a pasta não é um projeto git, **then** the system **shall** sair 64 | `evidence/F36S6_SEGURANCA_APP_CONTINUO/AT-008.antes.log` | true | `evidence/F36S6_SEGURANCA_APP_CONTINUO/AT-008.log` |
| AT-009 | The `seguranca-app.sh` **shall continue to** sair com os mesmos códigos, fazer os mesmos pedidos e dar a mesma linha no `--ficha` nas fixtures da F36 e da S5; a única linha nova do relatório é `comparacao: v1 · anterior=… · nota-anterior=… · novos=… · novos-gravidade=alta:N,media:N,baixa:N`, com `anterior=-` e `nota-anterior=-` quando não há anterior, e então todo achado conta como novo | `evidence/F36S6_SEGURANCA_APP_CONTINUO/AT-009.antes.log` | true | `evidence/F36S6_SEGURANCA_APP_CONTINUO/AT-009.log` |
| AT-010 | A `sdd-seguranca` (modo app publicado) e a `sdd-release` (`references/seguranca.md`) **shall** oferecer a instalação numa linha, com OK, quando a URL está no slot e o arquivo falta; `docs/security.md` e `docs/pt-BR/security.md` **shall** explicar a rodada, o aviso e o limite dos 60 dias dos repositórios públicos; o glossário `como-falar.md` explica "rodada semanal" e "issue"; o `MANIFEST.txt` e o pacote incluem o script e o modelo; as versões sobem | `evidence/F36S6_SEGURANCA_APP_CONTINUO/AT-010.antes.log` | true | `evidence/F36S6_SEGURANCA_APP_CONTINUO/AT-010.log` |

O "antes" de cada AT roda o arquivo de teste final contra o código de `4547bfb` (DESIGN revisado, antes do código).
Lá, os 10 ATs são vermelhos. O AT-009 também, porque a linha `comparacao:` ainda não existia; as partes do AT-009 que
não podem mudar seguem verdes na suíte inteira.

**Verify Gate (`sdd/bin/verify-gate.sh <DEFINE>`):** `evidence/F36S6_SEGURANCA_APP_CONTINUO/GATE.log`

---

## Veredito do avaliador

avaliador: N.A. (1 camada). No lugar dele ficaram:

- a revisão externa do DESIGN (D1);
- 3 rodadas de revisão do código, com o revisor `codex`, o 2º revisor `claude` e o auditor
  `openrouter:deepseek/deepseek-v4-flash`;
- as 4 sabotagens.

---

## Advisor Ledger

`sdd/reviews/LEDGER_REVISAO_F36S6_SEGURANCA_APP_CONTINUO.md` (lint verde). O loop da revisão saiu **PRONTO** na
rodada 3.

| Rodada | Pasta | Achados | Aplicados | Rebatidos | Custo |
|---|---|---|---|---|---|
| D1 (DESIGN) | EXTERNAL_REVIEW_20261203-083745 | 8 | 4 | 4 | US$ 0,37 |
| 1 | EXTERNAL_REVIEW_20261203-084950 | 5 | 5 | 0 | US$ 0,47 |
| 2 | EXTERNAL_REVIEW_20261203-090826 | 5 | 1 | 4 | US$ 0,47 |
| 3 | EXTERNAL_REVIEW_20261203-092033 | 1 | 0 | 1 | US$ 0,49 |

Total: US$ 1,80, mais o revisor `codex` na assinatura. Defeitos reais no código: a versão fixada em tupla que
escapou do grep (rodada 1), o `--publico` pulado nas saídas antecipadas (rodada 1) e a primeira rodada sem contagens
(rodada 1). Cada um tem teste.

---

## Segurança

| Item | Decisão | Motivo |
|---|---|---|
| S17 dado de terceiros | aplicado | AT-005: o JSON das issues abertas tem teto de 1 MiB, e só conta a issue aberta pela conta da Action com a marca numa linha exata |
| S12 texto injetado | aplicado | AT-004: nada lido do app vai para a issue; o link da execução só entra se casar com a expressão fixa |
| S16 segredo no workflow | aplicado | AT-007: o modelo não usa segredo além do token da própria execução; `persist-credentials: false` |
| S19 permissões do workflow | aplicado | AT-007: só `contents: read` e `issues: write` |
| S20 injeção em Action | aplicado | AT-007: actions presas por SHA; nenhum `${{` dentro de `run:` |
| S07 teste ativo | recusado | escolha do brainstorm: o teste ativo fica à mão por enquanto |

---

## Final Status

Pronto para publicar, com o Verify Gate no piso sobre o último commit da frente (`GATE.log`). A frente tem 17
testes, 4 sabotagens pegas e o loop da revisão em PRONTO. Falta declarada (C6): a primeira execução real da Action
acontece num projeto que instalar o modelo.

---

## Next Step

**Ready for:** `/sdd-release F36S6_SEGURANCA_APP_CONTINUO`

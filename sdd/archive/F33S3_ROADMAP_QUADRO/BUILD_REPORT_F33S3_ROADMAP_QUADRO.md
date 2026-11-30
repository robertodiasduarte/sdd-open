# BUILD REPORT: F33 S3 — o quadro e a ligação com fora

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | F33S3_ROADMAP_QUADRO |
| **Date** | 2026-11-29 |
| **DEFINE** | [DEFINE_F33S3_ROADMAP_QUADRO.md](../features/DEFINE_F33S3_ROADMAP_QUADRO.md) (1.1) |
| **DESIGN** | [DESIGN_F33S3_ROADMAP_QUADRO.md](../features/DESIGN_F33S3_ROADMAP_QUADRO.md) (1.1) |
| **Status** | Complete |

---

## Summary

28 de 28 itens do manifest. `roadmap.sh quadro` (colunas Depois · Próximo · Em andamento · Publicado, K1 e K8),
`--json` no `estado` e no `quadro` (um documento só, `"formato": 1`, sem caminho, comando, máquina nem pessoa; K2),
a chave `apetite` no leitor e no gravador (`--apetite`; K7, no formato 1 por decisão do Roberto), a fase da fatia
aberta numa branch nova (achado da abertura: dava "Release · /sdd-new-session"), o publicador
`sdd/bin/roadmap-publicar.sh` com o slot `roadmap.publicar_cmd` (K3) e as chamadas na `sdd-new-session` 1.10.0,
`sdd-release` 2.21.0 e `sdd-handoff` 2.5.0 (K4); a `sdd-roadmap` 1.1.0 grava a feature nova ao abrir frente existente.
Docs EN e pt-BR, contrato, config, convenções. Testes escritos antes do código, 4 sabotagens pegas. Revisões: DESIGN em
2 rodadas (paga: 2 achados do auditor; fresca: 13), todas tratadas antes ou durante o build.

---

## Landmines lidas no build

| Superfície | LM-nnn | Veredito | Como / onde |
|------------|--------|----------|-------------|
| testes novos | LM-001, LM-002 | ✔ tratado | repositórios e bare reais, dos dois lados; `AT-nnn.antes.log` vermelhos contra `3253f82`; 4 sabotagens |
| revisão paga | LM-010 | ✔ tratado | saldo de `/credits` anotado; auditor `claude` (o qwen estourou o teto 2 vezes na S2) |
| sha no JSON | LM-012 | ✔ tratado | o sha só sai no stdout; nenhum arquivo do pacote o leva |
| subprocess no Windows | LM-014, LM-015, LM-029 | ✔ tratado | bloco `_sdd_c.reconfigure` no publicador; JSON em bytes; `SDD_ROADMAP_BASH` |
| starter | LM-035 | ✔ tratado | frases nos trechos que as trocas tiram; `test_gerar_starter` (34, OK); `AT006_Starter` |
| MANIFEST | LM-037 | ✔ tratado | script e módulo de testes; publish-gate sobre o pacote verde |
| teto de linhas | LM-038 | ✔ tratado | new-session 451, release 464, handoff 199, roadmap 180 |
| linha de identificação | LM-053 | ✔ tratado | `MODO_INICIANTE.md` com `sdd-release v2.21.0` |
| `discover` vazio | LM-058 | ✔ tratado | `test -f tests/test_f33s3_roadmap_quadro.py` no gate |
| `print` fora do cp1252 | lição da v2.31.0 | ✔ tratado | os `print` do módulo novo usam só `·`, letras com acento e ASCII |

---

## Candidatos ao playbook

```text
<<<CANDIDATO_PLAYBOOK
secao: Reviews / harness
sup: `revisão` `contexto fresco` `DESIGN` `cenário` `repositório temporário`
regra: Na F33 (S1, S2 e S3), o par pago revisou o DESIGN em "sem achados" (o auditor achou 2 na S3); a leitura em contexto fresco que MONTA repositórios temporários e roda o script atual contra os cenários do DESIGN achou 13 defeitos, 4 deles provados na regra central (fase da fatia aberta). **Do instead:** além do par, peça a revisão fresca do DESIGN com a instrução explícita de executar cenários contra o código de hoje e de comparar "hoje × como o DESIGN manda", antes do build.
evidencia: sdd/features/DESIGN_F33S3_ROADMAP_QUADRO.md (Advisor Ledger, D2-1 a D2-13)
ficha: —
mordeu_antes: —
>>>
```

---

## Seleção de modo

| Item | Valor |
|---|---|
| Sinais | 28 itens, leitor, gravador e publicador acoplados pelo mesmo JSON e pelos mesmos textos |
| Recomendação | default |
| Decisão do usuário | default, pela autorização de seguir as recomendações (Roberto, 2026-11-29, pipeline autônomo) |
| Refatorar | ligado (o cabeçalho e as partes da linha da frente viraram funções comuns de `estado` e `quadro`) |

---

## Drift detectado

- DESIGN 1.0 → 1.1 pelas revisões D1 e D2: a Decision 5 ganhou 6 guardas (só com fase `Release`; não com tudo
  `shipado` — achado no 1º teste da S1, `test_c3`; não quando a branch mexe num ledger; pausa sem documento mantém a
  `proxima:`) e usa o caminho do documento da branch; `referencias_quebradas` no JSON; regex do apetite só ASCII e NFC;
  publicador com `10 ⇒ 11`; manifest de 24 para 28 itens.
- DEFINE 1.1: AT-005 com "fila sem frentes" no `11`.

---

## Files Created

| File | Verified |
|------|----------|
| `sdd/bin/roadmap-publicar.sh` | ✅ |
| `tests/test_f33s3_roadmap_quadro.py` | ✅ |

---

## Verification Results

lint: slot vazio

---

## Qualidade (avisos)

> Só o código novo ou alterado desde `origin/main`. Aviso: não reprova.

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
| AT-001 | **When** o leitor roda `quadro`, ele **shall** imprimir as seções DEPOIS, PRÓXIMO, EM ANDAMENTO e PUBLICADO nessa ordem, cada uma com a contagem e as frentes na ordem da fila, nas colunas dos Termos, com ▶ na frente do `proximo`, as descartadas numa linha "Descartadas:" e cada frente no estado que o `estado` dá a ela; com fila sem frentes, malformada ou ausente, **shall** sair como o `estado` (`10`, `2`, `11`) (K1, K8) | `evidence/F33S3_ROADMAP_QUADRO/AT-001.antes.log` | true | `evidence/F33S3_ROADMAP_QUADRO/AT-001.log` · `evidence/F33S3_ROADMAP_QUADRO/AT-001.sabotagem.log` · `evidence/F33S3_ROADMAP_QUADRO/OPEN_quadro.log` |
| AT-002 | **When** o leitor roda `estado --json` ou `quadro --json`, o stdout **shall** ser só um documento JSON com `"formato": 1`, o `"comando"`, a fila lida (ref, commit, data), o corte, o `proximo` (id, ação, nota) e, por frente na ordem da fila, id, nome, posição, estado, coluna, fase, features, dependências, espera, branch, onde, último movimento (data ISO), fatias, próxima, por que, decisão e apetite; os dois documentos **shall** ser iguais fora o `"comando"`, e a linha `RESULTADO:` **shall** ir para o stderr (K2) | `evidence/F33S3_ROADMAP_QUADRO/AT-002.antes.log` | true | `evidence/F33S3_ROADMAP_QUADRO/AT-002.log` · `evidence/F33S3_ROADMAP_QUADRO/OPEN_quadro.json` |
| AT-003 | **If** a fila está ausente, malformada ou é de ensaio (`--fila`), ou o repositório está numa pasta com o nome da pessoa, **then** o JSON **shall not** conter caminho absoluto, a pasta pessoal, o nome da máquina, o `user.name`/`user.email` do git nem comando montado; sem fila ou com fila malformada, o stdout **shall** ficar vazio e o exit **shall** ser o mesmo do texto (`11`, `2`); um teste de formato **shall** fixar o conjunto de campos, que só cresce (K2) | `evidence/F33S3_ROADMAP_QUADRO/AT-003.antes.log` | true | `evidence/F33S3_ROADMAP_QUADRO/AT-003.log` · `evidence/F33S3_ROADMAP_QUADRO/AT-003.sabotagem.log` |
| AT-004 | **Where** o `sdd/config.yaml` tem `roadmap.publicar_cmd` preenchido e a fila existe, o publicador **shall** rodar o comando uma vez, por `bash -c` na raiz do repositório, com o JSON do `quadro` no stdin, e sair `0` com uma linha "publicado" quando o comando sai `0`; a saída do comando não é repetida (K3) | `evidence/F33S3_ROADMAP_QUADRO/AT-004.antes.log` | true | `evidence/F33S3_ROADMAP_QUADRO/AT-004.log` |
| AT-005 | **If** o slot está vazio, ausente ou sem `sdd/config.yaml`, ou o projeto não tem fila ou a fila não tem frentes, **then** o publicador **shall** sair `11` sem rodar nada e sem frase além do `RESULTADO:`; **if** o comando sai diferente de `0`, não existe, passa de 60 s ou a fila está malformada, **then** o publicador **shall** imprimir uma só linha de aviso, que **shall not** repetir o texto do comando nem a saída dele (onde um token apareceria), e sair `20`, matando o comando que passou do teto (K3, G16) | `evidence/F33S3_ROADMAP_QUADRO/AT-005.antes.log` | true | `evidence/F33S3_ROADMAP_QUADRO/AT-005.log` · `evidence/F33S3_ROADMAP_QUADRO/AT-005.sabotagem.log` |
| AT-006 | **Where** o projeto tem `sdd/bin/roadmap-publicar.sh`, a `sdd-new-session` (depois do Abrir frente), a `sdd-release` (item 18, depois do `proximo`) e a `sdd-handoff` (3b, pulando quando chamada pela release) **shall** chamá-lo, com `11` ⇒ nada e `20` ⇒ a linha de aviso, nunca parando; a `sdd-roadmap` **shall** gravar a feature nova junto com o `branch:` ao abrir frente existente; o starter gerado **shall not** citar o publicador nem o roadmap (K4, P11) | `evidence/F33S3_ROADMAP_QUADRO/AT-006.antes.log` | true | `evidence/F33S3_ROADMAP_QUADRO/AT-006.log` |
| AT-007 | **When** uma frente tem `- apetite:` no molde dos Termos, o `estado` e o `quadro` **shall** mostrá-lo na linha da frente e o JSON **shall** trazer horas e data separadas; **if** o valor está fora do molde (N zero, data que não existe, texto livre) ou repetido, **then** o leitor **shall** reprovar com a linha e o conserto; a chave desconhecida **shall** dizer que a fila pode ser de uma versão mais nova do pacote (K7) | `evidence/F33S3_ROADMAP_QUADRO/AT-007.antes.log` | true | `evidence/F33S3_ROADMAP_QUADRO/AT-007.log` |
| AT-008 | **When** o gravador roda `incluir … --apetite <valor>` ou `editar <ID> --apetite <valor>`, a fila **shall** ganhar a linha `- apetite:` (no `incluir`, na ordem das chaves; no `editar`, trocada no lugar ou acrescentada no fim do bloco, como as outras chaves), `--apetite ""` **shall** apagá-la, e valor fora do molde **shall** sair `2` pelo leitor, sem push (K7) | `evidence/F33S3_ROADMAP_QUADRO/AT-008.antes.log` | true | `evidence/F33S3_ROADMAP_QUADRO/AT-008.log` |
| AT-009 | **While** uma frente está aberta numa branch com commits fora da padrão e nascida depois do último ledger da frente (o ledger existe na base comum com a padrão), o leitor **shall** tomar a fase do documento de fase mais avançado que a branch acrescentou ou mudou desde a base, entre as features da frente; sem nenhum, o `proximo` **shall** dar a ação Brainstorm com `/sdd-brainstorm`; a branch que produziu o último ledger (ledger ausente na base) **shall continue to** dar a ação de antes, nos dois jeitos de fatia (achado da abertura) | `evidence/F33S3_ROADMAP_QUADRO/AT-009.antes.log` | true | `evidence/F33S3_ROADMAP_QUADRO/AT-009.log` · `evidence/F33S3_ROADMAP_QUADRO/AT-009.sabotagem.log` · `evidence/F33S3_ROADMAP_QUADRO/OPEN_proximo.log` |
| AT-010 | The system **shall continue to** passar os testes da S1 e da S2 (`tests/test_f33_roadmap.py`, `tests/test_f33s2_roadmap_ligacao.py`), a suíte inteira, o `test_gerar_starter`, o `check-versions.py --base origin/main` e o publish-gate em modo CI sobre o pacote montado, que **shall** conter `sdd/bin/roadmap-publicar.sh` e **shall not** conter `sdd/ROADMAP.md` | `evidence/F33S3_ROADMAP_QUADRO/AT-010.antes.log` | true | `evidence/F33S3_ROADMAP_QUADRO/AT-010.log` · `evidence/F33S3_ROADMAP_QUADRO/GATE.log` · `evidence/F33S3_ROADMAP_QUADRO/GATE-1-vermelho.log` |

Os casos que passam nos `antes` são os de controle, o lado que não muda por construção ("starter sem o publicador",
"worktree sem commit continua como antes", e o "apetite recusado" do AT-007, que o leitor velho recusa por ser chave
desconhecida); o caso novo de cada AT está vermelho no mesmo log. Os contadores `PASS n · FAIL n` contam só os casos
que passaram.

**Verify Gate (`sdd/bin/verify-gate.sh <DEFINE>`):** exit 0 com `--strict` em `ba0a0ae` (3.164 testes, 6 pulados, 36 min) ·
`evidence/F33S3_ROADMAP_QUADRO/GATE.log`. A 1ª passada (`ac15672`) saiu 2 por 1 teste de estilo da suíte
(`test_windows.Pulos`: o teste do teto usava `os.name` em vez da constante `SEM_SINAL` de `tests/apoio.py`; consertado) ·
`evidence/F33S3_ROADMAP_QUADRO/GATE-1-vermelho.log`. Os `antes` foram regerados contra `3253f82` (o código antes do
build) com o módulo de testes final, numa worktree temporária.

---

## Veredito do avaliador

avaliador: N.A. (1 camada). No lugar dele, as revisões em contexto fresco executaram casos em repositórios temporários.

---

## Advisor Ledger

`sdd/reviews/LEDGER_REVISAO_F33S3_ROADMAP_QUADRO.md`. DESIGN: rodada D1 paga (revisor deepseek sem achados; auditor
`claude` com N1 e N2, aplicados) e D2 em contexto fresco (13 achados, 12 aplicados e 1 rebatido por escopo; Advisor
Ledger do DESIGN). Código: rodada 1 paga (revisor sem achados; auditor `claude` com N1, `%cs` do git 2.25, aplicado
com teste) e a revisão em contexto fresco, que executou casos:

| # | Defeito | Sev | Veredito | Evidência |
|---|---|---|---|---|
| C1 | a fatia aberta contava documento apagado ou arquivado pela branch e apontava um arquivo que não existe | média | APLICADA | `--name-status`, só `A`/`M` e fora de `sdd/archive`; `AT009_FatiaAberta.test_documento_apagado_ou_arquivado_nao_e_da_fatia_nova` |
| C2 | a descartada com worktree aberta sumia do quadro (rodapé dizia "1 frente aberta") | média | APLICADA | a linha "Descartadas:" diz a worktree aberta; `AT001_Quadro.test_descartada_com_worktree_aberta_aparece_no_rodape` |
| C3 | o teste do teto passava sem matar o filho (gravava o pid do bash) | média | APLICADA | o teste grava o pid do `sleep`; `AT-005.teto.sabotagem.log` (`killpg` → `kill` fica vermelho) |
| C4 | `--json` antes do comando vazava a mensagem de uso no stdout | baixa | APLICADA | `--json` lido antes de validar o comando; `AT001_Quadro.test_json_antes_do_comando_nao_vaza` |
| C5 | a `sdd-release` não dizia o que fazer com o 0 e o 64 do publicador | baixa | APLICADA | "0 ou 11 ⇒ nada; 20 ou outro ⇒ a linha de aviso", como nas outras duas |
| C6 | bloco YAML (`>`/`|`) no slot virava "o comando saiu 2" | baixa | APLICADA | aviso "bloco de várias linhas"; caso novo em `AT005_NuncaPara.test_falha_vira_uma_linha_de_aviso_sem_o_comando_nem_a_saida` |

Os testes de C1, C2, C4 e do N1 falham contra `8987708` (`REVISAO-CODIGO.antes.log`); o de C6 passou a conferir o
motivo do aviso.
Rodada 2 paga (`ac15672`): sem achados. Rodada 3 (`ba0a0ae`, depois do conserto do 1º gate): 1 achado do revisor,
refutado pelo auditor e pelo desempate `codex` (REBATIDA_EVIDENCIA). Custo das revisões: US$ 0,26 na OpenRouter (4
rodadas; saldo de US$ 10,08 para US$ 9,82) e o auditor `claude` pela assinatura (US$ 3,17 nominal).

---

## Segurança

S1 (o mesmo do G16 da governança): o publicador nunca mostra o comando do slot nem a saída dele (`stdout`/`stderr` em
`DEVNULL`; teste com uma isca e sabotagem `AT-005.sabotagem.log`); o doc e o `config.example.yaml` mandam o token para
uma variável de ambiente, nunca para o `sdd/config.yaml`.

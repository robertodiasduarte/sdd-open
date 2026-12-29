# HANDOFF: Atos interpretativos nas bases normativas (F93, a skill sdd-kb)

> Ficha da feature — **1 arquivo por feature**, slices como subseções (mais recente no topo).

## Ficha

| Attribute | Value |
|-----------|-------|
| **Feature** | KB_DEGRAU_DECISAO_JUDICIAL |
| **Código** | F93 |
| **Objetivo** | quem mantém uma base normativa cataloga decisão judicial, decisão do CARF e solução de consulta, sabe quem cada ato obriga, pesquisa atos novos em site oficial e não consegue tratar como confirmado o que só tem apoio de decisão provisória ou sem efeito geral |
| **Status** | 🚢 s4 publicada na v2.76.0 (`sdd-nbc-review` e `sdd-rtc-review` 1.4.0): bases RTC sem regra confirmada apoiada só em notícia, e bases NBC com a NBC TG 52, os contratos de energia e o texto atual do CFC. As 4 fatias saíram; falta o Roberto decidir se encerra a frente. A base IRPF é da F103 |
| **Última sessão** | 2026-12-29 |
| **Branch / pasta** | `kb-atos-interpretativos` · a worktree dessa branch (`git worktree list`) |
| **Artefatos** | `sdd/anexos/F93/plano-atos-interpretativos.md` (o plano das 4 fatias) · da s4: `sdd/features/DEFINE_KB_DEGRAU_DECISAO_JUDICIAL_s4.md`, `sdd/features/DESIGN_KB_DEGRAU_DECISAO_JUDICIAL_s4.md`, `sdd/reports/BUILD_REPORT_KB_DEGRAU_DECISAO_JUDICIAL_s4.md`, `sdd/reviews/LEDGER_REVISAO_KB_DEGRAU_DECISAO_JUDICIAL_s4.md`, `sdd/reviews/GOVERNANCA_REVIEW_KB_DEGRAU_DECISAO_JUDICIAL_s4.md` · da s3: `sdd/features/DEFINE_KB_DEGRAU_DECISAO_JUDICIAL_s3.md`, `sdd/features/DESIGN_KB_DEGRAU_DECISAO_JUDICIAL_s3.md`, `sdd/reports/BUILD_REPORT_KB_DEGRAU_DECISAO_JUDICIAL_s3.md`, `sdd/reviews/LEDGER_REVISAO_KB_DEGRAU_DECISAO_JUDICIAL_s3.md` · da s2: `sdd/features/DEFINE_KB_DEGRAU_DECISAO_JUDICIAL_s2.md`, `sdd/features/DESIGN_KB_DEGRAU_DECISAO_JUDICIAL_s2.md`, `sdd/reports/BUILD_REPORT_KB_DEGRAU_DECISAO_JUDICIAL_s2.md`, `sdd/reviews/LEDGER_REVISAO_KB_DEGRAU_DECISAO_JUDICIAL_s2.md` · da s1: os mesmos nomes, sem `_s2` |
| **Verify Gate** | 🟢 0 — `bash sdd/bin/verify-gate.sh sdd/features/DEFINE_KB_DEGRAU_DECISAO_JUDICIAL_s4.md`, 495 testes, 2026-12-29 |

## Publicado

<!-- publicado:inicio (gerado por sdd/bin/ficha-publicado.py a partir de sdd/releases/; não edite à mão) -->
- 2026-12-29 · s4 · 2.76.0 · parcial · CONCERNS · deploy release automática pelo workflow release.yml (push na main com a tag v2.76.0 no mesmo commit) · trilha completa · 56e79259
- 2026-12-28 · s3 · 2.75.0 · parcial · CONCERNS · deploy release automática pelo workflow release.yml (push na main com a tag v2.75.0 no mesmo commit) · trilha completa · eadcb3b3
- 2026-12-28 · s2 · 2.74.0 · parcial · CONCERNS · deploy release automática pelo workflow release.yml (push na main com a tag v2.74.0 no mesmo commit) · trilha completa · a4b101ed
- 2026-12-27 · s1 · 2.73.0 · parcial · CONCERNS · deploy release automática pelo workflow release.yml (push na main com a tag v2.73.0 no mesmo commit) · trilha completa · daa0a394
<!-- publicado:fim -->

## ⚠️ Atualizar as bases NBC, RTC e IRPF com a sdd-kb nova

Decisão do Roberto em 2026-12-27. A `sdd-kb` 2.5.0 é a ferramenta; RTC e NBC já passaram por ela na s4
(v2.76.0); **a do IRPF ainda não**, e o caminho está livre desde a v2.75.0.

| Base | O que fazer | Onde |
|---|---|---|
| RTC (`sdd/kb/rtc-*`) | feito na s4: regras apoiadas só em notícia corrigidas, atos novos pesquisados | s4, publicada na v2.76.0 |
| IRPF | rever as 11 regras com a ficha do ato e pesquisar atos novos | F103, branch `kb-irpf` |
| NBC (`sdd/kb/nbc-*`) | feito na s4: NBC TG 52, contratos de energia e as 3 normas relidas | s4, publicada na v2.76.0 |

O Roberto escolhe o que entra, ato por ato. Gravou numa base `nbc-*` ou `rtc-*`, inclusive só a linha "Última pesquisa": regere a semente do
revisor e confira com `semente --conferir`; sem isso, `test_f79_nbc_review`, `test_f79_nbc_s2` e `test_f87_rtc_review` reprovam.

## Falta

Ordem das fatias: `bash sdd/bin/roadmap.sh fatias F93`.

1. **Decidir se a F93 se encerra.** As 4 fatias saíram; o que sobra abaixo cabe na curadoria das bases ou em outra frente. Só o Roberto encerra.
2. **Antes de uma versão futura mudar de novo um ato já publicado, corrigir o limite 6 do motor.** Os outros 6 a s4 evita pelo conteúdo, com teste: tabela "Limites conhecidos" do `sdd/features/DEFINE_KB_DEGRAU_DECISAO_JUDICIAL_s3.md`.
3. **Atualizar a base IRPF** com a `sdd-kb` nova, na F103.

🐛 bug fix
- quem trouxe regra da RTC com a v2.74.0 ou anterior pode ter a base reprovada na `sdd-kb`: falta uma fonte no catálogo e as linhas de conflito no índice. A v2.75.0 não repete o defeito nem conserta a base; o aluno roda o `validate_kb.py` e acerta com a `sdd-kb`.
- regra, família ou tabela que volta a um texto já trazido não aparece de novo nas novidades; já era assim na v2.74.0.
- repetir o comando com outro horário, depois de uma queda, pode guardar 2 vezes o texto que saiu; nenhum texto se perde.
- a ficha do aluno que é link para fora da base é lida e mostrada; a gravação é recusada.
- `TG52-20-AO-OPTAR`: na saída da norma, o comparativo em texto só cabe "se necessário para o entendimento" (item 15). O Roberto deixou para depois.
- `TG40-25-VALOR-JUSTO`: "em certos casos" é quando o valor justo da participação discricionária não puder ser medido de forma confiável (item 29(c)).
- ressalvas menores de regras das NBC TG 12, 25, 36 e 40, no campo `nota` de `sdd/reports/evidence/KB_DEGRAU_DECISAO_JUDICIAL_s4/conferencia-21-regras.json`: já eram assim antes da s4.
- `NFE-UB12-10-PRODUCAO-SEM-REJEICAO` não traz a data da NF-e monofásica nem a do não contribuinte do ICMS; `DFE-OBRIG-SIMPLES-NACIONAL` espera o Ato Conjunto 27 (as duas para a F87 s6).
- conferir na nota técnica o `finNFe` do exemplo normativo da `sdd-kb`: ele diz 2 ou 4, e várias respostas de teste disseram que ajuste é 3 (candidata a outra frente).

- `sdd/kb/rtc-legislacao/quick-reference.md` diz só "Opção semestral (setembro e março)": falta o prazo excepcional de 01/09 a 30/10/2026, que a regra `SIMPLES-OPCAO-REGULAR` já traz.
- a decisão do STF nas ADIs 8.053 e 8.071 não foi lida (o site não abriu): quando o texto oficial chegar, ela ganha ficha, no máximo como premissa.
- quem já tem as bases não recebe por item o alerta do adiamento, a linha "Última pesquisa" nem as linhas das NBC TG 12, 36 e 40 e da página de documentação da NFS-e: está no registro da v2.76.0.

✨ melhoria
- próxima atualização da base NBC, de preferência antes do fechamento de 2027 (nenhuma regra está errada; vêm da leitura da Revisão NBC 31 em 2026-12-29):
  1. `TG40-7-SIGNIFICANCIA`: trocar "reescreve os itens 8 e 20" por texto mais exato. Só muda a frase inicial de cada item ("divulgar" vira "apresentar" ou "divulgar nas notas"); as listas do que informar ficam iguais.
  2. fonte `REVNBC31`: hoje aponta para o LegisWeb, em 6 bases `nbc-*`. O texto oficial abre no [CFC](https://www1.cfc.org.br/sisweb/SRE/docs/RevisaoNBC31.pdf) e no [Diário Oficial de 22/12/2025](https://www.in.gov.br/web/dou/-/norma-brasileira-de-contabilidade-nbc-n-31-de-13-de-novembro-de-2025-676924051).
  3. catálogo de `nbc-demonstracoes-contabeis`: fechar a lacuna sobre a [retificação de 25/02/2026](https://www.in.gov.br/web/dou/-/aviso-de-retificacao-nbc-31-688896216). Ela só corrige texto e não toca os itens 8 e 20; na NBC TG 40, troca um termo no item 19A.
  4. regra nova para os itens 19A e 19B da NBC TG 40, que valem com a NBC TG 51 (exercícios iniciados a partir de 01/01/2027): nota sobre instrumentos com opção de venda classificados no patrimônio líquido. Caso raro; nenhuma regra os cita hoje.
- as 2 regras da NBC TG 52 aparecem também na lista de micro e pequena empresa (o `@nbc-quadro-geral` vale para todo porte), como a `TG51-VIGENCIA`.
- `sdd/kb/_index.yaml` guarda `updated:` antigo nas 8 bases; nenhum programa lê o campo.
- exercitar o caminho novo do `trazer` com um ato verdadeiro: até aqui, só bases fictícias.
- usar o modo Pesquisar uma vez contra os sites reais: as 18 execuções usaram páginas fictícias.
- exercitar o teto de 20 páginas por rodada e a recusa da oferta, que hoje só têm prova de texto.
- lacuna escrita com as palavras "pendente de revisão" na linha "Última pesquisa" faria o `--strict` recusar uma base assinada: avisar no texto da skill.
- ler na fonte oficial a IN RFB 2.058/2021 (se mudou depois da IN RFB 2.183/2024) e o Regimento do CARF consolidado, arts. 99, 123 e 129: não abriram por acesso automático, e os textos da skill dizem isso.
- barrar CPF sem pontuação na ficha (G14, adiado): 11 dígitos seguidos também aparecem em número de processo.
- pôr em `sdd/precos/` o preço dos modelos do Claude em uso (`claude-opus-5-6`, `claude-sonnet-5-6`, `claude-haiku-5-5`): o custo da sessão saiu `n/d`.
- publicar o `sdd-starter` com a `sdd-kb` 2.5.0 e os revisores 1.4.0: a cópia foi gerada só como teste.
- o `CUSTO_FRENTE_F93.md` só soma a s1: a linha `features:` da F93 na fila não lista a s2, a s3 nem a s4. O custo de cada uma está no `CUSTO_` da própria fatia, em `sdd/reports/`.

Curadoria: na fila (`sdd/curadoria/fila/KB_DEGRAU_DECISAO_JUDICIAL_s4/20261229T140911Z`: 4 deltas, 1 candidata, 4 promoções); a da s3 também espera o lote.

## Definition of Done

- [x] A `sdd-kb` cataloga os atos com ficha e reprova status acima do teto (s1).
- [x] A pessoa pede uma pesquisa e recebe a lista de candidatos antes de qualquer gravação (s2).
- [x] O `trazer` dos revisores NBC e RTC leva a ficha e o `apoio` (s3).
- [x] As bases de `sdd/kb/` têm cada linha da lista da s4 decidida pelo Roberto.
- [x] As bases NBC e RTC passaram pela `sdd-kb` nova (s4); a do IRPF, na F103.

## ⛔ Landmines desta feature

- **Ato numa base mãe:** a s4 publicou as primeiras linhas `orientacao-oficial`; nenhuma base tem ficha de ato ainda. Os limites do motor estão no DEFINE da s3, e `tests/test_f93_bases_s4.py` reprova semente que caia neles, menos no 6.
- **O motor é um só:** mude `scripts/motor_revisao.py` e rode `python3 scripts/gerar-motor-revisao.py`; não edite as cópias dentro das duas skills.
- **Expressão que lê dado (INV-005):** forma nova no motor entra na lista "Formas dos dados que o motor lê" do DEFINE da s3, com um teste.
- **`log.md` não ganha operação nova:** o validador antigo recusaria a entrada. A pesquisa se registra na linha "Última pesquisa" do `index.md`.
- **Texto da skill e execuções andam juntos:** `casos/conferir.py`, em `sdd/reports/evidence/KB_DEGRAU_DECISAO_JUDICIAL_s2/`, amarra as 18 execuções aos textos da `sdd-kb`. Mudou um deles, o Verify Gate da s2 reprova até as execuções serem refeitas.
- **Campo por preencher com chaves** (`{artigo}`) já passou como valor e sustentou `confirmado`: teste sempre a ficha com o texto do molde.
- **Colchetes duplos em teste** são lidos pelo `publish-gate` como link interno: monte o valor em pedaços.
- **Tabela dentro do File Manifest do DESIGN** é lida como dependência: ponha a verificação por tarefa numa seção `##` própria.
- **`test_python_resolver.Limpeza`** falha dentro do Claude Code pela proteção do `rm`. As autorizações da s1 à s4 valeram para uma execução cada: peça outra.

## Eventos

- 2026-12-29 — dúvida da `TG40-7-SIGNIFICANCIA` resolvida: a regra está certa. A alteração 5 da Revisão NBC 31, lida no CFC e no Diário Oficial, muda os itens 8 e 20 da NBC TG 40 para quando a NBC TG 51 for aplicada; a cópia da norma no site do CFC ainda não traz a mudança. A base não mudou; o Roberto mandou anotar 4 ajustes para a próxima atualização da base NBC.
- 2026-12-29 — Release da v2.76.0 no ar: testes da tag verdes em Linux, macOS e Windows; soma e atestado do pacote conferidos; os 2 revisores 1.4.0 dentro dele, iguais aos da tag.
- 2026-12-29 — o Roberto dispensou a revisão externa das 2 sementes geradas e do anexo do desenho, julgou que a INV-005 não se aplica à s4 e autorizou uma execução do `test_python_resolver.Limpeza` sem a proteção do `rm`; passou.
- 2026-12-29 — s4 construída: Verify Gate verde, avaliador de contexto fresco com PASS nos 14 critérios, revisão externa em 4 rodadas, US$ 3,40.
- 2026-12-29 — o Roberto mandou corrigir 3 regras NBC que já estavam publicadas incompletas (`TG36-4-DISPENSA`, `TG36-31-ENTIDADE-DE-INVESTIMENTO`, `TG40-25-VALOR-JUSTO`), completar a NBC TG 52 e liberou a 4ª rodada da revisão.
- 2026-12-28 — Release da v2.75.0 no ar: testes da tag verdes em Linux, macOS e Windows; soma e atestado do pacote conferidos; os 2 revisores 1.3.0 dentro dele, iguais aos da tag.
- 2026-12-28 — o Roberto mandou escrever a lista e os testes de formas da INV-005 sem mexer no motor; os 7 testes saíram sem leitura externa, por escolha dele.
- 2026-12-28 — o Roberto aceitou publicar a s3 com os limites raros anotados (regra de parada do 4º ciclo de avaliação).
- 2026-12-28 — o Roberto liberou 5 rodadas de revisão externa e 2 ciclos de avaliação além do limite do método e mandou pôr a proteção geral: conferir uma cópia da base com o validador antes de gravar algo ligado a um ato.
- 2026-12-28 — o Roberto decidiu que cada troca de ficha ou de linha do catálogo registra o antes, o depois, quem decidiu e quando.
- 2026-12-28 — Release da v2.74.0 no ar: testes da tag verdes em Linux, macOS e Windows; soma do pacote conferida e `sdd-kb` 2.5.0 dentro dele, igual à da tag.
- 2026-12-29 — DEFINE da s4 pronto, 14 critérios. Condição para o futuro: antes de uma versão mudar de novo um ato já publicado, corrigir o limite 6 do motor.
- 2026-12-28 — mudança de escopo: o Roberto incluiu na s4 a atualização da base NBC com a `sdd-kb` nova.
- 2026-12-28 — o Roberto autorizou uma execução do `test_python_resolver.Limpeza` sem a proteção do `rm`; passou.
- 2026-12-27 — o Roberto decidiu que as bases NBC, RTC e IRPF serão atualizadas com a `sdd-kb` nova, depois dela publicada.
- 2026-12-27 — o Roberto decidiu que a linha "Última pesquisa" mantém as lacunas ainda abertas e mostra o antes e o depois, e dispensou as revisões NBC e RTC da spec da s2: o alarme veio só de nomes de site.
- 2026-12-27 — o Roberto decidiu que a ficha exige `classificada_por` e `classificada_em` (achado G04 da governança); o valor anterior e o motivo vão para o `log.md`, sem trava.

## Veredito

- 🟡 CONCERNS: só os avisos do ledger `sdd/releases/KB_DEGRAU_DECISAO_JUDICIAL/s4_v2.76.0.yaml`, sem WAIVED.

---

## Prompt de retomada

```text
Feche as sobras da F93 no SDD Open (atos interpretativos nas bases normativas) e ajude o Roberto a decidir se a frente se encerra. Responda em português.

Contexto: as 4 fatias saíram (v2.73.0 a v2.76.0). A sdd-kb cataloga e pesquisa atos; os revisores NBC e RTC levam a ficha e o apoio para a base do aluno; as bases RTC e NBC foram atualizadas.
Pasta: a worktree da branch kb-atos-interpretativos (ache com git worktree list). Confira com pwd e git status -sb; se a sessão nasceu em outra pasta, pare e avise.
Leia primeiro: sdd/handoffs/HANDOFF_KB_DEGRAU_DECISAO_JUDICIAL.md, seção "Falta"; sdd/reports/evidence/KB_DEGRAU_DECISAO_JUDICIAL_s4/conferencia-21-regras.json, campo nota.

Tarefas:
1. git fetch origin && git merge --ff-only origin/main.
2. Mostre ao Roberto cada item de "Falta" com a recomendação: corrigir agora numa fatia nova, mandar para a curadoria ou para outra frente (F87 s6 para as normas da reforma). A TG40-7-SIGNIFICANCIA já foi conferida e está certa; os 4 ajustes da Revisão NBC 31 esperam a próxima atualização da base NBC.
3. Pergunte se a F93 se encerra. Só ele encerra.
Pronto quando cada item de "Falta" tiver destino decidido pelo Roberto.

Não faça: gravar em sdd/kb/ sem decisão item por item; mexer na base do IRPF, que é da F103; publicar o sdd-starter.
Landmines: mudou regra ou catálogo de base nbc-* ou rtc-*, regere a semente e confira com semente --conferir; número de 11 dígitos e CPF ou CNPJ fictício são barrados na publicação; git add só por nome, sem git stash.
```

---

## Histórico de slices

### s4, bases RTC e NBC — 2026-12-29

- RTC: nenhuma regra confirmada se apoia só em notícia; 9 linhas viram `orientacao-oficial`; o alerta do adiamento cita a AGU e diz que a decisão do STF não foi lida.
- NBC: 2 regras da NBC TG 52, 1 dos contratos de energia, 3 corrigidas e o texto atual das NBC TG 12, 36 e 40.
- As 8 regras da lista e as 21 que citam as 3 normas foram lidas contra o texto oficial por agentes de contexto fresco.
- Os 7 limites da s3 são evitados pelo conteúdo, sem mexer no motor; o limite 6 fica como condição para o futuro.

### s3, motor dos revisores NBC e RTC — 2026-12-28

- O `trazer` leva, com a regra, as fontes de apoio, as linhas do catálogo que faltam e a ficha de cada ato; ato que muda sozinho vira item das novidades.
- O que o aluno editou não é trocado sem ele mandar; cada troca registra o antes e o depois.
- Antes de gravar algo ligado a um ato, uma cópia da base passa pelo validador da `sdd-kb`.
- Revisão externa: 1 rodada do DESIGN e 8 do código, US$ 3,64 ao todo; 4 ciclos de avaliação em contexto fresco.
- Com as sementes publicadas, os 2 revisores dão a mesma saída da v2.74.0.

### s2, modo Pesquisar — 2026-12-28

- A pessoa pede, ou aceita a oferta ao criar a base, e recebe até 10 candidatos lidos em site oficial, antes de qualquer gravação.
- 18 execuções com agentes em contexto fresco, refeitas 2 vezes porque o texto mudou depois delas.
- A revisão do código achou que "não sei" gravaria a linha da pesquisa; consertado com teste vermelho antes.
- Revisão externa: 3 rodadas do DESIGN e 2 do código, US$ 0,83 ao todo.

### s1, tipos de fonte, ficha do ato e travas — 2026-12-27

- Define, Design, piloto de 25 tarefas, revisão externa, avaliação e publicação numa sessão só, com a publicação autorizada pelo Roberto.
- O piloto parou uma vez, na tarefa 25: o `publish-gate` leu um valor de teste como link interno.
- As 11 bases de `sdd/kb/` dão a mesma saída da 2.3.4, byte a byte.
- Revisão externa: 3 rodadas do DESIGN e 1 do código, US$ 0,84 ao todo.

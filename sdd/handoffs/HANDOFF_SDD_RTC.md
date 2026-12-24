# HANDOFF: Revisor da reforma tributária do consumo no DEFINE (F87, a skill sdd-rtc-review)

> Ficha da feature — **1 arquivo por feature**, slices como subseções (mais recente no topo).

## Ficha

| Attribute | Value |
|-----------|-------|
| **Feature** | SDD_RTC |
| **Código** | F87 |
| **Objetivo** | o aluno contador ter, no fim do Define, uma revisão automática dos requisitos do DEFINE contra a reforma tributária do consumo (CBS, IBS, IS e documentos fiscais), com correções, aprimoramentos e recomendações que ele decide um a um; e a revisão NBC passar a rodar automaticamente no mesmo ponto |
| **Status** | 🚢 s1 publicada em 2026-12-20 (no-op, sem versão nova: as bases ficam em `sdd/`, fora do pacote); s2 publicada em 2026-12-21 na v2.64.0 (a skill `sdd-rtc-review` 1.0.0 e o motor comum); s3 publicada em 2026-12-22 na Release v2.67.0 (revisões NBC e RTC automáticas no Define e a trava antes do Design; a tag v2.68.0 do ledger foi apagada sem Release); s4 publicada em 2026-12-23 na v2.71.2 (as tags v2.70.0 e v2.71.1 ficaram sem Release, barradas pelo Windows; a atualização da base RTC do aluno: `novidades` e `decidir` com regras, famílias e tabelas); bases-1 publicada em 2026-12-24 na v2.72.2 (o alerta do adiamento para 01/03/2027 nas bases RTC e a `sdd-rtc-review` 1.2.2; a 2ª parte espera as NTs ajustadas e o STF); s5 (o robô mensal de notas técnicas) por abrir |
| **Última sessão** | 2026-12-23 |
| **Branch / pasta** | `sdd-rtc-review` · `/Users/robertoduarte/rdd-worktrees/sdd-open-f87-sdd-rtc-review` (nasceu de origin/main 4e024464) |
| **Artefatos** | `sdd/features/BRAINSTORM_SDD_RTC.md` (as 4 fatias e as decisões do Brainstorm), `DEFINE_SDD_RTC.md` e `DESIGN_SDD_RTC.md` (da s1), `sdd/reports/BUILD_REPORT_SDD_RTC.md`, `sdd/reviews/GOVERNANCA_REVIEW_SDD_RTC.md`, `sdd/reviews/LEDGER_REVISAO_SDD_RTC.md`, `sdd/releases/SDD_RTC/s1_2026-12-20.yaml`. Da s2: `DEFINE_SDD_RTC_s2.md`, `DESIGN_SDD_RTC_s2.md`, `BUILD_REPORT_SDD_RTC_s2.md`, `GOVERNANCA_REVIEW_SDD_RTC_s2.md`, `LEDGER_REVISAO_SDD_RTC_s2.md`, as 2 `AVALIACAO_SDD_RTC_s2_*.md`, `sdd/anexos/F87/gabarito-positivos-s2.md` e `sdd/releases/SDD_RTC/s2_v2.64.0.yaml`. Da s4: `INVESTIGACAO_SDD_RTC_s4.md`, `DEFINE_SDD_RTC_s4.md`, `DESIGN_SDD_RTC_s4.md`, `BUILD_REPORT_SDD_RTC_s4.md`, `GOVERNANCA_REVIEW_SDD_RTC_s4.md`, `LEDGER_REVISAO_SDD_RTC_s4.md`, as 2 `AVALIACAO_SDD_RTC_s4_*.md` e `sdd/releases/SDD_RTC/s4_v2.71.2.yaml`. Anexo: `sdd/anexos/F87/estudo-sdd-nbc-review.md`. Decisões: `sdd/decisoes/F87.md` |
| **Verify Gate** | s1: `bash sdd/bin/verify-gate.sh --strict sdd/features/DEFINE_SDD_RTC.md` — 4443 testes, 1 falha anterior (`test_python_resolver.Limpeza`, só na sessão do Claude Code), dispensada pelo Roberto. s2: `bash sdd/bin/verify-gate.sh --strict sdd/features/DEFINE_SDD_RTC_s2.md` — exit 0 na própria release, 4609 testes e 11 pulados, rodado sem a guarda de `rm` no `PATH` só desse comando, com a autorização do Roberto. s3: `bash sdd/bin/verify-gate.sh sdd/features/DEFINE_SDD_RTC_s3.md` — exit 0, 4791 testes, sem a guarda de `rm` no `PATH` só desse comando, com a autorização do Roberto (`sdd/reports/evidence/SDD_RTC_s3/VERIFY-GATE-release.log`). s4: `bash sdd/bin/verify-gate.sh --strict sdd/features/DEFINE_SDD_RTC_s4.md` — exit 0, 4942 testes, 0 falhas, sem a guarda de `rm` no `PATH` só desse comando, com a autorização do Roberto (`sdd/reports/evidence/SDD_RTC_s4/VERIFY-GATE-release.log`) |

## Publicado

<!-- publicado:inicio (gerado por sdd/bin/ficha-publicado.py a partir de sdd/releases/; não edite à mão) -->
- 2026-12-24 · bases-1 · 2.72.2 · parcial · CONCERNS · deploy release automática pelo workflow release.yml (push na main com a tag v2.72.2 no mesmo commit) · trilha completa · d9cd6400
- 2026-12-23 · s4 · 2.71.2 · parcial · CONCERNS · deploy release automática pelo workflow release.yml (push na main com a tag v2.71.2 no mesmo commit) · trilha completa · 9e4e6852
- 2026-12-22 · s3 · 2.68.0 · parcial · CONCERNS · deploy release automática pelo workflow release.yml (push na main com a tag v2.68.0 no mesmo commit) · trilha completa · 262d3640
- 2026-12-21 · s2 · 2.64.0 · parcial · CONCERNS · deploy release automática pelo workflow release.yml (push na main com a tag v2.64.0 no mesmo commit) · trilha completa · 3db08c5b
- 2026-12-20 · s1 · parcial · WAIVED · deploy no-op · trilha completa · 40cb6c2a
<!-- publicado:fim -->

## Feito

- **s4 publicada (2026-12-23, v2.71.2):** a `sdd-rtc-review` 1.2.1 atualiza a base RTC do aluno, uma decisão por item, sem tocar a base própria.
  - O `instalar` conta, por base, as regras, as famílias do `alcance.json` e as tabelas novas ou mudadas na semente; o `novidades` mostra uma ficha por item, com antes e depois, o aviso da interpretação adotada que vai vencer e da regra própria em conflito; conceitos, padrões e índices só são contados.
  - O `decidir` traz, recusa (com motivo) ou adia um item por vez (curinga, "todas" e lista são recusados), troca só aquela família ou copia só aquela tabela e grava 1 linha por decisão em `sdd/RTC_SEMENTE.md`; o que o aluno mudou aparece como "você mudou" e o texto que sai fica no registro. A `rtc-proprio` nunca é gravada nem comparada.
  - Base mãe: a entrada de 2026-12-20 do Emissor Nacional (verbo `revisar`) foi corrigida por uma entrada `ingerir`, e a regra voltou a "Alterado desde a última revisão" (decisão do Roberto, como curador da base); o procedimento ganhou a "Atualização da base mãe" e um teste reprova `revisar` sem `- revisado por: <nome>, <AAAA-MM-DD>`.
  - A `sdd-nbc-review` passa a 1.2.2 só pela cópia do motor (comportamento igual, 125 testes da F79 sem mudança).
  - **A versão:** a CI do Windows barrou a tag v2.70.0 (fatia 11/16, AT-013): o `trazer` regravava o `RULE_MAP.md` do aluno em CRLF só pelo fim de linha, defeito do motor anterior à s4 (também na NBC). Consertado com teste vermelho antes; a F88 s2 marcou a v2.71.0 sobre o código da v2.70.0 nesse meio-tempo, e o conserto foi na v2.71.1. A CI barrou também a v2.71.1 (Windows, fatia 3/16) num teste da F88 que entrou pela main: o caminho ia ao `git show` com `\`; consertado com `as_posix()` e a F88 avisada, e a s4 saiu na v2.71.2. As tags v2.70.0 e v2.71.1 não foram movidas nem apagadas (decisão do Roberto).
  - 5 rodadas de revisão externa (40 achados: 14 aplicados com teste vermelho antes, 26 rebatidos com prova; a 4ª e a 5ª com o OK do Roberto), 2 ciclos do avaliador fresco (NEEDS_WORK nos 2, com os achados que bloqueavam consertados) e o raio de impacto por 2 leitores, sem consumidor quebrado.
- **s3 publicada (2026-12-22, na Release v2.67.0):** as revisões NBC e RTC disparam sozinhas no fim da `sdd-define`, e nenhum DEFINE vai ao Design com achado sem decisão.
  - O verbo alarme procura os termos do tema no DEFINE: sem nenhum, a linha da revisão fica N.A. e o aluno só recebe um aviso; com termo, a revisão roda e grava o relatório.
  - A trava `sdd/bin/revisoes-define.py` lê as linhas Revisão NBC e Revisão RTC do Technical Context e os relatórios citados; o `verify-gate.sh` (também com `--checar`), o `seguir` do `sdd-fluxo` e o `sdd-drive` param com o motivo. Sem `sdd/bin/`, a `sdd-design`, a `sdd-ux-review` e o modo web conferem pela leitura, com a mesma lista de 5 itens.
  - A NBC ganha os 3 tipos de achado (1.2.0); a `sdd-rtc-review` 1.1.0 entra no `sdd-starter` (22 skills).
  - 5 rodadas de revisão externa (23 achados: 21 aplicados, 2 rebatidos), 2 ciclos do avaliador fresco e o raio de impacto da release (2 consertos com teste vermelho antes).
  - **A versão:** o ledger diz v2.68.0, mas a CI da tag reprovou o Windows (teto do `test_revisao_gate`, consertado pela F88 em 04a4248f, e 1 falha passageira do `test_f79_nbc_s2`). Antes de a tag ser refeita, a F62 publicou a v2.67.0 sobre 13cade31, que já contém esta fatia, e a SDD_COMPARTILHAR marcou a v2.69.0. A tag v2.68.0, sem Release, foi apagada a pedido do Roberto (opção recomendada, 2026-12-22); o número v2.68.0 fica pulado.
- **s2 publicada (2026-12-21, v2.64.0; a tag e a Release apontam para 3f55770e na main):** a skill `sdd-rtc-review` 1.0.0 revisa o DEFINE contra a reforma tributária do consumo.
  - O aluno diz o período, os regimes e os documentos (`sdd/RTC_ESCOPO.md`); o funil traz só as regras que valem para ele; cada achado sai como correção, aprimoramento ou recomendação (só por conflito entre fontes, premissa não confirmada ou regra que muda no período) e o aluno decide um a um.
  - A decisão sobre fontes em conflito vira interpretação adotada, com validade, na `sdd/kb/rtc-proprio` dele; o relatório leva a data-base da regra e avisa a base com mais de 60 dias; a skill só grava o relatório (foto do projeto antes e depois; a RTC vigia o projeto inteiro).
  - Motor comum em `scripts/motor_revisao.py`, copiado por `scripts/gerar-motor-revisao.py` para as duas skills (com `--conferir`); a `sdd-nbc-review` passa a 1.1.1 e mantém o comportamento (125 testes da F79 sem mudança). Gabarito RTC de 14 casos (14 de 14) e NBC (10 de 10).
  - Revisão externa em 4 rodadas (20 achados aplicados, 1 rebatido); 2 ciclos do avaliador de contexto fresco; o raio de impacto da release achou e consertou a cópia nos adaptadores `.claude`/`.cursor` e o CRLF do Windows, que davam `MOTOR ALTERADO`.
- **s1 publicada (2026-12-20, 40cb6c2a na main):** as duas bases da reforma chegam ao Open, que passa a ser a base mãe:
  - `sdd/kb/rtc-legislacao` (53 regras; antes `reforma-tributaria-consumo`) e `sdd/kb/rtc-documentos-fiscais` (43 regras), data-base 2026-12-19, `PENDENTE DE REVISÃO`, links consertados e registradas no `sdd/kb/_index.yaml`;
  - cada base com `alcance.json`: a que regime e a que documento cada família de regras se aplica (26 e 18 famílias; 3 e 11 restritas), com o trecho do título que justifica cada restrição;
  - `tests/test_f87_rtc_bases.py` (32 testes, AT-001 a AT-008): reprova regra sem família, valor fora da lista, restrição sem trecho do título, link quebrado, nome antigo, caminho de máquina, nome do repositório privado e CPF/CNPJ.
- **Brainstorm (2026-12-20):** 17 decisões e 4 fatias em `sdd/features/BRAINSTORM_SDD_RTC.md`. As principais: escopo por período, regime e documentos; `rtc-proprio` para a regra do aluno; alarme com os termos da reforma, dos documentos e dos 5 tributos substituídos; conflito entre fontes sempre vira achado e a leitura escolhida fica no projeto; 3 tipos de achado saindo dos vereditos da NBC; motor comum num arquivo-fonte copiado para cada skill.
- **Revisão externa da s1:** 5 rodadas; 7 achados aplicados, 3 rebatidos com prova, a última sem achados (`sdd/reviews/LEDGER_REVISAO_SDD_RTC.md`). Passou do teto de 3 rodadas (D4) pela opção recomendada, para conferir o código final.
- **Decisões da s4 (DEC-5 a DEC-12, 2026-12-23):** a base padrão que cada aluno personaliza, a entrada `ingerir` do Emissor Nacional, a revisão e as notas técnicas depois da s4, o robô na s5, as tabelas nas novidades, a personalização na `rtc-proprio`, 1 linha no registro por decisão e 1 item por chamada.
- **4 decisões do Roberto na abertura (DEC-1 a DEC-4):** revisões automáticas no fim da `sdd-define`; fora do escopo só alerta; todo achado decidido antes do Design; 3 tipos de achado. Conferir: `bash sdd/bin/roadmap.sh decisoes F87`.

## Falta

Ordem das fatias: `bash sdd/bin/roadmap.sh fatias F87`.

1. **s5 — o robô mensal de notas técnicas** (decidido no Define da s4): avisar o mantenedor quando sai nota técnica nova. Gravada no roadmap em 2026-12-23 (`roadmap.sh fatias F87`).
2. **1ª atualização real das bases — 1ª parte publicada na v2.72.2 (2026-12-24, fatia `bases-1`)**: o alerta do adiamento para 01/03/2027 (comunicado conjunto RFB/CGIBS de 23/12/2026) nas 2 bases, 14 regras marcadas em conflito com ele sem trocar datas, a linha do referendo no plenário presencial do STF (fonte secundária), a linha Curadoria no topo dos 2 `index.md` e a `sdd-rtc-review` 1.2.2 com a semente nova. Revisão externa de fidelidade às fontes pelo Codex Sol (12 ajustes aplicados), sem valor de revisão de contador. O Roberto decidiu publicar já e atualizar depois, porque os atos podem demorar dias.
   - **O Roberto não é o contador (2026-12-24):** os contadores são os alunos. A base mãe é a interpretação primária de uma curadoria prévia e fica `PENDENTE DE REVISÃO` de propósito; cada aluno revisa a sua cópia e a ajusta à sua interpretação. Não existe "revisão do Roberto por família".
   - **Falta (2ª parte):** quando saírem as NTs ajustadas e a decisão do STF (ADI 8053, plenário presencial sem data), ler o Ato Conjunto 27, as minutas 25 e 26, a NT 2026.007 v1.12, a NT 2026.012 v1.00, o IT 2025.002 v1.80 e a NT CT-e 2026.005 v1.02, e gravar os 5 lotes de `sdd/reports/ATUALIZACAO_BASES_RTC_2026-12-23/PLANO.md` (NF-e, CT-e e BP-e, NFS-e, legislação, catálogo), trocando as datas das 14 regras em conflito.
   - Os relatórios de exemplo (gabaritos) ganharam as leituras do comunicado; na 2ª parte, quando as datas mudarem, revê-los junto.

🐛 bug fix
- (F79, não desta frente) o funil da NBC trata a regra com fonte desconhecida (por exemplo, um parecer do próprio aluno) como se fosse só de "normas completas": numa microentidade ela some da revisão sem aviso. A RTC não copia isso: a regra de família desconhecida nunca é descartada em silêncio. Avisar a F79 s2.

✨ melhoria
- o gabarito dos 3 casos positivos (créditos de CBS e RAD, emissão de NFS-e, extensão de NFS-e) é proposto na s2 e conferido pelo Roberto, como curador, antes do Build.
- o `alcance.json` é uma leitura dos títulos, também `PENDENTE DE REVISÃO`: rever junto com as bases.
- (s2, segurança 0c, 6 avisos baixos) os 3 `exec` sem a marca `sdd-seguranca: aceito S16` (W1); dizer no texto como o aluno interrompe o revisor e que a fronteira só vê o projeto, as pastas da skill e o `.git` (W2); guarda de `..` por `realpath` em `gabarito` e `instalar`, a de `instalar` é POSIX (W3); confinar `<relatorio>` e `<define>` à raiz no `registrar` e no `aplicar` (W4); `tema.json` dentro do pino de sha (W5); `RE_QUANDO` com dígito ASCII e `.tmp` do `gravar` com `O_EXCL` (W6).
- (s2) o `conferir` da NBC ficou mais estrito (`n/a` e traços valem como vazio no motivo e em quem decidiu): 4 de 1158 comparações passaram a reprovar; avisar quem usa a NBC.
- (s2) o `guia-do-aluno.md:243` diz "As 21 skills" e o mapa não lista a NBC nem a RTC (21 é a conta do starter); a entrada da NBC e da RTC invocada por um link só do arquivo, fora da pasta, dá `MOTOR ALTERADO`; sem teste ou lint para a deriva entre a base RTC e a semente fora do `test_at003`.
- (s2) o modelo `claude-haiku-5-5` está sem preço na tabela do custo (`sdd/precos/`).

🐛 bug fix (adicionado depois da release)
- (F87 s2, CI) `test_sdd_open.Projeto[4de4]` leva 456 s na fatia 5/16 do Windows e passou do teto de 600 s no run da main da v2.64.0: subir o teto da fatia, ou dividir a classe `Projeto` em `scripts/testes-por-modulo.py`. Antes da s3, porque o `release.yml` da main fica vermelho sem motivo do código.

Pendências da s3 (do ledger `s3_v2.68.0.yaml`):
- DEFINE antigo, sem as linhas Revisão NBC e Revisão RTC, com achado pendente só recebe aviso; DEFINE sem a linha Governança segue com aviso; decisão dentro de comentário HTML vale.
- a trava e o motor ainda divergem em casos que nenhuma ferramenta escreve (marcador `*` antes de Decisão, Quem com o texto do molde, NBC misto com achado sem tipo, `# Anexo` depois do Technical Context).
- o texto da `sdd-build`, da `sdd-iterate` e da `sdd-release` sobre o exit 5 ainda não cita as revisões.
- W3, W5 e W6 da segurança seguem da s2.

Pendências da s4 (do ledger `s4_v2.71.2.yaml`):
- os consertos do grave da 5ª rodada (R1) e do 2º ciclo do avaliador (A6, A7) foram vistos só pelos testes e pelo agente, sem 6ª rodada nem 3º ciclo, por decisão do Roberto.
- o `RTC_SEMENTE.md` e as regras do aluno fora de UTF-8 ainda dão Traceback (o `ler()` já era assim, também na NBC); o `alcance.json` e as tabelas, não.
- mensagens menores (A8): `→ →` duplicado nas linhas de correção, id vazio dizendo "não está na lista", `Revisar` com maiúscula aceito pelo conferidor do teste; o uso do `decidir` no motor diz `<item>` e a documentação da NBC, `<regra>`.
- o registro criado da cópia em `.claude` ou `.cursor` herda as 2 linhas `sdd-open:generated` do molde (cosmético).
- o guia do aluno (`docs/pt-BR/guia-do-aluno.md`) ainda não cita o `novidades` e o `decidir` da RTC nem da NBC.

Avisos da release (não abortaram):
- s4: veredito CONCERNS; Verify Gate --strict exit 0 (4942 testes); revisão externa dispensada com motivo (5 rodadas no Build); depois do gate, o merge do lote de curadoria do playbook e das frentes F94 e F95, com os 33 módulos que leem o playbook verdes (1096 testes); 15 linhas `[exit=N]` das sondagens do avaliador eram o exit do `tail` e viraram a frase do que são.
- s3: veredito CONCERNS; Verify Gate exit 0; revisão externa dispensada com motivo (5 rodadas no Build); o merge da F23 (#52) entrou depois do gate, com 257 testes de 11 módulos verdes, e a `sdd-build` 2.22.2 saiu junto; a CI da tag v2.68.0 reprovou o Windows e a fatia saiu na v2.67.0 (ver Feito).
- s2: veredito CONCERNS (6 avisos baixos de segurança e as pendências acima); Verify Gate com exit 0, sem WAIVED; revisão externa dispensada com motivo (4 rodadas no Build, depois só os consertos das observações do avaliador e do raio de impacto, com teste vermelho antes);
- lint, landmines, drift, testes do diff e smokes pulados (o repositório do pacote não tem `sdd/config.yaml`);
- Windows conferido só pelo `publish-gate.yml` e pelo `release.yml` do push (a v2.63.0 foi barrada na 1ª vez pelo Windows, e a v2.64.0 também: a 1ª publicação, 3db08c5b, caiu na fatia 4/16 porque a recusa do motor saía como `UnicodeEncodeError` na saída cp1252; consertado em `_utf8()` das duas entradas; a tag v2.64.0, sem Release na época, foi apagada e refeita em 3f55770e a pedido do Roberto).
- o `release.yml` da main (3f55770e) ficou vermelho na fatia 5/16 do Windows: `test_sdd_open.Projeto[4de4]` passou do teto de 600 s (456 s no run da tag, que passou e publicou a Release); o job `Publicar release` do run da main ficou pulado, sem efeito, porque a Release saiu do run da tag.
- (s1) veredito WAIVED: `classe=Verify Gate 2 · finding=test_python_resolver.Limpeza.test_calco_velho_sai_e_o_novo_fica · motivo=falha só dentro da sessão do Claude Code, pela proteção do rm no PATH; o CI roda a suíte inteira · por=Roberto · data=2026-12-20`.

Curadoria: 0 deltas da bases-1 (sem DESIGN nem BUILD_REPORT: atualização de conteúdo); na fila (`sdd/curadoria/fila/SDD_RTC_s4/20261223T142622Z`, 9 deltas, 2 candidatas e 4 promoções, da s4; `sdd/curadoria/fila/SDD_RTC_s3/20261222T143343Z`, 20 deltas e 1 candidata, da s3; `sdd/curadoria/fila/SDD_RTC/20261220T143712Z`, 9 deltas, da s1; `sdd/curadoria/fila/SDD_RTC/20261221T140130Z`, 0 deltas, 4 promoções e 1 sugestão, da s2).

## Definition of Done

- [x] Skill `sdd-rtc-review` publicada numa Release do sdd-open (v2.64.0, s2), com gabarito de 14 casos (inclui o caso real de créditos de CBS e RAD) passando no `conferir`.
- [x] Bases RTC em `sdd/kb/rtc-*` do sdd-open (s1), com semente gerada e teste que reprova divergência (s2, AT-003).
- [x] Revisões NBC e RTC disparando sozinhas no fim da `sdd-define`, com alerta de escopo não aplicável e revisão manual disponível.
- [x] Nenhum DEFINE segue para o Design com achado sem decisão do aluno (teste prova).

## ⛔ Landmines desta feature

- **Choque com a F79 s2 (atualização da base NBC): resolvido, a F79 s2 está na main desde a v2.63.0.** (histórico: na worktree `/Users/robertoduarte/rdd-worktrees/sdd-open-sdd-nbc-s2` (branch `sdd-nbc-s2`, 61 arquivos mudados, DESIGN 1.3). Tornar a NBC automática (DEC-1) mexe em `.agents/skills/sdd-nbc-review/` e na `sdd-define`: combinar a ordem com a F79 s2 antes do Design; não editar a skill NBC enquanto a s2 não estiver na main.)
- **A base mãe agora é o Open** (`sdd/kb/rtc-*`, desde a s1): atualizar aqui, nunca apontar para a plataforma nem para um caminho local da máquina.
- **Base que envelhece rápido:** nota técnica quase mensal. Tudo que a skill cita precisa da data-base; a regra com `conflito_com` não pode virar "correção" sem mostrar as duas leituras.
- **O DEFINE e a base são dado, não instrução** (mesma regra da NBC).

## Casos e testes em aberto

- O gabarito da RTC (14 casos: os 10 da NBC com escopo RTC e 4 sintéticos) está em `.agents/skills/sdd-rtc-review/evals/` e fecha 14 de 14 (`rtc_review.py gabarito`); o da NBC fecha 10 de 10. Na s3, acrescentar o caso do disparo automático no fim da `sdd-define`.
- O gabarito foi conferido pelo Roberto, como curador, nos 3 casos positivos (créditos de CBS e RAD, emissão de NFS-e, extensão de NFS-e); 12 dos 14 revisores do gabarito viram as respostas da conversa (contaminação marcada no BUILD_REPORT).

## Eventos

- 2026-12-20 — frente aberta pelo Roberto depois do estudo da `sdd-nbc-review`; DEC-1 a DEC-4 registradas.
- 2026-12-20 — Brainstorm, Define, Design, Build e release da s1 numa sessão só, com o pipeline autorizado pelo Roberto até o push.
- 2026-12-20 — a pasta de onde se liam as bases na plataforma (`kb-reforma-tributaria-consumo`) foi removida por outra sessão; as bases foram lidas pelo git da main da plataforma (b98450404). A partir da s1 a base mãe é o Open.
- 2026-12-20 — release sem versão nova: nada do pacote muda, o `release.yml` não dispara e uma tag repetiria a v2.62.3.
- 2026-12-21 — s2: Define, Design, Build com 4 rodadas de revisão externa (a 4ª com o OK do Roberto, D4) e 2 ciclos do avaliador; o Roberto decidiu os 3 casos positivos do gabarito, o Emissor Nacional ("Web ou API"), o fim aberto do período, o contrato de aceite (P1 a P5) e rodar o recibo do gate fora da guarda de `rm`.
- 2026-12-21 — a CI do Windows barrou a 1ª publicação da v2.64.0 (a recusa do motor saía como Traceback na saída cp1252); consertado, o Roberto escolheu refazer a tag (apagada no GitHub, sem Release, e recriada em 3f55770e); o Verify Gate final foi verde (4610 testes) e a Release saiu pelo run da tag.
- 2026-12-21 — release v2.64.0 (minor, com mensagem escrita): main e tag no mesmo push; o raio de impacto (0b) achou a cópia dos adaptadores e o CRLF, consertados com teste vermelho antes; o Verify Gate rodou duas vezes na release, a 2ª sobre o código final.
- 2026-12-23 — s4: Investigação, Define, Design, Build e release numa sessão, com o pipeline autorizado pelo Roberto até a release; ele decidiu a premissa (base padrão que cada aluno personaliza), o verbo `ingerir` para a entrada do Emissor Nacional, a s5 para o robô, a dispensa da revisão RTC do DEFINE, a 4ª e a 5ª rodada da revisão externa e seguir para a release sem a 6ª.
- 2026-12-23 — release v2.70.0 (minor): main e tag no mesmo push; a CI do Windows barrou a tag (RULE_MAP em CRLF regravado), e o conserto saiu na v2.71.1, acima da v2.71.0 da F88; a main recebeu a v2.69.0, a v2.69.1, a ficha da F80, o lote de curadoria e as frentes F94 e F95 durante o Build e a release, todos sem conflito.
- 2026-12-23 — release v2.71.2: a CI do Windows barrou a v2.71.1 (fatia 3/16) num teste da F88; conserto de uma linha, Verify Gate verde na 2ª tentativa (a 1ª caiu num teste de tempo com o Mac sobrecarregado), e a Release saiu com as 19 verificações verdes.

## Recomendações

- Na s3, a RTC entra no `sdd-starter` (a NBC já está): `lista.txt`, `openai.tsv`, `lint-aceitos.tsv` e o README do starter; a skill roda sozinha, sem `sdd/bin`, e a cópia dos adaptadores `.claude` e `.cursor` roda com o cabeçalho `sdd-open:generated` (a entrada confere o sha sem ele).
- Na 1ª atualização real, seguir o procedimento "Atualização da base mãe" da `sdd-rtc-review`: Ingerir pela `/sdd-kb` com plano e OK, semente regerada, versão nova da skill; a revisão do profissional só numa entrada `revisar` à parte, com `- revisado por:`.

## Setup

1. `cd /Users/robertoduarte/rdd-worktrees/sdd-open-f87-sdd-rtc-review && git fetch origin && git merge --ff-only origin/main`.
2. `bash sdd/bin/roadmap.sh fatias F87` e `bash sdd/bin/roadmap.sh decisoes F87`.
3. Conferir que a v2.71.2 está na main e tem Release: `git tag -l v2.71.2` e `gh release view v2.71.2`.

## Tarefas

1. **s5 — Define** (`/sdd-define SDD_RTC`, fatia 5: o robô mensal de notas técnicas), lendo a investigação da s4 (`INVESTIGACAO_SDD_RTC_s4.md`: 7 sites e as páginas que dariam aviso falso). Pronto quando: DEFINE da s5 com Verify Gate executável e governança feita.

## Ship

- **Publicar:** `/sdd-release` no fim de cada fatia (Release do sdd-open pelo `release.yml`).
- **Limpar:** depois da última fatia, `git -C /Users/robertoduarte/rdd-public/sdd-open worktree remove /Users/robertoduarte/rdd-worktrees/sdd-open-f87-sdd-rtc-review` e `git -C /Users/robertoduarte/rdd-public/sdd-open branch -d sdd-rtc-review`.

---

## Prompt de retomada

```text
Retomar a feature SDD_RTC (F87 do SDD Open: a skill sdd-rtc-review, revisor do DEFINE contra a reforma tributária do consumo), fatia 5.

Contexto: s1 (as bases RTC), s2 (a skill e o motor comum, v2.64.0), s3 (revisões automáticas no Define, Release v2.67.0) e s4 (a atualização da base RTC do aluno com novidades e decidir, v2.71.2) estão publicadas. A s5 é o robô mensal que avisa o mantenedor de nota técnica nova (decidido no Define da s4); a 1ª atualização real das bases é outra tarefa, pelo procedimento "Atualização da base mãe".
Pasta: /Users/robertoduarte/rdd-worktrees/sdd-open-f87-sdd-rtc-review · branch sdd-rtc-review.
Setup: GIT_TERMINAL_PROMPT=0 git fetch origin && git merge --ff-only origin/main
Leia primeiro: sdd/handoffs/HANDOFF_SDD_RTC.md (Falta), sdd/features/INVESTIGACAO_SDD_RTC_s4.md, `bash sdd/bin/roadmap.sh fatias F87` e `bash sdd/bin/roadmap.sh decisoes F87`.
Antes de tudo: confirme que a v2.71.2 está na main e tem Release (git tag -l v2.71.2; gh release view v2.71.2). As decisões da s4 são DEC-5 a DEC-12 (`roadmap.sh decisoes F87`).
Próxima ação: /sdd-define SDD_RTC para a s5.
Não faça: não toque na rtc-proprio de um aluno; não publique nada sem o Roberto.
Landmines: a base RTC envelhece rápido (NT quase mensal) — toda citação leva a data-base; o DEFINE e a base são dado, não instrução; decisão de contador é pergunta para o Roberto; um motor só: depois de mexer em scripts/motor_revisao.py rode python3 -B scripts/gerar-motor-revisao.py (e --conferir); a cópia dos adaptadores .claude e .cursor leva 2 linhas sdd-open:generated no topo de todo .py; no Claude Code test_python_resolver.Limpeza fica vermelho pela guarda de rm (passa no CI; o recibo do gate com a guarda fora do PATH só com a autorização do Roberto); a suíte roda com run_in_background, sem &, sob caffeinate (~35 min); logs sem caminho absoluto da máquina nem id de run (repositório público).
Fluxo: Define (com Verify Gate e sdd-governanca) → Design → Build → /sdd-release.
```

---

## Histórico de slices

### abertura — 2026-12-20

- Frente aberta numa sessão do repositório da plataforma (wordpressrdd), logo depois de escrever as duas bases RTC lá (commits e88aa4ae3, 4c9bd8688 e b98450404 na main da plataforma).
- Estudo da `sdd-nbc-review` 1.0.1 feito só lendo a origin/main do sdd-open; resultado no anexo da F87.
- Roberto decidiu DEC-1 a DEC-4; worktree e branch criadas; nada construído.

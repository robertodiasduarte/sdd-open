# Convenções de saída dos comandos

Todo script do SDD Open fala a mesma língua. A regra única: **símbolo sempre acompanhado de
palavra**. Ninguém depende de cor nem de emoji isolado para entender o que aconteceu — leitores
de tela, pipes, terminais sem cor e o Git Bash do Windows leem o mesmo que você.

## Vocabulário

| Símbolo | Palavra | Significado | Exemplo |
|---|---|---|---|
| `▶` | ação | algo está sendo feito agora | `▶ init — plano` |
| `✅` | sucesso | um passo terminou bem | `✅ .agents/skills/ com 9 skill(s) sdd-*` |
| `⚠️` | atenção | algo merece olhar, **não bloqueia** | `⚠️ gemini: adaptador incompleto — rode sync --vendors gemini` |
| `ℹ️` | informação | vale saber, nada a fazer; nunca no lugar de um `⚠️` | `ℹ️ versão nova: não conferida — sem resposta em 5 s (o resto do diagnóstico vale)` |
| `🛑` | bloqueio | parou; a linha diz a causa | `🛑 este comando precisa de um repositório git` |
| `→` | próximo passo | o que fazer agora | `→ rode 'git init' aqui, ou entre na pasta do seu projeto` |
| `+` `~` `=` | plano | criar · atualizar · já correto | `+ AGENTS.md (novo)` |

## A linha final de todo comando

```text
RESULTADO: <PALAVRA>
→ <o que fazer agora>
```

Palavras usadas: `INSTALADO` · `SINCRONIZADO` · `ATUALIZADO` · `ATUALIZADO, N PARA MESCLAR` (sdd-open.sh upgrade; ver [upgrade.md](pt-BR/upgrade.md)) · `EM DIA` · `DIVERGENTE (n)` · `DRY-RUN` ·
`CANCELADO` · `DIAGNÓSTICO CONCLUÍDO` · `ERRO` · `CONFERIDO` · `DIFERENTE` · `REPROVOU` · `NÃO CONFERIDO` · `NÃO SE APLICA` (sdd-open.sh; os cinco últimos são do `verificar`) · `VERDE` · `VERMELHO` · `INCONCLUSIVO` ·
`ASSINATURA HUMANA` · `CLARIFICAR` · `SPEC INVÁLIDA` (verify-gate.sh, report-lint.py) · `PULADO` ·
`ERRO DE USO` (gate-baseline.sh, gate-shell-evidencia.sh, avaliador-guard.sh, test-baseline.sh, sabotagem.sh, metricas-diff.sh) ·
`COMMIT RECUSADO` (sdd/hooks/pre-commit; ver [hooks.md](hooks.md)) · `PRONTO` · `CONTINUAR` · `BLOQUEADO` ·
`AGUARDANDO_RECIBO` · `AGUARDANDO_HUMANO` · `PARAR` · `MANIFEST ILEGÍVEL` · `ENTRADA ILEGÍVEL` · `SLOT INVÁLIDO`
(sdd-fluxo.sh; ver [chained-flow.md](chained-flow.md)) · `PASSA` · `REPROVA` (contraste.sh) · `LIMPO` · `DRIFT`
(prompt-drift-scan.sh; ver [llm-in-code.md](llm-in-code.md)) · `HÁ O QUE JULGAR` · `NADA A COLHER` · `BLOCO VÁLIDO` ·
`BLOCO INVÁLIDO` · `PAR VÁLIDO` · `TRAVA` · `ENFILEIRADO` · `COLHEITA FALHOU` · `FILA OK` · `FILA ACIMA DO LIMITE` ·
`ENTRADA CONFERIDA` · `ENTRADA RECUSADA` · `NADA A JULGAR` · `REGISTRADO` (playbook-curator.sh; ver
[playbook-curation.md](playbook-curation.md)) · `CURTA` · `COMPLETA` · `GIT FALHOU` (trilha.sh) · `GRAVADO` · `SEM LEDGER` ·
`LEDGER ILEGÍVEL` (ficha-publicado.py) · `PUBLICA` · `NAO_PUBLICA` · `NAO_SEI` (push-de-papel.py da `sdd-release`) ·
`NADA A COPIAR` (copiar-docs.sh da `sdd-new-session`) · `REPROVADO` · `VALIDO` · `VENCIDO` · `NAO DECIDIDO`
(investigacao-lint.sh) · `CONCLUIDO` · `CONTINUAR` · `PARADA` · `FALHA` · `RECIBO GRAVADO`
(sdd-drive.sh; ver [sdd-drive.md](sdd-drive.md)) · `NO AR` · `NAO ESTA NO AR` · `FALHOU` · `AINDA NAO SEI` (deploy-do-sha.sh) ·
`PODE INSTALAR` · `OLHE ANTES` · `NÃO INSTALE` · `PENDENTES (n sem conferência válida · m reprovada(s))` · `NENHUMA PENDENTE` (seguranca-skill.py) ·
`SEM ACHADO GRAVE` · `ACHADOS GRAVES` (seguranca-motor.sh; também `INCONCLUSIVO` e `ERRO DE USO`) ·
`SIMULACAO` · `MOVIDO` (sdd-archive.py) · `OK` · `REPROVOU` · `NADA A MEDIR` (slot.sh; ver
[adaptation-guide.md](adaptation-guide.md)) · `NADA ACHADO` · `AVISOS` · `BLOQUEADO` (seguranca-varredura.sh; ver
[security.md](security.md)) · `NÃO LI TUDO` (segredos.py da `sdd-release` e `--segredos`) · `LIDO` · `NAO LIDO`
(pr-comentarios.py da `sdd-release`) · `NADA NOVO` · `SEM BANCO` (desempenho-varredura.sh) · `RELATÓRIO PRONTO`
(desempenho-diagnostico.sh; ver [performance.md](performance.md)) · `NÃO MEDIDO` (metricas-diff.sh) · `NADA A FAZER`
(roadmap.sh; ver [fronts-queue.md](fronts-queue.md)) · `NAO PUBLICADO` (roadmap-publicar.sh).

Um estado que não é sucesso **nunca** termina em silêncio. É isto que impede o exit `3` do gate
(inconclusivo: não é vermelho, e sem `--strict` não vira `1`) de parecer verde para quem lê.

## Erros: causa e conserto, sempre

Todo erro tem **duas linhas**: a primeira diz o que aconteceu, a segunda o que fazer, com o
comando quando houver. "Erro inesperado" não existe.

```text
🛑 .gemini/settings.json não é JSON válido (linha 12: Expecting ',' delimiter)
RESULTADO: ERRO
→ corrija ou renomeie o arquivo e rode de novo — nada foi alterado
```

## Exit codes

| Script | Códigos |
|---|---|
| `verify-gate.sh` (`--checar`: só `0`, `5` e `64`, sem rodar o `cmd`) | `0` verde · `2` vermelho · `3` inconclusivo · `4` assinatura humana · `5` clarificar (marcador ativo, revisão NBC, RTC ou IRPF aberta — REVISÃO SEM DECISÃO —, ou linha `Governança` sem valor final — GOVERNANÇA NÃO REVISADA) · `64` spec inválida — `--strict` remapeia 3/4/5 → `1` |
| `sdd-open.sh` | `0` ok/ajuda/cancelado/dry-run · `1` divergente ou sem permissão · `2` (`init` e `upgrade`) o pacote não confere com o publicado, nada foi escrito · `64` uso/pré-condição · `65` marcadores do AGENTS.md · `66` JSON inválido · `upgrade`: `0` atualizado, em dia, dry-run ou cancelado · `1` falha de escrita (rode de novo, ele retoma) · `64` sem registro e sem `--de`, `--de` que não é pacote, pacote mais velho que o projeto ou de versão desconhecida · `verificar`: `0` conferido (tudo igual ao publicado; regrava só as linhas `assinatura:` e `gravado:` do registro) · `1` diferente (lista o que difere; nada foi escrito) ou falha ao regravar o registro · `2` a assinatura reprovou ou o pacote publicado não abre · `20` não conferido (sem registro, sem `gh`, sem rede, versão sem Release) ou não se aplica (no código-fonte do SDD Open) |
| `versao-nova.sh` | `0` em dia · `10` saiu versão nova · `20` não conferida (sem rede, recusa, teto de 5 s, nenhuma versão, projeto sem registro) · `30` checagem desligada · `64` uso — nunca bloqueia quem chama |
| `playbook-lint.sh` | `0` ok · `1` zero hits / colapso · `2` formato inválido · `64` uso |
| `skill-lint.py` · `report-lint.py` · `design-lint.py` · `handoff-lint.py` · `kb-dominios.py` | `0` ok · `1` violações · `64` uso (no `skill-lint.py`, também opção desconhecida; `--conversa` liga a conferência da camada de conversa; no `report-lint.py`, `--pendente` sai `1` quando acha `avaliador: PENDENTE`) |
| `gate-baseline.sh` | `0` a base reprovou avaliando · `2` a base passou (sem dentes) · `3` inconclusivo · `64` uso |
| `sabotagem.sh` | `0` o teste pega a sabotagem (vermelho com ela, verde sem) · `2` não pega (verde com ela) · `3` inconclusivo (já falha sem ela, 126/127, trecho que não casa 1 vez) · `64` uso — a árvore de trabalho só recebe o log |
| `metricas-diff.sh` | `0` rodou: AVISOS, NÃO MEDIDO ou NADA ACHADO (só avisa; o stdout é só a seção `## Qualidade (avisos)`, e o `RESULTADO:` vai para stderr) · `64` uso: opção, fora de git, base que não resolve, limite de `qualidade:` inválido, sem Python 3.9 |
| `gate-shell-evidencia.sh` | `0` nenhum exit de formatador · `2` ≥ 1 acusado · `64` uso ou git que falha |
| `avaliador-guard.sh` | `0` árvore commitada · `1` suja (lista e comando de commit) · `2` não conferido · `64` uso |
| `test-baseline.sh` | `0` só falhas conhecidas (ou `PULADO`) · `2` falha nova · `3` inconclusivo · `64` uso |
| `sdd/hooks/pre-commit` | `0` limpo (silêncio, ou `⚠️` de regra pulada) · `1` recusado — todos os achados `🛑 [classe]`, `RESULTADO: COMMIT RECUSADO`, um `→` por classe |
| `sdd/hooks/pre-push` | `0` sempre (só avisa `⚠️` quando atrás de `origin/<branch padrão>`) |
| `sdd-fluxo.sh` | `review-design`: `0` EXIGIDO · `1` DISPENSAVEL · `64` manifest ilegível (rode a revisão) · `loop`: `0` PRONTO · `10` CONTINUAR · `20` BLOQUEADO · `30` AGUARDANDO_RECIBO · `64` (with `--design`: also without `D<n>` or `--ledger`, or a ledger that ends inside an open fence) · `revisao-design`: `0` registered, dispensed or not required · `2` required and not registered (with `--ledger`: missing or invalid line) · `64` · `despachar`: `40` AGUARDANDO_HUMANO · `64` · `seguir`: `0` SEGUIR · `1` PARAR · `64` · `estado`: `0` ligado · `1` desligado · `64` valor inválido · `modelo`: `0` (o valor de `papeis.<papel>`, ou linha vazia) · `64` papel fora da lista ou valor inválido ([model-per-role.md](model-per-role.md)) |
| `adversarial-review.sh` | `0` REVIEW COMPLETA · `64` uso, slot vazio, diff vazio ou > 8 MB, pasta não ignorada · `65` credencial (sem troca de engine) · `66` CLI ausente · `67` auditor = revisor ou lista esgotada · `68` REVIEW INVÁLIDA (resposta sem vereditos) · `--conferir`: `0` CONFERE · `2` NÃO CONFERE · `--ledger`: `0` LEDGER OK · `2` LEDGER SEM REVIEW · `64` ilegível ([adversarial-review.md](adversarial-review.md)) |
| `adversarial-review-gate.sh` | `0` GATE VERDE · `2` GATE VERMELHO (cada ❌ com o campo e o valor lido) · `3` GATE QUEBRADO (não conseguiu se isolar; nada foi chamado) · `64` uso ([adversarial-review.md](adversarial-review.md)) |
| `seguranca-app.sh` | `0` SEM ACHADO · `1` ACHADOS · `2` CHAVE EXPOSTA (S11 num script servido: modo incidente) · `3` INCONCLUSIVO (a página não respondeu) · `64` ERRO DE USO (slot vazio, URL fora da lista, catálogo ilegível, sonda sem regra) ou PAROU (sem Python 3.9) · achado do banco (S01, S03, S04, S08) é `1`; chave de serviço servida é `2` · `--nomes` grava os nomes no relatório · `--ficha`: `0` (catálogo ausente ou DEFINE ilegível viram ressalva na linha; `64` só para chamada errada) · `--fichas`: `0` ou `64` ([security.md](security.md)) |
| `seguranca-varredura.sh` | `0` NADA ACHADO · `1` AVISOS (CONCERNS na release) · `2` BLOQUEADO (segredo literal ou tabela sem RLS acrescentados) · `64` ERRO DE USO (opção, slot inválido, catálogo ilegível, fora de git) ou PAROU (sem Python 3.9, como os outros de `sdd/bin`) · `--stack`, `--regras`, `--checklist`, `--agents`: `0` ou `64` ([security.md](security.md)) |
| `segredos.py` (da `sdd-release`; também `seguranca-varredura.sh --segredos`) | `0` NADA ACHADO · `1` NÃO LI TUDO (texto acima de 1 MB) · `2` BLOQUEADO (chave, senha literal ou `.env` no diff, num arquivo novo ou num commit da frente; o valor nunca sai) · `64` ERRO DE USO |
| `pr-comentarios.py` (da `sdd-release`) | `0` LIDO (só comentários de OWNER, MEMBER ou COLLABORATOR) · `1` NAO LIDO (sem `gh`, `gh` falhou, resposta ilegível) · `64` ERRO DE USO |
| `seguranca-motor.sh` | `0` SEM ACHADO GRAVE · `1` ACHADOS GRAVES (crítico ou alto) · `3` INCONCLUSIVO (nenhuma camada testada: sem nota) · `64` ERRO DE USO (opção desconhecida, sem git, `--raiz` fora de um repositório git, pasta de saída sem permissão) ou ERRO (o resumo saiu fora do contrato: defeito do motor, nada gravado) · grava `RELATORIO.md`, `resumo.json` e `evidencia-camada-N.json`; nunca o valor de uma chave ([MOTOR_NOTA.md](../.agents/skills/sdd-seguranca/references/MOTOR_NOTA.md)) |
| `seguranca-skill.py` | `0` PODE INSTALAR · `1` OLHE ANTES · `2` NÃO INSTALE (ordem escondida, baixar e executar, ou ler segredo e mandar para fora) · `64` ERRO DE USO (pasta sem `SKILL.md`) · `--pendentes`: `0` NENHUMA PENDENTE · `1` PENDENTES (skill nova, alterada, a reconferir ou conferida e reprovada) · só lê a skill, sem rede ([security.md](security.md)) |
| `desempenho-varredura.sh` | `0` NADA ACHADO · NADA NOVO (só achados que já existiam) · SEM BANCO · `1` AVISOS (CONCERNS na release; nunca aborta) · `64` ERRO DE USO (opção, catálogo ilegível, fora de git, detecção de stack que falhou) ou PAROU (sem Python 3.9) — **nunca `2`** ([performance.md](performance.md)) |
| `desempenho-diagnostico.sh` | `0` RELATÓRIO PRONTO (com ou sem achados) · `64` ERRO DE USO (modo, sem `--consentimento` na coleta, string de conexão ou senha, data inválida, CLI ausente ou que não leu nada, arquivo ilegível) — nada é executado antes de os argumentos passarem ([performance.md](performance.md)) |
| `contexto-lint.sh` | `0` VERDE · `2` VERMELHO (`🛑 [classe]` por achado) · `--validade`: `0` VALIDO · `1` VENCIDO · `2` sha ou ref inexistente · `--sugerir`: `0` (GERAR · REUSAR · PULAR) · `64` uso ([context-and-governance.md](context-and-governance.md)) |
| `patterns-lint.sh` | `0` VERDE · `2` VERMELHO · `64` uso |
| `governanca-fronteira.sh` | `0` SÓ O PERMITIDO MUDOU · `1` ESCRITA FORA DO PERMITIDO (`FORA:`) · `64` fronteira não verificada |
| `governanca-bloco.py` | `0` bloco válido (NA · REVISADO · PADRAO_AUSENTE) · `1` `resultado: FALHA` · `2` BLOCO INVÁLIDO · `64` uso |
| `revisoes-define.py` | `0` REVISÕES FECHADAS ou DEFINE SEM AS LINHAS DE REVISÃO (só avisa) · `5` REVISÃO ABERTA (linha que não terminou, dispensa sem motivo, nome ou data, relatório fora da forma ou achado sem decisão) · `64` uso — só lê |
| `docs-extract-decisions.sh` | `0` índice gravado · `2` conservação violada · `64` uso |
| `sdd-drive.sh` | `0` CONCLUIDO (`gate-verde`, `simulacao`) · `10` CONTINUAR (`ACAO:`) · `20` PARADA (`motivo:` tabelado) · `40` AGUARDANDO_HUMANO · `2` FALHA do próprio script · `64` uso |
| `deploy-do-sha.sh` | `0` NO AR · `2` fora do ar · `3` INCONCLUSIVO (sem `gh` ou `git`, ou sem login) · `4` AINDA NAO SEI · `64` uso |
| `sdd-archive.py` | `0` SIMULACAO ou MOVIDO · `2` FALHA · `64` uso |
| `slot.sh` | `0` OK · `2` REPROVOU · `3` INCONCLUSIVO (o comando saiu com outro código ou por sinal, ou o script foi interrompido) · `10` NADA A MEDIR · `11` PULADO (slot vazio, ausente ou sem `sdd/config.yaml`) · `64` ERRO DE USO (chave desconhecida, flag sem valor, ref que não resolve, aspas sem fechar, erro de sintaxe ou `#` no comando) ([adaptation-guide.md](adaptation-guide.md)) |
| `eval-agree.sh` | `0` MEDIDO · `2` SEM DADOS (inclusive sem a pasta padrão) · `64` uso ou pasta passada inexistente |
| `eval-revisores.sh` | `0` MEDIDO · `2` SEM DADOS (inclusive sem a pasta padrão) · `64` uso, ou pasta, `--ledgers` ou `--registry` inexistente ([adversarial-review.md](adversarial-review.md)) |
| `custo-feature.sh` | `0` MEDIDO · `2` SEM DADOS (nenhuma marca, sessão, revisão nem volta do gate da feature; no `--execucao`, nenhuma mensagem da pasta) · `64` uso, pasta ou mapa inexistente, mapa sem linha válida ([adversarial-review.md](adversarial-review.md)) |
| `papel-serie.sh` | `0` COMPLETA · `20` PARADO PELO TETO (teto pago ou nominal da pasta de medição, acumulado com n/d, execução interrompida de outra série, cobrança desconhecida, pay-per-token com teto pago zero) · `21` FRONTEIRA (escrita fora da cópia ou remoto na cópia: execução inválida) · `22` REFERÊNCIA FORA DA META (nenhum candidato chamado) · `64` uso, série que o `papel-medir.sh` recusa (antes de chamar) ou referência que ele não conferiu ([model-per-role.md](model-per-role.md)) |
| `papel-medir.sh` | `0` ESCOLHIDO · `1` SEM GANHO MEDIDO · `3` REFERÊNCIA FORA DA META · `4` PARCIAL · `64` uso ou gabarito sem o que comparar; `--so-referencia`: `0` REFERÊNCIA NA META · `3` · `4` ([model-per-role.md](model-per-role.md)) |
| `marca-fase.sh` | `0` MARCADO, ou DESLIGADO com `SDD_TRACE=off` · `64` uso: evento, fase ou feature inválidos (nada gravado), ou pasta do trace sem escrita |
| `adapters/sessao-*.py` | `0` LIDO (JSONL só com números em stdout) · `2` SEM REGISTRO · `64` uso |
| `ledger-revisao-lint.sh` | `0` ok · `2` violação (`arquivo:linha — motivo`) · `64` uso, arquivo ilegível, ou arquivo sem linha de dados e sem linha `sem achados:` |
| `sdd-decisoes-lint.sh` | `0` ok · `2` violação (`arquivo:linha — motivo`) · `64` uso, caminho inexistente, tabela de marcas ausente ou nenhuma pergunta |
| `contraste.sh` | `0` PASSA · `2` REPROVA, ou `--self-test` VERMELHO · `64` uso ([llm-in-code.md](llm-in-code.md)) |
| `prompt-drift-scan.sh` | `0` LIMPO · `2` DRIFT, ou `--self-test` VERMELHO · `64` uso, caminho que não dá para ler, config ilegível ou slot inválido; nunca conclui LIMPO sem ter lido ([llm-in-code.md](llm-in-code.md)) |
| `playbook-curator.sh` | `0` ok (há o que julgar, delta aplicado, par válido, bloco válido) · `1` NADA A COLHER, ou `--preparar` sem documentos · `2` playbook, delta, par ou bloco inválido, TRAVA, ou `--self-test` falhou · `3` `--cruzar` com aviso de invariante · `64` uso; no `--aplicar` e no `--aplicar-inv` o stdout é só o arquivo novo, e o `RESULTADO:` vai para stderr ([playbook-curation.md](playbook-curation.md)) |
| `playbook-curator.sh` (fila) | `--enfileirar`: `0` ENFILEIRADO · `1` NADA A COLHER ou STAGING SEM DOCUMENTOS · `2` COLHEITA FALHOU (a entrada fica na fila, marcada) · `--fila`: `0` FILA OK · `10` FILA ACIMA DO LIMITE (mais de 5) · `--conferir-entrada`: `0` ENTRADA CONFERIDA · `1` NADA A JULGAR · `2` ENTRADA RECUSADA · `--registrar`: `0` REGISTRADO · `64` uso ([playbook-curation.md](playbook-curation.md)) |
| `roadmap.sh` | `0` OK (`ref`: imprime `REF: <nome>`, também com a fila vazia) · `2` REPROVOU (fila malformada; no `lint`, também referência quebrada ou fila alterada fora da padrão; `fatias`: arquivo fora do molde ou frente fora da fila; `roadmap.sh investigacoes`: arquivo de apontamentos fora do molde) · `10` NADA A FAZER (no `fatias`, sem fatia; no `decisoes --na-ficha`, sem item) · `11` PULADO (sem `sdd/ROADMAP.md` na padrão; no `investigacoes`, frente sem investigação nem apontamento) · `20` BLOQUEADO (`proximo` com `depois de` desconhecido, corte que não resolve, ou só frentes que dependem de uma descartada) · `64` ERRO DE USO ([fronts-queue.md](fronts-queue.md)) |
| `simples.py` | `define <DEFINE.md>`: `0` OK (a frase "Em palavras simples" certa, ou um DEFINE sem ela, com ⚠️) · `2` REPROVOU (vazia, com o texto do molde ou acima de 160 caracteres) · `64` ERRO DE USO ([fronts-queue.md](fronts-queue.md)) |
| `cartao.sh` | `0` OK (o cartão no stdout, o `RESULTADO:` no stderr) · `10` NADA A FAZER (branch padrão, HEAD solto, ou nada começado e nenhuma frente com a branch; no `--tarefa`, também sem a lista de tarefas) · `20` BLOQUEADO (mais de uma feature aberta: escolha com `--feature`; no `--abrindo` sai `0`, com os nomes) · `64` ERRO DE USO; fora do `0` o stdout fica vazio ([fronts-queue.md](fronts-queue.md)) |
| `roadmap-publicar.sh` | `0` OK (o comando do slot saiu 0) · `11` PULADO (slot vazio no `sdd/config.yaml` e no `git config sdd.quadro-publicar-cmd`, sem fila ou fila sem frentes; nada roda) · `20` NAO PUBLICADO (o comando falhou, não existe, passou do teto de 60 s, aspas sem fechar no slot, token não guardado, atalho ou com permissão aberta, ou fila ilegível; uma linha de aviso com a causa e a seta com o conserto, sem o comando nem a saída dele) · `64` ERRO DE USO — nunca para quem chama ([fronts-queue.md](fronts-queue.md)) |
| `quadro-token.sh` | `guardar`: `0` gravado · `1` nada gravado (token vazio ou com caractere inesperado) · `64` uso, sem terminal (o agente não grava token) ou atalho no caminho · `conferir`: `0` guardado · `1` não guardado, ou com um valor que o publicador recusa · `2` arquivo ou pasta legível por outros usuários (`chmod 600` ou `700`) · `64` uso; nunca mostra o valor ([fronts-queue.md](fronts-queue.md)) |
| `roadmap-gravar.sh` | `0` OK (enviado, ou mostrado sem `--push`) · `2` REPROVOU (a fila ficaria inválida, frente que não existe, id repetido, decisão dupla, conta inválida ou com caractere de controle, `R$` com número num texto público, gravador ou vizinho dele igual a uma versão antiga do da branch padrão; `apontamento` para alvo que não existe, da própria frente, ou `--retirar` sem a linha) · `10` NADA A FAZER · `11` PULADO (sem fila; use `criar`) · `20` BLOQUEADO (a busca falhou, o envio foi recusado duas vezes, ou a mesma frente mudou em outra sessão) · `64` ERRO DE USO (sem `origin`, sem identidade do git) ([fronts-queue.md](fronts-queue.md)) |
| `investigacao-resumo.sh` | `0` OK (listado, ou o resumo gravado num arquivo novo fora de repositório git) · `2` REPROVOU (item ou seção que não existe, repetida ou pedida duas vezes; `--para` que existe, sem a pasta ou dentro de um repositório git; arquivo fora de UTF-8; achado da varredura ou não conferido) · `64` ERRO DE USO (opção, escolha fora do molde, sem escolha, sem `--para`) ([fronts-queue.md](fronts-queue.md)) |
| `carteira.sh` | `0` OK · `2` REPROVOU (conta inválida: chave desconhecida ou repetida, número fora do molde ou igual a zero, veredito gravado diferente do calculado, escolha diferente do veredito sem motivo, obrigatória sem descrição; tese fora do molde; trecho da tese que não está nela, curto ou sem a tese) · `10` NADA A FAZER (`tese`: sem `sdd/TESE.md` na padrão) · `11` PULADO (`lista` e `tese` sem `sdd/ROADMAP.md` na padrão) · `64` ERRO DE USO; no `conta --json` o stdout é só o documento, e o `RESULTADO:` vai para stderr ([fronts-queue.md](fronts-queue.md)) |
| `trilha.sh` | `0` TRILHA: curta (com a linha `AVISO: investigação:` quando o diff toca o banco sem `INVESTIGACAO_<F>.md`; o exit não muda) · `1` TRILHA: completa (com o motivo) · `2` o git falhou · `64` uso |
| `investigacao-lint.sh` | `0` OK (lint) ou VALIDO (`--validade`) · `1` VENCIDO (`--validade`: linhas `VENCIDA I-nn (…)`) · `2` REPROVADO (linhas `FALHA <classe>: …`) ou NAO DECIDIDO (commit ou caminho desconhecido) · `64` uso, sem Python ou sem a skill `sdd-investigar` |
| `ficha-publicado.py` | `0` GRAVADO · `1` SEM LEDGER (nada gravado) · `2` LEDGER ILEGÍVEL (a linha dele diz `n/d`; as outras são gravadas) ou ficha que não dá para ler ou gravar · `64` uso |
| `push-de-papel.py` (em `.agents/skills/sdd-release/scripts/`) | `0` PUBLICA · `1` NAO_PUBLICA · `2` NAO_SEI · `64` uso, ou o `deploy-espera-testes.py` ausente ao lado |
| `copiar-docs.sh` (em `.agents/skills/sdd-new-session/scripts/`) | `0` N COPIADO(S) ou NADA A COPIAR · `2` uma cópia falhou · `64` uso, pasta inexistente ou checkout principal fora de um repositório git |
| `sdd-kb/scripts/gate.sh` | `0` verde · `2` vermelho (caso bom rejeitado, caso ruim aceito ou por outro motivo, âncora ausente, RULE_MAP do exemplo derivado, ou rodado da cópia gerada pelo `sync`) |
| `sdd-kb/scripts/validate_kb.py` · `kb_normativo.py` | `0` PASS · `2` FAIL · `64` uso |
| `sdd-engenharia-reversa-saas/scripts/validate_reverse.py` | `0` ok · `2` reprovado, arquivo ilegível ou uso |

O `kb-dominios.py` termina como os outros lints: no verde, `✅ <DEFINE>: KB Domains válido (…)`, os
testes do RULE_MAP (`<domínio>: <REGRA> → <teste>`), `RESULTADO: VERDE` e, se houver testes, `→ ponha
estes testes no cmd do Verify Gate…`; no vermelho, `🛑` por problema (o nome que falta vem com os que
existem, até 10, e "e mais N"), `RESULTADO: VERMELHO` e `→` com o conserto. O `gate.sh` imprime uma linha
só no verde (`RESULTADO: VERDE — 4 aceitas, 12 rejeitadas pelo motivo certo, …`).

**Exceção declarada:** `validate_kb.py` e `kb_normativo.py` vieram do starter com as mensagens em inglês
(`PASS:` · `FAIL:` · `WARN:`) e exit `2` na falha. Os testes portados conferem o texto dessas razões, então
elas ficam como estão; a skill `sdd-kb` manda o agente traduzir a saída para quem lê.

**Exceção declarada:** `validate_reverse.py` (skill `sdd-engenharia-reversa-saas`) entrou byte a byte como foi
validado fora do pacote: imprime uma linha de JSON (`ok`, `errors` com códigos como `OBSERVADO_SEM_SESSAO`,
contagens e `scope`), sem `RESULTADO:` nem `→`, e sai `2` na falha. Quem lê a saída é o agente, e a skill
manda traduzir cada código para quem usa. Limite conhecido: com a saída
padrão forçada para ASCII (`PYTHONIOENCODING=ascii`), um código de erro com acento faz o script cair com
`UnicodeEncodeError` e exit `1`, sem o JSON; rode-o com a saída em UTF-8, o padrão do Python 3.

## Cor

`NO_COLOR` (convenção POSIX) desliga qualquer cor. Cor é só realce; nunca carrega significado.

## Comando sem argumento

`sdd-open.sh` sem argumento imprime a ajuda e sai `0`. Comando sem argumento é pedido de ajuda,
não erro de uso.

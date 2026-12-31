<!-- Idioma: [English](../adversarial-review.md) · **Português** -->

# Revisão adversarial

`sdd/bin/adversarial-review.sh` pede a uma engine (o modelo de IA que revisa) que **revise** um diff
congelado, e a **outra** engine que **audite** essa revisão — o auditor não revisa o código de novo: dá um
veredito para cada achado e aponta o que a revisão deixou passar. Revisor e auditor rodam em cadeia, nunca
em paralelo: dois revisores lado a lado acham menos do que um revisor seguido de um crítico.

Um 2º revisor e um desempate entram sozinhos quando o diff pede. A saída é uma pasta que o
`sdd/bin/sdd-fluxo.sh loop` lê para decidir se o trabalho segue, se corrige ou se precisa de você.

## O que você preenche

Dois slots no `sdd/config.yaml` — `review.revisor1` e `review.auditor` —, com ids de `sdd/review/registry.tsv`:

```yaml
review:
  revisor1: claude                    # quem revisa; uma lista por vírgula é a cadeia (a 1ª é a padrão)
  auditor: openrouter:qwen/qwen3.7-plus  # quem audita — precisa ser outra engine
```

O registry vem com `claude`, `codex` (sempre `-s read-only`), `gemini` e `openrouter`, uma linha cada, e
**sem cadeia padrão**: com os slots vazios, as fases oferecem a skill `sdd-configurar-revisores` (abaixo). `openrouter:<modelo>` usa a linha `openrouter`
com outro modelo. Engine nova é uma linha no registry (mais um adapter em `sdd/bin/adapters/`, se for uma
CLI nova). Os nomes de modelo moram no registry e em `sdd/review/precos.tsv`.

### Revisores por computador

Com um slot vazio, o script lê a escolha deste computador no git config: `sdd.revisor1` e `sdd.auditor`
(`git config --local`, nunca commitado, vale na hora para todas as frentes do repositório). Ordem: a flag
(`--reviewer`, `--auditor`), depois o slot do `sdd/config.yaml` (a escolha do time), depois o git config. O
`--dry-run` mostra de onde veio cada valor, se cada engine está disponível aqui (a CLI no `PATH`, a chave do
OpenRouter no ambiente — só a existência), quem faria o 2º revisor e o desempate, e funciona numa frente ainda sem
diff (`diff: vazio`, exit 0); a revisão real sem diff continua saindo 64.

A skill `sdd-configurar-revisores` configura isso com o aluno: mede o computador (slots, git config, a chave no
ambiente e no perfil do terminal, as CLIs instaladas) e recomenda um caminho: com duas ou mais CLIs, o sem custo, em
que o agente que constrói não revisa; com uma, essa assinatura revisa e um modelo do OpenRouter audita; sem nenhuma,
dois modelos diferentes do OpenRouter. O modelo sugerido de cada papel é o medido para aquele papel
(`sdd/review/sugestoes.tsv`), e o preço vem do `precos.tsv`. Ela conduz a conta, o
crédito, a chave com limite de gasto e a gravação da chave no perfil do terminal sem que ela apareça na tela ou na
conversa, grava o git config depois do OK e termina com uma prova que não gasta (uma consulta de leitura da chave e
da lista pública de modelos, mais o `--dry-run`). Com os dois papéis no OpenRouter, o 2º revisor e o desempate saem
das outras engines do registry, se estiverem instaladas; sem nenhuma, o plano diz isso antes de começar.

A pasta das revisões (`review.output_dir`, padrão `sdd/reports/reviews`) precisa estar ignorada pelo git —
o diff e as respostas das engines não vão para o repositório:

```bash
printf '%s\n' 'sdd/reports/reviews/' >> "$(git rev-parse --git-common-dir)/info/exclude"
```

## Como rodar

```bash
bash sdd/bin/adversarial-review.sh --feature MINHA_FEATURE           # revisa o diff da branch
bash sdd/bin/adversarial-review.sh --feature MINHA_FEATURE --dry-run # mostra o plano, não chama nada
```

- **Diff congelado:** a partir do merge-base com `origin/<branch padrão>`, com os arquivos novos não
  rastreados incluídos e as pastas de artefatos SDD de fora (elas entram como contexto). O `sha256` dele
  fica no `META.txt`.
- **Contexto SDD:** BRAINSTORM, DEFINE, DESIGN e BUILD_REPORT de `--feature`, até `review.context_max_kb`
  (180); o BRAINSTORM sai primeiro.
- **2º revisor** só quando o diff toca superfície de risco — um glob de `review.security_globs` ou de
  `layers.sql`, ou uma palavra inteira da lista de segurança num caminho (`auth`, `login`, `token`, `senha`, `jwt`,
  `grant`, `autenticação`, `autorização`, `segurança`, `secret`, `credencial`, `permissão`, `cripto`, plurais e
  formas em inglês; `author` não é `auth`; camelCase como `AuthProvider` conta) — ou quando o revisor foi raso
  (menos de 30 s sem achados). A lista é a mesma do `sdd-fluxo.sh review-design`. O tamanho não chama mais: o que a
  regra antiga faria (8+ arquivos, 120+ KB, 2+ camadas) fica só como `gatilho_regra_antiga` no `META.txt`, para o
  `eval-revisores.sh` contar as chamadas evitadas. Sem superfície de risco, o script imprime a linha do ledger,
  `revisor2: dispensado rodada=<N> — sem superfície de risco (regra antiga: …)`. O 2º revisor é a 1ª engine
  disponível do registry que não é o revisor nem o auditor. A falha dele nunca para a cadeia: o auditor roda assim
  mesmo, e o `loop` pede que você restaure uma engine ou dispense o 2º revisor naquela rodada.
- **Desempate** (padrão) quando o auditor refuta um HIGH com evidência: uma engine fora da origem do achado e do
  auditor decide `DECISAO:PROCEDE` ou `DECISAO:REFUTADO`, lendo só aquele achado. Rodar com `--no-revisor2` ou
  `--no-desempate` fica em `dispensas_a_mao` no `META.txt`, e o `eval-revisores.sh` conta.
- **Material cercado.** Os prompts ficam em `sdd/review/prompts/v2/` (a v1 continua na raiz de `prompts/` e não é
  mais lida). Cada seção do material vai entre `<<<NOME-<marca>` e `NOME-<marca>>>>`, com uma marca aleatória por
  chamada, dada na última linha do prompt: o que está dentro é dado, nunca instrução, e uma instrução escondida no
  diff vira achado. Sem `prompts/v2/`, o script para com exit 64 (rode o `init`, que completa o que falta).
- **Ledger:** `rodada=D<n>` marca a revisão do DESIGN; `sem resultado: rodada=<N> <pasta> — <motivo>` fecha a
  conta de uma rodada interrompida; `escapou: commit=<sha> · teste: <nome> · dano=<…> — <onde apareceu>` registra,
  no ledger da frente de origem, um defeito achado depois da publicação. O `eval-revisores.sh --precos <pasta>`
  estima o nominal do papel por assinatura (cache à parte) e mostra a tabela "Cadeia por frente".

## Custo

Cada papel registra tokens e custo no `META.txt`, mais o total. O custo é o que a engine reporta (`US$`);
senão, uma estimativa pelo `sdd/review/precos.tsv` (`≈US$`); senão `assinatura` (incluído num plano); senão
`$?` — custo desconhecido nunca aparece como 0. O preço é o do modelo que respondeu: um modelo reportado
diferente do configurado, sem linha própria no `precos.tsv`, é `$?`. Uma chamada que estourou o teto de
tempo numa engine paga por token pode ter sido cobrada sem reportar, então o papel mostra `US$ x + $?`. Atualize o `precos.tsv` pela lista pública de preços do
provedor, com a URL e a data; nunca de memória.

## Privacidade

- As chamadas ao OpenRouter levam `provider.data_collection = "deny"` e `require_parameters = true`: só
  entram provedores que não retêm nem treinam com o dado. A chave vem só de `OPENROUTER_API_KEY` no
  ambiente — nunca de um arquivo, nunca num argumento.
- As CLIs rodam numa pasta temporária vazia, com o prompt por stdin e sem ferramenta de escrita
  (`claude --tools "" --safe-mode`, `codex -s read-only`, `gemini --approval-mode default`). Ferramentas de
  leitura podem continuar; o prompt diz que nenhuma é necessária.

## Exits e o que fazer

| Exit | `RESULTADO:` | O que quer dizer | O que fazer |
|---|---|---|---|
| 0 | REVIEW COMPLETA | revisor e auditor responderam no formato | `bash sdd/bin/sdd-fluxo.sh loop --review <pasta> …` |
| 64 | PAROU | uso, slot vazio, id desconhecido, diff vazio, diff acima de 8 MB, pasta não ignorada | a linha depois do `→` |
| 65 | PAROU | falha de credencial — a revisão **nunca** troca de engine por isso | conserte a credencial que o `→` nomeia |
| 66 | PAROU | CLI fora do `PATH`, e nenhuma outra engine na lista | instale a CLI ou acrescente uma engine à lista |
| 67 | PAROU | auditor = revisor, ou todas as engines da lista sem cota | escolha outro auditor, `--um-engine`, ou acrescente uma engine |
| 68 | REVIEW INVÁLIDA | uma resposta sem o bloco de vereditos — **nunca** "zero achados" | rode de novo; se repetir, troque aquela engine |

Um 429 (limite por minuto) é tentado de novo 2 vezes na mesma engine; cota, cobrança e tempo esgotado passam
para a próxima engine da lista, com uma linha ⚠️ dizendo quem respondeu no lugar.

## Uma engine só

`--um-engine` deixa a mesma engine revisar e auditar, em chamadas separadas. O `META.txt` e o ledger da
release registram `diversidade: nenhuma`, e a saída avisa: a auditoria tem os mesmos pontos cegos da
revisão. Mais fraca, mas honesta — e nunca em silêncio.

## Na release

A `sdd-release` exige um review externo **desta** versão do código:

```bash
bash sdd/bin/adversarial-review.sh --conferir    # 0: imprime a linha review_externo para o ledger
bash sdd/bin/adversarial-review.sh --ledger sdd/releases/<F>/<arquivo>.yaml   # 0: o ledger tem a linha
```

O `--conferir` recalcula o diff e compara o `sha256`. Sem uma revisão que confira, a release pergunta — antes
do OK único — se roda a revisão agora ou se publica sem ela, com um motivo escrito que vai para o ledger como
`review_externo: dispensado — <motivo>`. O `--ledger` roda na pasta da frente, logo depois do commit da
release: a pasta da revisão é ignorada pelo git e só existe ali.

Quando o diff tinha superfície de risco e a revisão rodou com `--no-revisor2`, o `--conferir` não a aceita sozinha:
acrescente `--aceitar-sem-revisor2 "<motivo>"`, e o motivo vai para a linha do ledger como
`revisor2=dispensado — <motivo>`.

## Gate offline

```bash
bash sdd/bin/adversarial-review-gate.sh       # -v mostra também o valor lido em cada conferência
```

Ele roda a revisão de ponta a ponta com os adapters **reais**, contra stubs que respondem no formato de cada
engine (`sdd/review/stubs/`: um JSON como o do `claude -p`, o JSONL do `codex exec`, o JSON do
`gemini -o json` e um servidor HTTP local com a forma da API da OpenRouter). Confere no `META.txt` o que cada
adapter extraiu — vereditos, engine e modelo, tokens, custo — e o contrato (exits 65, 67, 68; 429 tentado de
novo na mesma engine; cota passando para a próxima; nenhuma engine chamada fora do roteiro de cada cenário; a
chave nunca num arquivo). Sem rede e sem crédito: os proxies apontam para uma porta morta, a chave é falsa e
gerada na execução, e as CLIs no `PATH` dos adapters são os stubs (uma função exportada ou um `BASH_ENV` não
conseguem trocá-las).

| Exit | `RESULTADO:` | Significado |
|---|---|---|
| 0 | GATE VERDE | todas as conferências passaram |
| 2 | GATE VERMELHO | alguma falhou; cada ❌ diz o campo e o valor lido |
| 3 | GATE QUEBRADO | o gate não conseguiu se isolar (stub ausente, registry sem as 4 engines, CLI real à frente no shell dos adapters); nada foi chamado |
| 64 | PAROU | uso |

O gate prova as 4 engines do pacote (`sdd/review/registry.tsv` ao lado de `sdd/bin/`), não engines que você
acrescentou. Os textos de falha dos stubs são sintéticos (marcados no `cenarios.tsv`): uma CLI que muda a
mensagem de erro é pega pela revisão real, não aqui. Uma CLI que muda o formato de saída: atualize o
`<engine>.py` dela e as linhas dela no `cenarios.tsv`.

## eval-agree

```bash
bash sdd/bin/eval-agree.sh [<pasta das revisões>]   # padrão: review.output_dir
```

Lê as revisões já feitas (`EXTERNAL_REVIEW_*/META.txt` e `auditor.verdicts.jsonl`) e mostra, por auditor
(engine e modelo), quantos vereditos foram AGREE, DISAGREE_EVIDENCE, DISAGREE_CONCERN e NOVO, e a
`taxa_agree` = AGREE / (AGREE + DISAGREE_EVIDENCE + DISAGREE_CONCERN). Um auditor que quase sempre concorda
pode não estar auditando: compare com outra engine no papel de auditor. A taxa reflete os diffs que este
projeto revisou, não um benchmark. Nunca chama engine. Exits: `0` MEDIDO · `2` SEM DADOS (também quando a pasta padrão ainda não existe) ·
`64` uso, ou uma pasta passada que não existe.

## eval-revisores

```bash
bash sdd/bin/eval-revisores.sh [<pasta das revisões>] [--ledgers <pasta ou arquivo>] [--registry <registry.tsv>]
```

Responde "quanto custou cada engine de revisão, e o que ela achou que valia o conserto?" com o que o projeto
já registrou. Lê o `META.txt` e os arquivos de vereditos de cada `EXTERNAL_REVIEW_*`, mais os ledgers da
revisão (`sdd/reviews/LEDGER_REVISAO_{F}.md`), e mostra uma linha por papel + engine + modelo (o modelo como o
`META.txt` registra, com o provedor: o mesmo modelo por dois provedores aparece em duas linhas):

| Coluna | Significado |
|---|---|
| Cobrança | como a engine cobra, pela 4ª coluna do `registry.tsv`: `pay-per-token`, `assinatura`, ou `desconhecida` quando a engine não está no registry |
| Rodadas · Falhas | chamadas que responderam · chamadas que falharam, por motivo: `credencial` (exit 65), `cota ou tempo` (67), `resposta inválida` (68), `trocada por outra engine` (a engine prevista falhou e outra respondeu) |
| Pago US$ | o que saiu do saldo: custo numérico só das engines `pay-per-token` (pelo `registry.tsv`); `0.0000` para engine por assinatura, `n/d` quando a cobrança é desconhecida |
| Nominal US$ | todo custo numérico, reportado ou estimado (`≈`), inclusive o valor de tabela que uma engine por assinatura reporta |
| Achados | achados do arquivo de vereditos do papel (os `NOVO`, para o auditor) |
| Aplicados · Com dano · Falsos positivos · Fora de escopo · Sem classificar | do ledger: `APLICADA` · `dano` = `sim` · `REBATIDA_EVIDENCIA` · `REBATIDA_ESCOPO` · sem linha no ledger, ou `dano` = `?` |
| Pago por dano · Nominal por dano | custo dividido pelos achados com dano, nas duas bases; `—` quando não há nenhum |
| AGREE | só para o auditor: a mesma taxa do `eval-agree.sh`, com a amostra ao lado |

Chamada sem custo numérico (`assinatura` sem valor, `$?`) aparece como `n/d em N de M` e nunca conta como
zero; um custo escrito `US$ n + $?` (a engine estourou o tempo) soma o `n` e mostra `incerto em N de M`. As
somas usam aritmética decimal exata. Tudo o que ficou fora dos números vai para `fora da conta`, com o motivo:
linha do ledger que não casa com nenhum achado, linha repetida, rótulo que não é o da engine que respondeu,
`META.txt` ilegível. Exits: `0` MEDIDO · `2` SEM DADOS · `64` uso, ou um caminho passado que não existe.

**O ledger.** Um arquivo por frente, `sdd/reviews/LEDGER_REVISAO_{F}.md`, uma linha por achado decidido (molde:
`sdd/templates/LEDGER_REVISAO_TEMPLATE.md`):

```text
| achado | sev | veredito | rodada | evidência | dano | revisão | classe |
```

A `classe` é a última coluna: nas rodadas do DESIGN, a linha `classe:` do achado na resposta do revisor
(`premissa-sem-prova`, `at-sem-cobertura`, `verificacao-nao-roda`, `decisao-sem-alternativa`, `sem-recuperacao`,
`contradiz-contexto` ou `outro`), ou `—` sem ela; nas rodadas do código, sempre `—`. Um ledger com o cabeçalho
antigo, de 7 colunas, continua válido: cada cabeçalho vale para as linhas abaixo dele, e uma rodada nova num ledger
antigo traz o cabeçalho de 8 colunas antes das linhas dela. O `eval-revisores.sh` mostra, por frente, quantos
achados das rodadas do DESIGN caíram em cada classe, com `sem classe` para o `—` e para a linha de 7 células.

As 4 primeiras células são as que o `sdd-fluxo.sh loop --ledger` já lê; `dano` (`sim`, `nao`, ou `?` num ledger
marcado `retroativo: sim`) e a pasta da revisão vêm depois. `bash sdd/bin/ledger-revisao-lint.sh <arquivo>…`
confere: `0` ok · `2` violação com `arquivo:linha — motivo` · `64` uso, arquivo ilegível ou nada a conferir. O
arquivo guarda só o ledger: toda linha de tabela dele é o cabeçalho ou um achado, e outra tabela reprova. O
que conta como dano está escrito em `sdd/review/CRITERIO_DANO.md`: o achado foi aplicado, o conserto veio com
um teste que falha no código antigo, e o cenário afeta dado, dinheiro, acesso, publicação ou disponibilidade.
Quem marca é quem decide o achado, nunca outro modelo.

**Leia com estes limites.** O script conta o que foi registrado; não julga e não recomenda cadeia. Poucas
rodadas dão número instável: toda taxa vem com a amostra. Engine por assinatura tem custo nominal e pago
zero, e por isso há duas colunas. O `META.txt` não separa o custo da tentativa que falhou antes de uma troca
de engine: ele fica na linha da engine que respondeu. Nunca chama engine e nunca usa rede.

## custo-feature (custo por fase e por feature)

```bash
bash sdd/bin/marca-fase.sh inicio|fim <fase> <FEATURE>
bash sdd/bin/custo-feature.sh <FEATURE> [--saida <arquivo>|-] [--precos <pasta>] [--reviews <pasta>] [--ledgers <pasta>]
                               [--dir-sessoes <agente>=<pasta>]
bash sdd/bin/custo-feature.sh --frente <ID> [--ficha <arquivo>] [--saida <arquivo>|-]
bash sdd/bin/custo-feature.sh --linha-de-base <mapa.tsv> [--precos <pasta>] [--reviews <pasta>]
```

O `eval-revisores` mede só a revisão. O `custo-feature` responde "quanto esta feature custou, fase por
fase?". Cada skill de fase grava uma marca de início e uma de fim (`marca-fase.sh`) em
`sdd/traces/<FEATURE>.jsonl`, o mesmo arquivo em que o `verify-gate.sh` grava cada volta do gate. A regra
das marcas está em `sdd/templates/fragments/MARCA_FASE.md`. No fecho da release, o script lê três fontes e
grava `sdd/reports/CUSTO_<FEATURE>.md`:

- as marcas;
- o registro local de cada agente, por um leitor por agente (`sdd/bin/adapters/sessao-claude.py`,
  `sessao-codex.py`; agente novo é um `sessao-<agente>.py` novo);
- os `META.txt` das revisões da feature (o `docs_sdd` cita `DEFINE_<FEATURE>.md`, ou o ledger da feature
  cita a pasta).

O relatório tem uma linha por fase, mais `sem fase` (o que caiu entre a 1ª e a última marca, mas fora de
qualquer par início/fim), `revisão` e o total. As colunas são execuções, entrada, saída, cache lido, cache
criado, pago, nominal e tempo ativo:

| Coluna | O que é |
|---|---|
| Pago US$ | cobrança do agente (`claude`, `codex`) ou da engine da revisão pelo `registry.tsv`: assinatura é `0.0000`, `pay-per-token` é o nominal, desconhecida é `n/d` |
| Nominal US$ | tokens × tarifa: entrada e saída da `precos.tsv`, cache lido e cache criado da `precos-cache.tsv` (o mesmo par engine · modelo), mais o custo da revisão nos `META.txt` |
| Tempo ativo | por turno, da mensagem que o abre ao último registro do agente nele; a espera por uma pessoa fica fora. O total conta só as sessões: a revisão rodada em primeiro plano já está dentro do turno do agente |

Os leitores devolvem só números (horário, modelo, tokens). Nenhum texto da conversa, caminho de arquivo ou
argumento de ferramenta sai deles, porque o relatório costuma ser público e o registro da sessão guarda a
conversa inteira. Um nome de modelo fora de `[A-Za-z0-9._:/@-]` sai como `?`. O registro do Claude Code
repete a mesma mensagem uma vez por bloco de conteúdo, então o leitor agrupa as linhas por `message.id`. O
Codex informa totais acumulados, então o leitor dele usa a diferença entre dois totais seguidos. As chamadas
da revisão nunca caem no registro de sessão do projeto (rodam numa pasta temporária vazia, e o adaptador do
claude roda sem gravar sessão), então nenhum custo é contado duas vezes.

O cache lido costuma ser a maior parte dos tokens de uma sessão longa e custa uma fração da entrada. Por
isso, modelo sem preço de cache sai `n/d`, e não cobrado como entrada. O pacote traz a `precos-cache.tsv`
só com o cabeçalho (o SDD Open não nomeia modelo nem preço). Cada projeto preenche a sua, com a fonte e a
data, ou passa `--precos <pasta>` com tabelas fora do repositório. `n/d` nunca conta como zero: o total diz
`US$ x + n/d` (também para o custo de revisão escrito `US$ n + $?`). Sem nenhuma marca, `sem fase` sai `n/d`, com aviso. As somas são exatas (decimal). O
relatório mostra também as voltas do Verify Gate no trace ("2 (verde na 2ª)") e o que ficou fora da conta
(linhas ilegíveis, par sem preço, fase sem fim).

**Modelo por linha (F41).** Logo abaixo de cada fase, de `sem fase` e de `revisão`, sai uma sub-linha
`↳ modelo <agente> · <modelo>` por modelo, com os tokens e o custo dele, fora do total. As contas são exatas e cada
célula é arredondada uma vez, na escrita; quando as parcelas escritas não somam o valor escrito da linha, a sub-linha
`↳ arredondamento` mostra a diferença (`<0.000001` vale o teto, nunca zero). O mesmo vale para o `**total**` diante das
linhas escritas das fases. Sub-linha sem token, sem custo e sem `n/d` não sai. A linha `Modelos sem preço:` diz qual
`agente · modelo` foi usado sem preço, nas sessões e nos papéis de revisão por assinatura; a `sdd-release` a transforma
em aviso (veredito CONCERNS), sem bloquear.

**Preços do projeto.** Sem `--precos`, o script lê a tabela do registry e, por cima, par agente · modelo por par,
`sdd/precos/precos.tsv` e `sdd/precos/precos-cache.tsv` do projeto. A pasta `sdd/precos/` fica fora do pacote (o
`git archive` e o `init` não a levam): o preço de vendor mora no projeto que o usa, copiado da página oficial, com a URL
e a data. Modelo com preço por faixa de tamanho do prompt não cabe numa tabela de um preço só: deixe-o fora, com um
comentário, e ele sai `n/d`.

**Sessão aberta na pasta da frente.** O leitor do Claude Code procura as conversas em
`~/.claude/projects/<pasta da frente convertida>`: só a sessão aberta na pasta da frente entra no custo. Por isso a
frente se conduz numa sessão aberta na pasta dela. Fase marcada sem nenhuma mensagem lida sai com a linha
`⚠️ Sessão fora da pasta:`, que diz a causa e o conserto. Se o trabalho foi feito numa sessão de outra pasta, aponte à
mão a pasta das sessões: `--dir-sessoes claude=<pasta>` (repetível, um por agente) passa o `--dir` ao leitor, e o
relatório diz "pasta apontada à mão", nunca o caminho. Tudo o que essa pasta tiver nas janelas das fases conta; o
script nunca procura sessão em outra pasta pelo horário, porque outras sessões rodam ao mesmo tempo.

**Total da frente.** `--frente <ID>` soma os `sdd/reports/CUSTO_<FEATURE>.md` das features da frente (a linha
`features:` da fila, lida pelo `roadmap.sh estado --json`) em `sdd/reports/CUSTO_FRENTE_<ID>.md`: uma linha por
feature (sem relatório, `n/d`), uma por modelo (relatório anterior à F41 entra em `sem modelo`) e o total, que fecha
com a soma das linhas por modelo. `--ficha <arquivo>` troca, na seção `## Diagnóstico` de uma cópia da ficha da frente,
a linha `- Custo da frente …` (sempre uma só), que a `sdd-release` grava com `roadmap-gravar.sh ficha`. O total fica só
no repositório: o Diagnóstico não sai no quadro publicado. Exits: `0` MEDIDO · `2` SEM DADOS (nenhuma feature com
relatório) · `64` uso (ID, fila, frente fora da fila, ficha sem `## Diagnóstico`).

A seção `## Por fase` (F41 s3) soma as linhas de cada fase entre as features, com o modelo dentro de cada fase: as
`↳ modelo` e a `↳ arredondamento` de uma fase somam a linha dela; as fases mais a linha `arredondamento` (o que as fases
de uma feature não somam até o total dela) somam o `**total**`, igual ao do `## Por modelo`. Fase sem modelo (relatório
anterior à F41) mostra `↳ modelo — · sem modelo`.

**Refazer um relatório antigo.** `custo-feature.sh <FEATURE> --regenerar --dir-sessoes claude=<pasta>` reescreve o
`sdd/reports/CUSTO_<FEATURE>.md` que existe com os preços de hoje e só as sessões da pasta apontada (a da frente). Com
marca de fase no trace, por fase; sem nenhuma, uma linha `sem divisão por fase` com a pasta inteira (nunca pelo
horário). Sem nenhuma mensagem lida, sai `2` e o relatório fica como estava. Sem `META.txt` da revisão, a linha
`revisão` e as sub-linhas dela vêm do relatório anterior (e entram no total); sem volta do gate no trace, a linha
`Voltas do Verify Gate:` também; o relatório diz o que veio de lá. Sem `--dir-sessoes`, sem o relatório ou com
`--saida` ⇒ `64`. Rodar duas vezes dá o mesmo relatório, salvo a data.

**Custo no quadro.** `custo-feature.sh --quadro <CUSTO_FRENTE_<ID>.md>` imprime o objeto `custo` em JSON (total, fases
com modelos, modelos; cada valor em dinheiro como `{"texto", "valor", "nd"}`, `valor` `null` quando a célula é só
`n/d`); qualquer linha fora do molde ⇒ `2`, sem imprimir nada. Quem o usa é o `roadmap-publicar.sh`, só com
`roadmap.publicar_cmd` e `roadmap.publicar_custo: sim` (`docs/pt-BR/fronts-queue.md`).

`--linha-de-base` recebe um mapa com três colunas separadas por TAB (feature · pasta cujas sessões ler ·
ledger, ou `-`). Ele imprime uma linha por feature: sessões (nominal, a sessão inteira, sem dividir por
fase), revisão (nominal, ou `n/d` sem `META.txt`), rodadas de revisão e achados com dano. Compare features
pela coluna `Sessões`, que existe dos dois lados. Exits: `0` MEDIDO · `2` SEM DADOS · `64` uso. Nunca chama
modelo e nunca usa rede.

Um papel despachado em contexto fresco (avaliador, curador, cartógrafo…) ganha marca própria, `papel-<papel>`, em
volta do despacho. A marca de papel não abre nem fecha fase. O relatório mostra cada papel numa sub-linha
`↳ papel <nome> · <modelos>` abaixo das fases, e a sub-linha fica **fora do total**, porque essas mensagens já estão na
fase delas. O `--execucao <pasta>` imprime, em linhas `chave=valor`, o custo de uma execução cuja pasta de trabalho foi
`<pasta>`; o `papel-serie.sh` o usa para medir cada execução. Como escolher um modelo mais barato por papel:
[model-per-role.md](model-per-role.md).

## Limites

- As engines veem só o diff e o contexto SDD: não veem produção, o banco nem um deploy feito fora do git.
- Um projeto que instalou o pacote antes desta versão recebe `sdd/review/` e `sdd/bin/adapters/` pelo `init`
  (ele completa o que falta), mas fica com o `sdd/config.yaml` antigo: acrescente os slots `review.*` à mão,
  a partir do `sdd/config.example.yaml`.

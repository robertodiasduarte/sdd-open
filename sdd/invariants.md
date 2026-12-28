# Invariantes — regras que nunca podem ser quebradas

Invariante não é landmine: a landmine do `sdd/playbook.md` diz "isto me mordeu"; a invariante diz "isto
nunca pode ser violado, e aqui está o que vigia". Quem escreve neste arquivo é o lote de curadoria da
`sdd-playbook` (`references/lote.md`), com o seu OK por item; a trava é
`bash sdd/bin/playbook-curator.sh --validar-inv sdd/playbook.md sdd/invariants.md`. Explicação longa:
`docs/playbook-curation.md` do pacote.

Toda landmine ativa com `mordeu` de 1 para cima, ou com `promovido_para` preenchido, precisa estar
classificada aqui: como origem de uma invariante, ou em `## Descartados` com o motivo.

Gramática (1 linha por invariante; abaixo da primeira, linha fora dela é erro):

    - [INV-NNN] estado=ok|auto|humano origem=seed|LM-nnn[,LM-mmm] [check=<caminho>] :: <regra> · por quê: <texto> [· tarefa: <…> | · motivo: <…>]

- `ok`: o check roda sem alguém lembrar (hook, CI ou passo obrigatório com script). Com origem numa
  landmine promovida, o check é o `promovido_para` dela; senão, `check=` aponta um arquivo que existe.
- `auto`: dá para automatizar e ainda não foi; exige `· tarefa:` com o comando ou o alvo.
- `humano`: exige julgamento; exige `· motivo:` dizendo por que máquina não pega.
- `origem=seed`: regra que não veio de uma landmine.
- IDs estáveis: nunca renumerar nem reusar.
- `## Descartados`: landmine que não é regra do sistema (defeito de ferramenta, por exemplo):
  `- [LM-nnn] descartado :: <motivo>`.

## Invariantes

- [INV-001] estado=ok origem=LM-004 :: Migration só conta como aplicada com prova por leitura registrada em `## Migrations aplicadas` do BUILD_REPORT · por quê: o comando de aplicar pode sair 0 com a migration fora do banco (outro projeto ligado, recusa do servidor, SQL sem efeito), e o código vai para produção chamando o que não existe
- [INV-002] estado=ok origem=LM-005 check=sdd/bin/ledger-revisao-lint.sh :: O arquivo `LEDGER_REVISAO_{F}.md` guarda só o ledger: toda linha com forma de linha de tabela é conferida ou acusada, inclusive fora da tabela, em comentário ou em bloco cercado, e o `ledger-revisao-lint.sh` e o `eval-revisores.sh` leem o arquivo com a mesma função (`linhas_uteis`, `linha_solta`) · por quê: na F19 a regra que escolhia "a tabela do ledger" regrediu 2 vezes e deixou linha sem conferir; o `sdd-fluxo.sh loop` lê essas linhas, e duas cópias da regra já divergiram uma vez (no pacote, `tests/test_eval_revisores.py` compara o texto das duas funções)
- [INV-003] estado=auto origem=LM-020 :: Log de evidência que vai para o git nunca traz segredo por extenso, nem o de teste: a chave é montada em tempo de execução, o teste não ecoa a saída que a contém e as evidências passam por varredura de segredos antes do commit · por quê: o log é commitado e publicado como prova; na F18/F20 a chave falsa da sonda travou a varredura do pacote e na F36S4 a mensagem de falha do unittest ecoou o token de teste em 2 logs · tarefa: estender a regra H3 do `sdd/hooks/pre-commit` aos arquivos staged em `sdd/reports/evidence/` (hoje ela só olha arquivos de configuração e o gitleaks é opcional), com teste que commita um log com token e espera a recusa
- [INV-004] estado=humano origem=LM-001 :: Teste de aceite prova o comportamento executando o código, e cada asserção que sustenta o AT faz o teste falhar quando o comportamento é tirado (sabotagem registrada com `sdd/bin/sabotagem.sh`); conferir só que o texto, a chamada ou o arquivo existe não conta como prova · por quê: asserção de presença fica verde com o comportamento quebrado; na F36S5 um teste que conferia só a existência de um arquivo criado pelo próprio teste só foi pego na 3ª rodada da revisão · motivo: saber se uma asserção prova o comportamento exige ler o que o próprio teste montou antes; a sabotagem só cobre o trecho que alguém escolheu sabotar
- [INV-005] estado=humano origem=LM-062 :: Expressão regular que lê ou valida dado só entra com a lista escrita das formas que o dado pode ter e um teste por forma, com uma forma que tem de passar e uma que tem de ser recusada · por quê: a forma esquecida passa em silêncio; na F32, cada uma das 5 rodadas de revisão achou uma forma nova, e na F93 s1 um campo por preencher sem espaço nas chaves passou no validador e sustentou uma regra `confirmado` · motivo: máquina confere que os testes existem, mas saber se a lista de formas está completa exige conhecer o dado e a sintaxe dele

## Descartados
- [LM-012] descartado :: regra de publicação deste pacote, já barrada pelo `scripts/publish-gate.sh` do repositório, que não é instalado no projeto do aluno; não é regra do sistema que o aluno constrói
- [LM-035] descartado :: regra de manutenção deste pacote (a lista e o gerador do starter em `scripts/`), já barrada pelo lint do `scripts/gerar-starter.py` e pelos testes de `test_gerar_starter`, que não são instalados no projeto do aluno; não é regra do sistema que o aluno constrói (mesmo motivo do descarte da LM-012)
- [LM-037] descartado :: regra de publicação deste pacote (o `MANIFEST.txt` e o `scripts/publish-gate.sh`, que já barra o arquivo não declarado), que não é instalada no projeto do aluno; não é regra do sistema que o aluno constrói (mesmo motivo do descarte da LM-012)
- [LM-061] descartado :: regra de manutenção deste pacote (a versão das skills no SKILL.md, o scripts/check-versions.py e os testes de tests/ que fixam o número), que não é instalada no projeto do aluno; não é regra do sistema que o aluno constrói (mesmo motivo do descarte da LM-012)

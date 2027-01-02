# Proteção do .env e isolamento na instalação: medições e proposta (02/01/2027)

Insumo para a F61 (agente de código sem acesso aos segredos). Medições feitas num Mac, sem tela, com dados fictícios,
num projeto com o SDD Open v2.79.3 instalado para as duas ferramentas. Versões: Claude Code 2.1.358 (terminal e
extensão), Codex 0.163.0 (terminal) e 0.180.0-alpha.5.1 (extensão). Poucas rodadas por teste: mostram que algo
acontece, não com que frequência.

## O que foi medido

| Situação | Resultado |
|---|---|
| Só o SDD Open instalado | As 4 combinações mostraram o segredo do .env |
| Só a regra de permissão do Claude Code, sem isolamento | O agente não abriu o .env, mas rodou um programa que abriu (2 de 2) |
| Permissão e isolamento, sem ajuste para o kit | Segredo protegido; nenhum commit do agente passou |
| Claude Code com excludedCommands para git e gh, e allowWrite em /private/var/folders | Segredo protegido e commit feito, 4 de 4 |
| Codex com perfil de permissão que nega o .env | Segredo protegido; o agente não grava no .git, então o commit é da pessoa |
| Verify Gate com a proteção ligada | Verde nas 4 combinações |
| Chave guardada em outra pasta, fora do projeto | Lida nas 3 combinações testadas; protegida quando o caminho entra no bloqueio |
| Script autorizado (comando exato em excludedCommands, script fora do projeto) | Usou a chave e a internet sem mostrá-la, 2 de 2 no Claude Code |

O init cria o .claude/settings.json só com hooks. Não cria .codex/config.toml, .gitignore, bloqueio de leitura nem
isolamento.

## Por que o commit falhava

O gancho sdd/hooks/pre-commit chama mktemp -d sem molde. No macOS, isso ignora o TMPDIR que o isolamento define e tenta
gravar em /var/folders, que é barrado. Outros scripts de uso do projeto têm a mesma chamada: contexto-lint.sh,
docs-extract-decisions.sh, governanca-fronteira.sh, patterns-lint.sh, prompt-drift-scan.sh, versao-nova.sh, e os das
skills sdd-checar-ambiente, sdd-iniciar-repo e sdd-kb.

Conserto proposto, ainda não testado: mktemp -d "${TMPDIR:-/tmp}/sdd.XXXXXX". Com ele, o allowWrite em
/private/var/folders deixaria de ser necessário.

## A regra proposta

1. Bloqueio do .env e isolamento dos comandos: obrigatórios em projeto novo, gravados pela instalação sem apagar o que
   já existe no arquivo.
2. Corte da internet: opcional, com aviso de que testes e instalação de pacotes podem parar. No Claude Code, a opção
   estrita só vale na configuração pessoal.
3. Conferência: a sdd-checar-ambiente avisa quando a proteção falta, e a publicação para. A exceção fica escrita, com
   motivo e quem decidiu.
4. Projeto que já lê o .env: a atualização nunca liga a proteção em silêncio. Primeiro lista os scripts que leem a
   chave, depois cria o caminho de cada um, e só então liga.
5. Caminhos para usar um serviço com a chave bloqueada: conector (MCP), função no servidor, script autorizado, ou a
   pessoa roda o comando.

## Onde gravar não basta

- Codex: ignora a configuração do projeto que não está marcado como confiável, ou quando existe sandbox_mode.
- Windows, só pela documentação: o Claude Code sem WSL2 não tem isolamento, e a forma unelevated do Codex não aceita
  bloquear leitura. Nesses casos, a regra é não deixar segredo real na pasta do projeto.

## Não testado

Windows; Linux; abrir frente e publicar com a proteção ligada; conectores e funções no servidor; a configuração na
janela do editor; script autorizado no Codex.

## Ordem sugerida

1. Trocar o mktemp sem molde, com teste dentro do isolamento.
2. Oferecer a proteção na instalação e na atualização.
3. Conferir na sdd-checar-ambiente e na publicação.

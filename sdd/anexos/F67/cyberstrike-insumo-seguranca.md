# Insumo CyberStrike para a F67: Ronda de segurança

- **Data da leitura:** 14/12/2026
- **Fonte:** `github.com/CyberStrikeus/CyberStrike`, branch `main`, commit `3687711a904bc931c1bdd8fe50c456c1133db1fd` (14/12/2026, 02:59 UTC)
- **Método:** leitura do código e da documentação num clone raso. Nada foi instalado nem executado.

- **O que é:** recorte, para esta frente, do insumo técnico sobre o CyberStrike (leitura de 14/12/2026). Os identificadores C-nn seguem a numeração do documento completo; as lacunas são afirmações de outras frentes.
- **Situação:** insumo para o Brainstorm ou o Define. Não decide nada.

## 1. Resumo

O CyberStrike é um agente de IA para testes de invasão autorizados. Ele foi construído sobre o código do opencode e acrescenta ferramentas próprias de teste. O que interessa ao SDD Open não são os ataques, e sim **seis mecanismos em que o código, e não o prompt, impõe uma regra ao agente**:

1. Prova de isolamento entre usuários por troca de credencial e comparação de respostas (serve à **F69**).
2. Achado que só muda de estado com prova reexecutável (serve à **F67** e à **F44**).
3. Registro do que foi testado, inclusive o que deu limpo (serve à **F67**).
4. Detector de chave em JavaScript publicado, que mascara o valor na origem (serve à **F60**).
5. Teto de gasto com disjuntor e corte de sessão (serve à **F70**).
6. Assinatura de skills com quatro estados (serve à **F66** e à **F55**, mais como alerta do que como modelo).

Há também quatro falhas de desenho no próprio CyberStrike que valem como contraexemplo (seção 9).

**Restrição de licença:** o CyberStrike é AGPL-3.0 e o SDD Open é MIT. Só as ideias podem ser aproveitadas. Nenhum trecho de código, de prompt ou de skill pode ser copiado para o SDD Open. Este documento descreve os mecanismos com palavras próprias por esse motivo.

## 2. Como ler as afirmações

Cada afirmação tem um identificador `C-nn` e uma classe, no mesmo padrão da `sdd-investigar`:

| Classe | Significado |
|---|---|
| `codigo` | lido no código do commit citado |
| `documentado` | está na documentação do projeto, sem conferência no código |
| `inferido` | conclusão minha a partir do código lido |
| `nao_verificado` | não conferi |

Os caminhos são relativos à raiz do repositório do CyberStrike. `pkg/` abrevia `packages/cyberstrike/src/`.

## 5. F67 e F44: achado preso à prova

### 5.1 Ciclo de vida do achado

- **C-13** (`codigo`, `pkg/session/vulnerability-status.ts`): um achado tem seis estados: `draft`, `triaged`, `pending_fix`, `fixed`, `rejected`, `duplicate`. As transições permitidas estão numa tabela única; qualquer outra é recusada com a lista das válidas.
- **C-14** (`codigo`, `pkg/tool/triage-vulnerability.ts`): rejeitar exige motivo. Marcar como duplicado exige o identificador do original, e o código decide qual dos dois fica ativo (o de maior gravidade ou mais evidência), não o agente.
- **C-15** (`codigo`, `pkg/inspection/verification.ts`): passar de `draft` para `triaged` exige um token. O token só é emitido quando o agente repete uma das requisições listadas como evidência do achado. Ele é um resumo SHA-256 de sessão, requisição, status e início do corpo, com um segredo gerado por processo. Sem token válido a transição é recusada.
- **C-16** (`codigo`, `pkg/agent/prompt/vuln/common-prompt.txt`): antes de reportar, o agente tem de cumprir três etapas: requisição normal, requisição de ataque e diferença mensurável entre as duas. "Os dois devolvem 200" não é achado.

### 5.2 Limite do mecanismo

- **C-17** (`inferido`): o token de C-15 prova que **houve uma repetição** da evidência. Não prova que a resposta confirma o achado: o resumo inclui o que veio, e não um critério de aprovação. É uma trava contra "declarei sem rodar", não contra "rodei e interpretei errado". Para o Open, o equivalente mais forte é o que o SDD já pede: comando com exit code e arquivo de evidência abrível.

### 5.3 Aplicação no Open

Para a Ronda (F67) e a nota na release (F44) (`inferido`):

- Dar a cada achado da ronda um estado, com transição só por regra: `aberto` → `conferido` exige o arquivo de evidência; `descartado` exige motivo escrito.
- Agregar o achado sistêmico. **C-18** (`codigo`, `pkg/tool/vuln-scope.ts`, função `aggregateSignature`): cabeçalho de segurança ausente, CORS permissivo e cookie sem proteção viram **um** achado com a lista de endereços afetados, não um por endereço. A nota da plataforma do Open (F63) tem o mesmo problema potencial de inflar a contagem.

## 6. F67: registro do que já foi conferido

- **C-19** (`codigo`, `pkg/session/coverage-note.ts` e `pkg/tool/coverage-note.ts`): depois de testar uma classe de problema, o agente grava uma nota curta com o alvo, a classe e o alcance. O alcance é `wide` (vale para a instalação inteira, como TLS e cabeçalhos) ou `local` (vale para um recurso).
- **C-20** (`codigo`): a nota é gravada também quando o resultado é limpo. A existência da nota marca a célula como testada. O armazenamento só aceita acréscimo.
- **C-21** (`codigo`): as notas de alcance amplo entram sozinhas no prompt dos agentes seguintes, com teto de 10, para que não repitam o teste.
- **C-22** (`codigo`, texto da ferramenta): o próprio projeto avisa do risco: uma nota escrita sem ter rodado o teste faz as próximas conferências pularem aquela classe e pode esconder uma falha real.

Aplicação (`inferido`): a Ronda ganha um inventário por acréscimo com data, item conferido, alcance e resultado. Duas diferenças recomendadas em relação ao CyberStrike:

1. **A nota precisa de validade.** No CyberStrike a nota vive só durante a sessão. Num projeto que dura meses, "conferido em 14/12" tem de vencer; senão vira o risco de C-22.
2. **A nota aponta para a evidência.** O registro do Open deve trazer o caminho do arquivo de evidência, para não depender da palavra do agente.

## 9. Contraexemplos: falhas de desenho do CyberStrike

Só as linhas que dizem respeito a esta frente; a numeração segue o documento completo.

| ID | Falha | Evidência | Lição para o Open |
|---|---|---|---|
| **C-39** | A ferramenta `scope_check` recebe do próprio agente a lista de alvos permitidos | `codigo`, `pkg/tool/scope-check.ts`: `scope_items` é parâmetro da chamada | O alvo permitido vem de arquivo do projeto (`sdd/config.yaml`), nunca do agente (F67, F69) |
| **C-40** | O escopo do motor de repetição é "todo host já capturado na sessão" | `codigo`, `pkg/tool/http-replay.ts`, função `inScope` | Se a captura incluir um domínio de terceiro, ele entra no escopo. Escopo é lista declarada, não o que foi observado (`inferido`) |
| **C-42** | Documentação e código divergem sobre a senha do servidor | `documentado`, `SECURITY.md`: sem a senha o servidor sobe sem autenticação. `codigo`, `pkg/cli/cmd/serve.ts`: sem a senha o comando encerra com erro. `codigo`, `pkg/server/server.ts`: chamada local sem cabeçalho de proxy passa sem senha | Documento de segurança envelhece. A Ronda deve conferir o comportamento, não o texto |

## 13. O que não foi verificado

- **C-52** (`nao_verificado`): se o aviso da licença MIT do opencode foi preservado no repositório.
- **C-53** (`nao_verificado`): o comportamento em execução. Tudo aqui vem de leitura; nenhum teste do projeto foi rodado.
- **C-54** (`nao_verificado`): os pacotes `packages/vortex`, `packages/hackbrowser` e `packages/brain` além do citado.
- **C-55** (`nao_verificado`): o desenho atual da assinatura do SDD Open (F55 1ª etapa). As perguntas da seção 8.3 dependem dessa conferência.
- **C-56** (`nao_verificado`): a versão Pro, que é fechada.

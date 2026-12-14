# Insumo CyberStrike para a F69: Isolamento entre usuários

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

## 4. F69: prova de isolamento entre usuários

A ficha da F69 diz que "RLS ligada não prova isolamento". O CyberStrike tem uma ferramenta que faz justamente essa prova.

### 4.1 O que o código faz

- **C-01** (`codigo`, `pkg/tool/access-probe.ts`): a ferramenta `access_probe` recebe uma requisição capturada de um usuário (o dono). Ela repete essa requisição com a credencial de cada outro usuário da sessão e, por padrão, também sem credencial nenhuma.
- **C-02** (`codigo`, mesmo arquivo, função `classifyAccess`): o veredito de cada repetição sai de uma função pura, sem modelo de linguagem. As regras para leitura são:

| Resposta à identidade trocada | Veredito |
|---|---|
| 401, 403 ou redirecionamento (3xx) | `enforced` (isolamento aplicado) |
| 404 | `enforced` (o servidor esconde o objeto) |
| 2xx com corpo pelo menos 90% igual ao do dono | `broken` (isolamento quebrado) |
| 2xx com corpo diferente | `weak-lead` (pista: pode ser o dado da própria identidade) |
| erro de transporte | `error` |

- **C-03** (`codigo`, função `tokenSimilarity`): a semelhança entre os corpos é o índice de Jaccard sobre o conjunto de palavras separadas por espaço. O limiar de "quebrado" é 0,9. O comentário do código explica a escolha: mesma estrutura com valores diferentes fica bem abaixo de 0,9.
- **C-04** (`codigo`): para gravação (POST, PUT, PATCH, DELETE) o critério muda. Um 2xx para a identidade errada já é a falha, julgada pelo status. A requisição do dono não é reenviada, para não duplicar a alteração dele. O resultado avisa que uma gravação rodou com outra identidade e pede conferência dos efeitos.
- **C-05** (`codigo`): o parâmetro `safe_only` recusa métodos de gravação. O padrão é `false`, isto é, **a gravação é testada por padrão**. O comentário no topo do arquivo diz o contrário (que só leitura é repetida automaticamente). Comentário e código divergem.
- **C-06** (`codigo`): a matriz é limitada a 10 identidades (`MAX_IDENTITIES`).
- **C-07** (`codigo`): antes de enviar, a ferramenta confere se o host está entre os hosts capturados na sessão e recusa se não estiver.
- **C-08** (`codigo`): a orquestração (`runAccessMatrix`) recebe a função de envio como parâmetro. Isso permite testar a lógica com um aplicativo falso de várias identidades, sem rede.
- **C-09** (`codigo`, `packages/web/src/prompts/vuln/wstg-authorization/prompt.txt`): o agente de autorização é instruído a pular os recursos que a própria interface mostra a todos os papéis (`shared: true`). Um 2xx para dois papéis num recurso compartilhado por desenho não é falha. A pista verdadeira é o recurso que um papel só alcança por endereço direto.
- **C-10** (`codigo`, mesmo prompt): um candidato é pista, não achado. Só vira achado com as duas respostas lado a lado: a legítima e a da credencial trocada.

### 4.2 Como isso se traduz para o SDD Open

A stack de referência do Open é Supabase com RLS. A tradução proposta (`inferido`):

1. **Dois usuários de teste**, A e B, cada um com uma linha própria em cada tabela protegida.
2. **Três leituras por tabela** pela API do Supabase: com o token de A (referência), com o token de B e só com a chave pública.
3. **Veredito por regra fixa**, como em C-02:
   - B ou a chave pública recebem a linha de A: falha.
   - Lista vazia, 401 ou 403: isolamento aplicado. No Supabase a RLS costuma devolver 200 com lista vazia, e não 404. A regra tem de tratar lista vazia como negação.
   - Linhas diferentes das de A: conferir se são as do próprio B.
4. **Lista declarada do que é público por desenho** (equivalente a C-09), num arquivo do projeto. Tabela fora da lista que responda a B é falha.
5. **Gravação fora do padrão.** Diferente de C-05, a recomendação é começar só com leitura e exigir opção explícita para testar gravação, sempre contra dados de teste.
6. **Saída como comando com exit code**, para entrar no Verify Gate: `0` isolado, `2` quebrado, `3` inconclusivo (por exemplo, usuário de teste ausente).

### 4.3 Cuidados

- **C-11** (`inferido`): o limiar de 0,9 por palavras falha em respostas muito curtas (por exemplo `{"ok":true}`), que ficam idênticas para qualquer identidade. Para o Open, comparar pela chave primária da linha é mais seguro do que por semelhança de texto.
- **C-12** (`inferido`): tratar 404 como "aplicado" (C-02) está certo para leitura, mas esconde o caso em que o recurso nem existe. A referência do dono precisa ser 2xx; sem isso o resultado é inconclusivo, não aprovado. O código do CyberStrike já recusa comparar quando a referência falha.

## 9. Contraexemplos: falhas de desenho do CyberStrike

Só as linhas que dizem respeito a esta frente; a numeração segue o documento completo.

| ID | Falha | Evidência | Lição para o Open |
|---|---|---|---|
| **C-39** | A ferramenta `scope_check` recebe do próprio agente a lista de alvos permitidos | `codigo`, `pkg/tool/scope-check.ts`: `scope_items` é parâmetro da chamada | O alvo permitido vem de arquivo do projeto (`sdd/config.yaml`), nunca do agente (F67, F69) |
| **C-40** | O escopo do motor de repetição é "todo host já capturado na sessão" | `codigo`, `pkg/tool/http-replay.ts`, função `inScope` | Se a captura incluir um domínio de terceiro, ele entra no escopo. Escopo é lista declarada, não o que foi observado (`inferido`) |

## 13. O que não foi verificado

- **C-52** (`nao_verificado`): se o aviso da licença MIT do opencode foi preservado no repositório.
- **C-53** (`nao_verificado`): o comportamento em execução. Tudo aqui vem de leitura; nenhum teste do projeto foi rodado.
- **C-54** (`nao_verificado`): os pacotes `packages/vortex`, `packages/hackbrowser` e `packages/brain` além do citado.
- **C-55** (`nao_verificado`): o desenho atual da assinatura do SDD Open (F55 1ª etapa). As perguntas da seção 8.3 dependem dessa conferência.
- **C-56** (`nao_verificado`): a versão Pro, que é fechada.

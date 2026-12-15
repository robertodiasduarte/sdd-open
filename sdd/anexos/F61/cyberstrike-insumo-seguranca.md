# Insumo CyberStrike para a F61: Agente de código sem acesso aos segredos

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

## 11. F61: o princípio "trava no código"

- **C-49** (`codigo`, `pkg/tool/vuln-scope.ts`, comentário de abertura): os autores mediram que um modelo mais capaz registrou 6 achados fora da sua especialidade numa única requisição, enquanto um modelo mais simples registrou zero. Concluíram que regra de prompt não segura esse desvio e passaram a recusar na camada da ferramenta.
- **C-50** (`codigo`, mesmo arquivo e `pkg/tool/vrt-check.ts`): a recusa devolve uma mensagem que diz para onde encaminhar o que foi observado. O agente não fica sem saída.
- **C-51** (`codigo`, mesmo arquivo): a classe de um achado é derivada do título e do CWE por regra fixa; a categoria informada pelo modelo não é usada.

Aplicação (`inferido`): reforça o desenho mínimo da F61. Três regras práticas:

1. O bloqueio de leitura do `.env` e de arquivos de chave fica em permissão negada e em hook.
2. A mensagem de bloqueio diz o que fazer no lugar (C-50), por exemplo "peça ao usuário para definir a variável no ambiente".
3. Quanto mais capaz o modelo, mais ele contorna instrução em texto (C-49). O teste da F61 deve rodar com o modelo mais capaz disponível.

## 9. Contraexemplos: falhas de desenho do CyberStrike

Só as linhas que dizem respeito a esta frente; a numeração segue o documento completo.

| ID | Falha | Evidência | Lição para o Open |
|---|---|---|---|
| **C-41** | O pedido de permissão não isola nada | `documentado`, `SECURITY.md`: o sistema de permissão é recurso de interface, não isolamento | Para a F61: negar o acesso ao `.env` por permissão e por hook; instrução em texto não basta |
| **C-44** | Não há tratamento de conteúdo do alvo como dado não confiável | `codigo`: a busca por "untrusted" e por instrução de ignorar ordens nos prompts de `pkg/agent/prompt` e `pkg/session/prompt` só retorna os prompts que **atacam** modelos de terceiros | Um agente que lê páginas de um alvo hostil sem essa regra fica exposto a injeção. Para a F61: todo conteúdo lido de fora é dado, e a regra precisa estar escrita e testada |

## 13. O que não foi verificado

- **C-52** (`nao_verificado`): se o aviso da licença MIT do opencode foi preservado no repositório.
- **C-53** (`nao_verificado`): o comportamento em execução. Tudo aqui vem de leitura; nenhum teste do projeto foi rodado.
- **C-54** (`nao_verificado`): os pacotes `packages/vortex`, `packages/hackbrowser` e `packages/brain` além do citado.
- **C-55** (`nao_verificado`): o desenho atual da assinatura do SDD Open (F55 1ª etapa). As perguntas da seção 8.3 dependem dessa conferência.
- **C-56** (`nao_verificado`): a versão Pro, que é fechada.

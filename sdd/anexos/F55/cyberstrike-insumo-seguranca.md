# Insumo CyberStrike para a F55: Assinatura conferida na instalação e na atualização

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

## 8. F66 e F55: assinatura de skills

### 8.1 O desenho do CyberStrike

- **C-33** (`documentado`, `docs/skill-signing.md`; `codigo`, `pkg/skill/signing.ts`): cada skill traz três campos no cabeçalho: `sha256`, `signature` e `signed_by`. O resumo é calculado sobre o arquivo inteiro sem essas três linhas. A assinatura Ed25519 é feita sobre o resumo em hexadecimal. A chave pública vai embutida no binário e a conferência não usa rede.
- **C-34** (`codigo`, função `verify`): a conferência devolve um de quatro estados:

| Estado | Condição | Carrega? |
|---|---|---|
| `official` | resumo confere e assinatura válida | sim |
| `community` | resumo confere, sem assinatura oficial | sim |
| `unverified` | não há campo `sha256` | sim |
| `tampered` | resumo não confere ou assinatura inválida | **não** |

- **C-35** (`codigo`, `pkg/skill/skill.ts`): só `tampered` bloqueia o carregamento.
- **C-36** (`documentado`): há comando para conferir todas as skills ou uma só, e roteiro de troca de chave. Depois da troca, as skills assinadas com a chave antiga aparecem como adulteradas de propósito, para forçar a atualização.

### 8.2 Dois furos a evitar

- **C-37** (`inferido`, a partir de C-34 e C-35): **rebaixamento.** Quem altera uma skill oficial não precisa forjar a assinatura. Basta apagar os três campos (a skill vira `unverified` e carrega) ou recalcular o `sha256` e apagar a assinatura (vira `community` e carrega). O bloqueio só pega a adulteração descuidada. A documentação do projeto assume isso ao dizer que "o sistema informa em vez de bloquear".
- **C-38** (`inferido`): falta uma lista do que **deveria** ser oficial. Sem um manifesto assinado com os nomes das skills oficiais, a ferramenta não distingue "skill da comunidade" de "skill oficial que perdeu a assinatura".

### 8.3 Aplicação no Open

Perguntas a levar para o Brainstorm da F66 e da 2ª etapa da F55 (`inferido`). Não conferi o desenho atual da assinatura do Open; cada pergunta pede essa conferência.

1. A conferência do Open parte de uma **lista assinada das skills do pacote**, ou só do que cada arquivo declara sobre si? Só a primeira fecha o furo de C-37.
2. Uma skill do pacote **sem assinatura** é tratada como erro ou como "não verificada"? Deveria ser erro.
3. A frase de assinatura mostrada ao aluno distingue os quatro casos de C-34, em especial "adulterada" de "de terceiro"?
4. Existe roteiro de troca de chave como em C-36?

## 9. Contraexemplos: falhas de desenho do CyberStrike

Só as linhas que dizem respeito a esta frente; a numeração segue o documento completo.

| ID | Falha | Evidência | Lição para o Open |
|---|---|---|---|
| **C-43** | Skills de teste mandam executar script baixado sem revisão | `documentado`, issue #200 | Caso concreto para a conferência de skill de terceiro da `sdd-checar-ambiente` e para a F66 |

## 13. O que não foi verificado

- **C-52** (`nao_verificado`): se o aviso da licença MIT do opencode foi preservado no repositório.
- **C-53** (`nao_verificado`): o comportamento em execução. Tudo aqui vem de leitura; nenhum teste do projeto foi rodado.
- **C-54** (`nao_verificado`): os pacotes `packages/vortex`, `packages/hackbrowser` e `packages/brain` além do citado.
- **C-55** (`nao_verificado`): o desenho atual da assinatura do SDD Open (F55 1ª etapa). As perguntas da seção 8.3 dependem dessa conferência.
- **C-56** (`nao_verificado`): a versão Pro, que é fechada.

# Insumo CyberStrike para a F60: Chave secreta barrada no commit e antes de publicar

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

## 7. F60: chave secreta

### 7.1 Detector em JavaScript publicado

- **C-23** (`codigo`, `pkg/session/web/js-secrets.ts`): o detector é determinístico, sem modelo de linguagem. Ele procura formatos conhecidos no JavaScript servido pelo aplicativo e nos mapas de código-fonte: chaves da AWS, do Google, do GitHub, do Slack e do Stripe, bloco de chave privada e JWT. Há mais uma regra conservadora para campo com nome sensível (`api_key`, `client_secret`, `access_token` e parecidos) que recebe um texto de 8 caracteres ou mais.
- **C-24** (`codigo`, comentário do arquivo): o projeto decidiu **não** fazer detecção por entropia, por gerar falso positivo demais.
- **C-25** (`codigo`): todo valor é mascarado antes de sair do módulo: primeiros 4 e últimos 4 caracteres, mais o tamanho. Valor de até 8 caracteres é mascarado por inteiro. O armazenamento só recebe a versão mascarada (`pkg/session/web/data-collector.ts`).
- **C-26** (`codigo`): os achados são deduplicados pelo valor e limitados a 100 por varredura.

### 7.2 O que falta para o caso do Open

- **C-27** (`codigo`): não há regra para as chaves do Supabase. A busca por `sb_secret` e `service_role` no código do detector não retorna nada. A regra de JWT pega a chave `service_role` antiga, mas sem distingui-la da chave pública, que também é JWT.
- **C-28** (`inferido`): para a F60, o detector precisa de regra própria para `sb_secret_` e precisa decodificar o JWT para ler o papel (`service_role` é falha; `anon` é esperado no navegador).

### 7.3 Conferência dos workflows e das dependências

- **C-29** (`codigo`, `pkg/tool/ci-audit.ts`): a ferramenta de auditoria de integração contínua confere, entre outros itens:
  - gatilho `pull_request_target`;
  - workflow sem bloco `permissions` ou com permissão de escrita;
  - ação de terceiro sem versão fixada por SHA;
  - segredo impresso com `echo` ou `printenv`;
  - envio de artefato em workflow que usa segredos;
  - dependência sem versão fixa e ausência de lockfile;
  - token gravado no `.npmrc`;
  - ausência de Dependabot e de CODEOWNERS.
- **C-30** (`inferido`): a implementação procura texto dentro do arquivo decodificado (`includes`), não interpreta o YAML. Serve como lista de conferência, não como modelo de implementação.

Aplicação (`inferido`): a F60 ("antes de publicar") pode adotar três itens: segredo impresso em workflow, artefato com segredo e token no `.npmrc`. Lockfile e versão fixa interessam à F72.

### 7.4 Máscara nos arquivos de evidência

- **C-31** (`documentado`, issues #201, #202 e #203, abertas em 14/12/2026 por um terceiro): exemplos dentro das skills de teste gravam credenciais, tokens de sessão e chaves privadas em arquivo de saída sem máscara.
- **C-32** (`inferido`): o mesmo risco existe no Open. Os arquivos em `sdd/reports/evidence/` vão para o git, e uma evidência de teste de segurança pode conter um token. A F60 deve cobrir a pasta de evidência, não só o código, e aplicar a máscara de C-25 na geração da evidência.

## 13. O que não foi verificado

- **C-52** (`nao_verificado`): se o aviso da licença MIT do opencode foi preservado no repositório.
- **C-53** (`nao_verificado`): o comportamento em execução. Tudo aqui vem de leitura; nenhum teste do projeto foi rodado.
- **C-54** (`nao_verificado`): os pacotes `packages/vortex`, `packages/hackbrowser` e `packages/brain` além do citado.
- **C-55** (`nao_verificado`): o desenho atual da assinatura do SDD Open (F55 1ª etapa). As perguntas da seção 8.3 dependem dessa conferência.
- **C-56** (`nao_verificado`): a versão Pro, que é fechada.

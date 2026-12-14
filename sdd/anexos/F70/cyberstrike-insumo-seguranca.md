# Insumo CyberStrike para a F70: Limites de gasto que bloqueiam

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

## 10. F70: teto de gasto que bloqueia

- **C-45** (`codigo`, `pkg/replay/governor.ts`): o motor de envio tem quatro controles independentes, todos como máquinas de estado puras, testáveis sem relógio:
  - **teto global por sessão**: 5.000 requisições;
  - **disjuntor por host**: abre depois de 5 falhas seguidas e fica 30 segundos sem enviar;
  - **limite de concorrência que se ajusta**: começa em 2, sobe 1 a cada sucesso até 20 e cai pela metade quando o alvo dá sinal de sobrecarga;
  - **limite de taxa**: 5 requisições por segundo no início.
- **C-46** (`codigo`, `pkg/replay/govern.ts`): todo envio passa por uma única função que aplica teto e disjuntor. O documento `docs/inject-probe-before-after.md` registra o defeito anterior: uma ferramenta chamava a rede direto e gastava as 120 tentativas mesmo com 80% delas bloqueadas.
- **C-47** (`codigo`, `pkg/inspection/escalation-frontier.ts`): o orçamento de hipóteses do agente tem três camadas:
  1. teto de 25 hipóteses aceitas;
  2. teto de 80 chamadas no total, porque um modelo fraco repetia propostas duplicadas que não consumiam o primeiro teto;
  3. depois de 2 avisos de "orçamento esgotado" ignorados, o código cancela a sessão do agente.
- **C-48** (`inferido`): a camada 3 de C-47 é a lição central. Avisar o modelo de que o teto acabou não basta; o corte precisa ser feito pelo código.

Aplicação (`inferido`): a F70 trata do aplicativo do aluno, não do agente, mas o desenho se transfere:

1. **Um único ponto de passagem** para toda operação cara (C-46), como um módulo único para toda chamada de IA.
2. **Contar toda tentativa**, inclusive a recusada (camada 2 de C-47). Robô que insiste depois do bloqueio também gasta.
3. **Bloquear, não avisar** (C-48).
4. **Disjuntor por operação**, que se desliga sozinho e volta depois de um intervalo (C-45). É o "operação cara desligável" da ficha.

## 13. O que não foi verificado

- **C-52** (`nao_verificado`): se o aviso da licença MIT do opencode foi preservado no repositório.
- **C-53** (`nao_verificado`): o comportamento em execução. Tudo aqui vem de leitura; nenhum teste do projeto foi rodado.
- **C-54** (`nao_verificado`): os pacotes `packages/vortex`, `packages/hackbrowser` e `packages/brain` além do citado.
- **C-55** (`nao_verificado`): o desenho atual da assinatura do SDD Open (F55 1ª etapa). As perguntas da seção 8.3 dependem dessa conferência.
- **C-56** (`nao_verificado`): a versão Pro, que é fechada.

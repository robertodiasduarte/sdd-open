# LLM Prompts no DESIGN

## Regra principal

Extrair `LLM Prompts: true|false` do Technical Context do DEFINE.

Se ausente, vazio ou ambíguo: perguntar antes de concluir o DESIGN.

## Rechecagem defensiva

Mesmo com `false`, procurar sinais no Brainstorm, DEFINE, UX Review e escopo técnico:
- system/user prompt;
- arquivos em `prompts/`;
- chamadas a provider/model de LLM;
- RAG, embeddings usados para geração;
- classifier/synthesizer baseado em LLM;
- chatbot/agente;
- geração automática de texto/relatório;
- processo que usa resposta do LLM como entrada de nova chamada.

Se houver sinal material incompatível com `false`, não ignorar.

Perguntar se:
1. o DEFINE deve continuar como `false` porque são falsos positivos;
2. o DESIGN deve registrar divergência e usar `true`;
3. o usuário pretende revisar o DEFINE antes.

## Quando false

- Não criar `## LLM Prompts`.
- Registrar no Revision History somente se houve divergência/resolução relevante.
- Não chamar skill de prompt engineering.

## Quando true

Inserir `## LLM Prompts` imediatamente após `## Code Patterns` e antes de `## Data Flow`, com os nomes de seção,
coluna e campo exatamente como abaixo: são eles que o `design-lint.py` confere quando o DESIGN entra no projeto.

### Inventário

Uma linha por prompt de produção e por ferramenta que a IA do app chama:

| # | Nome | Tipo | Arquivo de destino | Versão | Provedor/Modelo | Origem da entrada | Consumidor da saída | Material de referência | Completeness | Refator de? |
|---|---|---|---|---|---|---|---|---|---|---|

Cobrir:
- todo arquivo planejado sob `**/prompts/**`;
- todo serviço do File Manifest que chama LLM em runtime;
- toda ferramenta que a IA chama.

### Tipo de cada linha

`one-shot`:
- uma chamada principal;
- a resposta não dispara novo ciclo de raciocínio/ação do mesmo processo.

`loop`:
- processo reason → act → observe → adjust;
- o LLM é chamado novamente com base em seu próprio output/observação anterior.

`ferramenta`:
- algo que a IA chama e que muda ou lê dado fora do prompt;
- linha própria, além da linha do prompt que a chama; o nome é o verbo do efeito (`fechar_mes`, `ver_balancete`);
- as colunas só de prompt (Origem da entrada, Consumidor da saída, Material de referência, Completeness, Refator de?)
  ficam `n/a`.

Na dúvida entre `one-shot` e `loop`, `loop`; na dúvida de outro tipo, perguntar.

### Contrato por prompt

Um bloco `#### Prompt N:` por linha `one-shot` ou `loop`, na ordem do inventário, com estes campos (rótulos exatos):
Tom/audiência, Tipo de saída, Fallback aprovado, Autônomo?, Verification interna e Eval mínimo pré-ship. Em `loop`,
também Intenção, Perfil de risco dos efeitos e Ground truth disponível. Depois da tabela, o **Material de referência a
injetar** (cópia literal) e as **Decisões já fechadas** (provedor, modelo e versão somente quando já decididos).

Para cada linha `ferramenta`, um bloco `#### Ferramenta N:`, onde N é o `#` da linha, com: Efeito; Reversível? (`sim`
ou `não`); Alternativa só leitura e Confirmação humana (obrigatórias se não reversível; a confirmação é do código, que
recusa a chamada da IA sem o aceite); Argumentos com efeito externo (cada um como `` `argumento`: validação do código ``,
separados por `;`, ou `nenhum`); Usada por (os `#` das linhas one-shot ou loop que a chamam).

Exemplo preenchido, com um prompt e uma ferramenta:

```markdown
## LLM Prompts

### Inventário

| # | Nome | Tipo | Arquivo de destino | Versão | Provedor/Modelo | Origem da entrada | Consumidor da saída | Material de referência | Completeness | Refator de? |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | resumo do fechamento | one-shot | `src/prompts/v1/resumo.md` | v1 | o que o projeto já usa | o balancete do mês | a tela de fechamento | o plano de contas | 1 resumo por mês | novo |
| 2 | ver_balancete | ferramenta | `src/ferramentas/ver_balancete.py` | v1 | n/a | n/a | n/a | n/a | n/a | n/a |

### Contrato por prompt

#### Prompt 1: resumo do fechamento

| Atributo | Valor |
|---|---|
| **Tom/audiência** | contador da empresa, em português, direto |
| **Tipo de saída** | Markdown com 3 parágrafos curtos |
| **Fallback aprovado** | "balancete incompleto: o resumo não foi gerado" |
| **Autônomo?** | sim, não pode pedir nada de volta |
| **Verification interna** | sim: todo valor citado está no balancete |
| **Eval mínimo pré-ship** | 5 balancetes reais, 5 de 5 sem valor inventado |

**Material de referência a injetar** (cópia literal; não só o ponteiro):
- o plano de contas da empresa

**Decisões já fechadas** (não reabrir na fase Build):
- o formato de saída

#### Ferramenta 2: ver_balancete

| Atributo | Valor |
|---|---|
| **Efeito** | mostra o balancete do mês, sem mudar nada |
| **Reversível?** | sim |
| **Alternativa só leitura** | n/a |
| **Confirmação humana** | n/a |
| **Argumentos com efeito externo** | nenhum |
| **Usada por** | 1 |
```

Não inventar tom, fallback, provedor, modelo ou schema.

Não escrever o prompt final nesta fase. O DESIGN compila o contrato para uso no Build.

## Cross-check

Antes de concluir:
- todo path `prompts/` do manifest aparece no inventário;
- todo runtime LLM conhecido aparece no inventário;
- toda linha do inventário aponta o consumidor da saída e o tipo de saída;
- cada item tem contrato;
- `one-shot`/`loop`/`ferramenta` foi classificado;
- toda `ferramenta` tem o contrato completo.

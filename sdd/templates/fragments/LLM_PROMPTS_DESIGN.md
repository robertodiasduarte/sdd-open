<!--
Fragmento — Seção "LLM Prompts" do DESIGN. Dono único do inventário e do contrato por prompt.

Reusável. A fase Design copia daqui até o fim para o DESIGN quando o DEFINE tem `LLM Prompts: true`,
entre os padrões de código e o fluxo de dados, e troca o que está entre chaves. Com `false`, a seção
não existe. `sdd/bin/design-lint.py` confere as colunas e os campos. A Design não escreve prompt nem
chama skill de prompt: a fase Build faz isso, com o contrato em mãos.
-->

## LLM Prompts

> Inventário dos prompts de produção desta feature: o que o sistema construído manda para um modelo.
> Texto para pessoas (e-mail, manual, aviso na tela) não entra, nem instrução interna do método.

### Roteador: qual é o Tipo de cada linha

| Tipo | Quando | Quem constrói na fase Build |
|---|---|---|
| `one-shot` | chamada única: system prompt, classificador, sintetizador, passe único | a skill de `prompts.builder_skill` |
| `loop` | processo que re-prompta o modelo com base na própria saída anterior: reavaliar até, gerador + avaliador, retry com julgamento | `sdd-loop-builder` primeiro (a LOOP_SPEC); depois um prompt por estágio LLM, pela skill de `prompts.builder_skill` |
| `ferramenta` | função que a IA do app chama (a que grava, fecha, envia ou apaga, e a que só lê): ganha linha própria, com o contrato no bloco `#### Ferramenta N:` | a descrição, a skill de `prompts.builder_skill` (`<tools>`); a validação de cada argumento, em código, com teste |

Sinal decisivo: *o processo re-prompta o modelo com base na própria saída anterior?* Sim, `loop`. Na
dúvida, `loop`. Laço só de código, sem modelo, e orquestração interna do método não entram no inventário.

Ferramenta que a IA chama é outra pergunta: *o modelo pode acionar isto?* Sim, linha
`ferramenta` (a que só lê também: `Reversível?` sim e `nenhum` nos argumentos), além da linha do prompt que a chama. Regra do nome: o nome é o verbo do efeito: `fechar_mes` fecha o mês,
`ver_balancete` só mostra. Nome que diz "gerenciar", "processar" ou "executar" não diz o que a ferramenta
faz e o modelo escolhe pelo nome; renomeie. Numa linha `ferramenta`, as colunas só de prompt (Origem da
entrada, Consumidor da saída, Material de referência, Completeness, Refator de?) ficam `n/a`.

### Inventário

| # | Nome | Tipo | Arquivo de destino | Versão | Provedor/Modelo | Origem da entrada | Consumidor da saída | Material de referência | Completeness | Refator de? |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | {nome} | one-shot | `{caminho do arquivo}` | {v1} | {provedor e modelo} | {de onde vem o dado} | {quem consome a saída} | {schema, regra ou trecho} | {itens contáveis, ou n/a} | {versão anterior, ou novo} |

Em `Tipo=ferramenta`, o arquivo de destino é o do código que implementa a ferramenta, onde ficam também a
validação dos argumentos; a descrição que o modelo lê vai no prompt que a usa (`Usada por`).

Em `Tipo=loop`, o arquivo de destino é `<pasta do processo>/LOOP_SPEC.md`. Cada estágio LLM grava em
`<pasta do processo>/<estágio>.<ext>`, com o nome da coluna `arquivo` da tabela de estágios. Esses
arquivos contam como inventariados e como previstos no File Manifest, derivados da linha.

### Contrato por prompt

Um bloco `#### Prompt N:` por linha `one-shot` ou `loop` do inventário, na mesma ordem. Quanto mais
concreto, melhor o prompt: a skill de prompt não deve inferir nada. A linha `ferramenta` não tem bloco
de prompt: o contrato dela é o bloco `#### Ferramenta N:`, mais adiante.

#### Prompt 1: {nome}

| Atributo | Valor |
|---|---|
| **Tom/audiência** | {do DEFINE ou do UX_REVIEW; não invente} |
| **Tipo de saída** | {JSON, Markdown, texto; derivado do consumidor} |
| **Fallback aprovado** | {o que devolver sem dado suficiente} |
| **Autônomo?** | {sim, não pode pedir nada de volta; ou não, pode pedir} |
| **Verification interna** | {sim, com os pontos; ou não} |
| **Eval mínimo pré-ship** | {comando e amostras; por exemplo, 5 de 5 no contrato} |

Só em `Tipo=loop`, 3 linhas a mais na tabela, porque a `sdd-loop-builder` para sem elas:

| Atributo | Valor |
|---|---|
| **Intenção** | {o que o processo produz, para quem, e o que "pronto" significa de forma verificável} |
| **Perfil de risco dos efeitos** | {locais e reversíveis, locais e irreversíveis, ou externos} |
| **Ground truth disponível** | {onde estão os dados, ou nenhum} |

**Material de referência a injetar** (cópia literal; não só o ponteiro):
- {schema da saída}
- {regra do domínio}

**Decisões já fechadas** (não reabrir na fase Build):
- {provedor e modelo}
- {formato de saída}

### Contrato por ferramenta

Um bloco `#### Ferramenta N:` por linha `ferramenta`, onde N é o `#` da linha no inventário. Copie o molde
abaixo e troque o que está entre chaves; o molde fica dentro de uma cerca de código para o
`design-lint.py` não o ler como contrato já preenchido.

```text
#### Ferramenta {N}: {nome}

| Atributo | Valor |
|---|---|
| **Efeito** | {o que a ferramenta muda, uma frase} |
| **Reversível?** | {sim ou não} |
| **Alternativa só leitura** | {a ferramenta que mostra sem mudar; n/a se Reversível? é sim} |
| **Confirmação humana** | {quem aceita antes de a ação executar e onde o código recusa sem o aceite; n/a se sim} |
| **Argumentos com efeito externo** | {`argumento`: validação do código; outro: validação ; ou nenhum} |
| **Usada por** | {números de linhas one-shot ou loop, separados por vírgula} |
```

- **Efeito** e **Reversível?** são sempre obrigatórios. `Reversível?` é `sim` ou `não`, só isso.
- Com `não`, a **Alternativa só leitura** (a ferramenta que mostra o resultado sem mudar nada) e a
  **Confirmação humana** (quem aceita e onde o código recusa a chamada sem o aceite) também são
  obrigatórias. A confirmação é do código, não do prompt: instrução no texto do prompt não segura a ação.
- Cada argumento que muda algo fora do prompt (número de telefone, valor, destinatário, período) entra em
  **Argumentos com efeito externo**, na forma `` `argumento`: validação ``, separados por `;`, ou
  `nenhum`. A validação é a que o código faz antes de agir, não o que o prompt pede ao modelo.
- **Usada por** lista os números das linhas `one-shot` ou `loop` do inventário que chamam a ferramenta.

### Versionamento

- Prompt que já atendeu ao menos uma requisição real não se edita: refator cria `v{N+1}/`.
- O prompt vivo é o que o código importa, não o de maior número.
- Rollback é mudar uma linha de import.

### Gate do Build por Tipo

- **Antes de gravar**, o texto gerado passa por `bash sdd/bin/prompt-drift-scan.sh --conteudo <caminho>`.
  Num arquivo deste inventário, a saída 2 é o esperado e o arquivo é gravado.
- **`one-shot`:** a skill de `prompts.builder_skill` recebe a linha, o bloco do contrato e o material de
  referência literal; o texto devolvido é gravado no destino no mesmo turno.
- **`ferramenta`:** a skill de `prompts.builder_skill` escreve a descrição da ferramenta a partir do bloco
  `#### Ferramenta N:`; o código ganha a validação de cada argumento; a Build escreve um teste por argumento
  recusado e, para cada ferramenta irreversível, um teste em que a chamada da IA sem a confirmação humana
  não executa. Não há prompt a gravar na linha: a descrição vai no prompt que usa a ferramenta (`Usada por`).
- **`loop`:** `sdd-loop-builder` recebe o contrato e devolve o bloco com a LOOP_SPEC, a tabela de estágios, os
  prompts pendentes e o Verify Gate. Para cada estágio LLM, a skill de `prompts.builder_skill` recebe o bloco da
  linha, a linha do estágio e o contrato dele em PROMPTS PENDENTES. O bloco inteiro e cada prompt são gravados no
  mesmo turno; os estágios de código viram código, nunca prompt.
- **Relatório:** 1 entrada por prompt em `sdd/templates/fragments/LLM_PROMPTS_BUILD_REPORT.md`; em `loop`, 1
  pela LOOP_SPEC e 1 por estágio, marcadas como derivadas da linha.

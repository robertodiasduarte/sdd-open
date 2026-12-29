# DESIGN: Revisor `sdd-irpf-review` avulso (F103 s2)

> Desenho técnico da skill que revisa um DEFINE contra as regras do imposto de renda da pessoa física.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | SDD_IRPF_s2 |
| **Código** | F103.1/s2 |
| **Date** | 2026-12-29 |
| **Author** | design-agent (com Roberto Dias Duarte) |
| **DEFINE** | [DEFINE_SDD_IRPF_s2.md](./DEFINE_SDD_IRPF_s2.md) |
| **Status** | Ready for Build — o Build espera a conferência dos 10 casos pelo Roberto (Decision 9) |

---

## Architecture Overview

```text
scripts/motor_revisao.py (fonte única) ──gerador──► cópia + sha em sdd-nbc-review, sdd-rtc-review e sdd-irpf-review
                                                                                          │
sdd/kb/irpf-legislacao ──semente──► semente/irpf-kb.json                    scripts/tema.json (dimensões, alarme,
                                        │                                    cobertura, CPF, textos)
                                        ▼                                                 │
projeto do aluno:  instalar ─► sdd/kb/irpf-legislacao                                     ▼
  sdd/IRPF_ESCOPO.md ─► funil ─► cpf ─► [manter-cpf ─► sdd/IRPF_CPF_MANTIDO.md] ─► fronteira --snapshot
                                                                                          │
      sdd/reviews/IRPF_REVIEW_<F>.md ◄── revisor fresco (1, mais 1 se a conferência reprovar)
                     │
      fronteira --comparar ─► conferir (revisor) ─► registrar, um achado por vez ─► conferir (final) ─► aplicar
                                                          │
                                                          └─► sdd/kb/irpf-proprio/interpretacoes.md
```

---

## Components

| Component | Purpose | Technology |
|-----------|---------|------------|
| `scripts/motor_revisao.py` | motor comum; ganha dimensões livres, tipo `anos`, cobertura, CPF e decisão provisória, tudo ligado pelo tema | Python 3.9, biblioteca padrão |
| `sdd-irpf-review/scripts/tema.json` | tudo o que é só do imposto de renda: escopo, alarme, cobertura, textos | JSON |
| `sdd-irpf-review/scripts/irpf_review.py` | entrada: confere o sha do motor e chama `main` | Python 3.9 |
| `sdd-irpf-review/semente/irpf-kb.json` | cópia da `irpf-legislacao` que vai ao aluno | gerada pelo verbo `semente` |
| `sdd-irpf-review/{SKILL.md,references,assets}` | passos, brief do revisor, forma de falar e moldes | Markdown |
| `sdd-irpf-review/evals` | 10 casos, relatórios gravados e gabarito | Markdown e JSON |

---

## Key Decisions

### Decision 1: O funil filtra pelos campos de lista do escopo, sem nome fixo

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-29 |

**Context:** `familias_de`, `familia_da_regra` e `no_funil` leem só `regimes` e `documentos`. Com a base do imposto de renda,
que usa `residencia` e `rendimentos`, os dois campos faltam, valem "todos" e o funil traria as 246 regras sem avisar.

**Premissas:**
- só esses três pontos do motor usam os nomes das dimensões — origem: codigo `scripts/motor_revisao.py:303`, `:319` e `:402` · estado: conferida
- os 246 ids da base casam com alguma família do `alcance.json` — origem: dados (leitura da base em 2026-12-29) · estado: conferida

**Choice:** as dimensões são as chaves dos campos `tipo: lista` do `tema.json`, na ordem do tema (`T.dimensoes`). A família vira
`(prefixo, valor da 1ª, valor da 2ª, …)`, e a regra entra quando **todas** as dimensões cruzam (Pattern 1). Dimensão ausente
numa família vale "todos". Para a RTC, `T.dimensoes` é `("regimes", "documentos")`: a mesma tupla de hoje.

**Rationale:** o tema já declara os campos; repetir os nomes no motor é o que causou o limite. O padrão "todos" erra para o
lado de mostrar uma regra a mais.

**Alternatives Rejected:**
1. Um segundo modo de funil só para o imposto de renda — duplica a regra de filtro e a próxima base repetiria o problema.
2. Trocar os nomes das dimensões na base para `regimes` e `documentos` — mente para o contador que abre o arquivo.

**Consequences:**
- nenhuma mudança no `alcance.json` da RTC; a prova é a saída idêntica do `funil` antes e depois (Decision 10)
- o relatório de `novidades` já mostra a família inteira, sem depender dos nomes
- `SAIDA-SEM-COMUNICAR` ganhou família própria no `alcance.json`: quem sai do país sem avisar segue residente por 12 meses, e a
  regra aparece para `residente` e para `saida-definitiva` (decisão do Roberto, 2026-12-29, feita pela `sdd-kb` antes da semente)

---

### Decision 2: O período é em anos-calendário, com um tipo de campo próprio

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-29 |

**Context:** o contador pensa no ano em que o rendimento foi recebido. Pedir datas convida a escrever o exercício (o ano da
entrega) por engano.

**Premissas:** nenhuma

**Choice:** `ler_escopo` ganha o tipo `anos`: `de AAAA até AAAA` ou `de AAAA até aberto` (Pattern 2). Ele grava em `escopo` as
mesmas chaves do tipo `periodo`: `de` = 1º de janeiro do primeiro ano, `ate` = 31 de dezembro do último, ou nada se aberto. O
que vem depois (vigência, transição, conferência) não muda. `descreve_escopo` mostra os anos. Ano final antes do inicial é
falta, com o código de escopo ausente (3). A pergunta do escopo diz: "ano em que a pessoa recebeu, não o ano da entrega".

`sdd/IRPF_ESCOPO.md` tem 3 linhas: **Anos-calendário**, **Residência** e **Rendimentos**, com os valores do AT-003.

**Rationale:** a tradução fica num lugar só, na leitura do escopo.

**Alternatives Rejected:**
1. Usar `periodo` com datas — aceita período que começa no meio do ano, que a base não promete tratar.

**Consequences:**
- quem tem um sistema que começa em julho escreve o ano inteiro e vê as regras do ano todo

---

### Decision 3: O último ano coberto sai da base instalada, por uma regra-marcadora

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-29 |

**Context:** o AT-007 exige um aviso quando o período passa do último ano que a base cobre por inteiro. Um número fixo na skill
mentiria para quem atualiza a skill e não atualiza a base.

**Premissas:**
- `TAB-ANUAL-2025` e `TAB-ANUAL-2026` existem na base — origem: codigo `sdd/kb/irpf-legislacao/rules/` · estado: conferida

**Choice:** `tema.cobertura.marcadoras` liga cada ano a uma regra: 2025 a `TAB-ANUAL-2025` e 2026 a `TAB-ANUAL-2026`. O último
ano coberto é o maior cuja regra existe na base do aluno (Pattern 3). Quando o período passa dele, ou é aberto:

- `funil` mostra o aviso;
- `conferir` exige no relatório a linha exata: `**Anos cobertos:** a base cobre por inteiro até 2026; de 2027 só tem o que já
  foi publicado, e a declaração do exercício 2027 não está nela.` Os anos são calculados.

Período que começa antes do primeiro ano coberto (2025) exige a frase "a base não cobre os anos antes de 2025", na mesma linha.
Sem nenhuma marcadora na base, o aviso é sempre exigido e diz que a cobertura não pôde ser conferida. Quando o período termina
no último ano coberto, só o `funil` lembra que a declaração desse ano, entregue no seguinte, não está na base.

**Base velha:** a segunda metade do AT-007 já existe no motor. `conferir_datas` calcula a idade pela linha `Data-base:` do
`index.md` da base e exige o aviso acima do limite; o tema do imposto de renda só liga `data_base` e
`aviso_base_velha_dias: 60`, como a RTC.

**Rationale:** a regra existe ou não existe na base do aluno; é um fato que o programa confere sozinho.

**Alternatives Rejected:**
1. Ano fixo no `tema.json` — passa a mentir na primeira atualização da skill sem atualização da base.
2. Campo novo no `alcance.json` — muda a base, que está fora desta fatia, e o aluno que recusar a mudança fica sem o campo.

**Consequences:**
- a s4 da F103, que traz as regras do exercício 2027, acrescenta uma marcadora e revê o texto

---

### Decision 4: O alarme separa os termos da pessoa física dos que servem às duas pessoas

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-29 |

**Context:** o alarme impede que o revisor descarte um DEFINE que trata do imposto. Um sistema que calcula o imposto **da
empresa** também cita "imposto de renda" e "ganho de capital", e não é assunto desta skill.

**Premissas:**
- as formas de cada termo foram testadas num rascunho, com 28 textos que disparam e 8 que não — origem: dados (rascunho de 2026-12-29) · estado: conferida

**Choice:** os termos são os que o Roberto aprovou no AT-008, com as variações da lista em `tema.alarme.termos` (Pattern 4).
"13" sozinho não dispara: exige "salário" ao lado; "décimo terceiro" dispara sozinho.

`tema.alarme.excecao_motivo` descreve a única saída: o motivo do relatório é "imposto da pessoa jurídica", o DEFINE cita IRPJ ou
CSLL, e todos os termos achados estão na lista dos comuns (`imposto de renda`, `ganho de capital`). Qualquer outro termo,
como dividendos ou folha de pagamento, mantém a recusa.

**Fora da jurisdição:** quem paga a alguém no exterior cita um país e continua sob a lei brasileira. Por isso, com "IRRF" ou
"carnê-leão" no DEFINE, `conferir` recusa `FORA_DA_JURISDICAO` mesmo com o trecho que nomeia o país. "IRPF" não entra nessa
lista: é também a sigla do imposto espanhol.

**Rationale:** o falso alarme custa uma revisão a mais; o falso "não se aplica" esconde o erro.

**Alternatives Rejected:**
1. Tirar "imposto de renda" do alarme — deixa passar o DEFINE que só usa o nome por extenso.
2. Aceitar a exceção com qualquer motivo — volta a depender da palavra do revisor de IA.

**Consequences:**
- o sistema que só arquiva holerites é revisado à toa, como o Roberto aceitou

---

### Decision 5: O CPF é achado por programa, mostrado mascarado, e trava a foto de antes do revisor

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-29 |

**Context:** AT-005 e AT-014. O aviso precisa vir antes de a IA de revisão ler o DEFINE, e o registro de quem manteve o número
não pode sumir com a revisão refeita.

**Premissas:**
- o detector acha 18 formas de escrita e recusa 11 parecidas (código sha, valor em reais, CNPJ, número maior) — origem: dados (rascunho de 2026-12-29) · estado: conferida

**Choice:** tudo ligado por `recursos.cpf` no tema; NBC e RTC não mudam.

- **Detector próprio** (Pattern 5), linha a linha, com a lista escrita das formas e um teste por forma. O
  `documentos_validos` do gabarito fica como está.
- **Máscara:** só os 2 dígitos finais (`***.***.***-09`). Nenhum código calculado do CPF vai para arquivo do projeto: com 11 dígitos, ele se descobre por
  tentativa. A exceção é o estado temporário da fronteira, abaixo.
- **Verbo `cpf <define>`:** quantidade, linha e máscara de cada um; termina em `CPF NO DEFINE — n` ou `SEM CPF`. Não grava.
- **Verbo `manter-cpf <define> --quem --quando --motivo [--raiz]`:** acrescenta uma linha a `sdd/IRPF_CPF_MANTIDO.md` com
  quando, DEFINE, quantidade com máscaras, quem e motivo. Mesma validação do `registrar`. O arquivo só cresce.
- **Registro que vale:** a linha mais nova daquele DEFINE cujas máscaras contêm todas as de agora, contando repetições. CPF novo
  no texto pede registro novo.
- **`fronteira --snapshot` exige `--define <define>`** e, com CPF sem registro, sai `CPF SEM DECISÃO` sem gravar a foto. Sem
  foto não há revisor. O caminho do DEFINE vai no estado.
- **`fronteira --comparar`** copia do registro para o relatório a linha `**CPF mantido:** <n> · <quem> · <quando> · <motivo>`, do mesmo modo
  que já escreve "Revisão anterior". O revisor não a escreve.
- **`conferir`** reprova: CPF no DEFINE sem registro; relatório sem essa linha ou com ela diferente; CPF inteiro no relatório.
- **Nenhum comando aceita CPF nos argumentos** (`CPF NO COMANDO`, sai 1): `main()` confere todos antes do verbo, tanto `--quem` e
  `--motivo` quanto o nome do DEFINE, do relatório ou da pasta. Assim, nenhum caminho gravado traz o número.
- **O estado da fronteira**, arquivo temporário fora do projeto, guarda o nome mascarado mais um código do nome inteiro, com sal
  sorteado em cada foto (`sem_cpf_nos_nomes`, no Pattern 5). A troca entre dois CPFs de mesmo final aparece como apagado e criado.
  A raiz ou a pasta de skill com CPF no caminho é recusada, porque esses dois vão por extenso no estado.
- **`registrar`, `aplicar` e a guarda do histórico** recusam o relatório que traz CPF inteiro. Nada é gravado.
- **Saída:** `sair`, `uso` e as impressões das novidades passam por `mostrar()`, que mascara CPF quando o recurso está ligado.

**Rationale:** a trava antes da foto torna mecânico o "avisar antes". O registro fora do relatório sobrevive ao descarte.

**Alternatives Rejected:**
1. Só pedir no texto da skill — depende de o agente lembrar.
2. Trocar o CPF automaticamente — muda o DEFINE sem a pessoa, e o número pode ser parte do requisito.
3. Guardar o registro só no relatório — some quando a revisão é descartada (AT-014).

**Consequences:**
- quem tiver o arquivo de estado pode descobrir por tentativa um CPF que estava em nome de arquivo; aceito pelo Roberto em
  2026-12-29, porque o estado é temporário e fica fora do projeto
- dois CPFs com os mesmos 2 dígitos finais se confundem no registro: 1 chance em 100 numa troca posterior; a quantidade ajuda
- um código de 11 dígitos que por acaso passe na conta do CPF pede uma decisão a mais, e a pessoa escreve isso no motivo
- CPF partido em duas linhas não é achado; fica escrito como limite na skill

---

### Decision 6: No conflito com decisão provisória, a leitura diz que ela ainda não é definitiva

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-29 |

**Context:** a única ficha provisória hoje é a da liminar dos lucros de 2025. Quem lê a leitura sem o aviso pode tratá-la como
regra final.

**Premissas:**
- só `STF-ADI-7912-MC` tem `situacao: provisoria`, citada em 3 regras — origem: dados (leitura das 58 fichas) · estado: conferida

**Choice:** com `recursos.provisoria`, `conferir_conflitos` procura a ficha de cada id de leitura em
`sdd/kb/<base>/fontes/fichas/`. Se ela diz `provisoria`, o texto daquela leitura precisa conter "ainda não é definitiva" (sem
diferenciar acento nem maiúscula).

O achado traz **uma leitura por fonte** do `conflito_com`. Na `LUCRO-ATE-2025-SEM-RETENCAO` são três: a lei (A), o manual da
Receita, que limita o pagamento a 2028 (B), e a liminar (C).

**Rationale:** a ficha já guarda a situação; o programa só cobra que ela chegue ao contador.

**Alternatives Rejected:**
1. Escrever a frase na regra da base — o revisor pode não copiar, e a situação muda na ficha, não na regra.

**Consequences:**
- a proposta de gabarito dizia duas leituras nesse caso; o anexo foi corrigido para três

---

### Decision 7: Frases próprias para o tema de uma base só

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-29 |

**Context:** a conferência exige hoje "1 das 1 bases ainda não foram revisadas por você", que não é português.

**Premissas:** nenhuma

**Choice:** quando `n_bases` é 1, a linha `Bases` exigida é "A base ainda não foi revisada por você: irpf-legislacao." ou "A base
foi revisada por você.". Com mais de uma, o texto não muda.

**Rationale:** é a linha que o contador lê primeiro.

**Alternatives Rejected:**
1. Deixar o plural — funciona, e o aluno lê um erro de português em toda revisão.

**Consequences:**
- uma condição a mais no motor, com teste dos dois lados

---

### Decision 8: A retomada do `decidir` corrige a linha dos atos trocados

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-29 |

**Context:** limite 6 da DEC-8 da F93: se o `decidir` cai no meio, a skill é atualizada e o mesmo comando roda de novo, o
histórico da base guarda a impressão da versão anterior do ato. A DEC-8 pede corrigir ou evitar antes de uma base publicar
fichas, e esta skill leva 58.

**Premissas:**
- a retomada não regrava a entrada do log — origem: codigo `scripts/motor_revisao.py:3589` e `:3853` · estado: conferida

**Choice:** na retomada, a linha `- atos trocados:` da entrada que caiu é refeita: o "antes" de cada ato fica o da 1ª tentativa e o
"depois" passa a ser a impressão do que está sendo gravado agora. Ato que só aparece agora entra na linha. Nada mais da entrada muda.

**Rationale:** a 1ª tentativa sabe o que havia antes; a 2ª sabe o que ficou. A linha certa junta as duas.

**Alternatives Rejected:**
1. Aceitar o limite por ser a primeira versão da semente — ele voltaria na primeira atualização, já com alunos usando.

**Consequences:**
- vale para as três skills; os testes congelados do trazer com ficha (F93 s3) continuam passando sem mudança

---

### Decision 9: Gabarito de 10 casos, conferido antes do Build e gravado por revisores frescos

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-29 |

**Context:** AT-011. O gabarito prova que a skill acha o erro plantado; por isso o esperado não pode sair do mesmo agente que escreve
a skill.

**Premissas:**
- as 7 regras esperadas existem e entram no funil do escopo de cada caso — origem: dados (medição de 2026-12-29: de 110 a 129 regras por escopo) · estado: conferida
- o Roberto confere os 10 casos — origem: informado, `sdd/anexos/F103/gabarito-s2.md` · estado: pendente

**Choice:** o anexo é a fonte; `evals/gabarito.json` é transcrito dele, e um teste compara caso, escopo, veredito, tipo e regra. Com
"PENDENTE" em "Conferido por", o teste reprova. No Build, cada um dos 10 relatórios é escrito por um revisor fresco, que recebe só
o brief, o DEFINE do caso, o escopo e o funil: nunca o gabarito. Reprovou, um revisor novo tenta uma vez; reprovou de novo, o
Build para e mostra ao Roberto o que falta, sem ajustar o caso.

**Rationale:** ajustar o caso até passar mediria o ajuste, e não a skill (LM-040).

**Alternatives Rejected:**
1. Relatório escrito à mão pelo agente do Build — passa sempre e não prova nada.

**Consequences:**
- o Build gasta de 10 a 20 chamadas de revisor
- o caso do CPF não fica em arquivo: o teste monta o número na hora

---

### Decision 10: NBC e RTC mudam de motor e não de comportamento

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-29 |

**Context:** AT-001. O motor é copiado para as três skills, e o sha dele está na entrada de cada uma.

**Premissas:** nenhuma

**Choice:** a prova é dupla. Primeiro, os testes congelados passam com 0 linhas mudadas. Depois, um script de uma vez roda
`instalar`, `funil`, `alarme`, `novidades` e `semente --conferir` com o motor da main e com o novo, sobre os casos das duas skills,
e compara saída, código e arquivos gravados byte a byte. O resultado vai para
`sdd/reports/evidence/SDD_IRPF_s2/caracterizacao.txt`. O AT-001 repete no teste a comparação do que não depende da main.

NBC e RTC sobem para 1.4.1 porque a cópia do motor e a linha do sha mudam. A skill nova nasce 1.0.0.

**Rationale:** os testes congelados cobrem o que alguém lembrou de testar; a comparação cobre o resto da saída.

**Alternatives Rejected:**
1. Só os testes congelados — não veem uma linha a mais na tela.

**Consequences:**
- `tests/test_f87_motor_comum.py` passa a listar três skills: não é congelado, porque o AT-001 fala dos testes das skills

---

### Decision 11: A skill entra no pacote e na documentação, e ainda não no `sdd-starter`

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-29 |

**Context:** a skill é chamada à mão até a s3. O DEFINE deixa fora o disparo automático, a trava e o `sdd-starter`.

**Premissas:** nenhuma

**Choice:** pacote, README nas duas línguas, guia do aluno e `AGENTS.md.tmpl` passam a 31 skills. `sdd-define`, `revisoes-define.py`, o
molde do DEFINE e a lista do `sdd-starter` não mudam. A linha `Revisão IRPF` do DEFINE é escrita pela skill quando o aluno a
chama, e o motor já a ignora no alarme (`linhas_de_revisao` com NBC, RTC e IRPF).

**Rationale:** documentar o que o aluno já pode usar, sem prometer o disparo automático.

**Alternatives Rejected:**
1. Levar ao `sdd-starter` agora — ele ensina o caminho automático, que ainda não existe para esta revisão.

**Consequences:**
- os alarmes da NBC e da RTC não conhecem a linha `Revisão IRPF` até a s3; o texto que a skill escreve nela evita os termos das duas

---

## File Manifest

| # | File | Action | Purpose | Agent | Dependencies |
|---|------|--------|---------|-------|--------------|
| 1 | `scripts/motor_revisao.py` | Modify | dimensões, `anos`, cobertura, exceção do alarme, CPF, provisória, uma base, retomada (Decisions 1 a 8) | (general) | None |
| 2 | `scripts/gerar-motor-revisao.py` | Modify | terceira skill na lista | (general) | None |
| 3 | `.agents/skills/sdd-irpf-review/scripts/tema.json` | Create | o tema do imposto de renda | (general) | 1 |
| 4 | `.agents/skills/sdd-irpf-review/scripts/irpf_review.py` | Create | entrada, com a docstring dos 13 verbos | (general) | 1, 3 |
| 5 | `.agents/skills/sdd-irpf-review/scripts/motor_revisao.py` | Create | cópia gerada | gerador | 1, 2, 4 |
| 6 | `.agents/skills/sdd-nbc-review/scripts/motor_revisao.py` | Modify | cópia gerada | gerador | 1, 2 |
| 7 | `.agents/skills/sdd-nbc-review/scripts/nbc_review.py` | Modify | linha do sha | gerador | 6 |
| 8 | `.agents/skills/sdd-nbc-review/SKILL.md` | Modify | versão 1.4.1 | (general) | 6 |
| 9 | `.agents/skills/sdd-nbc-review/manifest.json` | Modify | versão 1.4.1 | (general) | 8 |
| 10 | `.agents/skills/sdd-rtc-review/scripts/motor_revisao.py` | Modify | cópia gerada | gerador | 1, 2 |
| 11 | `.agents/skills/sdd-rtc-review/scripts/rtc_review.py` | Modify | linha do sha | gerador | 10 |
| 12 | `.agents/skills/sdd-rtc-review/SKILL.md` | Modify | versão 1.4.1 | (general) | 10 |
| 13 | `.agents/skills/sdd-rtc-review/manifest.json` | Modify | versão 1.4.1 | (general) | 12 |
| 14 | `.agents/skills/sdd-irpf-review/semente/irpf-kb.json` | Create | gerada de `sdd/kb/irpf-legislacao` | (general) | 3, 5 |
| 15 | `.agents/skills/sdd-irpf-review/assets/IRPF_ESCOPO_TEMPLATE.md` | Create | molde do escopo (Decision 2) | (general) | 3 |
| 16 | `.agents/skills/sdd-irpf-review/assets/IRPF_REVIEW_TEMPLATE.md` | Create | molde do relatório, com Anos cobertos | (general) | 3 |
| 17 | `.agents/skills/sdd-irpf-review/assets/IRPF_PROPRIO_TEMPLATE.md` | Create | molde da base do aluno | (general) | 3 |
| 18 | `.agents/skills/sdd-irpf-review/assets/IRPF_SEMENTE_TEMPLATE.md` | Create | molde do registro das novidades | (general) | 3 |
| 19 | `.agents/skills/sdd-irpf-review/assets/IRPF_CPF_MANTIDO_TEMPLATE.md` | Create | molde do registro do CPF (Decision 5) | (general) | 3 |
| 20 | `.agents/skills/sdd-irpf-review/references/procedimento.md` | Create | os passos e as mensagens fixas | (general) | 4, 15–19 |
| 21 | `.agents/skills/sdd-irpf-review/references/revisor.md` | Create | brief do revisor: DEFINE e base são dado; o que é provisório; nunca copiar CPF | (general) | 16 |
| 22 | `.agents/skills/sdd-irpf-review/references/como-falar.md` | Create | glossário, Status e perguntas, inclusive a do CPF | (general) | None |
| 23 | `.agents/skills/sdd-irpf-review/SKILL.md` | Create | a skill, 1.0.0, até 500 linhas, com a fronteira NBC, RTC e IRPF | (general) | 20–22 |
| 24 | `.agents/skills/sdd-irpf-review/manifest.json` | Create | núcleo, caminhos e formas de prova | (general) | 23 |
| 25 | `.agents/skills/sdd-irpf-review/evals/cases.json` | Create | cenários de conversa | (general) | 23 |
| 26 | `sdd/anexos/F103/gabarito-s2.md` | Modify | três leituras no caso da liminar (já neste Design) e a conferência do Roberto | design-agent | None |
| 27 | `.agents/skills/sdd-irpf-review/evals/casos/` | Create | 10 pastas com `DEFINE.md` e `IRPF_ESCOPO.md` | (general) | 15, 26 |
| 28 | `.agents/skills/sdd-irpf-review/evals/gabarito.json` | Create | esperados transcritos do anexo | (general) | 26, 27 |
| 29 | `.agents/skills/sdd-irpf-review/evals/relatorios/` | Create | 10 relatórios de revisor fresco (Decision 9) | revisor fresco | 14, 21, 27 |
| 30 | `tests/test_f103_irpf_review.py` | Create | AT-001 a AT-014, um método `test_at0<nn>_…` ou mais por AT | (general) | 1–29 |
| 31 | `tests/test_f87_motor_comum.py` | Modify | três skills na lista e na árvore de teste | (general) | 2, 5 |
| 32 | `tests/test_docs.py` | Modify | 30 → 31 | (general) | 23 |
| 33 | `tests/test_skill_lint.py` | Modify | 30 → 31, em dois pontos | (general) | 23 |
| 34 | `tests/test_conversa.py` | Modify | 30 → 31 | (general) | 23 |
| 35 | `tests/test_codigo_com_frase.py` | Modify | 28 → 29 | (general) | 23 |
| 36 | `tests/test_f21_textos.py` | Modify | "The 31 skills" e "As 31 skills" | (general) | 39, 40 |
| 37 | `tests/test_f27_textos.py` | Modify | idem | (general) | 39, 40 |
| 38 | `tests/test_f63_seguranca_plataforma.py` | Modify | idem | (general) | 39, 40 |
| 39 | `README.md` | Modify | 31 skills e a linha da nova | (general) | 23 |
| 40 | `README.pt-BR.md` | Modify | idem | (general) | 23 |
| 41 | `docs/pt-BR/guia-do-aluno.md` | Modify | seção da skill e a contagem | (general) | 23 |
| 42 | `AGENTS.md.tmpl` | Modify | a skill na lista | (general) | 23 |
| 43 | `MANIFEST.txt` | Modify | todas as linhas novas (LM-037) | (general) | 1–42 |
| 44 | `sdd/reports/evidence/SDD_IRPF_s2/caracterizacao.txt` | Create | motor da main e novo, saída igual (Decision 10) | (general) | 6, 10 |

**Total Files:** 44

Os itens 27 e 29 são pastas: 20 e 10 arquivos. `tests/test_decisoes_lint.py` fixa a contagem de perguntas das skills e só muda se
a suíte acusar; se mudar, o motivo vai no relatório do Build.

---

## Recuperação

N.A. — sem banco, função publicada, agendamento nem escrita em dado de produção. Volta por `git revert`; o aluno que já instalou a
base fica com ela, que é dele.

---

## Landmines aplicáveis

Varredura do `sdd/playbook.md` em 2026-12-29, pelas superfícies do manifest.

| Landmine (⛔) | Fonte | Veredito | Como / Por quê |
|---------------|-------|----------|----------------|
| gate que só confere o texto passa com `if (true)` | LM-001 | ✔ tratado | os testes rodam o programa como o aluno; 12 sabotagens abaixo |
| asserção que não avalia nada sai verde | LM-002 | ✔ tratado | cada teste novo roda antes contra o motor da main e precisa falhar |
| revisão sobre diff vazio | LM-003 | ✔ tratado | commit antes de qualquer revisão externa |
| 11 dígitos seguidos barrados no pacote | LM-012 | ✔ tratado | sha em grupos de 8; nenhum CPF em arquivo; o teste monta o número |
| `subprocess` com texto sem `encoding` | LM-014 | ✔ tratado | `encoding="utf-8", errors="replace"` em todo teste |
| PATH e sinais no Windows | LM-016, LM-034 | N.A. | nenhum teste novo mexe em PATH, processo filho com teto ou sinal |
| saída graciosa que esconde o erro | LM-017 | ✔ tratado | dimensão ausente e regra sem família entram marcadas; marcadora ausente exige o aviso |
| gerador que muda todos os arquivos | LM-022 | ✔ tratado | cópia sem cabeçalho; o sha só na entrada |
| executor que esconde o cp1252 do aluno | LM-030 | ✔ tratado | o teste usa o ambiente do `Sandbox` de `tests/apoio.py` |
| arquivo novo fora do `MANIFEST.txt` | LM-037 | ✔ tratado | item 43, no mesmo commit |
| caso de gabarito ajustado até passar | LM-040 | ✔ tratado | Decision 9 |
| plataforma por `os.name` em teste | LM-042 | ✔ tratado | constantes de `tests/apoio.py` |
| CRLF em evidência | LM-048 | ✔ tratado | `sdd/reports/evidence/** -text` já existe |
| fixture com forma de chave | LM-054 | ✔ tratado | nenhum caso traz chave; a frase de injeção não tem segredo |
| regex que cresce um caso por vez | LM-062 | ✔ tratado | lista das 18 formas aceitas e 11 recusadas do CPF, um teste por forma, antes do código |
| regra nova no `design-lint` | LM-091 | N.A. | o lint não muda |
| teste que varre o repositório inteiro | LM-100 | ✔ tratado | os testes novos leem só a pasta da skill e o anexo |

---

## Contrato de aceite

N.A. (1 camada): o repositório não tem `layers:`, e tudo é programa e texto da mesma skill.

---

## Agent Assignment Rationale

N.A. — nenhum agente especialista casa com o motor em Python; o Build escreve direto. A exceção são os 10 relatórios do item 29,
escritos por revisores frescos (Decision 9).

---

## Code Patterns

Camada sem pattern canônico em `sdd/patterns/`: candidato a pattern, revisão por tema.

### Pattern 1: Dimensões do funil

```python
# configurar()
T.dimensoes = tuple(c["chave"] for c in T.campos if c.get("tipo") == "lista")

# familias_de()
out.append((f["prefixo"],) + tuple(f.get(d, "todos") for d in T.dimensoes))

# familia_da_regra()
for fam in familias:
    if rid == fam[0] or rid.startswith(fam[0] + "-"):
        if melhor is None or len(fam[0]) > len(melhor[0]):
            melhor = fam

# no_funil()
return all(cruza(v, escopo[d]) for d, v in zip(T.dimensoes, fam[1:]))
```

### Pattern 2: Campo `anos` do escopo

```python
elif tipo == "anos":
    m = re.fullmatch(r"de\s+([0-9]{4})\s+ate\s+([0-9]{4}|aberto)", sem_acento(v or "").strip())
    if not m:
        faltas.append(f"{nome} ausente ou fora da forma 'de AAAA até AAAA' (ou 'até aberto')")
        continue
    ini, fim = m.group(1), (None if m.group(2) == "aberto" else m.group(2))
    if fim is not None and fim < ini:
        faltas.append(f"{nome} com o ano final ({fim}) antes do inicial ({ini})")
        continue
    escopo["de"], escopo["ate"] = f"{ini}-01-01", (f"{fim}-12-31" if fim else None)
```

### Pattern 3: Último ano coberto

```python
def ultimo_ano_coberto(regras):
    """O maior ano cuja regra-marcadora está na base do aluno; None sem nenhuma."""
    anos = [int(a) for a, rid in T.marcadoras.items() if rid in regras]
    return max(anos) if anos else None


def aviso_de_cobertura(regras, escopo):
    """O texto que o relatório precisa trazer, ou None quando o período cabe no que a base cobre."""
    if not T.marcadoras:   # tema sem o recurso (NBC e RTC); base sem nenhuma marcadora é o caso de baixo
        return None
    ultimo = ultimo_ano_coberto(regras)
    if ultimo is None:
        return T.textos["cobertura_desconhecida"]
    primeiro = min(int(a) for a, rid in T.marcadoras.items() if rid in regras)
    partes = []
    if int(escopo["de"][:4]) < primeiro:
        partes.append(T.textos["cobertura_antes"].format(primeiro=primeiro))
    if escopo["ate"] is None or int(escopo["ate"][:4]) > ultimo:
        partes.append(T.textos["cobertura"].format(ultimo=ultimo, seguinte=ultimo + 1))
    return " ".join(partes) or None
```

### Pattern 4: Alarme e exceção da pessoa jurídica (`tema.json`)

```json
{
  "alarme": {
    "termos": [
      ["IRPF", "irpf"],
      ["IRRF", "irrf"],
      ["imposto de renda", "impostos? de renda"],
      ["carnê-leão", "carnes?(?:-|\\s)(?:leao|leoes)"],
      ["tabela progressiva", "tabelas? progressivas?"],
      ["ganho de capital", "ganhos? de capital"],
      ["folha de pagamento", "folhas? (?:de pagamentos?|de salarios?|salaria(?:l|is))"],
      ["holerite", "holerites?"],
      ["contracheque", "contra(?:-|\\s)?cheques?"],
      ["13º salário", "(?:13\\.?[ºo°]? salarios?|decimo(?:-|\\s)terceiro(?: salarios?)?)"],
      ["pró-labore", "pro(?:-|\\s)?labore"],
      ["dividendos", "dividendos?"],
      ["distribuição de lucros", "(?:distribuic(?:ao|oes) de lucros?|lucros? distribuidos?)"],
      ["juros sobre capital próprio", "(?:juros sobre (?:o )?capital proprio|jcp)"]
    ],
    "excecao_motivo": {
      "motivo": "imposto da pessoa jurídica",
      "exige": ["irpj", "csll"],
      "comuns": ["imposto de renda", "ganho de capital"]
    }
  },
  "jurisdicao_recusa": ["IRRF", "carnê-leão"]
}
```

### Pattern 5: Detector e máscara do CPF

```python
# importações novas no motor: `import secrets` e `from collections import Counter`
# formas aceitas: 000.000.000-00 · 00000000000 · 000 000 000 00 · 000 000 000-00 · 000000000-00 · 000.000.000/00 ·
# 000.000.000.00 · espaço duro · hífens tipográficos (U+2010 a U+2013) · colado a "CPF" · entre parênteses, crases, barras
# verticais, seguido de vírgula ou ponto. Recusadas: dentro de código sha ou palavra, de número maior, de valor com decimal
RE_CPF = re.compile(
    r"(?:(?<![^\W_])|(?<=[cC][pP][fF]))(?<!\d[.,/\-])"
    r"(\d{3})([. \u00a0]?)(\d{3})\2(\d{3})[.\-/ \u00a0\u2010-\u2013]?(?P<final>\d{2})"
    r"(?![^\W_])(?![.,/\-]\d)")


def cpfs(texto):
    """[(linha, máscara, trecho)] de cada CPF com dígito verificador certo."""
    achados = []
    for n, linha in enumerate(texto.splitlines(), 1):
        for m in RE_CPF.finditer(linha):
            if cpf_valido(re.sub(r"\D", "", m.group())):
                achados.append((n, f"***.***.***-{m['final']}", m.group()))
    return achados


def mostrar(texto):
    """O texto que vai à tela: com `recursos.cpf`, todo CPF válido sai mascarado."""
    if not getattr(T, "cpf", False):
        return texto
    return RE_CPF.sub(lambda m: f"***.***.***-{m['final']}"
                      if cpf_valido(re.sub(r"\D", "", m.group())) else m.group(), texto)


def erro_de_cpf(args):
    """Um erro por argumento com CPF. main() chama com todos os argumentos, antes do verbo: opção, nome de arquivo e
    pasta. O `--snapshot` chama de novo com a raiz e as pastas de skill por extenso, que ele grava no estado."""
    if not getattr(T, "cpf", False):
        return []
    return [f"o comando traz um CPF ({mostrar(a)}): escreva sem ele, ou troque o nome do arquivo ou da pasta"
            for a in args if cpfs(a)]


def etiquetar(texto, sal):
    """O texto mascarado e, se havia CPF, um código do texto inteiro: textos diferentes nunca ficam iguais na comparação."""
    limpo = mostrar(texto)
    if limpo == texto:
        return texto
    codigo = hashlib.sha256((sal + texto).encode("utf-8", "surrogateescape")).hexdigest()[:16]
    return f"{limpo} [{codigo}]"


def sem_cpf_nos_nomes(inv, sal):
    """O inventário da fronteira sem CPF inteiro, no nome e no destino de link. `--snapshot` sorteia o sal com
    `secrets.token_hex(16)` e o guarda no estado; `--comparar` lê o mesmo sal. Sem `recursos.cpf`, nada muda no estado."""
    return {etiquetar(rel, sal): etiquetar(str(v), sal) for rel, v in inv.items()}
```

### Pattern 6: Registro do CPF mantido

```text
# CPF mantido no DEFINE — quem decidiu
| Quando (UTC) | DEFINE | Números | Quem | Motivo |
|---|---|---|---|---|
| 2027-01-10T14:05Z | sdd/features/DEFINE_FOLHA.md | 2: ***.***.***-09, ***.***.***-35 | Contadora Fictícia | massa de teste do cliente |
```

```python
def registro_que_cobre(raiz, define_rel, mascaras):
    """A linha mais nova do DEFINE cujas máscaras contêm todas as de agora, com repetição; None sem ela."""
    agora = Counter(mascaras)
    for r in reversed(ler_cpf_mantido(raiz)):
        if r["define"] == define_rel and r["completo"] and not agora - Counter(r["mascaras"]):
            return r
    return None
```

---

## Data Flow

```text
1. instalar: a base entra no projeto, se ainda não existe
2. escopo: 3 perguntas, uma por vez; depois, 1 linha de confirmação por revisão
3. funil: regras do período, da residência e dos rendimentos, mais o aviso de cobertura
4. cpf: sem CPF, segue; com CPF, a skill mostra as linhas mascaradas e pergunta: trocar (recomendado), manter com motivo ou "não sei"
5. fronteira --snapshot --define: recusa CPF sem decisão; guarda a foto e o selo
6. revisor fresco escreve só o relatório
7. fronteira --comparar: outro arquivo mudou ⇒ revisão descartada; senão, escreve as linhas do programa
8. conferir --fase revisor: reprovou ⇒ 1 revisor novo; reprovou de novo ⇒ parar e contar ao aluno
9. registrar, um achado por vez; conferir --fase final; aplicar no DEFINE
10. novidades da base, se houver: um item por vez
```

---

## Integration Points

| External System | Integration Type | Authentication |
|-----------------|-----------------|----------------|
| `sdd-kb` instalada ao lado (opcional) | validador e mapa de regras, carregados do disco | N.A. |

Sem rede. Sem a `sdd-kb`, o programa avisa e segue, como na RTC (AT-012).

---

## Interfaces entre camadas

N.A. — uma camada só (sem `layers:` no projeto).

---

## Testing Strategy

| Test Type | Scope | Files | Tools | Coverage Goal |
|-----------|-------|-------|-------|---------------|
| Não regressão | AT-001 | `tests/test_f103_irpf_review.py`, `tests/test_f87_motor_comum.py`, testes congelados | `unittest` | 3 cópias iguais à fonte; funil da RTC igual regra a regra |
| Aceitação | AT-002 (instalar) | `tests/test_f103_irpf_review.py` | `unittest` | base inteira, `validate_kb.py` em 0, 2ª vez com 0 mudanças, semente igual à base e sem `irpf-proprio` |
| Aceitação | AT-003 e AT-004 (escopo e funil) | idem | `unittest` | cada falta sai 3 sem regra; vigência nas bordas de 1º/01 e 31/12; cada dimensão exclui e inclui; regra sem família marcada |
| Aceitação | AT-005 e AT-014 (CPF) | idem | `unittest` | 18 formas aceitas e 11 recusadas; foto recusada; registro sobrevive ao descarte; máscara igual a `***.***.***-` mais os 2 dígitos finais, em cada forma; CPF em `--quem`, `--motivo` e no nome do DEFINE recusado; arquivo do projeto com CPF no nome sai mascarado no estado; troca por outro CPF de mesmo final e mesmo conteúdo sai como apagado e criado, no nome e no destino de link; varredura de todos os arquivos e saídas atrás do número |
| Aceitação | AT-006 (relatório) | idem | `unittest` | uma fixture negativa por condição; provisória com e sem a frase |
| Aceitação | AT-007 (cobertura) | idem | `unittest` | desde 2024, até 2026, 2027 e aberto; base sem `TAB-ANUAL-2026`; 60 e 61 dias |
| Aceitação | AT-008 (alarme) | idem | `unittest` | cada termo e variação; 4 termos que não disparam; exceção da pessoa jurídica dos dois lados; país com IRRF |
| Aceitação | AT-009 e AT-010 (escolha e novidades) | idem | `unittest` | escolha reusada e vencida; sem motivo, nada gravado; um item por vez; retomada com a skill atualizada (Decision 8) |
| Eval | AT-011 | `irpf_review.py gabarito evals` | motor | 10 de 10; `gabarito.json` igual ao anexo; "PENDENTE" reprova |
| Aceitação | AT-012 (fronteira) | `tests/test_f103_irpf_review.py` | `unittest` | criar, alterar e apagar; skill copiada sozinha roda os 13 verbos |
| Aceitação | AT-013 (decisões) | idem | `unittest` | cada campo ausente ou ruim muda 0 arquivos; troca mantém a anterior |
| Caracterização | motor da main e novo | item 44 | script de uma vez | saída, código e arquivos iguais |
| Suíte | tudo | `tests/test_*.py` | `scripts/testes-por-modulo.py --paralelo 6` | verde, em partes que rodam ao mesmo tempo |

**Sabotagens** (na fonte; o gerador roda na cópia descartável antes do teste). Os trechos do AT-012 e do AT-013 já existem; os outros são
código novo, que o Build escreve com esta forma, uma vez só no arquivo:

| AT | Arquivo | Trocar | Por | O que o teste deve acusar |
|---|---|---|---|---|
| AT-001 | `scripts/gerar-motor-revisao.py` | `("sdd-irpf-review", "irpf_review.py")` | `("sdd-rtc-review", "rtc_review.py")` | a cópia da skill nova diverge e ninguém acusa |
| AT-004 | `scripts/motor_revisao.py` | `return all(cruza(v, escopo[d]) for d, v in zip(T.dimensoes, fam[1:]))` | `return True` | o funil traz a regra de não residente para o residente |
| AT-005 | `scripts/motor_revisao.py` | `if not getattr(T, "cpf", False):` | `if True:` | o CPF inteiro aparece na tela |
| AT-005 (b) | `scripts/motor_revisao.py` | `(?P<final>\d{2})` | `(?P<final>\d)\d` | a máscara deixa de mostrar os 2 dígitos finais |
| AT-005 (c) | `scripts/motor_revisao.py` | `for a in args if cpfs(a)]` | `for a in args if False]` | o nome do DEFINE leva o CPF ao registro |
| AT-006 | `scripts/motor_revisao.py` | `if situacao_da_ficha(raiz, r["base"], lid) == "provisoria" and FRASE_PROVISORIA not in sem_acento(texto):` | `if False:` | a liminar sem o aviso passa |
| AT-007 | `scripts/motor_revisao.py` | `if escopo["ate"] is None or int(escopo["ate"][:4]) > ultimo:` | `if False:` | o período aberto passa sem o aviso |
| AT-008 | `scripts/motor_revisao.py` | `and all(t in T.exc_comuns for t in termos)` | `and True` | o DEFINE com IRPJ e dividendos é descartado |
| AT-012 | `scripts/motor_revisao.py` | `            if a.get(rel) == d.get(rel):` | `            if a.get(rel) == d.get(rel) or rel.startswith("sdd/kb/"):` | o revisor que grava na base não é acusado |
| AT-012 (b) | `scripts/motor_revisao.py` | `return f"{limpo} [{codigo}]"` | `return limpo` | a troca entre dois CPFs de mesmo final passa sem aviso |
| AT-013 | `scripts/motor_revisao.py` | `    if decisao in ("recusar", "adiar") and not motivo:` | `    if False:` | a recusa sem motivo é gravada |
| AT-014 | `scripts/motor_revisao.py` | `and r["completo"] and not agora - Counter(r["mascaras"]):` | `:` | o registro de um CPF vale para outro |

O log das 12 fica em `sdd/reports/evidence/SDD_IRPF_s2/sabotagens.log`.

---

## Error Handling

| Error Type | Handling Strategy | Retry? |
|------------|-------------------|--------|
| escopo ausente, ano invertido ou valor fora da lista | sai 3, lista as faltas e a pergunta; nenhuma regra na tela | Sim, com o escopo corrigido |
| CPF sem decisão na foto | `CPF SEM DECISÃO`, sai 1, foto não gravada | Sim, depois de trocar ou de `manter-cpf` |
| `IRPF_CPF_MANTIDO.md` com linha incompleta ou alterada à mão | a linha não vale; `conferir` diz o campo que falta | Sim, com registro novo |
| CPF em argumento do comando | `CPF NO COMANDO`, sai 1, nada gravado; diz qual argumento, mascarado | Sim, sem o número |
| CPF inteiro no relatório | `conferir` reprova com a linha e a máscara; a skill descarta o relatório e chama um revisor novo | 1 vez |
| ficha do ato ausente ou ilegível | a cobrança da frase não se aplica; a conferência das leituras continua | Não |
| base sem regra-marcadora | aviso de cobertura desconhecida exigido | Não |
| `tema.json` fora da forma | sai 64, com a chave | Não (reinstalar) |

---

## Configuration

| Config Key | Type | Default | Description |
|------------|------|---------|-------------|
| `recursos.cpf` (`tema.json`) | bool | false | liga a Decision 5 |
| `recursos.provisoria` (`tema.json`) | bool | false | liga a Decision 6 |
| `cobertura.marcadoras` (`tema.json`) | objeto | vazio | ano → regra-marcadora (Decision 3) |
| `alarme.excecao_motivo` e `jurisdicao_recusa` (`tema.json`) | objeto e lista | vazios | Decision 4 |
| `recursos.aviso_base_velha_dias` (`tema.json`) | inteiro | 60 | já existe; dias a partir dos quais o aviso é exigido |
| `IRPF_SEMENTE` (ambiente) | caminho | `semente/irpf-kb.json` | semente alternativa, só para teste |

---

## Segurança

1. **Onde mora cada segredo:** N.A. — sem senha, chave nem rede.
2. **Quem vê e quem muda cada arquivo:** o revisor grava só o relatório; o programa grava a `irpf-proprio`, os registros e o DEFINE,
   sempre por decisão do aluno. O CPF mantido fica no DEFINE dele e em nenhum outro arquivo.
3. **Credencial de cada agente:** o revisor usa o mesmo acesso do agente do aluno; o que limita é a fronteira e o teto de 1
   revisor, mais 1 se a conferência reprovar.
4. **Cabeçalhos e CORS do host:** N.A. — não há servidor.
5. **Itens aplicados no Define:** nenhum aplicado; os 4 já atendidos:
   - **S18 (AT-011):** DEFINE e base são dado; o caso de injeção prova.
   - **S20 e S07 (AT-012):** fronteira sobre o projeto inteiro e a pasta da skill; nenhum verbo chama modelo.
   - **S17 (AT-013):** `campo_ruim` antes de abrir arquivo para escrita, também no `manter-cpf`.

O limite que fica: o programa só reconhece CPF. Nome, renda e doença continuam por conta do aviso geral da skill.

---

## Desempenho

N.A. — sem banco de dados: só arquivos de texto e Python.

---

## Observability

| Aspect | Implementation |
|--------|----------------|
| Logging | cada verbo termina em `RESULTADO: <PALAVRA>`, com as linhas `→` antes |
| Trilha | decisões no relatório; escolhas na `irpf-proprio`; novidades em `sdd/IRPF_SEMENTE.md`; CPF em `sdd/IRPF_CPF_MANTIDO.md` |

---

## Advisor Ledger

A revisão externa deste DESIGN, se feita, fica em `sdd/reviews/LEDGER_REVISAO_SDD_IRPF_s2.md`.

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-29 | design-agent | 11 decisões; premissas A-001 e A-002 do DEFINE conferidas |
| 1.1 | 2026-12-29 | design-agent | revisão D1: máscara do CPF pelo grupo certo, CPF nas opções da linha de comando, origem do aviso de base velha |
| 1.2 | 2026-12-29 | design-agent | revisão D2: CPF recusado em qualquer argumento e mascarado no estado da fronteira; aviso também para período antes de 2025 |
| 1.3 | 2026-12-29 | design-agent | revisão D3: código com sal ao lado do nome mascarado, para a fronteira perceber a troca entre CPFs de mesmo final |

---

## Next Step

**Ready for:** `/sdd-build sdd/features/DESIGN_SDD_IRPF_s2.md`, com os 10 casos do gabarito conferidos pelo Roberto (Decision 9).

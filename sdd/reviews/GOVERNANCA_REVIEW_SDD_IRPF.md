# GOVERNANÇA: SDD_IRPF

CONTAMINAÇÃO: sim — além dos 5 campos, o ambiente anexou como contexto de fundo mensagens do usuário à sessão que conduz o Define, a memória automática do projeto e o estado do git; a revisão abaixo foi feita pelo arquivo do DEFINE, com conferência na base que ele descreve.

| Feature | Data | Padrão do projeto | DEFINE |
|---|---|---|---|
| SDD_IRPF | 2026-12-28 | uso = clientes também · multi_cnpj = não · IA grava sozinha = não · guarda = outro prazo — enquanto o repositório existir | sdd/features/DEFINE_SDD_IRPF.md |

Usando o padrão do projeto: uso = clientes também, multi_cnpj = não, IA grava sozinha = não, responsável técnico = Roberto Dias Duarte — sem CRC: o SDD Open não faz escrituração, guarda = outro prazo — enquanto o repositório existir (histórico do git, tags e anexos das Releases).

**Gatilhos encontrados:** tributo / imposto — a base traz o imposto de renda da pessoa física e a retenção, que o contador vai usar para especificar sistemas (linhas 3, 21, 31, 40–46) · valor / dinheiro — 13 casos numéricos conferidos ao centavo e o exemplo do preço condicionado (linhas 46 e 56, AT-007) · folha — a retenção sobre o rendimento do trabalho (linhas 3, 43 e 89) · dado pessoal / CPF / CNPJ — a base não pode levar dado real nem CPF ou CNPJ válido (linhas 44, 58 e 144, AT-004)

**Cobertura:** 20 itens: 1 já cobertos · 2 lacunas · 17 N.A. · 0 na 2ª camada

## Lacunas

### G04 — Trilha de auditoria do negócio · severidade alta

**O que muda no app:** a conferência que libera a publicação deixa de ser só uma data: cada assunto provisório tem o seu registro, com quem conferiu, quando, em qual fonte e o que achou, e o gate recusa registro incompleto, com data futura ou ausente.

**Por quê:** o AT-010 é a trava que decide se a base pode ser publicada, e o gate só lê a data registrada (linha 141). Como está escrito, basta trocar a data no `index.md` para ele aprovar: não se pede quem conferiu, onde, nem o resultado. Uma data só para três assuntos (a liminar dos lucros de 2025, a medida provisória das apostas e as instruções da Receita) também aprova quem conferiu um e esqueceu os outros. O AT não diz o que acontece sem data ou com data futura, e uma data futura nunca passa de 7 dias. Daqui a cinco anos, a pergunta do perito será "no dia da publicação, o que vocês sabiam sobre a liminar, e quem olhou?". O git mostra quem trocou a data, mas não o que a pessoa viu. As outras decisões desta fatia já guardam o motivo: a restrição do alcance (AT-003), o conflito entre fontes (AT-008) e a classificação de cada ato por pessoa (AT-009). Falta só esta. **Base legal:** o catálogo não aponta base legal para este item — o fundamento técnico vale por si.

**Requisito (EARS):** **If** a base vai ser publicada e algum assunto provisório listado no `index.md` não tem registro próprio de conferência com data (real, não futura e de até 7 dias), quem conferiu (pessoa), a fonte consultada e o resultado ("sem mudança" ou o que mudou), **then** the system **shall** reprovar no gate, citando o assunto e o que falta. Cada conferência nova também entra no fim do `log.md`, sem apagar a anterior.

**Como provar:** `prova_manual` adaptado: 1) registre a conferência dos assuntos provisórios no `index.md`, com data, pessoa, fonte e resultado, e rode o `kb-frescor.py` com 7 dias: passa; 2) numa cópia de teste, apague só o resultado de um assunto: reprova, citando o assunto e o campo; 3) repita apagando a pessoa, a fonte e a data, e depois com data de amanhã e com data de 8 dias atrás: reprova nas cinco vezes; 4) apague o registro inteiro de um assunto e deixe os outros em dia: reprova, citando o que falta; 5) confira que o `log.md` ganhou uma entrada nova com o que foi visto e que as anteriores ficaram idênticas. O `prova_script` do catálogo é SQL contra uma tabela de trilha e não se adapta: o DEFINE não tem banco de dados (linhas 154 e 160). Os passos 1 a 4 cabem como fixtures de data fixa em `tests/test_f103_irpf_base.py`, que o `cmd` do Verify Gate já roda; o passo 5 fica no roteiro. Limite desta prova: o gate vê que o registro está completo, não que a pessoa de fato abriu a fonte.

**Decisão:** aplicar — Roberto Dias Duarte, 2026-12-28

### G09 — Aritmética exata · severidade alta

**O que muda no app:** a base passa a dizer como o valor calculado vai ao centavo (arredonda ou corta, e em qual passo) e em qual quota fica o centavo que sobra na divisão do saldo; o que a norma lida não disser aparece no índice como ponto sem resposta.

**Por quê:** o DEFINE promete resultado "ao centavo" (linha 56, AT-007), mas nenhum requisito manda escrever a regra que leva a esse centavo. Conferi na base: refiz os 13 casos oficiais arredondando e depois cortando a terceira casa, e os 13 passam dos dois jeitos. O AT-007, portanto, não distingue um sistema do outro. Com a tabela mensal da base, uma base de cálculo de R$ 5.350,50 dá R$ 562,66 arredondando e R$ 562,65 cortando. Nas quotas, a regra fala em partes iguais e não diz onde fica a sobra: R$ 1.000,00 em 3 quotas de R$ 333,33 somam R$ 999,99. O contador que especificar pela base terá de escolher sozinho, sem saber que escolheu. Além disso, os valores estão gravados como número comum nos arquivos de tabela, que muitos programas leem como ponto flutuante; o teste atual já lê em decimal exato, mas o DEFINE não exige isso. **Base legal:** o catálogo não aponta base legal para este item — o fundamento técnico vale por si.

**Requisito (EARS):** **If** a base não traz, com a fonte lida, como o valor calculado vai ao centavo e para onde vai o centavo residual das quotas, nem lista o ponto que faltar em "Pontos que as normas lidas não resolvem" do `index.md`, dizendo o que a base adota, **then** the system **shall** reprovar na conferência da base. **If** a conta de um caso é feita em ponto flutuante ou com critério de centavo diferente do escrito, **then** o teste **shall** reprovar.

**Como provar:** `prova_manual` adaptado: 1) procure na base a regra do centavo e a do centavo residual das quotas: cada uma está numa regra com fonte ou no índice como ponto sem resposta, com o que a base adota; 2) divida R$ 1.000,00 em 3 quotas pelo que está escrito: as partes somam R$ 1.000,00 e a sobra cai na quota indicada; 3) calcule o imposto da tabela mensal sobre a base de R$ 5.350,50: o resultado é o do critério escrito, e o outro critério reprova no teste; 4) numa cópia de teste, apague a regra do centavo e a menção no índice: a conferência reprova; 5) confira que o teste lê as tabelas e os casos em decimal exato, nunca em ponto flutuante. O `prova_script` do catálogo lê as colunas de um banco Postgres e não se adapta: o DEFINE não tem banco de dados (linhas 154 e 160). Os passos 2 a 5 cabem em `tests/test_f103_irpf_base.py`, que o `cmd` do Verify Gate já roda; o caso do passo 3 é fictício e fica no teste, fora dos 13 casos oficiais.

**Decisão:** aplicar — Roberto Dias Duarte, 2026-12-28; sem fonte oficial, a base arredonda e põe a sobra na primeira quota

## Já coberto

| Item | Onde no DEFINE (linha ou AT) |
|---|---|
| G11 — Regra com vigência e memória de cálculo | AT-001 exige `validate_kb.py` com exit 0, e o validador reprova regra sem data de início, tabelas que se sobrepõem e caso com data fora da vigência da regra (testes negativos em `tests/test_sdd_kb_normativo.py`, que roda na suíte completa, linha 121); AT-006 fixa a vigência do exercício 2026 no ano-calendário 2025; AT-007 recalcula fatos de 2025 e 2026 com a tabela da data. A memória de cálculo por cliente não se aplica: a base não grava resultado de ninguém |

## N.A.

| Item | Motivo |
|---|---|
| G01 — Lançamento que não se apaga | A feature não grava lançamento: publica regras, tabelas e casos em arquivos de texto |
| G02 — Partidas dobradas no banco | Não há lançamento nem banco de dados (linhas 154 e 160) |
| G03 — Fechamento de período | Não há competência contábil a fechar; o ano-calendário é a vigência da regra, tratada no AT-006 |
| G05 — Log forense de segurança | Não há login, sistema no ar, exportação nem leitura de dado sensível (linha 159) |
| G06 — Prova de que o log não foi editado | Não há log em banco que um administrador edite; a base e o `log.md` ficam no histórico público do git, nas tags e nas Releases (padrão do projeto) |
| G07 — Segregação de funções | Não há lançamento a aprovar nem alçada; a base sai `PENDENTE DE REVISÃO` de propósito, e quem a revisa é o contador que a recebe (linha 130) |
| G08 — Documento-fonte imutável | Não há lançamento ligado a documento de origem. O análogo é o catálogo com origem, data de captura e SHA-256 (linha 143); como os textos baixados ficam fora do git (linha 144), o hash só serve a quem guardar o arquivo |
| G10 — Importação idempotente | Não há importação de extrato nem de nota; a contagem fechada de 242 regras (AT-001) e o prefixo único (AT-003) já acusam duplicata |
| G12 — Conciliação com totais de controle | Não há lote nem conciliação financeira |
| G13 — Isolamento entre clientes | N.A. por porte: multi_cnpj = não; além disso, não há banco com dados de empresas |
| G14 — Retenção × proteção de dados | Nenhum dado pessoal de contribuinte fica guardado: os exemplos são fictícios e o AT-004 recusa CPF e CNPJ válidos |
| G15 — Backup com restauração testada | Não há banco de dados; a base vive no git do produto, com cópia no remoto público e nas Releases |
| G16 — Certificado digital e segredos | A feature não usa certificado nem segredo: só arquivos de texto e testes sem rede (linha 141) |
| G17 — IA sugere, humano confirma | N.A. por porte: IA grava sozinha = não; nenhum prompt nem chamada de modelo nesta fatia (linha 155), e quem classifica cada ato é uma pessoa (linha 96, AT-009) |
| G18 — Registro da decisão da IA | N.A. por porte: IA grava sozinha = não; não há sugestão de lançamento por IA |
| G19 — Taxa de correção | N.A. por porte: IA grava sozinha = não; não há sugestão de IA a medir |
| G20 — Responsabilidade técnica | N.A. por porte: IA grava sozinha = não; não há fechamento de período, e o `PENDENTE DE REVISÃO` (AT-005) mostra que nenhum contador respondeu ainda pelo conteúdo |

## 2ª camada

| Item | Por que ficou para depois |
|---|---|
| — | nenhum item nesta feature |

## Riscos aceitos

| Item | Quem | Quando | Por quê |
|---|---|---|---|
| — | — | — | nenhum: as 2 lacunas foram aplicadas |

## Aplicado no DEFINE

- G04 → AT-010 reescrito (antes: uma data só para todos os assuntos; agora: um registro por assunto) e Goals
- G09 → AT-012, novo, e Goals
- `prova_script`: nenhum gravado, porque a feature não tem banco; as provas entram em `tests/test_f103_irpf_base.py` no Build

---

> A skill recomenda; o profissional decide e responde.
>
> No Build, o passo *Aplicar a migration* da `sdd-build` prova por leitura (`information_schema`,
> `pg_policies`, `pg_trigger`) que o SQL criou o que estes itens exigem: os itens com `prova pós-build = sim`
> no catálogo têm o que conferir no banco depois de aplicada a migration.

# GOVERNANÇA: KB_DEGRAU_DECISAO_JUDICIAL_s3

CONTAMINAÇÃO: sim — o ambiente anexou aos 5 campos duas falas do usuário à sessão que despachou (o pedido de conduzir a s3 até a publicação e a pergunta sobre a release), a memória automática do projeto e o estado do git; nada disso entrou nos vereditos, que saem do DEFINE, do catálogo e da leitura do motor citado no DEFINE.

| Feature | Data | Padrão do projeto | DEFINE |
|---|---|---|---|
| KB_DEGRAU_DECISAO_JUDICIAL_s3 | 2026-12-28 | uso = clientes também · multi_cnpj = não · IA grava sozinha = não · guarda = outro prazo (enquanto o repositório existir) | sdd/features/DEFINE_KB_DEGRAU_DECISAO_JUDICIAL_s3.md |

Usando o padrão do projeto: uso = clientes também, multi_cnpj = não, IA grava sozinha = não, responsável técnico = Roberto Dias Duarte (sem CRC: o SDD Open não faz escrituração), guarda = enquanto o repositório existir.

**Gatilhos encontrados:** tributo, pelo sentido (as bases RTC e do IRPF em Out of Scope; solução vinculada e decisão que suspende a regra no AT-003; o contador como usuário em Target Users) · dado pessoal, pelo sentido (a restrição "sem nome de parte, sequência de 11 dígitos" em Constraints). A feature não grava lançamento, saldo, nota nem folha: ela muda a base de regras em que o contador se apoia.

**Cobertura:** 20 itens: 1 já cobertos · 1 lacunas · 17 N.A. · 1 na 2ª camada

## Lacunas

### G04 — Trilha de auditoria do negócio · severidade alta

**O que muda no app:** toda ficha ou linha do catálogo que o `trazer` trocar na base do aluno deixa registrado o que havia antes e o que ficou depois, com quem decidiu e quando; se o aluno tinha editado, o texto que saiu também fica guardado, da ficha e da linha.

**Por quê:** a ficha diz se o ato obriga, se é provisório ou se foi superado, e é dela que vem a força da regra. Anos depois, quem confere um trabalho precisa saber em que situação o ato estava na base naquele dia. O DEFINE registra parte disso: o AT-002 cita os arquivos gravados no log e o AT-007 grava 1 linha no registro e guarda o texto da ficha editada. Faltam duas coisas. No AT-005, a ficha e a linha do catálogo de um ato que já estava na base são trocadas junto com a regra, e nenhum AT pede o antes e o depois delas; hoje a linha `- antes:` do log, em `scripts/motor_revisao.py`, só traz o SHA-256 das regras. No AT-007, só o texto da ficha editada é guardado; como o ato é o par ficha e linha, a linha do catálogo que o aluno editou pode ser trocada sem cópia. **Base legal:** o catálogo não aponta base legal para este item — o fundamento técnico vale por si.

**Requisito (EARS):** **If** o `trazer` de uma regra ou de um ato for trocar uma ficha ou uma linha do catálogo que já existe na base do aluno e não puder registrar o id do ato, o SHA-256 de antes e o de depois do que mudou, quem decidiu e quando, e também o texto que saiu quando o aluno o tinha editado, **then** the system **shall** recusar a troca, dizer o motivo e gravar 0 arquivos na base.

**Como provar:**

`prova_manual`:

1. Numa base de teste com um ato não editado, traga uma regra cuja semente mudou a ficha e a linha do catálogo desse ato. O registro ou o log mostra o id do ato, o SHA-256 de antes e o de depois da ficha e da linha, quem decidiu e quando (UTC).
2. Compare o SHA-256 de antes com o histórico da semente (AT-011). Ele corresponde a uma versão já publicada.
3. Edite à mão a ficha e a linha do catálogo de outro ato e mande trazer o item desse ato. Os dois textos que saíram estão guardados no registro, iguais aos editados.
4. Tire a permissão de escrita do registro e repita o `trazer` numa cópia da base. O motor recusa, diz o motivo, e a base fica byte a byte igual.
5. Corte a gravação no meio e repita o comando. O antes registrado é o da base original, não o da tentativa que caiu, e não há entrada repetida.

Prova por comando: o `prova_script` do catálogo para este item é SQL sobre uma tabela de auditoria, e esta feature só grava arquivos, sem banco; não há tabela nem papel a que adaptá-lo. O equivalente no Verify Gate do DEFINE é um teste em `tests/test_f93_trazer_ficha.py`, no padrão de nome `test_f93s3_at<nnn>_…`, que execute os passos 1 a 5 e falhe se a troca acontecer sem o registro. O laço do `cmd` vai de 01 a 13: um AT novo precisa entrar nele.

**Decisão:** aplicar — Roberto Dias Duarte, 2026-12-28

## Já coberto

| Item | Onde no DEFINE (linha ou AT) |
|---|---|
| G10 — Importação idempotente | AT-001 (cada linha do catálogo entra uma vez), AT-004 (a linha do conflito só entra se o índice não cita a regra), AT-009 (repetir o comando depois de uma queda deixa 1 entrada no log e 1 linha no registro) e AT-011 (gerar a semente 2 vezes dá o mesmo arquivo) |

## N.A.

| Item | Motivo |
|---|---|
| G01 — Lançamento que não se apaga | a feature não grava lançamento contábil; a troca de ficha ou de linha do catálogo é tratada no G04 |
| G02 — Partidas dobradas no banco | não há débito nem crédito |
| G03 — Fechamento de período | não há competência que se feche; a base de regras não tem período contábil |
| G05 — Log forense de segurança | não há acesso, login, exportação nem leitura de dado sensível: o motor roda na máquina do aluno, sem rede |
| G06 — Prova de que o log não foi editado | o registro e o log já existem e são arquivos do projeto do próprio aluno; a fatia só acrescenta linhas neles e não cria trilha nova |
| G07 — Segregação de funções | não há lançamento nem alçada: o aluno decide sobre a base dele, uma decisão por item |
| G08 — Documento-fonte imutável | não há lançamento ligado a documento, e a ficha é um resumo, não o original do ato; a troca dela é tratada no G04 |
| G09 — Aritmética exata | não há valor nem cálculo |
| G11 — Regra com vigência e memória de cálculo | a feature não calcula nada e leva a regra com a vigência como veio da semente |
| G12 — Conciliação com totais de controle | não há lote nem total a conciliar |
| G13 — Isolamento entre clientes | N.A. por porte: multi_cnpj = não |
| G15 — Backup com restauração testada | não há banco nem serviço: a base são arquivos do projeto do aluno, e a queda no meio da gravação está no AT-009 |
| G16 — Certificado digital e segredos | a feature não usa certificado, chave nem rede |
| G17 — IA sugere, humano confirma | N.A. por porte: IA grava sozinha = não, e o motor não chama modelo |
| G18 — Registro da decisão da IA | N.A. por porte: IA grava sozinha = não; quem decide cada item é o aluno |
| G19 — Taxa de correção | N.A. por porte: IA grava sozinha = não |
| G20 — Responsabilidade técnica | N.A. por porte: IA grava sozinha = não, e não há fechamento de período |

## 2ª camada

| Item | Por que ficou para depois |
|---|---|
| G14 — Retenção × proteção de dados | não obrigatório nesta feature: o texto da ficha editada pelo aluno fica guardado no registro (AT-007) e pode trazer nome de parte que ele tenha escrito; o DEFINE só trata disso nos exemplos do repositório público |

## Riscos aceitos

| Item | Quem | Quando | Por quê |
|---|---|---|---|
| — | — | — | — |

## Aplicado no DEFINE

- G04 → AT-014 (novo), com teste no Verify Gate; o AT-007 passou a cobrir também a linha do catálogo.

---

> A skill recomenda; o profissional decide e responde.
>
> No Build, o passo *Aplicar a migration* da `sdd-build` prova por leitura (`information_schema`,
> `pg_policies`, `pg_trigger`) que o SQL criou o que estes itens exigem: os itens com `prova pós-build = sim`
> no catálogo têm o que conferir no banco depois de aplicada a migration.

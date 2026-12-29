# GOVERNANÇA: KB_DEGRAU_DECISAO_JUDICIAL_s4

CONTAMINAÇÃO: sim — além dos 5 campos, o ambiente anexou como contexto de fundo as perguntas da sessão coordenadora sobre o conteúdo da s4 com as respostas, a memória automática do projeto e o estado do git; nada disso entrou nos vereditos, que saem do DEFINE, do catálogo e da leitura das bases e dos testes que o DEFINE cita.

| Feature | Data | Padrão do projeto | DEFINE |
|---|---|---|---|
| KB_DEGRAU_DECISAO_JUDICIAL_s4 | 2026-12-28 | uso = clientes também · multi_cnpj = não · IA grava sozinha = não · guarda = outro prazo (enquanto o repositório existir) | sdd/features/DEFINE_KB_DEGRAU_DECISAO_JUDICIAL_s4.md |

Usando o padrão do projeto: uso = clientes também, multi_cnpj = não, IA grava sozinha = não, responsável técnico = Roberto Dias Duarte (sem CRC: o SDD Open não faz escrituração), guarda = enquanto o repositório existir (histórico do git, tags e anexos das Releases).

**Gatilhos encontrados:** tributo e nota fiscal, pelo sentido (regras da reforma tributária e da NFS-e: linhas 22–24, R1 a R5 nas linhas 69–73; AT-001 e AT-003) · dado pessoal, pelo sentido (a restrição "sem nome de parte, documento de pessoa ou empresa", linha 240). A feature não grava lançamento, saldo nem folha: ela muda a base de regras em que o contador se apoia.

**Cobertura:** 20 itens: 2 já cobertos · 2 lacunas · 15 N.A. · 1 na 2ª camada

## Lacunas

### G04 — Trilha de auditoria do negócio · severidade alta

**O que muda no app:** cada mudança de regra ou de catálogo nas 8 bases deixa também o motivo no `log.md`, e nenhuma entrada antiga do `log.md` pode ser reescrita ou apagada.

**Por quê:** o `log.md` é o que explica, anos depois, por que uma regra trocou de fonte ou uma linha mudou de tipo. O AT-012 já pede o antes, o depois, a fonte, a data e quem decidiu. Faltam duas coisas. A primeira é o motivo: sem ele, a troca de `NFSE-NOT-20261208-REL` por `NFSE-PAG-DOCATUAL` (R2) fica registrada sem dizer por que foi feita. A segunda é a proteção do que já estava escrito: a lista do que o AT-011 mantém byte a byte não inclui o `log.md`. O teste que existe hoje, em `tests/test_f87_rtc_s4.py`, só protege os primeiros 2.514 bytes do log de uma base, a `rtc-documentos-fiscais`. O risco é real: a entrada de 2026-12-20 desse log registra que um nome foi trocado "inclusive nas entradas anteriores deste log". **Base legal:** o catálogo não aponta base legal para este item — o fundamento técnico vale por si.

**Requisito (EARS):** **If** uma mudança de regra ou de catálogo da s4 não tem o motivo na entrada `ingerir` do `log.md`, ou o `log.md` de uma das 11 bases não começa pelo conteúdo exato que tinha na v2.75.0, **then** the system **shall** reprovar no Verify Gate e dizer a base e a entrada.

**Como provar:**

`prova_manual`:

1. Abra o `log.md` de cada uma das 8 bases que mudam. Cada regra e cada linha de catálogo alterada aparece com antes, depois, fonte, data, quem decidiu e motivo.
2. Compare o `log.md` das 11 bases com o da tag v2.75.0. O texto antigo está igual, e o novo só aparece no fim.
3. Numa cópia, troque uma palavra de uma entrada antiga e rode o teste. Ele reprova e diz a base.
4. Numa cópia, apague uma entrada antiga e rode o teste. Ele reprova.
5. Numa cópia, tire o motivo de uma entrada da s4 e rode o teste. Ele reprova e diz a entrada.

Prova por comando: o `prova_script` do catálogo é SQL sobre uma tabela de auditoria, e esta feature só grava arquivos, sem banco; não há tabela nem papel a que adaptá-lo. O equivalente é um teste em `tests/test_f93_bases_s4.py`, com o nome `test_f93s4_at<nnn>_…`, que leia o `log.md` da tag v2.75.0 e execute os passos 2 a 5. O laço do `cmd` vai de 01 a 12: um AT novo precisa entrar nele.

**Decisão:** aplicada — Roberto Dias Duarte, 2026-12-29 (AT-012)

### G08 — Documento-fonte imutável · severidade alta

**O que muda no app:** o registro de uma leitura já feita não se altera; quando a s4 troca a cópia de uma norma, a origem, a data e a impressão digital (SHA-256) antigas ficam guardadas, e cada fonte nova diz como foi lida e se existe cópia permanente dela.

**Por quê:** a regra só se defende se for possível voltar ao texto em que ela se apoiou. O DEFINE abre quatro brechas:

- **O AT-003 obriga a mexer num registro que não pode mudar.** Ele exige que nenhum arquivo da `rtc-documentos-fiscais` fora do `log.md` negue fonte oficial para 31/12/2026. As linhas 55 e 56 de `fontes/registro-captura-2026-12-19.txt` dizem "Nenhuma fonte oficial lida traz essa data". Isso era verdade em 19/12, e o catálogo confere o SHA-256 desse arquivo. Para cumprir o AT ao pé da letra, seria preciso reescrever o registro e trocar o SHA-256.
- **O AT-006 troca a cópia das NBC TG 12, 36 e 40 sem mudar o id.** Hoje as três linhas apontam para cópias datadas do Web Archive; passam a apontar para o endereço do CFC, onde o arquivo pode ser trocado. O AT-012 pede "o antes" de forma geral, mas nenhum AT exige guardar a origem e o SHA-256 antigos, que são a prova do texto usado até a v2.75.0.
- **A conferência do AT-006 cobre 20 regras, e há uma 21ª.** `TG25-45-VALOR-PRESENTE` cita a `NBCTG12R1` em `conflito_com`, não como fonte, e o conflito também depende do texto novo.
- **As fontes novas da RTC não têm exigência de SHA-256, data nem método de leitura.** O AT-006 só pede isso para as três normas do CFC. Perguntas frequentes e páginas mudam sem mudar de endereço. A `NFSE-PAG-DOCATUAL` passa a sustentar uma regra confirmada (R2), e a base não guarda cópia dela.

**Base legal:** o catálogo não aponta base legal para este item — o fundamento técnico vale por si.

**Requisito (EARS):** **If** um arquivo `fontes/registro-captura-*.txt` publicado na v2.75.0 muda, ou uma linha de catálogo perde a origem, a data ou o SHA-256 anteriores sem que os três fiquem no `log.md`, ou uma fonte nova ou relida entra sem SHA-256, data de leitura, método e a indicação de cópia permanente (o endereço, ou que não existe), **then** the system **shall** reprovar no Verify Gate e dizer o arquivo ou o id.

**Como provar:**

`prova_manual`:

1. Siga a regra R1 até a linha `RES-CGSN-191-2026` do catálogo e abra a origem. O texto é o da Resolução, e o SHA-256 confere pelo método anotado.
2. Compare os 4 arquivos `registro-captura-*.txt` das 2 bases RTC com os da tag v2.75.0. Estão iguais; a leitura de 28/12 está num registro novo, que diz que a data de 31/12/2026 foi achada em fonte oficial.
3. No `log.md` das bases das NBC TG 12, 36 e 40, ache a origem, a data e o SHA-256 antigos. Os três são iguais aos da v2.75.0.
4. Numa cópia, altere uma linha de um registro antigo e atualize o SHA-256 dele no catálogo. O teste reprova mesmo assim e diz o arquivo.
5. Numa cópia, tire o SHA-256 de uma fonte nova, ou o SHA-256 antigo da NBC TG 40 do `log.md`. O teste reprova e diz o id.

Prova por comando: o `prova_script` do catálogo é SQL sobre `documento` e `lancamento`, e esta feature não tem banco; não há tabela a que adaptá-lo. O equivalente é um teste em `tests/test_f93_bases_s4.py`, com o nome `test_f93s4_at<nnn>_…`, que compare com a tag v2.75.0 e execute os passos 2 a 5. O laço do `cmd` precisa incluir o AT novo.

O AT-003 contradiz o requisito e precisa da exceção dos registros de captura já publicados; o AT-006 precisa do antes guardado e da 21ª regra.

**Decisão:** aplicada — Roberto Dias Duarte, 2026-12-29 (AT-013 e AT-003)

## Já coberto

| Item | Onde no DEFINE (linha ou AT) |
|---|---|
| G07 — Segregação de funções | AT-012 (linha 126): quem edita o conteúdo não atesta a revisão; nenhuma entrada `revisar` pode ser criada, cada arquivo editado entra em "Alterado desde a última revisão", e `PENDENTE DE REVISÃO` continua. O teste reprova se a edição passar por revisão |
| G10 — Importação idempotente | AT-008 (linha 122): em 8 ordens de decisão, nenhum item trazido volta a sobrar e a base passa no validador depois de cada um; AT-011 (linha 125): cada semente é igual às bases |

## N.A.

| Item | Motivo |
|---|---|
| G01 — Lançamento que não se apaga | a feature não grava lançamento contábil; o análogo, a entrada antiga do `log.md`, está no G04 |
| G02 — Partidas dobradas no banco | não há débito, crédito nem banco (linha 257) |
| G03 — Fechamento de período | não há competência a fechar; a vigência é atributo da regra |
| G05 — Log forense de segurança | não há sistema no ar, acesso, login nem leitura de dado sensível: só arquivos de texto públicos |
| G06 — Prova de que o log não foi editado | a fatia não cria trilha nova, e a âncora fora do sistema já existe: histórico público do git, tags e Releases (padrão do projeto). A conferência das entradas antigas está no G04 |
| G09 — Aritmética exata | não há coluna de valor, cálculo nem rateio |
| G12 — Conciliação com totais de controle | não há lote financeiro; as contagens de regras e bases estão em Success Criteria e no AT-011 |
| G13 — Isolamento entre clientes | N.A. por porte: multi_cnpj = não |
| G14 — Retenção × proteção de dados | a base não guarda dado de pessoa: a linha 240 proíbe nome de parte e documento, com varredura antes da release |
| G15 — Backup com restauração testada | não há banco nem serviço; os arquivos vivem no repositório, com tags e Releases |
| G16 — Certificado digital e segredos | a feature não usa certificado nem chave, e o gate não usa rede |
| G17 — IA sugere, humano confirma | N.A. por porte: IA grava sozinha = não; as mudanças de conteúdo são decisões de Roberto Dias Duarte, uma por linha (linha 63) |
| G18 — Registro da decisão da IA | N.A. por porte: IA grava sozinha = não |
| G19 — Taxa de correção | N.A. por porte: IA grava sozinha = não |
| G20 — Responsabilidade técnica | N.A. por porte: IA grava sozinha = não, e não há fechamento de período |

## 2ª camada

| Item | Por que ficou para depois |
|---|---|
| G11 — Regra com vigência e memória de cálculo | não obrigatório nesta feature: o AT-001 confere a vigência só de R1 a R5. As datas de R6 e R7 (2027-01-01) e de R8 (2026-01-01), assim como o status e a fonte delas, estão na tabela (linhas 74–76), mas os AT-005 e AT-006 não as cobram |

## Riscos aceitos

| Item | Quem | Quando | Por quê |
|---|---|---|---|
| — | — | — | nenhum: as 2 lacunas foram aplicadas |

## Aplicado no DEFINE

- G04 → AT-012: motivo em cada mudança; o `log.md` das 11 bases começa pelo conteúdo da v2.75.0.
- G08 → AT-013 (novo); o AT-003 ganhou a exceção dos registros de captura já publicados; o AT-006 passou a 21 regras.
- G11 (2ª camada, sem decisão pendente) → AT-005 e AT-006 cobram fonte, status e vigência de R6 a R8.

---

> A skill recomenda; o profissional decide e responde.
>
> No Build, o passo *Aplicar a migration* da `sdd-build` prova por leitura (`information_schema`,
> `pg_policies`, `pg_trigger`) que o SQL criou o que estes itens exigem: os itens com `prova pós-build = sim`
> no catálogo têm o que conferir no banco depois de aplicada a migration.

# GOVERNANÇA: HOTFIX_CPF_MANTIDO

CONTAMINAÇÃO: sim — além dos 5 campos, o ambiente anexou como contexto de fundo duas mensagens do usuário à sessão que conduz o Define, a memória automática do projeto e o estado do git; a revisão abaixo foi feita pelo arquivo do DEFINE, com conferência no motor e no modelo do registro que ele cita.

| Feature | Data | Padrão do projeto | DEFINE |
|---|---|---|---|
| HOTFIX_CPF_MANTIDO | 2027-01-02 | uso = clientes também · multi_cnpj = não · IA grava sozinha = não · guarda = outro prazo (enquanto o repositório existir) | sdd/features/DEFINE_HOTFIX_CPF_MANTIDO.md |

Usando o padrão do projeto: uso = clientes também, multi_cnpj = não, IA grava sozinha = não, responsável técnico = Roberto Dias Duarte (sem CRC: o SDD Open não faz escrituração), guarda = enquanto o repositório existir.

**Gatilhos encontrados:** dado pessoal / CPF (linhas 22-24, 41-42, 51-53 e 151; AT-001 a AT-007)

**Cobertura:** 20 itens: 1 já cobertos · 1 lacunas · 17 N.A. · 1 na 2ª camada

## Lacunas

### G04 — Trilha de auditoria do negócio · severidade alta

**O que muda no app:** a impressão digital guardada no computador só vale junto com a linha do registro que diz quem manteve o CPF, quando e por quê; linha apagada ou editada faz a pergunta voltar, e uma decisão nova nunca apaga a anterior.

**Por quê:** a correção divide a decisão em dois lugares: no projeto fica quem, quando e motivo; no computador fica o que distingue o número. O DEFINE prova um sentido, a linha sem impressão digital (AT-004), e não diz nada do sentido contrário, a impressão digital sem a linha. Se o arquivo local bastar sozinho, o CPF segue para a IA sem que o projeto mostre quem autorizou. O mesmo vale para a linha editada à mão: o modelo do registro já pede "não apague nem edite linhas", mas nenhum AT recusa a linha com outro nome ou outro motivo. O AT-007 só recusa a linha com campo faltando. Há ainda a troca por CPF de mesmo final: as duas decisões mostram os mesmos 2 dígitos, e só as duas linhas, cada uma com a sua data, contam o que aconteceu; o DEFINE manda manter a linha antiga quando falta a impressão digital (AT-004), e não na troca (AT-001). **Base legal:** o catálogo não aponta base legal para este item — o fundamento técnico vale por si.

**Requisito (EARS):** **If** há impressão digital neste computador, mas a linha da decisão não está mais no registro do projeto ou traz quem, quando ou motivo diferentes dos que foram gravados, **then** `cpf --exigir`, a foto de antes (`fronteira --snapshot`) e o `conferir` **shall** recusar e pedir a decisão de novo, sem gravar nada; e **if** uma decisão nova é gravada para o mesmo DEFINE, **then** the system **shall** manter as linhas anteriores do registro sem nenhuma mudança.

**Como provar:** `prova_manual` adaptado: 1) num projeto de teste, com CPF fictício, rode `manter-cpf` com nome, data e motivo: o registro ganha 1 linha com os três, e `cpf --exigir` responde `CPF DECIDIDO`; 2) guarde uma cópia do registro, apague a linha e mantenha o arquivo local: `cpf --exigir`, a foto e o `conferir` recusam; 3) devolva a cópia e troque só o nome, depois só a data, depois só o motivo: os três pontos recusam em cada caso; 4) devolva a cópia original: volta a responder `CPF DECIDIDO`, sem pergunta; 5) troque o CPF por outro fictício de mesmo final e rode `manter-cpf`: o registro fica com 2 linhas, e a primeira é igual à da cópia.

`prova_script`: o do catálogo é SQL sobre uma tabela de trilha, e o DEFINE não tem banco nem tabela a que adaptar os nomes (linha 165: só texto, shell e Python); ligado ao gate, ele reprovaria sempre na guarda de schema. A prova negativa por comando equivalente é um teste em `tests/test_f109_hotfix_cpf_mantido.py` com os passos 2 a 5. O laço do `cmd` do Verify Gate (linha 124) vai só até 10 e monta o nome como `test_at0<nn>_`: o AT novo precisa entrar nele.

**Decisão:** aplicar — Roberto Dias Duarte, 2027-01-02

## Já coberto

| Item | Onde no DEFINE (linha ou AT) |
|---|---|
| G05 — Log forense de segurança | AT-001 (sem decisão para aquele número, os três pontos recusam antes de o texto ir para a IA), AT-007 (linha sem quem, quando ou motivo é recusada) e AT-006 (nenhum CPF inteiro em arquivo ou tela, fora o DEFINE). Limite declarado: a linha 141 deixa fora do escopo a pergunta na NBC e na RTC pedidas à mão e antes do revisor de governança, então nesses caminhos o CPF pode ser lido sem registro |

## N.A.

| Item | Motivo |
|---|---|
| G01 — Lançamento que não se apaga | A feature não grava lançamento; a linha de decisão que não se apaga nem se edita está em G04 |
| G02 — Partidas dobradas no banco | Não há débito, crédito nem banco de dados (linha 165) |
| G03 — Fechamento de período | Não há competência que se feche ou reabra |
| G06 — Prova de que o log não foi editado | Não há log em banco que um administrador edite: o registro é um arquivo do projeto, e o histórico do git mostra a edição posterior; a linha editada que continua valendo está em G04 |
| G07 — Segregação de funções | Não há lançamento, aprovação nem alçada; quem decide é o autor do DEFINE (linha 41) |
| G08 — Documento-fonte imutável | Não há documento ligado a lançamento; o vínculo entre a decisão e o número é a própria correção (AT-001 a AT-003) |
| G09 — Aritmética exata | A feature não calcula, rateia nem grava valor em dinheiro |
| G10 — Importação idempotente | Não há importação; conferir de novo os mesmos números não pede outra decisão (AT-002) |
| G11 — Regra com vigência e memória de cálculo | Nenhuma regra fiscal ou de cálculo muda (linhas 143 e 164) |
| G12 — Conciliação com totais de controle | Não há lote nem totais a conciliar |
| G13 — Isolamento entre clientes | N.A. por porte: multi_cnpj = não |
| G15 — Backup com restauração testada | Não há banco de dados; o registro vive no repositório, e perder o arquivo local só faz a pergunta voltar (AT-004 e AT-005) |
| G16 — Certificado digital e segredos | Não há certificado, chave de acesso nem rede (linha 152); o valor sorteado por decisão fica fora do projeto e legível só pelo dono (AT-006) |
| G17 — IA sugere, humano confirma | N.A. por porte: IA grava sozinha = não, e nenhum programa da feature chama modelo (linha 166) |
| G18 — Registro da decisão da IA | N.A. por porte: a feature não tem IA que grave, classifique ou sugira lançamento |
| G19 — Taxa de correção | N.A. por porte: a feature não tem IA que grave, classifique ou sugira lançamento |
| G20 — Responsabilidade técnica | N.A. por porte, e não há período a fechar; quem manteve o CPF fica com nome no registro (AT-007) |

## 2ª camada

| Item | Por que ficou para depois |
|---|---|
| G14 — Retenção × proteção de dados | Recomendado, não obrigatório nesta feature: o DEFINE não diz por quanto tempo o arquivo local guarda a impressão digital nem como apagá-la se o titular pedir. Ela vem de um CPF, e quem lê o valor sorteado e o código no mesmo arquivo consegue testar os números possíveis até achar o certo. Apagar o arquivo é seguro: a pergunta volta (AT-004) |

## Riscos aceitos

| Item | Quem | Quando | Por quê |
|---|---|---|---|
| — | — | — | nenhum |

## Aplicado no DEFINE

- G04 → AT-011 novo, no laço e no teste do Verify Gate; nenhum AT reescrito.
- G14 (2ª camada) → AT-012 novo, decidido por Roberto Dias Duarte em 2027-01-02, no passo de Segurança.

---

> A skill recomenda; o profissional decide e responde.
>
> No Build, o passo *Aplicar a migration* da `sdd-build` prova por leitura (`information_schema`,
> `pg_policies`, `pg_trigger`) que o SQL criou o que estes itens exigem: os itens com `prova pós-build = sim`
> no catálogo têm o que conferir no banco depois de aplicada a migration.

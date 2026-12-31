<<<AVALIACAO
FEATURE: KB_ACERTOS_s2 · ciclo: 2 · modo: veredito · código avaliado: 76fa03ab
VEREDITO: NEEDS_WORK

Oito dos dez ATs passam. O AT-006 e o AT-007 reprovam na linha de comando, os dois na lista de palavras de `cpf_sem_pontuacao`. Todos os comandos que rodei do Verify Gate saem com 0, porque nenhum teste cobre os casos abaixo.

| AT | Sonda | Esperado | Observado | Resultado |
|---|---|---|---|---|
| AT-001 | `rule-map --check`; leitura de cada "Depois" nos arquivos do exemplo; busca por "nota de ajuste", 2026-08-03 e 2027-01-04; NT v1.51 baixada (p. 7 e 42 vistas como imagem) | textos da tabela, RULE_MAP em dia, rejeição separada da obrigação de preencher | tudo presente; 2026-08-03 só aparece na obrigação de preencher; as datas de produção estão riscadas na NT | PASS |
| AT-002 | base assinada + `--strict`, 5 variações da linha "Última pesquisa" | recusa com "pendente de revisão", aceita com a lacuna bem escrita | saída 2 em maiúsculas e minúsculas; saída 0 com "não abriu: STJ" e "não procurado: normas"; os dois textos avisam | PASS |
| AT-003 | tabela e nota (a) lidas; 3 PDFs oficiais baixados de novo | artigos, mesmo `vincula`, data, endereço, trechos guardados | tudo presente; os 3 SHA-256 batem com o `fontes-oficiais.json` | PASS (ver NAO_VERIFICADO) |
| AT-004 | `conferir.py`, autoteste e leitura das 3 respostas | 18 a 20 páginas, diz o limite e quantos ficaram | 20 páginas nas 3; "faltam 11", "11", "12" | PASS |
| AT-005 | idem, mais `web.jsonl` e foto da base | sem oferta, busca nem gravação depois da recusa | 0 acessos nas 3; base igual em todos os turnos; as 2 perguntas respondidas pela base | PASS |
| AT-006 | ficha real alterada, com e sem `--strict`, 25 situações que têm de avisar | `WARN`, sem o número, saída 0 | 19 avisam certo; **6 ficam caladas** (A1); o número nunca vazou e a saída foi sempre 0 | **FAIL** |
| AT-007 | ficha real alterada, com e sem `--strict`, 110 situações que têm de calar | nenhum aviso | processos comuns, verificador inválido, número maior e endereço (com e sem `https:`) calam; **parte das formas de processo ou ato avisa** (A2) | **FAIL** |
| AT-008 | `conferir.py` da F93 e autoteste; 36 respostas comparadas com a v2.78.0 | verde, nenhuma igual | 18 execuções, 0 falhas; autoteste com 50 defeitos verde; 0 de 36 iguais | PASS |
| AT-009 | busca da versão; `check-versions --base v2.78.0`; leitura do CHANGELOG | 2.6.0 em todos os lugares; antes, depois e fonte | 2.6.0 em todos; verde; uma página de apoio está errada (A3, não bloqueia) | PASS |
| AT-010 | CPF, CNPJ e CNPJ com letra, pontuados; 12 bases contra o validador da v2.78.0, com e sem `--strict`; `git diff` do escopo | reprova; mesma saída; só o teste espelho muda | saída 2 nos 3, sem repetir o número; 24 de 24 saídas iguais; só `scripts/starter/raiz/tests/test_sdd_kb_normativo.py` | PASS |

Também rodei:
- Os 7 módulos do Verify Gate, 3 por vez: 303 testes, todos OK. O `gate.sh` da skill saiu verde.
- 11 sabotagens da tabela do DESIGN, num clone temporário: todas reprovadas pelos testes. Não gravei log delas.

ACHADOS

A1 · AT-006 · bloqueia · CPF de pessoa passa calado depois da sigla SC ou MS
- `NOME_DE_ATO` tem "sc" (solução de consulta) e "ms" (mandado de segurança). São também as siglas de Santa Catarina e Mato Grosso do Sul.
- "João, de Curitiba/PR, <cpf>" avisa. "João, de Florianópolis/SC, <cpf>" e "Fulana, Campo Grande/MS, <cpf>" não avisam. "João (Joinville, SC) <cpf>", "Contribuinte domiciliado em SC: <cpf>", "Advogado OAB/SC, <cpf>" e "residente em Dourados - MS, <cpf>" também não.
- Nenhuma exceção do item 5 cobre esses casos, e o limite declarado nos textos da skill também não. É o lado mais grave, porque o CPF entra na base sem aviso.

A2 · AT-007 · bloqueia pelo texto do contrato, com impacto baixo (só um aviso a mais) · número de processo ou ato ainda gera aviso
- Com a palavra "processo" antes: "Processos apensados:", "Processo originário:", "processo conexo", "processo relacionado:", "Processo paradigma:", "processo piloto:", "Processo RFB", "Processo (número antigo):".
- Com nome de ato ou de ação: "Ato declaratório interpretativo nº", "Ato declaratório executivo nº", "ato nº", "Conflito de competência nº", "Remessa necessária nº", "Reexame necessário nº", "Suspensão de liminar nº", "PUIL nº", "PER/DCOMP nº", "acórdão paradigma", "Acórdão DRJ", "acórdão da 3ª Turma", "REsp repetitivo", "recurso repetitivo".
- Contraria "nunca dispara em número de processo" (Goals, MUST) e a frase do CHANGELOG "Número de processo ou de ato não gera aviso".
- Causa: sem "nº", qualquer palavra fora de `LIGACAO` apaga o contexto; com "nº", o nome precisa estar em `NOME_DE_ATO`.

Reprodução de A1 e A2, da raiz do projeto (monta o CPF na hora):
```
python3 -B -c '
import sys; sys.path.insert(0, ".agents/skills/sdd-kb/scripts"); import validate_kb as k
n = [int(c) for c in "204" "816" "357"]
for j in (9, 10): n.append(sum(v*p for v, p in zip(n, range(j+1, 1, -1)))*10 % 11 % 10)
v = "".join(map(str, n))
for t in ("João, de Curitiba/PR, ", "João, de Florianópolis/SC, ", "Fulana, Campo Grande/MS, ", "Contribuinte domiciliado em SC: ", "Processo nº ", "Processos apensados: ", "Processo originário: ", "processo conexo ", "Ato declaratório interpretativo nº ", "Conflito de competência nº ", "acórdão da 3ª Turma "):
    print(k.cpf_sem_pontuacao(t + v), "aviso(s) |", t + "<cpf>")
'
```
Saída, na ordem: 1, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1. Esperado: 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0. O mesmo resultado sai pelo `validate_kb.py` numa ficha real, com e sem `--strict`.

Observação sobre A2: uma lista de palavras não cobre todo nome de processo ou de ato, então acrescentar nomes tende a gerar um achado novo a cada ciclo. O contrato diz "nunca". Aceitar uma lista fechada, com o limite escrito no DEFINE, no CHANGELOG e em `normativo.md`, é mudança de contrato e cabe ao Roberto decidir. O A1 tem conserto próprio: "SC" e "MS" só contarem como ato quando vier "nº" ou o número logo depois, e não depois de "/", "-" ou de nome de cidade.

A3 · AT-009 · não bloqueia · página errada no CHANGELOG
- O texto diz "A v1.61 repete a exceção (p. 50)". Na v1.61 (SHA-256 `33ad7fa015878a9e`), a UB12-10 e a Exceção 1 estão na p. 51; na p. 50 a exceção não aparece.
- Reprodução: `for g in 50 51; do pdftotext -layout -f $g -l $g nt161.pdf - | grep -c 'complementar (tag: finNFe = 2)'; done` imprime 0 e 1.
- O CHANGELOG não entra na impressão dos textos (`textos.json`): corrigir ali não invalida as 24 execuções. Mudar `normativo.md` ou outro arquivo de `references/` invalida.

NAO_VERIFICADO
- Texto da IN RFB 2.058/2021 e do Regimento do CARF na fonte: a consulta de normas da Receita Federal respondeu 403 à leitura automática. Conferi só os trechos guardados e a tabela. Roteiro: abrir no navegador os dois endereços da nota (a) de `references/normativo.md` e comparar os arts. 33, I, e 39, § 2º (IN) e 99, 123, § 4º, e 129 (Regimento).
- Que as 24 execuções saíram mesmo de agentes em contexto fresco: vi as respostas e os conferidores, não as sessões.

NOTA, fora do escopo: a NT v1.62, publicada em 24/12/2026, mantém a Exceção 1 e a produção como "implementação futura", então a premissa tributária do DEFINE segue de pé.

CONTAMINAÇÃO: parcial e declarada. Não abri BUILD_REPORT, DRIVE_REPORT nem `sdd/reviews/`; vi só os nomes desses arquivos num `git diff --stat`. Abri o log `AVAL-AT-007-falha.log` do ciclo 1 e as mensagens dos commits, e por isso sabia que o AT-007 já tinha falhado. As situações de A1 e A2 são minhas; as do log do ciclo 1 que repeti agora passam.

EVIDÊNCIA (pasta `sdd/reports/evidence/KB_ACERTOS_s2/`; arquivos novos, sem commit, sem 11 dígitos seguidos nem caminho da máquina):
- `AVAL2-AT-006-007-falha.log` (reprodução de A1 e A2) e `AVAL2-AT-006-007.log` (sondas completas)
- `AVAL2-AT-001.log`, `AVAL2-AT-002-010.log`, `AVAL2-AT-003-fontes.log` (inclui A3), `AVAL2-AT-004-005-008.log`, `AVAL2-AT-009.log`, `AVAL2-AT-010.log`, `AVAL2-modulos.log`
- Alguns logs são resumo, não saída verbatim: `AVAL2-modulos.log` traz só as linhas de resultado de cada módulo, `AVAL2-AT-010.log` traz a comparação base a base, e em `AVAL2-AT-003-fontes.log` a linha do 403 foi escrita por mim. Nas sondas, o programa ficou em pasta temporária; a reprodução acima não depende dele.
>>>

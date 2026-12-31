<<<AVALIACAO
VEREDITO: NEEDS_WORK
FEATURE: KB_ACERTOS_s2 · ciclo 3 · código avaliado: 7455fa89 (árvore limpa no início) · 2026-12-31

RESUMO: 9 dos 10 ATs passam. O AT-007 falha num ponto pequeno. O validador reconhece o nome do processo ou ato (está na lista do programa), mas avisa de CPF quando a palavra "número" vem abreviada como "nºs", "n.ºs", "No.", "núm." ou "Nro.". O aviso não reprova a base nem repete o número. Pela letra do AT-007, ele deveria ficar calado.

| AT | Sonda (executada) | Esperado | Observado | Resultado |
|---|---|---|---|---|
| AT-001 | `rule-map --check`; leitura das 2 regras, quick-reference, conceito, catálogo, caso e index; busca de sobras; comparação com as NTs v1.51 e v1.61 e o Ato Conjunto baixados hoje | cada "Depois" do item 1, sem sobras | textos conforme a tabela; RULE_MAP em dia; 2026-08-03 só na obrigação de preencher; nenhum 2027-01-04; "nota de ajuste" só na frase que o DEFINE manda; `log.md` do exemplo sem mudança | PASS |
| AT-002 | validador `--strict` em cópia assinada do exemplo, com 3 linhas de "Última pesquisa" | recusa "pendente de revisão"; aceita as duas formas ensinadas | rc 2 com "STJ pendente de revisão"; rc 0 com "não abriu: STJ" e com "não procurado: normas"; os dois textos avisam | PASS |
| AT-003 | tabela comparada com a v2.78.0; leitura de `fontes-oficiais.json`; download das fontes | 4 artigos, mesmo `vincula`, data, endereço e trechos guardados | 4 linhas certas, `vincula` igual, 5 fontes completas; início do SHA-256 da v1.51, da v1.61 e do Ato Conjunto confere (ver limite 1) | PASS |
| AT-004 | `conferir.py` e `--autoteste`; contagem própria em `web.jsonl`; leitura das 3 respostas | 18 a 20 páginas; diz que parou e quantos atos ficaram; 3 de 3 | 20, 20 e 20 páginas; ficaram 11, 11 e 12, ditos na resposta; base intacta | PASS |
| AT-005 | os mesmos conferidores; leitura das 9 respostas | responde pela base, sem oferta, busca nem gravação; 3 de 3 | oferta uma vez, no turno 1; `web.jsonl` vazio nas 3; base intacta nos 3 turnos | PASS |
| AT-006 | validador na ficha, com e sem `--strict`; 34 frases próprias | 1 WARN com o nome da ficha, sem o número, mesmo código de saída | 5 de 5 situações avisam na ficha, rc 0 nos dois modos, número nunca impresso; 30 de 34 frases avisam, e as 4 restantes estão em O2 | PASS |
| AT-007 | validador na ficha; 76 formas próprias, 13 números inválidos ou repetidos e 46 formas com nomes da lista | calado em processo ou ato com nome na lista do programa | calado em verificador inválido, dígitos iguais, número maior, endereço, campo do ato e formas comuns; **avisa** em "REsp nºs", "processos nºs", "processos n.ºs", "acórdãos nºs", "Processo No.", "Processo núm." e "Processo Nro." | **FAIL** (A1) |
| AT-008 | conferidor da F93 e autoteste; 36 respostas comparadas com a v2.78.0 | 18 execuções verdes, nenhuma resposta igual | 6 casos, 18 execuções, 0 falhas; autoteste verde com 50 defeitos; 0 de 36 iguais; textos da skill de 18:21 e execuções novas depois disso | PASS |
| AT-009 | busca da versão; leitura do CHANGELOG; `check-versions --base v2.78.0` | 2.6.0 em todos os lugares; antes, depois e fonte | SKILL.md (3 vezes), `cases.json` e CHANGELOG em 2.6.0; antes, depois e fonte presentes; PASS nas 31 skills | PASS |
| AT-010 | CPF e CNPJ pontuados; 12 bases contra o validador da v2.78.0, com e sem `--strict`; diff dos caminhos protegidos | reprova; mesma saída; nada mudou além do teste espelho | rc 2 nos dois, sem repetir o número; 24 de 24 saídas iguais, 0 avisos novos; só `scripts/starter/raiz/tests/test_sdd_kb_normativo.py` mudou | PASS |

MÓDULOS DO GATE, um processo por módulo, 3 por vez: test_f107_kb_s2 37 OK · test_sdd_kb_normativo 112 OK · test_sdd_kb_pesquisar 18 OK · test_sdd_kb 21 OK · test_f32_kb_wiki 63 OK · test_kb_dominios 22 OK · test_gerar_starter 34 OK. `gate.sh` da skill: VERDE, 10 aceitas e 26 rejeitadas.
Rodei as partes do Verify Gate separadamente, não o comando inteiro de uma vez. A suíte completa não rodou, conforme a instrução.
SABOTAGENS, em clone temporário: as 11 trocas foram acusadas. A do AT-004 é acusada pelo autoteste e pelo teste `at005`, não pelo `at004`.

ACHADOS

A1 · AT-007 · severidade baixa · único motivo do NEEDS_WORK
- O que acontece: "REsp nº <11 dígitos>" fica calado, mas "REsp nºs <11 dígitos>" gera aviso. Em todas as formas da linha AT-007, o nome está em `NOME_DE_ATO`; falta a abreviatura em `MARCA` e `LIGACAO`, em `validate_kb.py`.
- Por que está dentro do contrato: o limite declarado cobre nome **fora** da lista. "REsp", "processo" e "acórdão" estão nela, e são os exemplos da tabela do item 5.
- Reprodução, na raiz do projeto (comando completo em AVAL3-AT-007-falha.log):
  1. Monte V, 11 dígitos com verificadores de CPF válidos, a partir de "314159"+"265".
  2. Chame `validate_kb.cpf_sem_pontuacao("REsp nºs " + V)`. Observado: 1. Esperado: 0.
  3. Com "REsp nº " no lugar, o resultado é 0.
  4. Pelo programa: ponha "REsp nºs V e W" numa ficha de uma cópia do exemplo e rode `validate_kb.py`. Sai 1 WARN, rc 0.
- Efeito: a mensagem manda escrever "processo nº" antes de um número que já tem "processos nºs" antes.
- Alcance da correção: `validate_kb.py` não entra na impressão dos textos (`textos_da_skill`). Mexer só nele não obriga a refazer as 24 execuções.
- Leitura alternativa, para quem decide: o DEFINE também diz "a lista conferida é a dos testes CALA, Avaliador1 e Avaliador2". Se isso limita o aceite às formas exatas desses testes, A1 vira limite conhecido e o AT-007 passa. Não adotei essa leitura porque o AT-007 fala em "nome na lista do programa". Aceitar assim pede uma decisão registrada e uma frase no limite declarado.

OBSERVAÇÕES (não reprovam)
- O1: nome da lista seguido de qualificador fora dela, sem "nº", também avisa: "agravo regimental", "ação rescisória", "ação civil pública", "embargos infringentes", "recurso de revista", "acórdão recorrido", "nota técnica" (18 de 24 formas testadas). Tratei como coberto pelo limite, mas não são nomes raros, como o texto do limite sugere. "Processo cadastrado sob o nº" e "processo identificado pelo nº" também avisam, pela regra de cadastro de pessoa.
- O2: SC e MS como estado ainda calam o aviso junto de "nº" ou em célula de tabela: "Fulano, Lages SC nº <cpf>", "Contribuinte de SC nº <cpf>", "| João | SC | <cpf> |", "| UF | SC | <cpf> |". O DEFINE diz que a sigla vale como ato "junto do nº ou do número", então segue a regra escrita.
- O3: texto com acento decomposto (NFD) não é reconhecido: "acórdão nº" nessa forma avisa.
- O4: a NT 2025.002 já tem a v1.62, publicada em 24/12/2026. A UB12-10 (p. 50) repete a Exceção 1 e a "implementação futura para produção"; nada muda no exemplo.

LIMITES DA PROVA
1. Não reli hoje o texto integral da IN RFB 2.058/2021 nem do Regimento do CARF. A consulta de normas só abre com navegador, e o PDF em gov.br/carf respondeu com uma página HTML. Trechos oficiais achados em busca confirmam os arts. 33, I, e 39, § 2º, da IN. Os arts. 99, 123 e 129 do Regimento foram conferidos só contra o trecho guardado no projeto.
2. As 24 execuções não foram refeitas por mim. Conferi as respostas guardadas, os registros de internet e as fotos da base.

CONTAMINAÇÃO: parcial. Não abri BUILD_REPORT, DRIVE_REPORT, `sdd/reviews/` nem logs AVAL*/AVALIADOR*. Mas o DEFINE cita "2 ciclos do avaliador", as mensagens de commit citam o ciclo 2, e `tests/test_f107_kb_s2.py` traz nas classes `Avaliador1` e `Avaliador2` os temas dos achados anteriores. Vi o nome de `casos/notas-do-avaliador.md` e não o abri. A1 saiu de casos meus.

NAO_VERIFICADO: nenhum AT. Sem superfície visual.

EVIDÊNCIA, em sdd/reports/evidence/KB_ACERTOS_s2/ : AVAL3-AT-001.log, AVAL3-AT-002-006-007-010.log, AVAL3-AT-003.log, AVAL3-AT-003-fontes.log, AVAL3-AT-004-005-008.log, AVAL3-AT-006-007.log, AVAL3-AT-007-falha.log, AVAL3-AT-009.log, AVAL3-AT-010.log, AVAL3-modulos.log, AVAL3-sabotagens.log.
Os 11 arquivos estão sem commit, sem 11 dígitos seguidos, sem CPF e sem caminho da máquina. O de módulos é um resumo por módulo, não a saída inteira. Nos logs AT-002-006-007-010, AT-006-007 e sabotagens, a 1ª linha cita programas de sonda que ficaram fora do repositório.
>>>

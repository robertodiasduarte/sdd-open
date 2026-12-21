<<<AVALIACAO
VEREDITO: PASS

Ciclo 6, limitado à regressão do ciclo 5 e à permanência das correções do ciclo 4, no HEAD 3c694807. Provei tudo rodando o `nbc_review.py` em projetos novos, montados a partir de `evals/` com `instalar` dentro de `mktemp -d`. Não editei código nem documento do projeto. Só gravei 7 logs, todos em `sdd/reports/evidence/SDD_NBC/`, cada um com `$ comando` na 1ª linha e a saída verbatim:
- AVAL6-achadoA-repro-e-mesma-classe.log
- AVAL6-achado1-ciclo4-repro.log
- AVAL6-achado1-ciclo4-id-inexistente.log
- AVAL6-achado2-ciclo4-repro.log
- AVAL6-achado2-mesma-classe.log
- AVAL6-gabarito.log
- AVAL6-testes-f79.log

| Item | Sonda | Esperado | Observado | Resultado |
|---|---|---|---|---|
| 1. Achado A do ciclo 5 | As 9 reproduções: SAF-T e UTF-8 no `Motivo` da Decisão (`--fase final`, recusar); `cliente/AAAA-MM/tipo/` e EFD-REINF na Fora da base (real-extensao-nfse); `AAAA-MM` em "O DEFINE diz"; SHA-256 na Fora da base (real-creditos-cbs); `docs/PLANO-DE-CONTAS.md` e `sdd/REGRAS-CBS.md` na Regra delegada (real-conciliador); mais SAF-T no `Motivo` do cabeçalho | aprova | as 9 aprovam (rc=0) | PASS |
| 1. Mesma classe | 38 textos válidos com maiúsculas e hífen × 11 lugares do relatório = 418 sondas. Os textos: NF-e, NFS-e, CT-e, MDF-e, SPED-ECD, EFD-ICMS, EFD-REINF, DCTF-WEB, ISO-8601, UTF-16, SHA-512, AAAA-MM-DD, DD-MM-AAAA, MM-AAAA, CNAE-6920, CFOP-5102, R-2010, S-1200, LC-214, EC-132, ICMS-ST, PIS-COFINS, IBS-CBS, IRPJ-CSLL, DAS-MEI, DARF-2089, GPS-2100, IFRS-15, CPC-47, NBC-TG, BR-GAAP, PIX-QR, SAF-T e 5 nomes de arquivo. Os lugares: Motivo do cabeçalho, Motivo da Decisão (final), O DEFINE diz, A norma diz, Sugestão, Teste com números, Fora da base col. 2 e col. 3, Regra delegada, rodapé, rótulo `[X]` | aprova | as 418 aprovam | PASS |
| 1. Bordas da família | REV-02, REV-A, TG-1 e ITG-2002 nos mesmos 11 lugares | ver nota | reprovam em 9 dos 11 lugares ("… não existe em sdd/kb/ do projeto"); no Motivo do cabeçalho e no da Decisão, aprovam | nota (é o que a D3 1.9 decidiu, não bloqueia) |
| 1. Controle | relatório intacto; id fora do funil na Fora da base | aprova; reprova | aprova; reprova | PASS |
| 2. Achado 1 do ciclo 4 | As 35 variantes do ciclo 4 e do ciclo 3 de novo: continuação do `Regras:`, 2ª linha `Regras:`, link e id em "A norma diz", id e link na Fora da base, link de referência, hífen final etc. | reprova; o controle aprova | as 35 reprovam; o controle aprova | PASS |
| 2. Id inexistente | Os 8 lugares do ciclo 4 com `TG1002-99-INVENTADA` e com `TG1001-10-12-ERRO` (16 sondas) | reprova com "não existe" ou "fora do funil" | 16 de 16 reprovam com a mensagem certa; o controle aprova | PASS |
| 3. Achado 2 do ciclo 4 | "débito e⏎crédito", "patrimônio⏎líquido", "ativo⏎biológico", "valor⏎justo", "plano de⏎contas", espaço duplo; os casos de "Receita" do ciclo 3; o órgão por extenso | o termo partido reprova; o órgão aprova (D6) | todos os termos partidos reprovam; "Receita Federal/Estadual/Municipal", também com 2 espaços ou quebra, aprova; o controle aprova | PASS |
| 3. Mesma classe | os 16 termos de várias palavras × 7 separadores (quebra, quebra com recuo, CRLF, tab, 2 espaços, NBSP, linha em branco) | reprova | 112 de 112 reprovam ("TOTAL de falhas … 0") | PASS |
| 4. Sem regressão | `gabarito` e `test_f79*` | 10 de 10; OK | "GABARITO APROVADO — 10 de 10 casos"; "Ran 50 tests … OK" | PASS |

ACHADOS

Nenhum dentro do escopo.

Notas (não bloqueiam; decisão humana se quiser mexer):
- **Falso positivo que sobra da regra de família (D3 1.9).** Um texto válido que começa pelas letras de uma família da base ainda reprova: REV-02 e REV-A, que são números de revisão de documento, comuns em planilhas e manuais. A família REV existe por causa de REV29.
  - Reprodução: caso `sintetico-extrato`, relatório gravado. Troque `- **O DEFINE diz:**` por `- **O DEFINE diz:** (REV-02)` e rode `conferir <rel> <define> --fase revisor --raiz <proj>`. Sai rc=1 com "REV-02 não existe em sdd/kb/ do projeto (citada no relatório)".
  - Vale em todos os lugares, menos nos dois `Motivo`.
  - É consequência da regra que o humano aprovou. A mensagem diz exatamente o que corrigir, então o aluno consegue reescrever.
- TG-1 e ITG-2002 também reprovam. Isso parece correto: têm forma de citação de norma (família TG/ITG) e o id não existe.
- O que o ciclo 5 já tinha registrado continua igual:
  - "débito e⏎> crédito" (citação em bloco) e "débito e<br>crédito" (célula de tabela) não disparam o alarme;
  - nomes de campo (`receita_bruta`, `dre_mensal`…) e as formas de verbo ("debitar Banco e creditar Clientes") passam como N.A.

Notas fora do escopo: nada grave encontrado por acaso.
>>>

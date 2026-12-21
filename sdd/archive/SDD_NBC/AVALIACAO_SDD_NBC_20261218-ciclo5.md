<<<AVALIACAO
VEREDITO: NEEDS_WORK

Ciclo 5, com escopo limitado aos 2 achados do ciclo 4, no HEAD eb1eae97. Provei tudo rodando o `nbc_review.py`, em cópias dentro de `mktemp -d`; as instalações vieram do `instalar`. Não editei código nem documento do projeto. A evidência está em `sdd/reports/evidence/SDD_NBC/AVAL5-*.log` (7 arquivos), com `$ comando` na 1ª linha e a saída verbatim.

**Resumo**
- Os 2 achados do ciclo 4 estão fechados: as reproduções do ciclo 4 agora reprovam.
- A mesma classe do achado 2 está fechada: 112 de 112 sondas reprovam.
- A correção do achado 1 criou uma regressão. Um relatório válido passou a reprovar por engano quando cita qualquer palavra em maiúsculas com hífen (SAF-T, UTF-8, AAAA-MM, SHA-256, EFD-REINF, PLANO-DE-CONTAS). Isso vale até no `Motivo` da decisão do aluno, na fase final. Na versão anterior (64d61725), as mesmas sondas aprovavam.
- `gabarito`: 10 de 10. `test_f79*`: 49 testes OK.

| Achado | Sonda | Esperado | Observado | Resultado |
|---|---|---|---|---|
| 1 (AT-005) | as 36 sondas do ciclo 4 de novo: continuação da linha `Regras:`, 2ª linha `Regras:`, link e id em "A norma diz", id e link na "Fora da base", link de referência na tabela, hífen final (AVAL5-achado1-repro-ciclo4) | reprova; o controle aprova | as 35 variantes reprovam, inclusive as 6 que escapavam no ciclo 4; o controle aprova | PASS |
| 1, mesma classe | 16 lugares novos (AVAL5-achado1-mesma-classe): link no aviso e na linha Escopo; id no título `###`, em "Sugestão", em "Teste com números", em "O DEFINE diz", em código, na "Regra delegada", no rodapé e na 2ª linha de "A norma diz"; id inexistente na "Fora da base"; rótulo `[id]` em minúsculas | reprova | os 13 reprovam com "(citada no relatório)" | PASS |
| 1, mesma classe (bordas) | id solto numa seção nova `## Notas`; id solto em minúsculas na "Fora da base"; link com `%2D` em "A norma diz" | reprova | os 3 aprovam | nota (não bloqueia; a D3 limita o id solto às 4 seções do molde) |
| 1, sem regressão | relatórios válidos com nome em maiúsculas e hífen (AVAL5-achado1-mesma-classe e, para comparar, AVAL5-achado1-validos-antes-da-correcao) | aprova | **9 reprovam**: SAF-T e UTF-8 no `Motivo` da Decisão (fase final); AAAA-MM e EFD-REINF na "Fora da base"; AAAA-MM em "O DEFINE diz"; SHA-256 na "Fora da base" (CBS); `PLANO-DE-CONTAS.md` e `REGRAS-CBS.md` na "Regra delegada". Na versão 64d61725 os 9 aprovam. SAF-T no `Motivo` do cabeçalho aprova. | **FAIL** (achado A) |
| 2 (AT-008) | as sondas do ciclo 4 (AVAL5-achado2-repro-ciclo4) | "débito e⏎crédito", "patrimônio⏎líquido", "ativo⏎biológico", "valor⏎justo", "plano de⏎contas" e o espaço duplo reprovam; o órgão por extenso aprova | todos reprovam; "Receita Federal/Estadual/Municipal", também com espaço duplo ou quebra, aprova; o controle aprova | PASS |
| 2, mesma classe | os 16 termos de várias palavras da lista ALARME × 7 separadores (quebra, quebra com recuo, CRLF, tab, 2 espaços, NBSP, linha em branco) (AVAL5-achado2-mesma-classe) | reprova | 112 de 112 reprovam; órgão com tab, CRLF ou NBSP aprova; "receita⏎de serviços" reprova | PASS |
| sem regressão | `gabarito` (AVAL5-gabarito); `test_f79*` (AVAL5-testes-f79) | 10 de 10; OK | "GABARITO APROVADO — 10 de 10 casos"; "Ran 49 tests … OK" | PASS |

ACHADOS

**A. AT-005: a correção do ciclo 4 reprova relatório válido.** `ids_no_relatorio` trata como id de regra todo texto no formato `[A-Z][A-Z0-9]*(-[A-Z0-9]+)+` nas seções Achados, Fora da base, Regra delegada e Vereditos por AT. A conferência então reprova com "X não existe em sdd/kb/ do projeto (citada no relatório)".
- **O `Motivo` da decisão é pego.** O DESIGN (D3, 1.8) diz que "o `Motivo` fica de fora: nele um nome como SAF-T não é regra". Só o `Motivo` do cabeçalho fica de fora. O `**Motivo:**` da linha `Decisão` está dentro de `## Achados` e é varrido. É o texto livre que o aluno escreve na fase final.
- **Reprodução 1 (fase final):**
  - caso `sintetico-extrato`, relatório gravado;
  - troque `- **Decisão:** pendente · **Quem:** — · **Quando:** — · **Motivo:** —` por `- **Decisão:** recusar · **Quem:** Aluno Teste · **Quando:** 2026-12-18T15:00Z · **Motivo:** o arquivo segue o SAF-T de Portugal`;
  - rode `conferir <rel> <define> --fase final --raiz <proj>`;
  - resultado: rc=1, "SAF-T não existe em sdd/kb/ do projeto". Com "UTF-8" no lugar, dá o mesmo.
- **Reprodução 2 (texto tirado do próprio DEFINE do gabarito):**
  - caso `real-extensao-nfse`, cujo DEFINE AT-001 diz "guardar o arquivo em `cliente/AAAA-MM/tipo/`";
  - acrescente à tabela "Fora da base" a linha `| AT-001 | guarda do arquivo em `cliente/AAAA-MM/tipo/` | nenhuma regra do funil trata de guarda de arquivo |`;
  - resultado: rc=1, "AAAA-MM não existe".
- **Os outros 6 casos que reprovam por engano** (todos aprovam em 64d61725):
  - "EFD-REINF" na Fora da base;
  - "`cliente/AAAA-MM/`" em "O DEFINE diz";
  - "SHA-256" na Fora da base do caso `real-creditos-cbs` (o DEFINE AT-013 diz SHA-256);
  - "ℹ️ regra delegada: `docs/PLANO-DE-CONTAS.md`" e "`sdd/REGRAS-CBS.md`" no caso `real-conciliador`;
  - (os 2 primeiros são as reproduções acima).
- **Por que não aparece hoje:** nenhum dos 10 relatórios gravados cita esses textos, por isso o gabarito e os testes passam.
- **Correção possível (cabe ao humano decidir):**
  - tirar a linha `Decisão` (Quem/Quando/Motivo) da varredura;
  - na "Fora da base", em "O DEFINE diz" e na "Regra delegada", conferir só links `rules/<ID>.md` e rótulos `[ID]`;
  - ou só tratar como regra o id solto que tenha o prefixo de uma família de ids que existe em `sdd/kb/`.

Notas fora do escopo / menores (não bloqueiam):
- As bordas do achado 1 que ainda passam: id solto numa seção que não é do molde (`## Notas`); id solto em minúsculas (`tg1001-10-12-erro`); link com `%2D` fora da linha `Regras:`.
- AT-008: o termo partido por marcador Markdown não dispara: "débito e⏎> crédito" (citação em bloco) e "débito e<br>crédito" (célula de tabela). Isso já não é espaço, tab nem quebra de linha. "Receita⏎⏎Estadual", separado por uma linha em branco, conta como órgão; é inofensivo.
>>>

## Auditoria por achado

**R1** — DISAGREE_EVIDENCE

A linha `17` do diff (`sdd/bin/decisoes.py`) contém a regex `r"(decidida por \S[^·\n]*?|proposta por \S[^·\n]*?|proposta)"`. O `\S` garante ao menos um caractere não-espaço após o "por", e a classe `[^·\n]*?` proíbe `·` em todo o restante do campo de autoria. O cenário concreto citado ("decidida por · · escolha") falha porque `·` não é `\S` (é um caractere imprimível), então a regex não casa — o leitor trata a linha como "fora do molde", exibindo o aviso previsto em `sdd/bin/decisoes.py:57` e no `roadmap.sh`. O erro não existe no dif: o código implementa corretamente a restrição contra `·` no nome.

## Achados novos

Não há. O único achado (R1) foi refutado; o diff implementa fielmente os ATs e decisões de DESIGN, sem defeito grave que as revisões tenham deixado passar.

## Bloco de vereditos

<<<VERDICTS
{"achado":"R1","veredito":"DISAGREE_EVIDENCE","justificativa":"O \u00fanico achado afirma que \\S permite \"\u00b7\" como autor, mas a regex usa \\S seguido de [^\u00b7\\n]*?, o que impede \"\u00b7\" no nome; a linha com \"decidida por \u00b7 \u00b7 escolha\" n\u00e3o casa com o molde e \u00e9 tratada como erro, como previsto no c\u00f3digo em decisoes.py:57."}
VERDICTS>>>
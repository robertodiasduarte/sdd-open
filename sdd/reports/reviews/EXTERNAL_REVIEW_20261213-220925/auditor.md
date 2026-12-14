### Auditoria por achado

As REVISÕES não apresentam nenhum achado (identificador vazio). Não há o que julgar.

### Achados novos

**N1 — `sdd/bin/roadmap-gravar.sh` linha ~1038 (função `montar_decisao`): verbo `decisao` aceita texto que viola a regra do molde definida no DEFINE, pois permite que o texto contenha ` · substitui DEC-<n>` no meio da linha, desde que a linha não termine com esse padrão, o que pode confundir o leitor. Severidade: HIGH.**

**Cenário concreto de falha:**  
O DEFINE (Key Decision 6, item 3) e o DESIGN (Decision 3) estabelecem que o texto não pode terminar em `· substitui DEC-<n>`. No diff, a validação em `roadmap-gravar.sh` usa `DEC.FIM_PROIBIDO.search(TEXTO_DEC)` para recusar textos que terminam com `substitui DEC-<n>`. Porém, o regex `FIM_PROIBIDO` definido em `decisoes.py` como `re.compile(r"·\s*substitui\s+DEC-[0-9]+\s*$", re.I)` captura apenas ocorrências no *final* da string. Um texto como `"a decisão substitui DEC-1 e segue"` passa na validação, pois a âncora `$` não casa no meio. O leitor (`decisoes.py` função `ler`) ao encontrar uma ocorrência de `· substitui DEC-<n>` no meio do texto (ex.: `"a decisão · substitui DEC-1 · e segue"`) interpreta erroneamente como uma substituição válida, alterando o estado das decisões e potencialmente invalidando alvos de substituição. Isso quebra a regra de que `substitui` só deve ocorrer como último campo da linha.

**Prova no diff:**
- `sdd/bin/decisoes.py` linha 17: `FIM_PROIBIDO = re.compile(r"·\s*substitui\s+DEC-[0-9]+\s*$", re.I)` – só varre final da linha.
- `sdd/bin/roadmap-gravar.sh` linha ~395: `if DEC.FIM_PROIBIDO.search(TEXTO_DEC):` – aplica o regex que só varre final.
- `sdd/bin/decisoes.py` função `ler`, linha 65: `s = SUBST.match(resto)` – captura qualquer `· substitui DEC-<n>` no `resto`, independentemente da posição.

### Bloco de vereditos

<<<VERDICTS
{"achado":"(nenhum achado)","veredito":"AGREE","justificativa":"as revisões não listam achados; o veredito é vazio por ausência de alegação de defeito."}
{"achado":"N1","veredito":"NOVO","severidade":"HIGH","arquivo":"sdd/bin/decisoes.py","linha":17,"resumo":"o regex FIM_PROIBIDO só captura \"substitui\" no final da linha, permitindo texto com \"substitui\" no meio que o leitor interpreta como substituição válida, quebrando a regra do molde."}
VERDICTS>>>
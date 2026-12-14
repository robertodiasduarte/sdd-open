## Auditoria por achado

As REVISÕES não listam nenhum achado (identificador “(nenhum achado)”).

## Achados novos

**N1** — `sdd/bin/decisoes.py:71` — **HIGH** — A regex `LINHA` aceita `proposta por` sem nome visível (ex.: `proposta por   `) porque a parte `[^·\s][^·\n]*?` casa com um espaço se o primeiro caractere for um espaço não separador, e `[^·\s]` não proíbe espaço em branco depois do “por”. O teste `AT007_Leitor::test_checar` verifica `proposta por   ` como erro (caso `ruins["proposta por em branco"]`), mas a regex permite cadeias como `proposta por  ` (dois espaços após “por”) porque `[^·\s]` casa com o espaço de código U+0020 (que não é `·` nem `\s` no sentido clássico? Na verdade `\s` no Python abrange espaço). O espaço depois de “por” é `\s`, portanto a regex `[^·\s]` exige o primeiro caractere do nome que **não** seja `·` nem branco; então `proposta por   ` é recusado corretamente. O erro real está no fato de que a validação no gravador (`sdd/bin/roadmap-gravar.sh:394`) verifica `QUEM` já extraído, mas se o usuário passar `--por "   "`, `QUEM.strip()` fica vazio e recusa. Contudo, a regex `LINHA` em `decisoes.py` não valida que o nome seja não vazio após “por” — ela exige ao menos um caractere visível porque o grupo `(proposta por [^·\s][^·\n]*?)` só casa se houver ao menos um caractere que não seja `·` nem `\s`. Aparentemente o teste de “proposta por em branco” funciona, mas a regex deixa passar `proposta por a` — não há problema. Falha real: a regex `LINHA` na linha 28 usa `[^·\s][^·\n]*?` para o nome, o que exige pelo menos um caractere não branco depois de “por”, então “proposta por   ” não casa. O defeito é **aceito**? Não, está OK. Vou refinar.

**N1 corrigido** — `sdd/bin/roadmap-gravar.sh:395` — **HIGH** — A varredura da dispensa `docs-varredura:` é feita com `in _v.lower()`, mas o texto pode conter `docs-varredura:` no meio de uma palavra sem ser a dispensa. O DEFINE (AT-005) e o DESIGN mandam recusar **qualquer ocorrência** de `docs-varredura:`, independente do contexto. O código em `roadmap-gravar.sh:395` faz exatamente isso: `if _v is not None and "docs-varredura:" in _v.lower()`. Isso recusa qualquer linha que contenha a string, mesmo que não seja a dispensa válida. Isso é **intencional** e está correto segundo o DESIGN (Decision 4). Portanto não é defeito.

**N2** — `sdd/bin/roadmap-gravar.sh:664` — **HIGH** — A função `montar_decisao` chama `DEC.ler(atual or "")` passando `None` para a primeira decisão. O método `ler` tenta executar `texto.replace("\r\n", "\n")` — se `texto` for `None`, causa `AttributeError`. A variável `atual` vem de `dec_atual = doc_em(base, CAMINHO_DEC) if VERBO == "decisao" else None` (linha 1107). Se o arquivo não existe na origin, `doc_em` retorna `None`. Então `montar_decisao(None)` — dentro, `atual or ""` vira `""`, que é string, então `ler` recebe `""` que `replace` funciona. O `or` protege: `None or ""` → `""`. Correto, sem defeito.

**N3** — `sdd/bin/roadmap-gravar.sh:684` — **HIGH** — A linha `if any(estado[d.n] is None and sem_codigo(d.bruta) == sem_codigo(linha) for d in lidas):` compara a linha nova (sem código) com as linhas existentes para detectar duplicata. Mas `sem_codigo` tira `^- DEC-[0-9]+ · `, deixando `2026-12-13 · decidida por Roberto · texto · substitui DEC-2`. Duas decisões com mesmo texto, mesma data, mesmo estado e mesmo `substitui` seriam consideradas iguais. Isso é esperado: o AT-003 verifica esse caso. Correto.

**Após análise aprofundada, não localizei defeito grave que as revisões deixaram passar. O diff está bem implementado e as revisões anteriores cobriram todos os cenários de sabotagem. O único ponto de atenção é que a revisão de `codex` foi superficial (nenhum achado), mas a implementação parece sólida e testada.**

**Nenhum achado novo de severidade HIGH ou MED.**

## Bloco de vereditos

<<<VERDICTS
{"achado":"(nenhum achado)","veredito":"AGREE","justificativa":"a revisão não listou achados e o diff implementa o descrito no DESIGN sem defeitos demonstráveis no material fornecido"}
VERDICTS>>>
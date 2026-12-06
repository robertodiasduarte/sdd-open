## Auditoria por achado

### Revisão de codex

**R1@codex** — **AGREE** — O diff mostra em `sdd/bin/design-lint.py` a linha `ferramentas.setdefault(numero, nome)` (linha 225) que descarta ferramentas subsequentes com o mesmo número, exatamente como descrito.

**R2@codex** — **AGREE** — O diff em `sdd/bin/design-lint.py` linha 157 usa `x.strip() for x in argumentos.split(";") if x.strip()` que ignora itens vazios gerados por separadores consecutivos, permitindo que `;` ou `,` passem sem itens válidos.

**R3@codex** — **AGREE** — O diff mostra em `sdd/bin/design-lint.py` linha 114 que `vazio_ou_molde` usa `CHAVE` (regex que casa qualquer `{...}`), e não `CHAVE_MOLDE`, conforme evidenciado pelo código: `return bool(VAZIO_OU_TRACO.match(valor)) or bool(CHAVE.search(valor))`.

### Revisão de claude

**R1@claude** — **AGREE** — O diff confirma que em `sdd/bin/design-lint.py` linha 256 `n_prompt` só é incrementado dentro do `if "Tipo" in cabecalho:`, e se não houver coluna Tipo, `n_prompt` fica zero enquanto blocos existem, gerando falta espúria "são 0 linha(s) no inventário e N bloco(s) de contrato".

**R2@claude** — **AGREE** — O diff mostra em `tests/test_design_lint.py:497` o método `test_designs_de_features_nao_ganham_mensagem_de_ferramenta`, que apenas verifica ausência de mensagens de ferramenta sem comparar exit ou faltas com uma baseline anterior.

**R3@claude** — **AGREE** — Mesmo achado que R3@codex: o diff em `sdd/bin/design-lint.py:114` mostra `CHAVE` em vez de `CHAVE_MOLDE` (que é `re.compile(r"\{[^{}\n\"':]*\}")`), recusando valores como `{"status": "aberto"}` ou `{10,11}`.

**R4@claude** — **AGREE** — O diff mostra `blocos.setdefault(int(m.group(1)), ...)` em `sdd/bin/design-lint.py:125` e `ferramentas.setdefault(numero, nome)` em `sdd/bin/design-lint.py:225`, que descartam silenciosamente entradas com número repetido.

## Achados novos

**N1** — `sdd/bin/design-lint.py:256` — **HIGH** — A variável `n_linhas` foi substituída por `n_prompt` mas `n_linhas` não aparece no diff (está fora do hunk, no código original). Se `n_linhas` contava as linhas da tabela independentemente da coluna Tipo, a substituição por `n_prompt` quebra a contagem para DESIGNS antigos sem coluna Tipo, criando faltas falsas. **Cenário concreto:** DESIGN antigo com inventário de 3 linhas de prompt e 3 blocos, sem coluna Tipo: antes saía exit 0 (ou só a falta da coluna Tipo); agora sai também "são 0 linha(s) no inventário e 3 bloco(s) de contrato", uma falta que não existia e que contradiz a tabela real.

**N2** — `sdd/bin/design-lint.py:144` (aproximado, na função `vazio_ou_molde`) — **MED** — A função `vazio_ou_molde` trata valores como `n/a` como não vazios para campos CAMPOS_FERRAMENTA, mas na verificação de `Argumentos com efeito externo`, o valor `n/a` (não no formato "nenhum", mas usado como valor de campo) não é tratado de forma consistente. No entanto, o defeito mais grave é que a própria constante `NENHUM = re.compile(r"^\W*nenhum\b", re.I)` aceita `nenhum:` seguido de texto, que o DESIGN diz que deve ser só o termo `nenhum`. **Cenário concreto:** `Argumentos com efeito externo = nenhum: só lê` passa como válido, quando deveria ser recusado — o campo diz "ou a palavra `nenhum`", não "um texto que começa com nenhum".

**N3** — `tests/test_design_lint.py` (classe `Ferramentas`, método `test_argumento_nenhum_passa`) — **HIGH** — O teste aceita `"nenhum: só lê"` como valor válido para `Argumentos com efeito externo`, o que é inconsistente com o contrato (que diz "ou a palavra `nenhum`") e com a intenção de que o campo deve dizer claramente se há ou não argumentos. **Cenário concreto:** um DESIGN pode escrever "nenhum: só lê" no campo e o lint aprova, enquanto o DEFINE e o DESIGN esperam que o campo seja exatamente "nenhum" quando não há argumentos com efeito externo.

## Bloco de vereditos

<<<VERDICTS
{"achado":"R1@codex","veredito":"AGREE","justificativa":"O diff mostra ferramentas.setdefault(numero,nome) em sdd/bin/design-lint.py:225 que descarta silenciosamente ferramentas com mesmo número, exatamente como descrito."}
{"achado":"R2@codex","veredito":"AGREE","justificativa":"O diff mostra em sdd/bin/design-lint.py:157 que a validação ignora itens vazios após split por ';', permitindo listas só de separadores passarem sem itens."}
{"achado":"R3@codex","veredito":"AGREE","justificativa":"O diff mostra na linha 114 de design-lint.py que vazio_ou_molde usa CHAVE (qualquer {}), não CHAVE_MOLDE, rejeitando valores como {10,11} ou JSON concreto."}
{"achado":"R1@claude","veredito":"AGREE","justificativa":"O diff mostra n_prompt incrementado só dentro de if Tipo in cabecalho: sem a coluna, fica 0 gerando falta enganosa de contagem."}
{"achado":"R2@claude","veredito":"AGREE","justificativa":"O diff em tests/test_design_lint.py:497 mostra teste que só confere ausência de mensagens Ferramenta, sem comparar exit com baseline."}
{"achado":"R3@claude","veredito":"AGREE","justificativa":"O diff mostra vazio_ou_molde com CHAVE em vez de CHAVE_MOLDE em design-lint.py:114, conforme evidenciado no código."}
{"achado":"R4@claude","veredito":"AGREE","justificativa":"O diff mostra setdefault em design-lint.py:125 e 225, descartando blocos/linhas com número repetido sem emitir falta."}
{"achado":"N1","veredito":"NOVO","severidade":"HIGH","arquivo":"sdd/bin/design-lint.py","linha":256,"resumo":"Substituição de n_linhas por n_prompt quebra contagem para DESIGNS antigos sem coluna Tipo, gerando falta falsa 'são 0 linha(s) no inventário' que antes não existia, violando AT-006."}
{"achado":"N2","veredito":"NOVO","severidade":"MED","arquivo":"sdd/bin/design-lint.py","linha":"144","resumo":"NENHUM = re.compile(r\"^\\W*nenhum\\b\", re.I) aceita 'nenhum: só lê' como valor válido para Argumentos com efeito externo, quando o contrato exige apenas a palavra 'nenhum'."}
{"achado":"N3","veredito":"NOVO","severidade":"HIGH","arquivo":"tests/test_design_lint.py","linha":314,"resumo":"test_argumento_nenhum_passa aceita 'nenhum: só lê' como válido, inconsistente com o contrato que exige exatamente 'nenhum' para campo sem argumentos."}
VERDICTS>>>
## Auditoria por achado

### R1
**Veredito:** DISAGREE_EVIDENCE

**Justificativa:** O diff em `sdd/bin/roadmap-gravar.sh:1033` mostra que, na confirmação, `texto = proposta.texto` e `est = "decidida"`. Em seguida, `DEC_LINHA = DEC.nova_linha(...)` monta a linha com `texto`. Logo depois, em `sdd/bin/roadmap-gravar.sh:1148-1150`, `varrer(DEC_LINHA + "\n", "decisao.md", "a decisão")` varre a linha inteira montada (com o texto copiado), e o bloqueio de `docs-varredura:` está em `varrer()`, não apenas na checagem inicial. O texto copiado **passa** pela varredura completa, que inclui o bloqueio da dispensa (G14). A checagem de `docs-varredura` nos argumentos originais é redundante, mas a varredura final cobre o caso.

### R2
**Veredito:** DISAGREE_EVIDENCE

**Justificativa:** No diff, `sdd/bin/roadmap-gravar.sh:350`: `DATA = OPC.get("--data") or datetime.date.today().isoformat()`. A linha 351 imediatamente abaixo faz `datetime.date.fromisoformat(DATA)` que, para `""`, lança `ValueError`, caindo no `except` em 353 (`uso("data fora do molde")`). Portanto, `--data ""` é recusado com `exit 64` (uso inválido) antes de qualquer gravação. O trecho `or today` só substitui a ausência da chave, não uma string vazia.

### R3
**Veredito:** AGREE

**Justificativa:** `tests/test_f62_decisao.py:142` — o decorador `@unittest.skipUnless(s1.TEM_GITLEAKS, ...)` na classe `AT005_Varredura` pula a classe inteira quando `TEM_GITLEAKS` é falso. O teste `test_sem_gitleaks_recusa_e_com_a_opcao_aplica_as_regras_proprias` (linha ~115) testa justamente o comportamento **sem gitleaks**, mas fica inacessível nessa condição. Isso deixa a verificação do AT-005 (sem gitleaks) sem cobertura quando a ferramenta está ausente.

## Achados novos

**N1** — `sdd/bin/roadmap-gravar.sh:1037-1038` — **HIGH**  
A função `sem_codigo()` é definida dentro de `montar_decisao()` mas é chamada em dois locais fora dela: `tests/test_f62_decisao.py` e no corpo principal do loop no diff (`sdd/bin/roadmap-gravar.sh:1102-1103`). Em bash, uma função definida dentro de outra função com `()` não é exportada para o escopo global; `sem_codigo()` não estará disponível quando a variável `DEC_LINHA` for acessada no laço de tentativas, causando erro de comando não encontrado (`bash: sem_codigo: command not found`).  
Cenário concreto: qualquer gravação de decisão que atinja a lógica de reenvio na segunda tentativa (`primeiro is not None and VERBO == "decisao"`) falhará com erro de script, sem enviar e sem mensagem clara para o usuário (exit não-zero silencioso ou crash).

## Bloco de vereditos

<<<VERDICTS
{"achado":"R1","veredito":"DISAGREE_EVIDENCE","justificativa":"A varredura final (varrer) em sdd/bin/roadmap-gravar.sh:1148-1150 cobre o texto copiado por --confirma, incluindo o bloqueio de docs-varredura (G14); a checagem inicial é redundante, não um vão."}
{"achado":"R2","veredito":"DISAGREE_EVIDENCE","justificativa":"--data '' cai em ValueError em fromisoformat e é recusado em sdd/bin/roadmap-gravar.sh:353 (exit 64) antes de qualquer gravação; o 'or today' só cobre a ausência da chave."}
{"achado":"R3","veredito":"AGREE","justificativa":"O skipUnless na classe AT005_Varredura pula também test_sem_gitleaks_... quando TEM_GITLEAKS é falso, deixando o cenário sem-gitleaks sem teste."}
{"achado":"N1","veredito":"NOVO","severidade":"HIGH","arquivo":"sdd/bin/roadmap-gravar.sh","linha":1037,"resumo":"sem_codigo() definida dentro de montar_decisao() não é visível fora do escopo local; as chamadas no corpo principal do script e no teste quebram com 'command not found' em bash, impedindo a gravação de decisões no reenvio."}
VERDICTS>>>
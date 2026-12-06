## 1. Veredito geral

**APROVADO COM RESSALVAS**

O diff entrega o que DEFINE e DESIGN prometem:

- o Tipo `ferramenta` no molde e no roteador;
- o bloco `#### Ferramenta N:` com os 6 campos;
- o lint com as mensagens do Pattern 3 e os dois trechos de sabotagem, cada um 1 vez;
- a contagem de blocos de prompt separada das linhas de ferramenta;
- as frases canônicas do Pattern 4 nas superfícies, nos dois modos;
- os exemplos ilustrativos em en e pt-BR;
- o teste novo no `MANIFEST.txt`.

O caminho de DESIGN sem linha `ferramenta` está preservado: `n_prompt = n_linhas` sem coluna Tipo, e as linhas de Tipo inválido continuam contadas como prompt.

As ressalvas são três:

- a prova de não-regressão sobre os DESIGNs reais (AT-006) é pulada justamente no Verify Gate;
- dois furos de borda no lint deixam passar contrato de ferramenta sem conteúdo real.

## 2. Conformidade com o DEFINE e o DESIGN

- **AT-001:** cumprido. A linha `ferramenta` faz `continue` antes de entrar em `tipos_prompt` e na contagem; o teste `test_contrato_completo_passa_sem_os_campos_de_prompt` cobre o caso.
- **AT-002:** cumprido. Os campos ausente, vazio, traço e molde são cobertos, inclusive a lista só de separadores.
- **AT-003:** cumprido no caso especificado (valor inválido, alternativa ou confirmação ausente ou vazia). Há um furo de borda com "N.A." (R2).
- **AT-004:** cumprido. `FORMA_ARGUMENTO` é mais estrita que a do Pattern 3, pois recusa validação só com traço. Isso é coerente com a regra de "só traço é falta".
- **AT-005:** cumprido. O número precisa estar em `numeros_prompt`, que só recebe linhas `one-shot` e `loop`.
- **AT-006:** o código preserva o comportamento antigo. A prova prometida na cobertura do Verify Gate ("roda o lint também sobre os DESIGNs de `sdd/features/` e compara com o exit de antes") não executa no gate (R1).
- **AT-007 e AT-009:** cumpridos. As frases estão presentes, `FRASE_CONFIRMACAO` aparece 1 vez em `sdd-build/SKILL.md` e há o mutante por frase. "A confirmação é do código, não do prompt" está no fragmento e na Build.
- **AT-008:** versões sobem em `SKILL.md` e nos dois `web/MODO_WEB.md`, os testes de versão foram ajustados e o teste novo está no MANIFEST.
  - Limitação: o diff não traz `scripts/starter/trocas/` nem a saída de `test_gerar_starter`. A ausência de troca parece consistente, porque o texto novo das skills do starter não cita `sdd/bin/`, mas não pôde ser verificada.
- **SHOULD (S20 e `safety_and_effects`):** cumprido.

## 3. Achados

**R1 — `tests/test_design_lint.py:550` — MED — CONFIRMED**

O teste de não-regressão do AT-006 contra o lint de antes é pulado no Verify Gate. Por isso, o gate fica verde sem provar o que a cobertura do DEFINE atribui a ele.

- O gate roda sobre um `git archive HEAD`, que não tem `.git` nem `sdd/features/`, e o teste chama `skipTest` antes do laço.
- Com isso, nem as fixtures de `sdd/fixtures/design` são comparadas.
- Fora do gate, o teste depende do commit fixo `e33e5a0`. Depois de um squash ou rebase que o remova, `git show` falha e o teste também é pulado em silêncio.
- Cenário: uma mudança futura no `lint_prompts` altera a mensagem de contagem ou o exit de um DESIGN antigo. O Verify Gate sai 0 com o teste marcado "skipped".

**R2 — `sdd/bin/design-lint.py:158` — LOW — CONFIRMED**

A ferramenta irreversível só é recusada quando o campo condicional é exatamente `n/a`. Outras formas de "não se aplica" passam como preenchidas, e isso enfraquece o campo `Confirmação humana` da G17.

- `valor.strip("`* .").lower() == "n/a"` só casa a forma exata.
- `N.A.`, que é a convenção do próprio método ("N.A. — motivo"), vira `n.a` e não casa.
- `n/a — sem tela` e `nenhuma` também não casam.
- Cenário: `Reversível?` = `não` e `Confirmação humana` = `N.A. — a ação é rápida` saem com exit 0, sem a falta "irreversível sem Confirmação humana".

**R3 — `sdd/bin/design-lint.py:179` — LOW — CONFIRMED**

Os campos `Alternativa só leitura` e `Confirmação humana` com chaves de molde passam quando a ferramenta é reversível.

- Eles são excluídos da checagem genérica de chaves de molde.
- Só são conferidos no ramo `reversivel == "não"`.
- Cenário: com `Reversível?` = `sim`, deixar `{a ferramenta que mostra sem mudar; n/a se Reversível? é sim}` sem preencher sai com exit 0.
- Isso contraria a Decision 2 ("com chaves de molde é falta"; com `sim` os campos podem ficar `n/a`, não com o molde).

<<<VERDICTS
{"achado":"R1","arquivo":"tests/test_design_lint.py","linha":550,"severidade":"MED","confianca":"CONFIRMED","resumo":"A comparação do AT-006 com o lint de antes é pulada no Verify Gate (git archive sem .git nem sdd/features) e depende do commit fixo e33e5a0."}
{"achado":"R2","arquivo":"sdd/bin/design-lint.py","linha":158,"severidade":"LOW","confianca":"CONFIRMED","resumo":"Ferramenta irreversível com Confirmação humana ou Alternativa só leitura igual a 'N.A.' ou 'n/a — motivo' passa no lint, porque só a forma exata 'n/a' é recusada."}
{"achado":"R3","arquivo":"sdd/bin/design-lint.py","linha":179,"severidade":"LOW","confianca":"CONFIRMED","resumo":"Com Reversível? sim, Alternativa só leitura e Confirmação humana com chaves de molde não preenchidas passam, contra a Decision 2."}
VERDICTS>>>
# AVALIACAO — HOTFIX_KB_RULE_MAP_EM_VIGOR (avaliador de contexto fresco, modo veredito, ciclo 1, 2026-12-19)

VEREDITO: PASS

<<<AVALIACAO
veredito: PASS

Avaliação do HEAD 6141a9df (branch hotfix-kb-rule-map-em-vigor), feita só rodando os comandos. Não editei nada do projeto. As sondas que mudam a KB rodaram em cópias temporárias, no scratchpad.

Evidência gravada em `sdd/reports/evidence/HOTFIX_KB_RULE_MAP_EM_VIGOR/`:
- AVAL-gate.log: o `cmd` do Verify Gate, inteiro, sob caffeinate. Terminou com **exit=0**.
- AVAL-sondas.log: sondas de caixa-preta pela CLI, de AT-001 a AT-007, numa cópia do exemplo com `_index.yaml` de perfil normativo.
- AVAL-baseline.log: o origin/main com o `tests/test_sdd_kb_normativo.py` do HEAD por cima.
- AVAL-starter.log: a cópia do teste que vai para o starter, rodada no layout do starter simulado, mais o `test_gerar_starter.py`.

| AT | Sonda | Esperado | Observado | Resultado |
|---|---|---|---|---|
| AT-001 | `kb_normativo.py rule-map` na cópia do exemplo; depois troquei UB12-10-EXC1 para `nao-confirmado` e gerei de novo | "2026-08-03 → sem termo final" para `confirmado`, `premissa` e `nao-confirmado`; 0 "em vigor" | CRT3 (`confirmado`) e EXC1 (`premissa`, depois `nao-confirmado`) saem "2026-08-03 → sem termo final"; `grep -c "em vigor"` dá 0 | PASS |
| AT-002 | `de: 2033-01-01` em EXC1; gerei com `SDD_KB_HOJE=2026-12-19` e com `2034-01-01`, comparei com `cmp` e rodei o validador | "2033-01-01 → sem termo final"; os dois mapas iguais byte a byte | a célula sai certa, `cmp` diz IDENTICO, validador rc=0. O gerador só usa `date.today()` no comando de SHA (linha 222), fora do mapa | PASS |
| AT-003 | `sed -n 1,5p RULE_MAP.md` | 1 linha `> ` antes da tabela, citando `premissa` e `nao-confirmado` | a linha de legenda existe, entre o título e `\| Regra \|`, e traz "sem termo final", `premissa`, `nao-confirmado` e "sem ressalva escrita" | PASS |
| AT-004 | linha ALIQ-REF-2026; colunas contadas com awk; `kb-dominios.testes_do_rule_map` num mapa com a legenda e `teste:` preenchido | "2026-01-01 → 2026-12-31"; 9 colunas; o leitor devolve a regra e o teste | "2026-01-01 → 2026-12-31"; as 5 linhas da tabela têm 9 colunas; o leitor devolve `[('UB12-10-CRT3', 'tests/test_x.py::t')]` | PASS |
| AT-005 | troquei "→ sem termo final" por "→ em vigor" no mapa e rodei `validate_kb.py` | rc 2 com "RULE_MAP.md: missing or differs" e o comando | `FAIL: RULE_MAP.md: missing or differs from rules/ — run \`python3 .agents/skills/sdd-kb/scripts/kb_normativo.py rule-map <domain>\``, rc=2 | PASS |
| AT-006 | `data_fato` 2026-07-15 no caso de CRT3 | a mensagem traz "(2026-08-03 → sem termo final)" | `... is outside the vigência of UB12-10-CRT3 (2026-08-03 → sem termo final)`, rc=2 | PASS |
| AT-007 | regerei o exemplo e comparei com o que está gravado; validador; `gate.sh`; `git grep -i 'em vigor' / 'in force'` na skill | o exemplo em dia; validador 0; gate verde; o grep não acha nada | o regerado é igual ao gravado; validador PASS rc=0 (só o WARN de PENDENTE já conhecido); gate.sh "VERDE — 7 aceitas, 17 rejeitadas…"; grep rc=1 | PASS |
| AT-008 | `check-versions.py --base origin/main`; montar-pacote e publish-gate em modo ci; CHANGELOG | versão de correção nova e item que manda regerar | "PASS: check-versions — 27 skills"; "publish-gate GREEN"; SKILL.md em 2.3.4; o CHANGELOG 2.3.4 manda regerar e mostra o comando | PASS |
| Gate | o `cmd` inteiro do DEFINE | exit 0 | test_sdd_kb* 91 OK; kb_dominios 22 OK; f32 63 OK; gate.sh VERDE; exit=0 | PASS |
| Baseline vermelho | origin/main + os testes novos, `RuleMapVigencia` | AT-001/002/003/005/006/007 falham e AT-004 passa | 6 falhas, nesses ATs exatos; os 2 testes de AT-004 passam. Bate com o DEFINE | PASS |

ACHADOS
Nenhum que bloqueie. Três observações, sem ação pedida:
1. O teste do starter (`scripts/starter/raiz/tests/test_sdd_kb_normativo.py`) não tem `test_at004_kb_dominios_le_o_mapa_com_a_legenda`. Parece intencional: o starter não leva `sdd/bin/kb-dominios.py`, e o DESIGN diz que nenhum texto novo cita `sdd/bin/`. Rodado do repositório, esse teste dá 7 erros de caminho, o que é esperado, porque ele procura `skills/sdd-kb`. No layout do starter simulado passa tudo. Reprodução: `SS=$(mktemp -d); mkdir -p $SS/skills $SS/tests; cp -R .agents/skills/sdd-kb $SS/skills/; cp scripts/starter/raiz/tests/test_sdd_kb_normativo.py $SS/tests/; cd $SS && python3 -B -m unittest tests/test_sdd_kb_normativo.py` dá "Ran 69 tests … OK". O `test_gerar_starter.py` também passou: 34 testes OK.
2. Nas sondas o `git grep -i "em vigor"` fora da skill só achou os asserts dos testes, o ROADMAP e a revisão de governança. Nenhum consumidor fica com o rótulo antigo.
3. Na árvore de trabalho aparecem arquivos que não são meus: `sdd/features/DESIGN_HOTFIX_KB_RULE_MAP_EM_VIGOR.md` modificado e os AT-*.log não rastreados. Vêm do drive em andamento. Eu gravei só os AVAL-*.log, e a pasta da skill ficou sem `__pycache__`.
>>>

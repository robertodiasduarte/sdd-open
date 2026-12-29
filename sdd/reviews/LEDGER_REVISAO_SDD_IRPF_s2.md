# Ledger da revisão — SDD_IRPF_s2

Revisão do DESIGN da skill `sdd-irpf-review`. Revisor `openrouter:openai/gpt-6.1-sol`, auditor `openrouter:deepseek/deepseek-v4-flash`.

revisor2: dispensado rodada=D1 — sem superfície de risco
revisor2: dispensado rodada=D2 — sem superfície de risco
revisor2: dispensado rodada=D3 — sem superfície de risco
revisor2: dispensado rodada=D4 — sem superfície de risco

| achado | sev | veredito | rodada | evidência | dano | revisão | classe |
|---|---|---|---|---|---|---|---|
| R1 | HIGH | APLICADA | rodada=D1 | `DESIGN_SDD_IRPF_s2.md`, Pattern 5: a máscara usava o 3º bloco do CPF em vez dos 2 dígitos finais; agora o grupo tem nome. A prova dos trechos reprovou as 18 formas antes e passou depois; sabotagem AT-005 (b) nova | nao | EXTERNAL_REVIEW_20261229-154800 | contradiz-contexto |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=D1 | `scripts/motor_revisao.py:1086` e `:1109`: `conferir_datas` já calcula a idade pela `Data-base:` e exige o aviso, ligado por `aviso_base_velha_dias`. O revisor não recebeu o motor. A Decision 3 passou a dizer isso | nao | EXTERNAL_REVIEW_20261229-154800 | — |
| N2 | HIGH | APLICADA | rodada=D1 | `DESIGN_SDD_IRPF_s2.md`, Decision 5 já pedia a recusa em `--quem` e `--motivo`, sem o código; entrou `erro_de_cpf` no Pattern 5, com o caso na Testing Strategy | nao | EXTERNAL_REVIEW_20261229-154800 | — |
| R1 | HIGH | APLICADA | rodada=D2 | `DESIGN_SDD_IRPF_s2.md`, Decision 5 e Pattern 5: a recusa de CPF cobria só algumas opções; agora `main()` confere todos os argumentos, com nome de arquivo e de pasta, e o estado da fronteira guarda os nomes mascarados. Prova dos trechos verde; sabotagem AT-005 (c) nova | nao | EXTERNAL_REVIEW_20261229-155529 | contradiz-contexto |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=D2 | `DESIGN_SDD_IRPF_s2.md`, Pattern 3: `T.marcadoras` vazio é tema sem o recurso (NBC e RTC). Base do aluno sem marcadora cai em `ultimo is None` e devolve o aviso de cobertura desconhecida, caso que a prova dos trechos exercita. Entrou um comentário no código | nao | EXTERNAL_REVIEW_20261229-155529 | — |
| R1 | HIGH | APLICADA | rodada=D3 | `DESIGN_SDD_IRPF_s2.md`, Pattern 5: a correção da D2 comparava só os nomes mascarados, e a troca entre dois CPFs de mesmo final passava. Agora o nome leva um código do texto inteiro, com sal por foto. Reproduzido antes e percebido depois; sabotagem AT-012 (b) nova. O auditor discordou da gravidade, não do cenário. O Roberto autorizou a correção e 1 rodada extra em 2026-12-29 (D4) | nao | EXTERNAL_REVIEW_20261229-160039 | contradiz-contexto |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=D4 | O "não se aplica" com termo do alarme já é recusado em `scripts/motor_revisao.py:1143`. A recusa de `FORA_DA_JURISDICAO` com IRRF ou carnê-leão está em `DESIGN_SDD_IRPF_s2.md`: regra na Decision 4, chave `jurisdicao_recusa` no Pattern 4 e na tabela de configuração, caso "país com IRRF" na Testing Strategy. O revisor principal não teve achados | nao | EXTERNAL_REVIEW_20261229-160656 | — |
concluída: rodada=D4 design_sha256=04425377e6e5ca23b095c70a684e2634b8394ec06ccb83c6d9507833e181d500 EXTERNAL_REVIEW_20261229-160656

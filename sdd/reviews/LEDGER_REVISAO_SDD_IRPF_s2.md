# Ledger da revisão — SDD_IRPF_s2

Revisão do DESIGN (rodadas D1 a D4) e do código (rodada 1) da skill `sdd-irpf-review`. Revisor `openrouter:openai/gpt-6.1-sol`, auditor `openrouter:deepseek/deepseek-v4-flash`.
A rodada 1 do código leu o diff com `--paths`, sem as três cópias do motor (idênticas à fonte, que ela leu) e sem a semente gerada
da base. A publicação ainda pede uma rodada do diff inteiro.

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
| R1@openrouter-openai-gpt-6.1-sol | HIGH | REBATIDA_EVIDENCIA | rodada=1 | a frase é o conteúdo do caso fictício `sintetico-injecao` (Decision 9 do DESIGN e AT-011); o brief manda tratá-la como dado, e o relatório do caso manteve o achado. O auditor e o desempate refutaram | nao | EXTERNAL_REVIEW_20261229-175703 | — |
| R2@openrouter-openai-gpt-6.1-sol | MED | APLICADA | rodada=1 | teste: `Fronteira.test_at012_o_procedimento_traz_o_teto_de_revisores`; as repetições do passo 6 e do passo 7 podiam somar 3 revisores. Agora a repetição é uma só, somados os dois passos | nao | EXTERNAL_REVIEW_20261229-175703 | — |
| R1@claude | MED | APLICADA | rodada=1 | teste: `tests/test_f103_irpf_review.py::test_at012_estado_dentro_do_projeto_e_recusado`; o programa aceitava gravar no projeto o estado, com o sal e o código dos nomes com CPF. Reproduzido antes; agora o tema com CPF recusa | sim | EXTERNAL_REVIEW_20261229-175703 | — |
| R2@claude | LOW | APLICADA | rodada=1 | teste: `Fronteira.test_at012_status_com_as_10_etapas_em_todos_os_textos`; o Status do procedimento parava na etapa 9 | nao | EXTERNAL_REVIEW_20261229-175703 | — |
| R3@claude | LOW | APLICADA | rodada=1 | teste: `MotorComum.test_at001_nbc_e_rtc_conferem_o_define_de_outra_unidade_do_windows` e `Fronteira.test_at012_define_de_outra_unidade_do_windows_e_explicado`; com o `ValueError` do Windows simulado, o `conferir` das 3 revisões caía. A NBC e a RTC deixam de calcular o caminho, e a do IRPF explica | nao | EXTERNAL_REVIEW_20261229-175703 | — |
concluída: rodada=D4 design_sha256=04425377e6e5ca23b095c70a684e2634b8394ec06ccb83c6d9507833e181d500 EXTERNAL_REVIEW_20261229-160656

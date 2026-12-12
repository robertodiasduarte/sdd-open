# Ledger da revisão — CARTEIRA_DE_FRENTES

> Uma linha por achado decidido, de todas as rodadas da revisão adversarial desta frente. Conferido por
> `bash sdd/bin/ledger-revisao-lint.sh`. Critério da coluna `dano`: `sdd/review/CRITERIO_DANO.md`.

Engines: revisor `codex` (gpt-6.1-sol), auditor `openrouter:deepseek/deepseek-v4-flash`.

revisor2: dispensado rodada=D5 — sem superfície de risco
revisor2: dispensado rodada=4 — sem superfície de risco
revisor2: dispensado rodada=3 — sem superfície de risco
revisor2: dispensado rodada=2 — sem superfície de risco
revisor2: dispensado rodada=1 — sem superfície de risco
revisor2: dispensado rodada=D4 — sem superfície de risco
revisor2: dispensado rodada=D3 — sem superfície de risco
revisor2: dispensado rodada=D2 — sem superfície de risco
revisor2: dispensado rodada=D1 — sem superfície de risco

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| N1 | HIGH | APLICADA | rodada=D1 | DESIGN Decision 2 e Pattern 1: valor da hora, vezes, minutos, reais e multa iguais a zero saem 2 no conferir e no conta; caso no casos.json | nao | EXTERNAL_REVIEW_20261211-163237 |
| N1 | HIGH | APLICADA | rodada=D2 | DESIGN Pattern 1: implantacao_horas por is None, nunca or; calcular só depois do conferir, que recusa 0; caso implantação 0 no casos.json | nao | EXTERNAL_REVIEW_20261211-163445 |
| N1 | HIGH | APLICADA | rodada=D3 | DESIGN Pattern 1: texto do melhor caso do UX review e melhor_caso no JSON; casos de melhor caso no casos.json | nao | EXTERNAL_REVIEW_20261211-163742 |
| N2 | MED | APLICADA | rodada=D3 | DESIGN Decision 2: implantacao_horas informada tem de ser maior que zero, sem a frase contraditória | nao | EXTERNAL_REVIEW_20261211-163742 |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=D4 | DESIGN Pattern 1, linha do manter: o if c[manter_reais] vale para a expressão inteira; com manter_reais=0, manter_horas=10 e H=None o Python 3 devolve manter = 10, sem divisão | nao | EXTERNAL_REVIEW_20261211-164036 |
| R1 | HIGH | APLICADA | rodada=1 | roadmap-gravar.sh validar_conta lê escolha, motivo e data como o carteira.sh (sem BOM, sem comentário, linha com recuo); teste test_at005_nao_fazer_com_recuo_ou_comentario, vermelho antes | nao | EXTERNAL_REVIEW_20261211-174811 |
| R2 | MED | APLICADA | rodada=1 | carteira.sh calcular: multa com o valor ou as vezes num ano em nao sei sai sem conta, em vez de TypeError; 2 casos novos no casos.json, vermelhos antes | nao | EXTERNAL_REVIEW_20261211-174811 |
| R3 | MED | REBATIDA_EVIDENCIA | rodada=1 | DEFINE, Regras da conta: na multa V = 1 é artifício da conta (a multa acontece vezes num ano, não por mês); um equilíbrio em vezes por mês seria um número falso para o aluno; o auditor também discordou (DISAGREE_CONCERN) | nao | EXTERNAL_REVIEW_20261211-174811 |
| R1 | HIGH | APLICADA | rodada=2 | roadmap-gravar.sh validar_conta troca o comentário pelas quebras que ele tinha, como o carteira.sh; caso de comentário entre duas linhas no test_at005_nao_fazer_com_recuo_ou_comentario, vermelho antes | nao | EXTERNAL_REVIEW_20261211-181453 |
| R2 | MED | REBATIDA_EVIDENCIA | rodada=2 | o mesmo da rodada 1 (R3): na multa V = 1 é artifício do DEFINE; o auditor discordou com evidência (DISAGREE_EVIDENCE) | nao | EXTERNAL_REVIEW_20261211-181453 |
| R3 | MED | REBATIDA_EVIDENCIA | rodada=2 | DESIGN, carteira.sh lista: sem conta é o veredito de uma conta gravada; frente sem sdd/contas/<ID>.md é da fila de antes da F53 (AT-011) e listá-las encheria a revisão com a fila inteira | nao | EXTERNAL_REVIEW_20261211-181453 |
| N1 | MED | REBATIDA_EVIDENCIA | rodada=2 | carteira.sh calcular: no melhor caso manter = 0 e ganho > 0 (zeros recusados pelo conferir), então líquido <= 0 nunca ocorre no melhor caso; o não fazer por payback > 36 já leva a nota (ramo da linha 315) | nao | EXTERNAL_REVIEW_20261211-181453 |
| R1 | MED | REBATIDA_EVIDENCIA | rodada=3 | o mesmo das rodadas 1 e 2: na multa V = 1 é artifício do DEFINE; o auditor discordou (DISAGREE_CONCERN) | nao | EXTERNAL_REVIEW_20261211-182105 |
| R2 | MED | APLICADA | rodada=3 | roadmap-gravar.sh validar_conta lê linha a linha com strip(), como o carteira.sh (espaço Unicode some dos dois lados); caso com espaço não separável no test_at005_nao_fazer_com_recuo_ou_comentario, vermelho antes | nao | EXTERNAL_REVIEW_20261211-182105 |
| N1 | MED | REBATIDA_EVIDENCIA | rodada=3 | o mesmo N1 da rodada 2: no melhor caso manter = 0 e ganho > 0, então o ramo nunca se paga não ocorre com melhor_caso; o próprio auditor diz que as validações impedem o cenário | nao | EXTERNAL_REVIEW_20261211-182105 |
| R1 | HIGH | REBATIDA_EVIDENCIA | rodada=4 | a conta é um arquivo de uma chave por linha que a skill escreve; uma quebra no valor vira outra linha e nenhum leitor a distingue de uma linha do arquivo; o gravador recusa chave repetida, chave desconhecida e controle dentro da linha (AT-013), e o veredito gravado tem de bater com o recalculado sobre o mesmo arquivo | nao | EXTERNAL_REVIEW_20261211-193040 |
| R2 | MED | REBATIDA_EVIDENCIA | rodada=4 | o mesmo equilíbrio na multa das rodadas 1 a 3; o auditor discordou com evidência (DISAGREE_EVIDENCE) | nao | EXTERNAL_REVIEW_20261211-193040 |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=4 | roadmap.sh quadro --json: fila.ref é REF_NOME (o nome da branch, linha 1136), não um commit; a conta gravada pelo verbo conta entra na mesma branch e o lista a lê depois do fetch | nao | EXTERNAL_REVIEW_20261211-193040 |
| R1 | HIGH | APLICADA | rodada=5 | carteira.sh conferir lê a tese só quando a conta cita tese_trecho; tese fora do molde na padrão não barra conta sem trecho nem obrigatória; teste: test_at010_tese_fora_do_molde_nao_barra_conta_que_nao_a_cita, vermelho antes | sim | EXTERNAL_REVIEW_20261212-065111 |
revisor2: dispensado rodada=5 — sem superfície de risco
| R1 | MED | APLICADA | rodada=6 | carteira.sh: o lembrete da tese que falta (lista e tese) traz as 3 perguntas numeradas, como pede o AT-004; teste: test_at004_depois_entra_so_com_a_conta_e_o_lista_lembra, vermelho antes | nao | EXTERNAL_REVIEW_20261212-065520 |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=6 | TETO_TEXTO = 300 é constante global do carteira.sh (linha 78), usada também em entradas; o caso "longa" do test_at008_tese_suja_recusada_sem_gravar_nada passa com a recusa "passa de 300 caracteres" | nao | EXTERNAL_REVIEW_20261212-065520 |
revisor2: dispensado rodada=6 — sem superfície de risco
| N1 | MED | APLICADA | rodada=7 | carteira.sh entradas: tese_trecho e tese_porque presentes têm de vir os dois preenchidos (DESIGN, chaves opcionais: não vazias); teste: test_at006_trecho_e_porque_vazios_recusados, vermelho antes | nao | EXTERNAL_REVIEW_20261212-070031 |
revisor2: dispensado rodada=7 — sem superfície de risco
| R1 | LOW | REBATIDA_EVIDENCIA | rodada=8 | o teto do carteira.sh calcular olha só o veredito (r["veredito"] in TETO_TESE), não o caminho até ele; o ramo sem conta tem o caso "teto da tese: melhor caso fica sem conta" no casos.json, um caso por ramo como pede o AT-005 | nao | EXTERNAL_REVIEW_20261212-070525 |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=8 | NAO_FAZER = None é global no roadmap-gravar.sh (linha 355), antes do laço; o incluir sem --conta passa no test_at010_incluir_e_conta_sem_tese_como_antes e nos testes da F33S2 | nao | EXTERNAL_REVIEW_20261212-070525 |
revisor2: dispensado rodada=8 — sem superfície de risco

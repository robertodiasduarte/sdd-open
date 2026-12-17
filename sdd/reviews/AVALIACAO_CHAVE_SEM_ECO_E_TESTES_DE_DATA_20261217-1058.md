# Avaliação de contexto fresco — CHAVE_SEM_ECO_E_TESTES_DE_DATA (ciclo 1)

<<<AVALIACAO
VEREDITO: PASS

| AT | Sonda | Esperado | Observado | Resultado |
|----|-------|----------|-----------|-----------|
| AT-001 | `guardar-chave.sh`: chave digitada ao ver a frase com a leitura atrasada 1 s; em pedaços a cada 0,4 s; Enter como CR; 40 repetições sem atraso | exibição já desligada na frase, 0 vazamentos, chave gravada, exit 0 | tudo certo, 40/40. Na versão antiga, os 3 casos com atraso vazaram | PASS |
| AT-002 | os mesmos casos em `quadro-token.sh guardar p1` | idem | tudo certo, 40/40. Na versão antiga, os 3 casos com atraso vazaram | PASS |
| AT-003 | 12 interrupções por script: Ctrl-C antes, depois e junto da digitação, duas vezes e na janela de 1 s; SIGINT, SIGTERM e SIGHUP | morte pelo sinal, terminal igual ao de antes, nenhum arquivo criado | 24/24. Na versão antiga, 9 das 12 por script deixavam a exibição desligada. Ver achado 2 | PASS |
| AT-004 | aceito, vazio, com espaço, com aspas, Ctrl-D, terminal que já estava sem exibição, perfil com linha antiga | códigos 0/1/1 como antes e estado do terminal devolvido | códigos iguais aos da versão antiga; o terminal que já estava sem exibição continua sem ela; a linha antiga é trocada e a cópia do perfil é feita | PASS |
| AT-005 | `stty` falso: falha sempre; `-g` vazio; `-g` funciona e `-echo` falha; exit 127 | exit 1, "Nada foi gravado", sem pedir o segredo | 8/8; a frase nunca apareceu e nenhum arquivo foi criado | PASS |
| AT-006 | `apoio.roda_pty` contra scripts meus: um demora 2 s a desligar a exibição, outro nunca desliga; controle com `espera=False` | espera; reprova com o motivo; nada é digitado | esperou 2,1 s sem vazar; AssertionError "não desligou em 2 s: nada foi digitado" e nada chegou ao script; o controle vaza, como devia | PASS |
| AT-007 | relógio meu: módulos carregados num dia e os 82 testes da F62 executados no seguinte, sem filtro; também 2027-12-31 → 2028-01-01 | 0 reprovados | 0 de 82 nas duas viradas; na versão antiga, 12 de 82 | PASS |
| AT-008 | importei cada módulo de `tests/*.py` com o relógio espionado | 0 leituras da data na carga | 156 módulos, 0 leituras; na versão antiga, 2 (`test_f62_decisao:22` e `test_f62_fatia:26`) | PASS |
| AT-009 | F28, F42 e F62 no bash 3.2; comparação das linhas `assertNotIn` com `f7f087d4` | verdes e linhas intactas | 53, 42 e 107 testes OK (o padrão `test_f62*` inclui outros arquivos); linhas idênticas (13 e 15) | PASS |
| AT-010 | `check-versions --base origin/main` e `publish-gate` sobre o pacote montado; busca no MANIFEST | verdes; arquivos novos listados; versão nova | verdes; os 4 arquivos novos aparecem 1 vez cada; skill 1.0.3 → 1.0.4 | PASS |
| Verify Gate | `cmd` do DEFINE, conferido como idêntico | exit 0 | exit 0 | PASS |

ACHADOS

1. BAIXA: Ctrl-\ (SIGQUIT) deixa a exibição desligada nos dois scripts.
   - Reprodução: num terminal com bash 3.2 e HOME temporário, rode `/bin/bash sdd/bin/quadro-token.sh guardar p1`, tecle Ctrl-\ na frase e confira com `stty -a`: aparece `-echo`. O mesmo acontece com o `guardar-chave.sh`. Na sonda: rc=-3, eco_no_fim=False.
   - Alcance: já era assim em `f7f087d4`, e o DEFINE só lista Enter, valor recusado, Ctrl-C, SIGTERM e SIGHUP. O pedido original, porém, fala em "qualquer saída", e o comentário novo nos scripts diz "O trap a devolve em qualquer saída", o que não vale para este sinal.
   - Nada vaza e nada é gravado. Para recuperar o terminal: `stty sane`.

2. BAIXA: um Ctrl-C nos primeiros milissegundos do script às vezes é ignorado.
   - O script continua esperando na frase, com a exibição desligada. Na vez em que a sonda mandou um segundo Ctrl-C, ele encerrou o script e a exibição voltou.
   - Reprodução: enviar `\x03` pelo pty entre 0 e 60 ms depois de o script começar, repetidas vezes. Ocorreu em 1 de 460 tentativas no `guardar-chave.sh` e em 2 de 460 no `quadro-token.sh`. Na versão antiga, 0 em 300 por script.
   - Causa provável, não confirmada: o bash 3.2 descarta o SIGINT quando ele chega enquanto o `stty` filho termina normalmente.
   - Nos 24 casos do AT-003, com a frase já na tela, não ocorreu. Nada vaza e nada é gravado.
>>>

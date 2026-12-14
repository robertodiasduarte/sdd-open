## Auditoria por achado

**R1** — **AGREE**  
O reenvio em `sdd/bin/roadmap-gravar.sh` (trecho com `sem_codigo` no reenvio, por volta da linha 1109) compara a nova linha com **todas** as linhas lidas do arquivo, incluindo as que já foram substituídas. Uma linha histórica (DEC-1) que foi substituída e tem o mesmo texto que a nova proposta faz o sistema declarar `ENVIADO` sem gravar a decisão solicitada. Isso contraria o AT-008, que exige que o reenvio acrescente a linha nova quando ela não existe como decisão vigente.

## Achados novos

Não há. O único defeito grave identificado (reconhecimento indevido de sucesso no reenvio) já foi registrado pela revisão como R1; não há outro defeito de severidade HIGH ou MED omitido.

## Bloco de vereditos

<<<VERDICTS
{"achado":"R1","veredito":"AGREE","justificativa":"O reenvio usa sem_codigo sobre todas as linhas (inclusive substituídas), permitindo declarar sucesso ao encontrar uma linha histórica com o mesmo texto, contrariando o acréscimo."}
VERDICTS>>>
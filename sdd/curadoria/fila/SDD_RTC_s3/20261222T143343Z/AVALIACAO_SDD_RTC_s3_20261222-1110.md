<<<AVALIACAO
veredito: NEEDS_WORK

Resumo: os 15 ATs passam por execução. Rodei 321 testes dos módulos F87/F79, os dois gabaritos, a conferência do motor e 11 sondas minhas em projetos temporários. Tudo saiu como o DEFINE pede. Fica 1 achado pequeno no texto da leitura manual do AT-004, que é a parte mexida nas rodadas 3 a 5. É uma frase de duplo sentido que, na leitura mais natural, inverte uma regra. O conserto é de uma linha nas duas skills.

| AT | sonda | esperado | observado | resultado |
|---|---|---|---|---|
| AT-001 | `rtc/nbc_review.py alarme` com o termo ("reforma tributária" ou "depreciação") só nas 5 linhas do Technical Context, no corpo e em `### Governança`; arquivo ausente (AVAL-14). `test_at001_*`, inclusive a medição nos 85 DEFINEs (AVAL-10) | as 5 linhas não contam e o resto conta; nada é gravado; exit 0 nos dois casos e 64 sem arquivo | SEM ALARME / ALARME — 1 termo(s); a árvore ficou igual; ausente sai 64; testes OK | PASS |
| AT-002 | `test_at002_*` (texto do passo 14 e da referência; sequência por execução) e grep do passo 14 e de `references/revisoes-automaticas.md` | sem alarme grava `N.A. — sem termo do alarme` e avisa em 1 linha; com alarme grava o marcador antes, diz "IA vai ler", "até 2 revisores" e "para interromper"; NBC inteira antes da RTC | textos presentes (linhas 391-409 da SKILL e 59 da referência); testes OK. A obediência do agente não se prova por execução, como o próprio AT diz | PASS |
| AT-003 | p_trava.py: 25 casos em `revisoes-define.py` e em `verify-gate.sh --checar` (AVAL-11) | pendente, vazio, cortado, `# Anexo` com Decisão solta, data ou hora impossível, sem Resultado, linha pendente/falhou/outra feature/relatório inexistente saem 5, também com linha N.A. ou dispensada; decidido e CRLF saem 0 | igual ao esperado nos 25 casos | PASS |
| AT-004 | p_caminhos.sh (AVAL-15): `sdd-fluxo.sh seguir` para design e ux-review, `sdd-drive.sh iniciar`, `verify-gate.sh` da origin/main, sem `revisoes-define.py`, sem a linha Governança | seguir e drive param com o motivo; o drive recusa o gate anterior; sem o script e com a linha, sai 5 e diz "atualize sdd/bin/"; sem as linhas, só avisa | pendente e cortado: seguir exit 1 com PARAR e gate 5; decidido: 0; drive exit 20 citando A1; gate anterior: drive exit 2 "versão anterior"; sem script: gate 5 e seguir 1; sem linhas: VERDE com aviso; sem Governança: `GOVERNANÇA NÃO REVISADA` (que a skill reconhece) | PASS, com o ACHADO 1 no texto da leitura manual |
| AT-005 | p_semlinhas.sh (AVAL-20) e `test_at005_*` | DEFINE sem as linhas: só aviso com a frase pronta, citando o pendente, sem mudar o exit | aviso com `/sdd-rtc-review …` e "atenção, há revisão RTC sem fechar: … A1 sem decisão"; exit 0, e exit 2 quando o cmd falha | PASS |
| AT-006 | p_trava.py, dispensa sem motivo, sem nome, sem data e com 31/02/2026; dispensa completa (AVAL-11) | sai 5 citando o campo; a dispensa completa passa; a dispensa não vale com achado pendente | "dispensa sem motivo/nome/data válida"; completa 0; dispensada com A1 pendente 5 | PASS |
| AT-007 | p_tipos.sh, `nbc_review.py conferir --fase revisor` (AVAL-21) | tipo errado ou ausente reprova citando o achado | aprimoramento ou recomendação em divergente: exit 1 "A1 … tipo … não sai do veredito"; sem tipo: exit 1 | PASS |
| AT-008 | p_registrar.sh e p_troca.sh (AVAL-12, AVAL-13) | recusar, adiar ou trocar sem motivo recusa com sha igual; `aplicar` grava a pendência com o caminho | todas as recusas exit 1 com sha igual, inclusive a troca só de quem (Ana→Bruno); o DEFINE recebeu "Pendência adiada (A1 · AT-003) … motivo … · sdd/reviews/NBC_REVIEW_X.md" | PASS |
| AT-009 | gabaritos e motor (AVAL-22); relatório NBC antigo na fase final (AVAL-21); 321 testes F87/F79 OK (AVAL-10) | 14/14, 10/10, 23 achados NBC com tipo, antigo aceito | "APROVADO — 14 de 14", "10 de 10", "MOTOR IGUAL", 23 com tipo; antigo com adiar sem motivo: APROVADO fase final | PASS |
| AT-010 | entrada da skill por link só do arquivo; link para cópia com motor alterado e `PYTHONIOENCODING=cp1252` (AVAL-16) | roda; MOTOR ALTERADO | SEM ALARME exit 0; MOTOR ALTERADO exit 1, nas duas skills | PASS |
| AT-011 | registrar e aplicar sobre relatório por link fora da raiz (AVAL-12) | recusa com sha igual dos dois lados | "fora da raiz do projeto", exit 1, sha igual | PASS |
| AT-012 | `test_at012_*` (gera o starter de uma tag e roda instalar/funil/conferir sem sdd/bin), dentro da execução da AVAL-10 | 22 skills, com a rtc rodando | testes OK | PASS |
| AT-013 | p_fatias.sh (AVAL-17); recibo VERIFY-GATE-final.log | Projeto com ≤4 testes por unidade; cada unidade em exatamente 1 das 16 fatias | 7 unidades × 4 = 28; 1165 unidades, 0 repetidas, 0 sem fatia; no recibo, cada `Projeto[nde7]` tem testes=4 | PASS |
| AT-014 | p_registrar.sh (3 trocas), p_fronteira2.sh (AVAL-19) | anteriores legíveis; o relatório novo cita a versão guardada; sem poder guardar, recusa; repetir não muda | Ana, Bia, Caio e Duda legíveis; `**Revisão anterior:** sdd/reviews/historico/…`, com o motivo da Ana; com `historico` sendo arquivo: "DECISÃO ANTERIOR NÃO GUARDADA" exit 1; repetir mudando só a hora: sha igual | PASS |
| AT-015 | p_fronteira.sh (AVAL-18); `test_at015_*` | escrita fora: lista, não apaga, exit 1; selo errado reprova; teto 2/4 no texto | "criado: intruso.txt / alterado: DEFINE", "nada foi apagado", exit 1, os arquivos continuam; selo errado: "ESTADO DA FRONTEIRA ALTERADO" exit 1; teto e `tentativa n de 2` na referência | PASS |

ACHADOS
1. (baixa) A leitura manual da sdd-design e da sdd-ux-review tem uma frase que, lida do jeito mais natural, inverte a regra do "adiado sem motivo".
   - Reprodução: `grep -n 'adiado sem motivo\|vale também com a linha' .agents/skills/sdd-design/SKILL.md .agents/skills/sdd-ux-review/SKILL.md` (AVAL-23).
   - Na lista "pare se:", a design diz na linha 102 (e a ux-review na 113): "recusado sem motivo, adiado sem motivo (vale só no relatório NBC antigo, de títulos sem o tipo)".
   - No mesmo bloco, a linha 96/107 usa "(vale também com a linha `N.A.`…)" no sentido de "esta parada também se aplica". Com esse paralelo, a frase da linha 102/113 diz que parar por adiado sem motivo só vale no NBC antigo.
   - O script faz o contrário (`falta_na_decisao`: o adiado sem motivo só é aceito quando `antigo`). Quem conferir à mão pode deixar passar um relatório novo com `adiar` sem motivo e travar um relatório NBC antigo que está certo.
   - Conserto sugerido: "adiado sem motivo (exceto no relatório NBC antigo, de títulos sem o tipo)", nas duas skills.

Observações (não bloqueiam e não são contrato):
- Uma linha `**Decisão:**` dentro de um comentário HTML de várias linhas (`<!--` e `-->` em linhas próprias) é lida como decisão vigente: sai 0 (AVAL-11, caso "decisao do A1 dentro de comentario HTML"). Ela não aparece no relatório renderizado. O dano depende de alguém editar à mão, porque o `registrar` nunca escreve assim.
- O `test_python_resolver.Limpeza` está vermelho no recibo, pela guarda de rm desta máquina, e não foi contado.

NAO_VERIFICADO
- Que o agente de fato siga o passo 14 e não despache um 3º revisor: é comportamento do agente. Só o texto foi conferido, como o próprio DEFINE prevê no AT-002 e no AT-015.
- A suíte inteira e o `verify-gate.sh` sem `--checar` não rodaram, pela regra do ambiente. Valho-me do recibo VERIFY-GATE-final.log, em que só o Limpeza está vermelho.
- Não há superfície visual.

Evidência (todas com `$ comando` na 1ª linha, caminhos trocados por `<projeto>`/`<temporario>`, sem números de 11 dígitos):
<projeto>/sdd/reports/evidence/SDD_RTC_s3/AVAL-10-modulos-f87-f79.log até AVAL-23-leitura-manual-texto.log (AVAL-10 a AVAL-23). As AVAL-01 a AVAL-07 já existiam e não foram mexidas.
As sondas estão em <temporario>/probes/.
>>>

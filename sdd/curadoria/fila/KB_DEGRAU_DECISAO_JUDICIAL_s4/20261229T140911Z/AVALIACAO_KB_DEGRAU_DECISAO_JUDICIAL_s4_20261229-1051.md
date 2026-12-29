# Avaliação em contexto fresco — KB_DEGRAU_DECISAO_JUDICIAL_s4, ciclo 2

<<<AVALIACAO
feature: KB_DEGRAU_DECISAO_JUDICIAL_s4 · ciclo: 2 · commit avaliado: 2394ae10 (sem diferença local em `sdd/kb`, `.agents`, `tests`, `scripts` e `MANIFEST.txt`)
VEREDITO: PASS

O Verify Gate do DEFINE, rodado num clone descartável com `origin/main` no ponto de partida da frente (9c3a699e), saiu com exit 0:
- 11 bases aprovadas no validador e 2 sementes iguais às bases.
- 7 módulos de teste verdes: 30, 167, 51, 74, 32, 78 e 63 testes.
- `check-versions` verde contra a v2.75.0.
- Os 30 testes da fatia também passam no Python 3.9.6.

Além do gate, fiz quatro sondas próprias, sem reaproveitar o código de teste do projeto:
- **conteudo:** 109 conferências contra a tag v2.75.0, 0 falhas.
- **fontes:** 59 frases que sustentam R1 a R11 procuradas no texto oficial, 0 faltas.
- **aluno:** instala as bases da v2.75.0 e decide com os 2 revisores.
- **mutacoes:** 39 erros plantados, um de cada vez, e os testes do projeto acusaram os 39.

| AT | Sonda | Esperado | Observado | Resultado |
|---|---|---|---|---|
| AT-001 | conteudo, fontes e 3 mutações | R1 a R5 como na tabela; nenhuma regra confirmada sobre notícia | as 5 conferem; confirmadas sobre notícia: 2 na v2.75.0, 0 hoje; textos conferem com Resolução CGSN 191, Ato 12, FAQ, página da NFS-e, NT 1.61 e manual do Simples | PASS |
| AT-002 | conteudo e 2 mutações | 11 rótulos mudam, só eles; legenda separa os tipos | 11 mudanças (4+5+1+1), nenhuma a mais; as 2 legendas separam | PASS |
| AT-003 | conteudo, busca de "31/12/2026", notícia da AGU e 2 mutações | alerta cita a AGU, ações, datas, não leitura e referendo; ninguém nega a data | tudo presente nas 2 bases; a única negação que resta está num registro de captura antigo, exceção prevista | PASS |
| AT-004 | conteudo e 1 mutação | decisão do STF só como lacuna | sem ficha, linha ou regra; lacuna escrita nas 2 bases | PASS |
| AT-005 | conteudo, NBC TG 52 lida no DOU e 2 mutações | R6 e R7 completas; CPC 52 sai da consulta e entra na correspondência | confere com os itens 2, 4 a 7, 9 a 15 e 20 e com a vigência; linha 52 · IFRS 19 presente | PASS |
| AT-006 | conteudo, PDFs das NBC TG 12, 36, 40 e 48 e 3 mutações | R8 completa; 3 normas no CFC com SHA-256; aviso 13 e 22 mantido; 21 regras conferidas; R9 a R11 corrigidas | R8 a R11 conferem com os itens; as 21 são exatamente as que citam as 3 normas; as impressões batem com o texto de hoje | PASS |
| AT-007 | conteudo e 2 mutações | linha aprovada em 8 bases, ausente em 3 | idêntica ao DEFINE nas 8; ausente nas 3 | PASS |
| AT-008 | aluno (ordens) e 1 mutação | 8 ordens por revisor, 0 reprovação, 0 recusa, 0 sobra | RTC 8×11 e NBC 8×8 = 152 decisões, tudo zero, com as bases validadas após cada uma; um link entre as 2 regras da NBC TG 52 é acusado | PASS |
| AT-009 | aluno (edita), em RTC e NBC, com regra e linha de catálogo | nada muda sem decisão; o texto que sai fica guardado | arquivos iguais byte a byte após `novidades` e `instalar`; recusar mantém o texto; trazer guarda o antigo em `sdd/RTC_SEMENTE.md` ou `sdd/NBC_SEMENTE.md` | PASS |
| AT-010 | gate e mutações dos limites 1, 2, 3, 4, 5 e 7 nas sementes reais | reprovar, dizendo o limite e o item | os 6 acusados com número e item; o limite 6 não tem teste, como o DEFINE já previa | PASS |
| AT-011 | conteudo, gate e 5 mutações | 475 → 478, status e 14 conflitos mantidos, resto igual | NBC 379→382, RTC 96→96; só R1 a R11 mudaram; 3 bases paradas iguais; motor e `sdd-kb` intactos | PASS |
| AT-012 | conteudo e 4 mutações | 6 campos por mudança; log só cresce; lista de alterados; sem `revisar` | tudo confere, sem entrada a mais; as mutações dizem base e entrada | PASS |
| AT-013 | conteudo e 5 mutações | capturas intactas; valores antigos no log; método e cópia permanente | 4 capturas intactas; fontes novas e relidas completas; a trava da captura vale mesmo depois de outra fatia mexer na base | PASS |
| AT-014 | conteudo, fontes e 3 mutações | 8 regras conferidas; reprovar divergência, falta ou mudança posterior | 8 de 8 "confere", com a impressão do texto de hoje; na minha leitura, nenhuma divergência | PASS |

**ACHADOS**

Nenhum que reprove. Duas observações menores, que não violam critério:
1. **`TG52-20-AO-OPTAR`, saída da norma.** A regra diz que quem deixa a norma "também traz o comparativo, de valores e de texto". O item 15 só pede o de texto "se isso for necessário para o entendimento". A condição aparece para quem entra, não para quem sai. A conferência do Build já registra essa ressalva. Reprodução: `grep -n "quem deixa a norma" sdd/kb/nbc-quadro-geral/rules/TG52-20-AO-OPTAR.md`, comparado com o item 15 no DOU.
2. **`TG40-25-VALOR-JUSTO`, item 29(c).** "Em certos casos" não diz qual é o caso: quando o valor justo da participação discricionária não puder ser medido de forma confiável. Também está anotado na conferência do Build. Reprodução: `grep -n "em certos casos" sdd/kb/nbc-instrumentos-financeiros/rules/TG40-25-VALOR-JUSTO.md`.

Se alguma dessas duas regras mudar, a conferência e a semente precisam ser refeitas (AT-006 ou AT-014, e AT-011).

**NAO_VERIFICADO**
- **Servidor do CFC ao vivo.** `www1.cfc.org.br` recusou a conexão (curl 35, reset) para as NBC TG 12, 36 e 40, e não insisti. Li cópias dos PDFs que já estavam no scratchpad desta máquina, com o SHA-256 igual ao do DEFINE. O critério "conferência das fontes do CFC sem apontar mudança" se apoia só no `robo-cfc.log` do Build, que não repeti.
- **18 das 21 regras do AT-006.** Reli no texto da norma só as 3 corrigidas (R9 a R11). Nas outras 18 conferi a cobertura, o resultado gravado e a impressão do texto, não o conteúdo.
- **Quem fez as conferências.** Não há como provar por execução que foi um agente em contexto fresco.
- **SHA-256 das páginas da internet.** Conferi o conteúdo, não a soma, porque o script de extração do Build não está descrito a ponto de ser repetido.
- **Texto da LC 214, da NT 1.61, do Ato 12 e da notícia de 08/12.** Lidos em cópias locais já baixadas, não ao vivo.
- **Suíte inteira e `publish-gate`.** Não rodei; o DEFINE os deixa para antes da publicação.

**Evidência** (pasta `sdd/reports/evidence/KB_DEGRAU_DECISAO_JUDICIAL_s4/`): `AVAL-c2-gate.log`, `AVAL-c2-conteudo.log`, `AVAL-c2-fontes.log`, `AVAL-c2-at008.log`, `AVAL-c2-at009.log`, `AVAL-c2-mutacoes.log`, `AVAL-c2-python39.log`. Conferidos: sem caminho da máquina e sem 11 dígitos seguidos.

No `AVAL-c2-at009.log`, a linha da OTCFC1 mostra "base valida: False" ao recusar. Isso vem da edição que o meu roteiro fez: o `RULE_MAP.md` repete o título da fonte, e a base já reprovava antes da decisão. Não é defeito da fatia.

**Ambiente:** scripts e clones ficaram em `<pasta temporária>/`. No repositório gravei só os 7 logs. Não li os `AVAL-*` do outro ciclo nem a avaliação anterior; vi apenas os nomes na listagem.
>>>

# Avaliação em contexto fresco — KB_DEGRAU_DECISAO_JUDICIAL_s4, ciclo 1

<<<AVALIACAO
FEATURE: KB_DEGRAU_DECISAO_JUDICIAL_s4 · ciclo 1 · commit f9d7654a
VEREDITO: PASS

Os 14 ATs passaram por execução e não há achado bloqueante. Uma parte ficou sem leitura minha: os 3 PDFs atuais do CFC, que o servidor não entregou (ver NAO_VERIFICADO).

## O que rodei
- **Gate do DEFINE, copiado do YAML:** exit 0. 11/11 bases com PASS no `validate_kb`, 2/2 sementes iguais, 29 testes da s4 e os outros 6 módulos OK, `check-versions` contra v2.75.0 PASS. Log: `AVAL-gate.log`.
- **Sonda própria de conteúdo contra a tag v2.75.0**, sem usar o arquivo de teste da fatia: exit 0. Log: `AVAL-conteudo.log`.
- **Sonda própria do aluno:** 8 ordens com sorteio meu em cada revisor, validando toda a base depois de cada decisão. Logs: `AVAL-at008-ordens.log`, `AVAL-at009.log`.
- **15 mutações num clone descartável, uma por vez:** as 15 foram reprovadas pelo teste do AT esperado. Sem mutação, 29 OK. Log: `AVAL-mutacoes.log`. Os ATs 008 e 009 não tiveram mutação; neles a prova é a sonda própria.
- **Leitura das fontes oficiais (só GET):** log `AVAL-fontes.log`.

## Tabela por AT
| AT | Sonda | Esperado | Observado | Resultado |
|---|---|---|---|---|
| 001 | gate; sonda de conteúdo; 2 mutações pertinentes (fonte volta à notícia; rótulo); leitura das fontes | R1 a R5 como na tabela; 0 confirmada sobre `orientacao-oficial` | 0 confirmadas. Resolução CGSN 191 lida no DOU (§ 1º, § 1º-B, efeitos em 01/11/2026). Página da NFS-e de 24/12/2026 e FAQ 15.1/20.1 batem. Manual com o mesmo SHA-256 do catálogo e os 2 prazos | PASS |
| 002 | sonda compara os tipos com a tag; mutação de rótulo | 11 linhas mudam de tipo, nenhuma outra | 4 + 5 + 1 + 1 = 11; legenda separa os tipos | PASS |
| 003 | busca de "31/12/2026" nos textos; leitura do alerta; 2 mutações | alerta com AGU, ADIs, datas e ressalvas; ninguém nega a data | os 2 alertas completos; notícia da AGU confirma ADIs, 21/12, efeitos e 01/03/2027; nenhuma negação | PASS |
| 004 | sonda e mutação (ficha da ADI) | decisão do STF só como lacuna | 0 fichas; lacuna na linha de pesquisa | PASS |
| 005 | gate; NBC TG 52 lida no DOU; mutação | R6 e R7 fiéis; CPC 52 fora de `em-consulta` | itens 2, 4 a 7, 9 a 15, 20 e a vigência conferem com o texto das 2 regras | PASS |
| 006 | gate; mutação do aviso 13/22; evidência das 21 regras | R8, 3 linhas do CFC, 21 regras conferidas, R9 a R11 corrigidas | 21/21 "confere", com a impressão do texto atual. R9 a R11 batem com as cópias arquivadas das NBC TG 36 e 40 | PASS, com ressalva abaixo |
| 007 | sonda conta as linhas; mutação | 8 bases com, 3 sem | 8 e 3 | PASS |
| 008 | 8 ordens próprias por revisor | 0 reprovação, 0 recusa, 0 sobra | RTC: 11 itens, 88 decisões. NBC: 8 itens, 64 decisões. 0/0/0 nos dois | PASS |
| 009 | aluno editou 2 regras e 2 linhas de catálogo, em 3 bases; `novidades`, `recusar`, `trazer` | texto só sai com decisão e fica guardado | `novidades` não altera a base; recusar mantém; trazer troca e guarda o texto antigo; base válida em todos | PASS |
| 010 | gate (casos errados de cada limite do AT); mutação na semente real | reprovar dizendo limite e item | acusou `(7, 'nbc-quadro-geral: TG52-7-…')` | PASS |
| 011 | sonda contra a tag; `git diff` do motor e da `sdd-kb`; mutação | 478 regras, 0 status mudado, só R1 a R11, 14 em conflito | 382 + 96 = 478; 0; exatamente as 11; 14; motor e `sdd-kb` sem diferença da main | PASS |
| 012 | sonda (log só cresce, 11/11); 2 mutações | motivo em cada mudança; log antigo intacto | sem motivo e entrada antiga alterada foram acusados com base e entrada | PASS |
| 013 | capturas comparadas com a tag; 2 mutações | capturas intactas; valores antigos no log | 4/4 intactas; as 2 mutações acusadas | PASS |
| 014 | gate; mutação de uma data na R5; minha releitura das fontes | 8 regras conferidas e travadas | mutação deu "mudou depois da conferência"; reli na fonte R1, R2, R3, R5, R6 e R7. Da R4, só o comunicado de 06/08/2026 | PASS |

Superfície visual: não há.

## NAO_VERIFICADO
1. **PDFs atuais das NBC TG 12, 36 e 40 no CFC.** O servidor derrubou a conexão em todas as tentativas. Por isso não recalculei os 3 SHA-256 nem li os itens 30A a 30C, 5B a 5D e 44OO, que sustentam a R8. Para eles valem as evidências do build: `conferencia-8-regras.json`, `conferencia-21-regras.json` e `robo-cfc.log`.
2. **Robô do CFC.** `python3 -I scripts/nbc_cfc.py conferir .` me deu "4 iguais · 0 mudou · 36 não conferidas", pela mesma falha de rede. Não contradiz o log do build ("52 iguais · 0 mudou"), mas também não o reproduz. Para fechar os itens 1 e 2, repetir o comando quando o CFC responder.
3. **NT 2025.002 (R4), Ato Conjunto 12 e Anexo VI.** Não reabri.
4. **Suíte inteira e `publish-gate`.** O DEFINE os deixa fora do gate; não rodei.

## ACHADOS
Nenhum bloqueante. Duas observações de baixa gravidade na R9 (`TG36-4-DISPENSA`), em texto que já existia e está fora do que foi decidido para a fatia:
- **O1.** A regra diz "sócios avisados e sem objeção"; o item 4(a)(i) diz "foram consultados e não fizeram objeção". A conferência das 21 regras já anotou isso.
- **O2.** A regra pede "controladora acima que publique demonstrações consolidadas". O item 4(a)(iv), na redação da R3, também aceita demonstrações em que as controladas são medidas a valor justo pelo resultado.
- **Reprodução das duas:** comparar `sdd/kb/nbc-grupos-e-investimentos/rules/TG36-4-DISPENSA.md` com o trecho do item 4 em `AVAL-fontes.log` (cópia arquivada no Internet Archive, mesmo SHA-256 do catálogo da v2.75.0).
- **Cuidado:** corrigir o texto muda a impressão da regra e exige nova conferência (AT-006). É decisão do Roberto, pode ir para outra frente.

## Arquivos gravados
Só os 6 `AVAL-*.log` em `sdd/reports/evidence/KB_DEGRAU_DECISAO_JUDICIAL_s4/`: gate, conteudo, at008-ordens, at009, mutacoes, fontes. O `AVAL-fontes.log` é uma seleção de trechos, com os SHA-256 cortados em 16 caracteres para não formar 11 dígitos seguidos. Nos logs das sondas troquei o caminho da pasta temporária por `SCRATCH`. A 1ª linha do log do gate descreve o comando em vez de repeti-lo. O log do AT-009 é o da rodada final; as duas anteriores falharam por erro de uso da CLI na minha sonda, não do produto. Nenhum código ou documento do projeto foi editado.
>>>

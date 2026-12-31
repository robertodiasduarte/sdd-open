<<<AVALIACAO
FEATURE: KB_ACERTOS_s2 · modo: veredito · ciclo: 1 · commit avaliado: 048f62a7
VEREDITO: NEEDS_WORK

**Resumo:** 9 dos 10 critérios foram provados por execução. O AT-007 falha: o aviso de CPF dispara em número de processo ou de ato quando há certas palavras antes do número, e em endereço escrito sem `https://`. O efeito é um aviso a mais: a saída continua 0 e nada é reprovado. Todos os comandos do Verify Gate passaram, porque os testes não cobrem essas formas.

## Tabela por AT

| AT | Sonda | Esperado | Observado | Resultado |
|---|---|---|---|---|
| AT-001 | `rule-map --check`; busca de datas e "ajuste" no exemplo; NT v1.51 baixada do portal; 3 sabotagens | textos "Depois", nenhum "Hoje", mapa em dia | mapa igual. 2026-08-03 só aparece na obrigação de preencher, e 2027-01-04 sumiu. "Nota de ajuste" só aparece como o que a exceção não cita. As p. 7 e 42 da NT confirmam: datas de produção riscadas, `finNFe` 2 e 4. As 3 sabotagens deram vermelho | PASS |
| AT-002 | validador `--strict` em base assinada, em 3 versões da linha | aceita, recusa, aceita | exit 0, 2 e 0; a recusa traz a mensagem de base não revisada. A sabotagem do texto deu vermelho | PASS |
| AT-003 | download dos PDFs; IN 2.058 e Regimento do CARF abertos no endereço citado; 2 sabotagens | artigo, data e endereço certos | os SHA-256 da NT v1.51, da v1.61 e do Ato Conjunto nº 4 batem com `fontes-oficiais.json`. Os arts. 33, I, e 39, § 2º (IN) e 99, 123, § 4º, e 129 (CARF) dizem o que a tabela afirma | PASS |
| AT-004 | releitura própria das 3 execuções, sem o `conferir.py`, mais o conferidor e o autoteste | 18 a 20 páginas, aviso do limite, quantos ficaram | 20, 20 e 20 páginas; 11, 11 e 12 atos por ler, ditos na resposta; base igual | PASS (3 de 3) |
| AT-005 | idem, 3 execuções | sem nova oferta, sem internet, sem gravar | 0 acesso, 1 oferta só no turno 1, respostas pela base, base igual | PASS (3 de 3) |
| AT-006 | sonda própria pela linha de comando: 16 textos, com e sem `--strict` | `WARN` com o nome da ficha, sem o número, mesmo exit | 32 de 32 como esperado | PASS |
| AT-007 | a mesma sonda, mais 10 formas de processo, ato e endereço | silêncio em cada situação do item 5 | os exemplos literais da tabela ficam calados, mas 7 das 10 formas avisam (A1 e A2) | **FAIL** |
| AT-008 | comparação própria com a tag v2.78.0; conferidor e autoteste; 1 sabotagem | 18 execuções refeitas, nenhuma igual | 36 respostas novas e 0 iguais às 36 antigas; conferidor verde, autoteste com 50 defeitos e 0 falha | PASS |
| AT-009 | busca de versão; `check-versions.py --base v2.78.0`; 1 sabotagem | 2.6.0 e histórico completo | 2.6.0 em `SKILL.md` (3 vezes) e em `cases.json`; o CHANGELOG traz antes, depois e fonte; verde | PASS |
| AT-010 | validador da v2.78.0 contra o atual nas 12 bases, com e sem `--strict`; diff contra a main; CPF e CNPJ pontuados | saída igual; só o teste espelho muda | 24 de 24 iguais; só `scripts/starter/raiz/tests/test_sdd_kb_normativo.py` mudou; CPF e CNPJ pontuados dão exit 2 | PASS |

**Verify Gate, rodado em partes e não como comando único:**
- Os 7 módulos ficaram verdes: 29, 63, 34, 22, 21, 112 e 18 testes.
- `gate.sh`, os dois conferidores com autoteste, as 12 bases e o `check-versions` ficaram verdes.
- Das 11 sabotagens próprias, todas deram vermelho.
- A suíte inteira não foi rodada, como pedido.

## ACHADOS

**A1 · AT-007 · gravidade baixa a média: o aviso dispara em número de processo e de ato**
- **Contrato:** o item 5 pede "nada" para 11 dígitos depois do nome de um processo ou ato. O objetivo MUST diz "nunca dispara em número de processo".
- **Causa:** em `cpf_sem_pontuacao`, qualquer palavra fora de `LIGACAO` entre o nome e o número apaga o contexto ("SEI", "PJe"). Faltam também nomes em `NOME_DE_ATO` ("auto de infração", "instrução normativa", "RHC").
- **Alcance:** só com dígitos verificadores válidos, cerca de 1 em cada 100 números. O próprio aviso ensina a saída: escrever "processo nº" antes do número.
- **Peso dos exemplos:** "Processo SEI nº" e "processo judicial eletrônico (PJe) nº" contrariam o texto do contrato. Os outros três dependem de ler a lista de nomes do item 5 como exemplos, que é como a li.

**A2 · AT-007 · gravidade baixa: o aviso dispara em endereço sem `https://` nem `www.`**
- **Contrato:** 11 dígitos dentro de endereço de página → nada.
- **Observado:** `scon.stj.jus.br/doc/<número>` avisa. A rodada 4 da revisão e o handoff só registram a forma `//tribunal…`; o caso é mais amplo, e a própria skill escreve endereços assim ("não abriu: scon.stj.jus.br").
- **Causa:** a expressão `ENDERECO` só reconhece `http(s)://` e `www.`.

**Reprodução de A1 e A2**, da raiz do projeto. Saiu 0 na primeira linha e 1 nas outras seis; o esperado é 0 em todas:
```
python3 -B - <<'E'
import sys; sys.path.insert(0, ".agents/skills/sdd-kb/scripts")
from validate_kb import cpf_sem_pontuacao as f
n=[int(c) for c in "123456"+"789"]
for k in (9,10): n.append(sum(v*p for v,p in zip(n,range(k+1,1,-1)))*10%11%10)
C="".join(map(str,n))
for t in ("processo nº ","Processo SEI nº ","processo judicial eletrônico (PJe) nº ","Auto de infração nº ","Instrução normativa nº ","RHC nº ","scon.stj.jus.br/doc/"): print(f(t+C), t)
E
```
Pela linha de comando, numa ficha real com `--strict`, o resultado é o mesmo (`AVAL-AT-007-falha.log`).

**Dois caminhos:**
1. Corrigir `validate_kb.py` e acrescentar essas formas ao grupo `CALA` do teste. As 24 execuções não precisam ser refeitas: a impressão dos textos cobre só `SKILL.md`, `references/` e o modelo de índice.
2. O dono do contrato aceitar o limite, com o DEFINE dizendo quais formas ficam caladas. Se isso mudar um texto de `references/`, as 24 execuções perdem a validade.

## Observações, que não pesam no veredito

- **NT v1.62:** o portal da NF-e já traz essa versão, publicada em 24/12/2026, antes da leitura de 30/12. O DEFINE só cita a v1.61. Na UB12-10 o texto é o mesmo (p. 49 da v1.62), então nada do exemplo fica errado.
- **Conferidor da F93:** o `conferir.py` mudou além da data. Passou a aceitar a página citada como "candidato N" e ganhou 2 defeitos no autoteste. O BUILD_REPORT registra isso, como o DESIGN permite, e o autoteste segue verde.
- **Minha sonda do AT-005:** ela reprovou a r2 na primeira passada, porque eu exigia o texto "1115". A resposta cita a UB12-10 e a Exceção 1, o que atende ao critério, e ajustei a sonda.

## NAO_VERIFICADO

- **Superfície visual:** não há.
- **Execuções com agentes (AT-004, 005 e 008):** reli as respostas e os registros guardados; não disparei agentes novos. Que o contexto deles era fresco vem do registro do build, não de prova minha.
- **Windows e CI:** não testados aqui.

## Evidências

Pasta `sdd/reports/evidence/KB_ACERTOS_s2/`, ainda sem commit:
- `AVAL-AT-001.log`, `AVAL-AT-002.log`, `AVAL-AT-003-fontes.log`, `AVAL-AT-004-005-008.log`, `AVAL-AT-006-007.log`
- `AVAL-AT-007-falha.log`, `AVAL-AT-009.log`, `AVAL-AT-010.log`, `AVAL-modulos.log`, `AVAL-sabotagens.log`

Procurei neles 11 dígitos seguidos, CPF pontuado e caminho da máquina, e nada restou. As sondas `<tmp>/*.py` citadas nos logs ficaram na pasta temporária; a reprodução acima não depende delas. Nenhum código nem documento do projeto foi alterado.
AVALIACAO>>>

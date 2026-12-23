# Avaliação de contexto fresco — SDD_COMPARTILHAR, ciclo 3

> Bloco devolvido pelo avaliador, com os marcadores de caminho que ele mesmo usou. Ciclo extra, autorizado pelo Roberto em 2026-12-22.

<<<AVALIACAO
FEATURE: SDD_COMPARTILHAR · ciclo 3 · modo veredito · commit ee8485fb
VEREDITO: NEEDS_WORK

Só o AT-003 reprova. Os casos exatos de B1, B2 e B3 foram consertados, mas os três voltam em formas vizinhas: data e norma que somem depois de um caminho, nome de cliente que sobra em pasta com ponto ou vírgula, e segredo em coluna de token. Nos casos C1 e C2, o relato diz só "caminho do computador", sem o "confira o resto da linha" que o AT exige quando o fim do caminho é incerto. A pessoa confirma sem saber.

O AT-011 agora passa. Os outros 12 também passam, com ressalvas baixas em AT-008 e AT-013.

**Como provei**
- Usei comandos reais do `compartilhar.sh`, em projeto temporário, contra o servidor falso em 127.0.0.1. Nenhum pedido foi a servidor real.
- As listas de formas do AT-003 foram medidas direto em `limpeza.py`. Os casos principais foram levados até o servidor falso.
- As 9 classes de `test_f80_compartilhar.py` deram verde (72 testes). Não rodei a suíte inteira nem o Verify Gate.
- Fiz 5 sabotagens numa cópia. A suíte pegou 4; na 5ª (sem teto de leitura) o teste ficou preso, então a falta aparece.

## Tabela por AT
Logs em <projeto>/sdd/reports/evidence/SDD_COMPARTILHAR/AVAL-c3-*.log

| AT | Sonda | Esperado | Observado | Resultado |
|---|---|---|---|---|
| 001 | 3 tipos; SIGTERM em 5 momentos do `preparar`; SHA-256 antes e depois | cópia só do tipo, fora do git, originais iguais | assim; nenhuma cópia parcial. Sorteio repetido: só pela suíte | PASS |
| 002 | 14 endereços e 4 formas de config | exit 5, sem cópia, 0 pedidos | assim nos vazios e inválidos; `HTTPS://` maiúsculo é aceito, o que é correto | PASS |
| 003 | formas dos ciclos 1 e 2, cerca de 80 caminhos, 70 de senha, 8.000 CPFs falsos, ponta a ponta | dado sai; data, norma e número inválido ficam; fim incerto é avisado | sobra nome de cliente e segredo; somem data, norma e número inválido; sem aviso | **FAIL** (C1, C2, C3) |
| 004 | comentários, invisíveis, ordens visíveis | o escondido sai; ordem avisada; 0 pedidos antes do sim | escondido sai na sonda e no servidor; ordem e 0 pedidos pela suíte | PASS |
| 005 | origens fora do recorte | recusa com arquivo e motivo, sem cópia | assim | PASS |
| 006 | 10 mudanças depois do sim × `autorizar` e `enviar`; 5 selos ruins | 0 pedidos, nova confirmação | 0 pedidos em todas | PASS |
| 007 | 3 tipos; BOM, CRLF, emoji; cópia trocada na espera | ordem certa, bytes confirmados, cópia apagada | assim | PASS |
| 008 | intervalo real; servidor pede 6 s e 45 s; resposta em 8 s; retomada | nunca antes do intervalo; sai com 10 ao fim da espera | 5,0 s entre consultas; 0 consultas cedo; `--espera 1` saiu em 1,3 s e, com servidor lento, em 5,2 s | PASS (ver C5) |
| 009 | SIGINT e SIGTERM, 1× e 2×, em 4 passos; SIGKILL; 5 desvios × 5 passos | nenhum segredo fora da memória, nenhum desvio | permissão nunca apareceu; outro servidor recebeu 0 pedidos | PASS |
| 010 | código forjado, lista, HTML, JSON fundo, arquivos forjados, em 4 passos | frase própria, nada do servidor | assim | PASS |
| 011 | 13 respostas × 3 passos; 4 passos aos pingos; dúvida com outra cópia, título e conteúdo; todos os comandos durante um `enviar`; 4 primeiros `preparar` juntos, 5 vezes; 2× Ctrl-C em 10 distâncias | dúvida segura; um comando por vez; repete só o que não duplica | ver o bloco abaixo | PASS |
| 012 | SHA-256; contrato igual, alterado e ilegível; `init` e `sync` | idêntico, compara, instala | assim; publicou no projeto novo | PASS |
| 013 | registro como pasta, atalho e só leitura; recusa; 2 sinais seguidos | 0 pedidos sem registro; campos e resultado | assim. Disco cheio: só pela suíte | PASS (ver C6) |
| 014 | 17 caracteres no título; 8 nomes de arquivo; 9 respostas forjadas do `abrir` | recusar ou neutralizar | título e nomes recusados; do `abrir`, só passou o código `DIGITE-SUA-SENHA-AQUI` (sugestão já feita) | PASS |

**AT-011 em detalhe**
- **Trava:** os 7 comandos que mexem no projeto recebem EM ANDAMENTO, também de uma subpasta. Só `contrato`, que não usa o projeto, roda junto. Nos primeiros `preparar` juntos, sempre 1 passa e 3 param, com 1 cópia.
- **503:** com código do contrato, 3 tentativas e "nada foi publicado". Sem código, ou com código inventado, no `publicar`: 1 tentativa e NAO SEI.
- **Corpo aos pingos:** `publicar` para em 30 s com 1 pedido e NAO SEI, e o `autorizar` seguinte para com 3. `registrar` e `abrir` param em 95 s, com 3 tentativas.

## Achados do ciclo 2

| Achado | Agora |
|---|---|
| B1 data, norma e número inválido | frases citadas ficam; CPF inválido começado por 0: 0 cortados em 3.000. **Volta em outra forma (C1)** |
| B2 parênteses, apóstrofo, colchete, cifrão | não se reproduz. **Volta com ponto e vírgula (C2)** |
| B3 senha na coluna e na linha de baixo | não se reproduz para `senha`. **Falta para token e API key (C3)** |
| B4 trava | não se reproduz |
| B5 dois Ctrl-C no `publicar` | não se reproduz em 10 tentativas; sem traceback |
| B6 "iniciado" repetido | não se reproduz; agora anota "retomado" |
| B7 teste da dúvida por tentativa | existe e pega a sabotagem |
| B8 servidor lento | 5,2 s em vez de 8,1 s |
| B9 texto comum | decoradores e frases com "token" ficam; `/home/painel` ainda sai, agora com aviso; coluna Token é limite declarado |

As formas do ciclo 1 (A1 a A11) que repeti não voltaram.

## ACHADOS QUE VIOLAM O TEXTO DO AT

**C1 · ALTA · AT-003 · data, norma e número inválido somem depois de caminho sem extensão, e o relato não avisa**
- `Em <casa>/fulano/app rodei em 2026-12-22 o arquivo main.py` chega ao servidor como `Em [caminho retirado]`.
- `Veja <casa>/fulano/notas da Medida Provisória 1303 em docs/mp.md` chega como `Veja [caminho retirado]`.
- Medido na limpeza, com o mesmo efeito: `22.12.2026`, `ISO 27001`, `NR 12`, `Convênio ICMS 142` e um CPF falso de dígito inválido.
- Condição: haver, adiante na mesma frase, uma barra ou um nome de arquivo.
- Causa em `_fim_do_caminho`: as pastas e o último nome atravessam a frase, e `DATA_OU_NORMA` só conhece data com barra e uma lista curta de siglas. O retorno é "certeza", por isso não há aviso.
- Alcance: nos `.md` deste repositório há 284 linhas com caminho. Só 3 perderam data, e nas 3 ela era parte do nome do arquivo. O defeito é real, mas não apareceu em texto daqui.
- Logs: `AT003-datas-e-pastas`, `AT003-ponta-datas`, `AT003-documentos`.

**C2 · ALTA · AT-003 · nome de cliente sobra em pasta ou arquivo com ponto ou vírgula, e o relato não avisa**
- Chegam ao servidor:
- `<casa>/fulano/Clientes/Padaria Falsa Ltda. Matriz/c.pdf` → `[caminho retirado]. Matriz/c.pdf`
- `<casa>/fulano/Clientes/Dr. Fulano Falso/c.pdf` → `[caminho retirado]. Fulano Falso/c.pdf`
- `<casa>/fulano/Clientes/Falsa, Irmaos e Cia/c.pdf` → `[caminho retirado], Irmaos e Cia/c.pdf`
- Medido na limpeza: `Metalurgica S.A. Falsa` (macOS e Windows), `J. Falso Contabilidade`, `Contrato, Padaria Falsa.pdf`, `Padaria - Falsa`, e caminho entre aspas com "Lei" no nome.
- "Ltda.", "S.A." e "Dr." são nomes de pasta comuns para o público desta skill.
- O último nome em minúscula (`padaria falsa`) também sobra, mas com aviso. É limite declarado e não reprova.
- Logs: os mesmos dois primeiros de C1.

**Conserto sugerido para C1 e C2.** Tentar acertar o fim do caminho já falhou em três ciclos. O AT pede o aviso, e ele é mais fácil de garantir:
- marcar "confira o resto da linha" sempre que o corte atravessou um espaço fora de aspas ou crase, ou que sobrou texto depois dele, inclusive após `.`, `,` ou ` -`;
- parar o caminho em data ISO, data com ponto e número solto de 3 ou mais dígitos;
- quando houver aspas ou crase fechando, cortar até o fecho sem olhar data ou norma.

**C3 · MÉDIA · AT-003 · segredo em coluna de token ou API key passa se o rótulo não começa a célula**
- `| Sistema | Access token |` com o valor na linha de baixo chega inteiro ao servidor.
- O mesmo na limpeza com `Novo token`, `Bearer token`, `Usuário/Token` e `Minha API key`. `### Chave de API` com o valor embaixo também sobra.
- O AT cita `token` e `api key` como rótulo "na coluna ou na linha de baixo". O comentário do código diz que a restrição é de propósito, mas nem o DEFINE nem o cartão a declaram.
- Conserto: aceitar as formas comuns (access, refresh, bearer, novo, minha), ou declarar o limite no DEFINE e no cartão.
- Log: `AT003-colunas`.

**C4 · BAIXA · AT-003 · outras formas que sobram**
- `D:/Clientes/Padaria Falsa/c.pdf` (barra normal), `~/Clientes/…`, `%USERPROFILE%\…` e `/users/fulano` em minúscula.
- Celular com 0 e sem separador nenhum (12 dígitos).
- Logs: `AT003-caminhos-novos`, `AT003-numeros`.

**C5 · BAIXA · AT-008 e AT-011 · o prazo total não cobre o cabeçalho da resposta**
- Um servidor que manda o cabeçalho 1 byte a cada 0,5 s prende o comando. `consultar` com `--espera 1` e `publicar` seguiam presos aos 50 s.
- Depois do Ctrl-C o resultado sai certo (INTERROMPIDO e NAO SEI). Exige servidor defeituoso, por isso não reprovo por ele.
- Causa: `ler_ate` só mede o corpo.
- Log: `AT008-AT011-cabecalho-aos-pingos`.

**C6 · BAIXA · AT-013 · dois Ctrl-C quase juntos durante a espera**
- Numa de 12 tentativas (0,5 ms entre os dois), e uma vez na sonda do AT-009, o registro ficou só com "iniciado", sem o resultado.
- Nada tinha sido publicado e a tela disse isso. É uma corrida rara, por isso não reprovo por ela.
- Conserto: chamar `sem_sinais()` antes de `fechar("interrompido")`.
- Log: `AT013-dois-sinais`.

## SUGESTÕES (não reprovam)
- Frase comum depois de um caminho some sem aviso: `Rode <casa>/fulano/app e abra src/index.ts` vira `Rode [caminho retirado]`. O conserto de C1 resolve.
- `Token renovado em: 2026-12-22T10:00` e `Token de design: v2.67.0-beta` perdem a linha inteira.
- Senha em HTML (`<b>Senha:</b> valor`, `<td>`) passa. O AT não cita HTML.

## Para passar no próximo ciclo
- Obrigatório: C1, C2 e C3, com teste nos dois sentidos e conferindo também o texto do aviso.
- C4 a C6 podem virar pendência.
- Alternativa que depende do Roberto: aceitar C1 a C3 como limite, com o DEFINE e o cartão dizendo isso.

## Observações
- Gravei no projeto só os 37 `AVAL-c3-*.log`. Não editei código nem documento.
- Os logs não são 100% verbatim: caminhos, números, e-mails, SHA-256, ids e portas falsos foram trocados por marcadores. Duas frases de teste também, porque o gitleaks as lia como chave. A `docs-varredura` sobre os 37 deu VERDE.
- Refiz duas sondas de sinal: na 1ª rodada, em segundo plano, o SIGINT era ignorado e o resultado não valia. Os logs são da 2ª.
- Sondas novas em <temp>/aval3: `s8.py` a `s11.py` e `sab.py`.
- Não provei: Windows, Codex real e servidor real.
AVALIACAO>>>

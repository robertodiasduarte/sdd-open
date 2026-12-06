# Ledger da revisão — F41_CUSTO_DA_FRENTE (s3)

> Uma linha por achado decidido, de todas as rodadas da revisão adversarial da s3. Os ledgers da s1 e da s2 estão em
> `sdd/archive/F41_CUSTO_DA_FRENTE/`. Conferido por `bash sdd/bin/ledger-revisao-lint.sh`. Critério da coluna `dano`:
> `sdd/review/CRITERIO_DANO.md`.

Engines: revisor `codex` (gpt-6.1-sol), auditor `openrouter:deepseek/deepseek-v4-flash`.

revisor2: dispensado rodada=1 — sem superfície de risco

sem resultado: rodada=1 EXTERNAL_REVIEW_20261205-154626 — o auditor parou por falta da chave da OpenRouter no ambiente desta sessão (exit 65, sem custo); refeita com a chave carregada só no processo

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1 | HIGH | APLICADA | rodada=1 | linha de tabela sem o `\|` (ou com espaço antes dele) era ignorada pelo `--quadro` e o custo saía incompleto como inteiro; agora as somas (modelos = total, fases = total, sub-linhas = fase, contagem de features) são conferidas e a linha que some dá exit 2 ⇒ `custo: null`; teste: test_at021_linha_estragada_some (vermelho antes: exit 0 com o JSON); sabotagem pega em `REVISAO-S3-R1.sabotagem.log`; commit `fix … revisão R1` | sim | EXTERNAL_REVIEW_20261205-154933 |
| R2 | MED | APLICADA | rodada=1 | relatório com `define` em `n/d` e as outras linhas `0.0000`: o `## Por fase` somava as linhas e dava `0.0000 + n/d`, o `## Por modelo` dava `n/d`, e o `--quadro` recusava a frente inteira; o total do `## Por fase` passou a ser a soma dos totais escritos das features (o fecho continua pela linha `arredondamento`); teste: test_at018_total_so_nd_igual_nas_duas_secoes (vermelho antes: as células diferiam); o auditor discordou (DISAGREE_EVIDENCE: "o --quadro recusa, é seguro"), mas recusar um relatório legítimo apaga o custo publicado da frente | sim | EXTERNAL_REVIEW_20261205-154933 |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=1 | `mods` nasce com `{"sem fase": {}, "revisão": {}}` em `sdd/bin/custo-feature.sh:830`, antes de qualquer caminho do `--regenerar`; o caso sem marca roda nos testes AT-013, AT-015 e AT-023 e nos 11 relatórios reais regenerados sem marca, todos exit 0 | nao | EXTERNAL_REVIEW_20261205-154933 |

revisor2: dispensado rodada=2 — sem superfície de risco

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1 | MED | APLICADA | rodada=2 | linha de tabela que vale zero (ou só n/d com o total já n/d) e perde o `\|` não mexe em nenhuma soma e passava; agora, dentro de uma tabela, linha que não começa por `\|`, ou com espaço antes dele, dá exit 2 ⇒ `custo: null`; teste: test_at021_linha_estragada_some (casos `sem fase`, vermelho antes: exit 0); sabotagem pega em `REVISAO-S3-R1-RODADA2.sabotagem.log`; o auditor discordou (DISAGREE_EVIDENCE, "as somas pegam"), mas a linha que vale zero não muda soma nenhuma, e o teste mostrou | sim | EXTERNAL_REVIEW_20261205-160031 |

revisor2: dispensado rodada=3 — sem superfície de risco

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1 | MED | APLICADA | rodada=3 | linha que imita o cabeçalho (`\| Fase \| … 1e9 …`) ou o separador era pulada sem conferência e, valendo zero, não mexia em soma nenhuma; agora cabeçalho e separador são as 2 primeiras linhas de cada tabela, iguais byte a byte ao que o `--frente` escreve, cada seção aparece uma vez só, e linha de dados com nome de cabeçalho dá exit 2 ⇒ `custo: null`; teste: test_at021_linha_que_imita_cabecalho (3 casos; vermelho antes: exit 0 com o JSON) em `REVISAO-S3-R3.antes.log` → `REVISAO-S3-R3.log`; auditor AGREE | sim | EXTERNAL_REVIEW_20261205-223212 |
| R2 | MED | APLICADA | rodada=3 | sub-linha `↳ modelo — · sem modelo` numa fase, com o `## Por modelo` sem `sem modelo`, saía `parcial: false`; o auditor discordou (DISAGREE_EVIDENCE: o `--frente` honesto nunca escreve isso), mas o `--quadro` lê um arquivo do git que pode ter sido editado à mão, e o conserto é uma condição a mais; agora `sem modelo` em qualquer fase marca `parcial`; teste: test_at019_sem_modelo_so_na_fase_e_parcial (vermelho antes: `parcial` false) | sim | EXTERNAL_REVIEW_20261205-223212 |

revisor2: dispensado rodada=4 — sem superfície de risco

Rodada 4 = a passada de confirmação sobre o código final da rodada 3 (o `--conferir` da release pede a revisão da
versão que sobe). Os dois achados são da mesma classe dos anteriores (LM-062: leitor por regex que cresce um caso por
vez); o conserto fecha a classe: toda linha de dados tem de ser a que o `--frente` escreveria com as mesmas células, e
cada tabela é contígua.

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1 | MED | APLICADA | rodada=4 | texto depois do último `\|` era descartado pelo `[1:-1]` e o relatório passava; agora a linha tem de ser igual a `"\| " + " \| ".join(células) + " \|"`, o que também recusa espaço a mais; teste: test_at021_linha_fora_da_forma_ou_tabela_partida (vermelho antes: exit 0 com o JSON) em `REVISAO-S3-R4.antes.log` → `REVISAO-S3-R4.log`; auditor AGREE | sim | EXTERNAL_REVIEW_20261205-223959 |
| N1 | MED | APLICADA | rodada=4 | linha em branco no meio de uma tabela era aceita; agora a linha em branco fecha a tabela, e linha de tabela depois dela na mesma seção dá exit 2 ⇒ `custo: null`; teste: test_at021_linha_fora_da_forma_ou_tabela_partida (caso `linha em branco`) | sim | EXTERNAL_REVIEW_20261205-223959 |

revisor2: dispensado rodada=5 — sem superfície de risco

Rodada 5 = a passada de confirmação sobre o código que sobe (`7de905c`), além do teto de 3. Os dois achados não foram
consertados nesta fatia, para não abrir outra volta de revisão: ficam como pendência na ficha (R1 🐛, R2 ✨), para a
próxima fatia.

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1 | MED | REBATIDA_ESCOPO | rodada=5 | defeito real, deixado para a próxima fatia: o `marca-fase.sh` aceita a fase `total` (`sdd/bin/marca-fase.sh:43`), e o `ler_fases()` confunde esse nome com o total do relatório (`sdd/bin/custo-feature.sh:1207`); nenhuma skill do método usa a fase `total`; pendência 🐛 na ficha; auditor AGREE | nao | EXTERNAL_REVIEW_20261205-224643 |
| R2 | MED | REBATIDA_ESCOPO | rodada=5 | num projeto sem a fila, a ordem de commitar `sdd/traces/<F>.jsonl` está no fragmento `sdd/templates/fragments/MARCA_FASE.md:36`, que o Encerramento da `sdd-release` cita, e não no próprio SKILL.md; nenhum dado se perde hoje; pendência ✨ na ficha (escrever a ordem no Encerramento, fora do bloco da frente); auditor DISAGREE_CONCERN | nao | EXTERNAL_REVIEW_20261205-224643 |

revisor2: dispensado rodada=6 — sem superfície de risco

Rodada 6 = confirmação sobre `70dc6e4` (os 3 testes de texto ajustados depois do gate vermelho da release).

sem achados: rodada=6 EXTERNAL_REVIEW_20261205-233858

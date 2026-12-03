# Ledger da revisão — F39_CONSERTOS_SEGURANCA

> Uma linha por achado decidido, de todas as rodadas da revisão adversarial desta frente. Conferido por
> `bash sdd/bin/ledger-revisao-lint.sh`; critério da coluna `dano`: `sdd/review/CRITERIO_DANO.md`.

Engines: revisor codex (gpt-6.1-sol), 2º revisor claude (claude-opus-5-5, gatilho segurança), auditor
openrouter:deepseek/deepseek-v4-flash. Rodada D1 sobre DEFINE e DESIGN.

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1@claude | MED | REBATIDA_EVIDENCIA | rodada=D1 | a branch não vai a público antes da release; DEFINE e DESIGN entram na main no mesmo push que publica o conserto (prompt da frente: reprodução só depois do conserto publicado); o auditor também discordou | nao | EXTERNAL_REVIEW_20261203-080116 |
| R2@claude | LOW | APLICADA | rodada=D1 | `chave_url` em sdd/bin/seguranca-app.sh: usuário e senha fora das minúsculas; DESIGN Decision 5 | nao | EXTERNAL_REVIEW_20261203-080116 |
| R3@claude | LOW | REBATIDA_EVIDENCIA | rodada=D1 | tests/test_f39_consertos.py: a classe TestAT002PastaNaoLida tem `@unittest.skipIf(*SOU_ROOT)` e `@unittest.skipIf(*SEM_CHMOD)` | nao | EXTERNAL_REVIEW_20261203-080116 |
| R4@claude | LOW | REBATIDA_ESCOPO | rodada=D1 | `$P` sem aspas é a forma de todos os Verify Gates do repositório e o pacote nasce em `mktemp -d` (scripts/montar-pacote.sh:37); com `\"$P\"` o verify-gate.sh --print mostrou as aspas literais no comando (medido 03/12) | nao | EXTERNAL_REVIEW_20261203-080116 |
| R1@claude | MED | APLICADA | rodada=1 | teste: `test_r1_claude_conferencia_0_da_versao_antiga_nao_vale` · o registro grava a versão do auditor; "pode instalar" sem ela (1.0.0) volta como "reconferir" no --pendentes; vermelho em `REVISAO-CODIGO-R1.antes.log`; o auditor discordou sem medir (a impressão digital da skill disfarçada não muda com o conserto) | sim | EXTERNAL_REVIEW_20261203-081537 |
| R2@claude | LOW | APLICADA | rodada=1 | teste: `test_r2_claude_mp3_sem_id3_e_midia` · cabeçalho de quadro MPEG sem valor reservado conta como mídia; vermelho em `REVISAO-CODIGO-R1.antes.log` | nao | EXTERNAL_REVIEW_20261203-081537 |
| N1 | MED | REBATIDA_EVIDENCIA | rodada=1 | a URL escrita já vem sem query (`escrever_valor("url")` → `sem_query`, sdd/bin/seguranca-app.sh:372); o que vem depois do host fica exato de propósito (DEFINE AT-005: maiúsculas só no esquema e no host) | nao | EXTERNAL_REVIEW_20261203-081537 |
| R1@codex | MED | APLICADA | rodada=2 | teste: `test_r1_codex_aprovacao_antiga_mais_recente_vence` · o "0" sem versão vira o veredito "reconferir" e a linha mais recente vence; vermelho em `REVISAO-CODIGO-R2.antes.log`; o auditor discordou ("o registro é cronológico"), mas duas linhas da 1.0.0 da mesma impressão já bastam, como o teste mostra | nao | EXTERNAL_REVIEW_20261203-082753 |
| R1@claude | MED | APLICADA | rodada=2 | teste: `test_r1_claude_texto_utf16_com_extensao_de_midia_nao_e_midia` · camada I fora do quadro MP3 (FF FE é a marca de UTF-16); vermelho em `REVISAO-CODIGO-R2.antes.log` | sim | EXTERNAL_REVIEW_20261203-082753 |
sem achados: rodada=3 EXTERNAL_REVIEW_20261203-083421

Rodada 4: o código rebaseado na v2.39.0 (a revisão da rodada 3 não valia mais para ele, pelo `diff_sha256`).

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1@codex | HIGH | REBATIDA_EVIDENCIA | rodada=4 | arquivo UTF-8 válido não entra no ramo de mídia: segue para `examinar_texto` com todas as regras (sdd/bin/seguranca-skill.py, depois do `except UnicodeDecodeError`); DESIGN, diagrama "UTF-8 válido ───► examinar_texto"; desempate e auditor: REFUTADO | nao | EXTERNAL_REVIEW_20261203-103728 |
| R1@claude | MED | REBATIDA_EVIDENCIA | rodada=4 | a assinatura só conta com a extensão de mídia junto (`ext in EXT_MIDIA and eh_midia(dado)`), e mesmo a mídia vista passa pelas regras visíveis (`examinar_regras`, K1 a K4); só os canais escondidos ficam de fora, por decisão (DESIGN Decision 2: dado binário os imita por acaso); o auditor discordou | nao | EXTERNAL_REVIEW_20261203-103728 |
| R2@claude | LOW | APLICADA | rodada=4 | teste: `test_r2_claude_olhe_antes_da_versao_antiga_nao_vale` · o "olhe antes" da 1.0.0 volta como "reconferir", o "não instale" dela continua; vermelho em `REVISAO-CODIGO-R4.antes.log`; sabotagem em `AT-004-revisao-r4.sabotagem.log` | sim | EXTERNAL_REVIEW_20261203-103728 |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=4 | `_achado_fixo` existe desde antes da frente (sdd/bin/seguranca-skill.py:272); a suíte roda K0-pasta e K0-ilegivel sem erro | nao | EXTERNAL_REVIEW_20261203-103728 |
| N2 | MED | REBATIDA_EVIDENCIA | rodada=4 | endereço sem `://` não casa a expressão e `chave_url` devolve o texto como está (sdd/bin/seguranca-app.sh:1239), a comparação exata de antes | nao | EXTERNAL_REVIEW_20261203-103728 |
| N3 | MED | REBATIDA_EVIDENCIA | rodada=4 | o próprio auditor diz "nenhum erro real identificado" | nao | EXTERNAL_REVIEW_20261203-103728 |

sem achados: rodada=5 EXTERNAL_REVIEW_20261203-104438

Rodada 6: o código rebaseado de novo, agora na v2.39.1 (F36S6 publicou antes; o `diff_sha256` mudou).

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1@claude | MED | REBATIDA_ESCOPO | rodada=6 | o mesmo da rodada 4: com a assinatura e a extensão de mídia, as regras visíveis rodam (K1 a K4 pelo texto, `examinar_regras`); só os canais escondidos (comentário HTML, invisível, base64) ficam de fora, por decisão (DESIGN Decision 2: dado binário os imita por acaso) — qualquer cabeçalho forte também se forja, então apertar a assinatura não fecha o caminho; examinar os canais escondidos na mídia com limiar de falso positivo fica como melhoria na ficha; o auditor discordou | nao | EXTERNAL_REVIEW_20261203-114840 |
| R2@claude | LOW | APLICADA | rodada=6 | teste: `test_r2_claude_nome_instalado_vale_no_filtro_e_na_tela` · o nome é o da entrada instalada (o atalho para uma pasta de cache não muda o filtro do SDD nem o nome mostrado), como antes da F39; vermelho em `REVISAO-CODIGO-R6.antes.log`; sabotagem em `AT-003-revisao-r6.sabotagem.log`; o auditor concordou | sim | EXTERNAL_REVIEW_20261203-114840 |
| R3@claude | LOW | APLICADA | rodada=6 | teste: `test_r3_claude_n1_reconferir_nao_e_sem_conferencia` · a linha ⚠️ diz "sem conferência de segurança válida (nova, alterada ou conferida por versão antiga do auditor)"; vermelho em `REVISAO-CODIGO-R6.antes.log`; o auditor concordou | nao | EXTERNAL_REVIEW_20261203-114840 |
| N1 | MED | APLICADA | rodada=6 | teste: `test_r3_claude_n1_reconferir_nao_e_sem_conferencia` · `RESULTADO: PENDENTES (n sem conferência válida · m reprovada(s))`; vermelho em `REVISAO-CODIGO-R6.antes.log`; sabotagem em `AT-004-revisao-r6.sabotagem.log` | nao | EXTERNAL_REVIEW_20261203-114840 |

Rodada 7: o código com os consertos da rodada 6.

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1@codex | MED | REBATIDA_EVIDENCIA | rodada=7 | os testes do app herdados usam o `SCRIPT` de tests/test_f36s5_didatico.py:17, que lê `SDD_SEGURANCA_APP`; e o `sabotagem.sh` roda numa cópia inteira da árvore, onde o script testado é o sabotado; o auditor discordou | nao | EXTERNAL_REVIEW_20261203-120247 |
| R1@claude | LOW | APLICADA | rodada=7 | teste: `test_at005_esquema_e_host_sem_diferenca_de_maiusculas` · o endereço passa a ter host de letras (`localhost`), e o `.upper()` agora muda o host; sabotagem do `.lower()` do host em `AT-005-revisao-r7.sabotagem.log` (antes, com IP, ela passaria) | nao | EXTERNAL_REVIEW_20261203-120247 |
| N1 | MED | REBATIDA_EVIDENCIA | rodada=7 | `true` é o cabeçalho das fontes TrueType da Apple (sfnt version); a coleção `ttcf` sem assinatura cai em `K0-midia`, o lado seguro (avisa a mais, nunca conta como vista) | nao | EXTERNAL_REVIEW_20261203-120247 |

Rodada 8: o código com o teste da rodada 7.

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1@claude | LOW | REBATIDA_ESCOPO | rodada=8 | o registro só é escrito pelo próprio auditor (`registrar`, veredito `str(veredito)` de 0 a 2); quem consegue gravar uma linha vazia no `~/.sdd` grava um "0" válido com o mesmo efeito, então não há ganho para um ataque; na main, qualquer linha já contava como conferida (`if imp not in imps`); o auditor concordou | nao | EXTERNAL_REVIEW_20261203-120936 |
| N1 | MED | REBATIDA_EVIDENCIA | rodada=8 | o mesmo R1@codex da rodada 4 (desempate: REFUTADO): arquivo UTF-8 válido não é mídia, segue para `examinar_texto` com todas as regras, inclusive os canais escondidos; o K0 do AT-001 é para o que não pôde ser lido como texto | nao | EXTERNAL_REVIEW_20261203-120936 |

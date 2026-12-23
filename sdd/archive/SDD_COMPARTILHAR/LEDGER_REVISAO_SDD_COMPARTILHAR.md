# Ledger da revisão — SDD_COMPARTILHAR

Revisão do DESIGN da F80: revisor codex (gpt-6.1-sol), auditor openrouter:deepseek/deepseek-v4-flash. Rodada D1 sobre o DEFINE e o DESIGN. O auditor concordou com os 2 achados e não trouxe novo.

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1 | HIGH | APLICADA | rodada=D1 | DESIGN Decision 6: a repetição de `consultar` espera ao menos o último intervalo do servidor, também entre duas chamadas — sem código ainda (Design) | nao | EXTERNAL_REVIEW_20261222-114811 |
| R2 | HIGH | APLICADA | rodada=D1 | DESIGN Decision 8: o registro é gravado com `fsync` antes de qualquer pedido, e não só aberto — sem código ainda (Design) | nao | EXTERNAL_REVIEW_20261222-114811 |
revisor2: dispensado rodada=D1 — sem superfície de risco

Rodada D2 sobre o DESIGN corrigido (mesmo revisor e auditor). O auditor concordou com o achado e não trouxe novo.

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1 | HIGH | APLICADA | rodada=D2 | DESIGN Decision 8: selo novo na mesma autorização grava a lista completa de novo antes da rede, e toda linha traz o selo — sem código ainda (Design) | nao | EXTERNAL_REVIEW_20261222-115424 |
revisor2: dispensado rodada=D2 — sem superfície de risco

Rodada D3 sobre o DESIGN corrigido (mesmo revisor e auditor). O revisor aprovou, sem achado; o auditor trouxe 2 médios novos, os 2 rebatidos.

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| N1 | MED | REBATIDA_EVIDENCIA | rodada=D3 | DESIGN Decision 5 ("exceção nunca é impressa crua: só o nome da classe") e Decision 7; no código, `envio.py` `_uma_vez` captura `ValueError` e trata o corpo como vazio; caso no `test_at010_texto_do_servidor_nunca_e_repetido` | nao | EXTERNAL_REVIEW_20261222-115814 |
| N2 | MED | REBATIDA_EVIDENCIA | rodada=D3 | DESIGN Decision 5, consequência já declarada: o 0600 do Unix também não separa processos da mesma conta, e a pasta temporária do Windows é da conta; a permissão, que é o que o AT-009 protege, não vai a disco | nao | EXTERNAL_REVIEW_20261222-115814 |
revisor2: dispensado rodada=D3 — sem superfície de risco
concluída: rodada=D3 design_sha256=a462983b4e8cbfa51a13906786f466db8bce2c39bda23d0ae50075ef4d810ad1 EXTERNAL_REVIEW_20261222-115814

Revisão do código, rodada 1, sobre o commit fad6930c: revisor codex (gpt-6.1-sol), 2º revisor openrouter:qwen/qwen3.7-plus (aprovou, sem achado), auditor openrouter:deepseek/deepseek-v4-flash. O auditor rebateu o R1 e o R2; o desempate (claude) confirmou o R1. O R2 foi aplicado apesar da rebatida: o AT-005 promete que Design não entra, e a cópia aceitava um.

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1 | HIGH | APLICADA | rodada=1 | `compartilhar.py`: o login guarda o endereço que o emitiu e `enviar` não o usa em outro; `test_at009_o_login_de_uma_biblioteca_nao_vai_a_outra` | nao | EXTERNAL_REVIEW_20261222-122326 |
| R2 | MED | APLICADA | rodada=1 | `recorte.py` `conferir_nome`: o nome do documento vale também na cópia; `test_at005_documento_de_fora_posto_na_copia` | nao | EXTERNAL_REVIEW_20261222-122326 |
| R3 | MED | APLICADA | rodada=1 | `compartilhar.py` `esperar_permissao` e `envio.py` `pedir`: a espera pedida é o teto, também na repetição; `test_at008_a_espera_pedida_e_o_teto` | nao | EXTERNAL_REVIEW_20261222-122326 |
| N1 | HIGH | APLICADA | rodada=1 | `compartilhar.py` `c_autorizar`: o login anterior só é apagado depois de o novo estar guardado; `test_at009_link_novo_que_falha_nao_perde_o_anterior` | nao | EXTERNAL_REVIEW_20261222-122326 |
| N2 | MED | APLICADA | rodada=1 | mesmo conserto e mesmo teste do N1 | nao | EXTERNAL_REVIEW_20261222-122326 |

Revisão do código, rodada 2, sobre o commit 65680aad (mesmos revisores e auditor; o 2º revisor aprovou, sem achado). O auditor rebateu o R1; o desempate (claude) confirmou.

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1 | HIGH | APLICADA | rodada=2 | `envio.py` `nada_mudou`: só repete o 503 do código que o contrato põe em 503; `test_at011_repete_so_o_que_nao_duplica` | nao | EXTERNAL_REVIEW_20261222-124714 |
| R2 | MED | APLICADA | rodada=2 | `compartilhar.py` `nome_na_tela`; `test_at005_o_nome_recusado_nao_mostra_o_dado` | nao | EXTERNAL_REVIEW_20261222-124714 |
| R3 | MED | APLICADA | rodada=2 | `envio.py` `pedir`: a consulta é cortada na espera pedida, com folga de 5 s para não perder a permissão a caminho; `test_at008_servidor_lento_nao_prende_alem_da_folga` | nao | EXTERNAL_REVIEW_20261222-124714 |
| R4 | MED | APLICADA | rodada=2 | `tests/test_f80_compartilhar.py`: `SEM_SYMLINK` no teste que cria os atalhos | nao | EXTERNAL_REVIEW_20261222-124714 |

Revisão do código, rodada 3, sobre o código do ciclo 2 do avaliador (mesmos revisores e auditor). O auditor rebateu o R1 e o desempate (claude) confirmou a rebatida; o auditor trouxe 3 novos, os 3 rebatidos. O R1 do 2º revisor está como R4.

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1 | HIGH | REBATIDA_EVIDENCIA | rodada=3 | o link só vem do servidor configurado, por https e sem redirecionamento; o contrato separa o endereço das funções do da página, então exigir o mesmo domínio quebraria o caso legítimo; o caminho da página é conferido em `envio.py` `abrir` | nao | EXTERNAL_REVIEW_20261222-130554 |
| R2 | MED | APLICADA | rodada=3 | `envio.py` `ler_ate`: prazo total de leitura; `test_at008_resposta_que_pinga_tem_prazo_total` | nao | EXTERNAL_REVIEW_20261222-130554 |
| R3 | MED | APLICADA | rodada=3 | `compartilhar.py` `main`: o primeiro `preparar` também pega a trava; `test_at011_a_trava_vem_antes_da_pasta_das_copias` | nao | EXTERNAL_REVIEW_20261222-130554 |
| R4 | MED | APLICADA | rodada=3 | `compartilhar.py`: saída 3 por 503 do contrato diz `INDISPONIVEL`, como a SKILL.md ensina a ler; `test_at011_desiste_na_terceira` | nao | EXTERNAL_REVIEW_20261222-130554 |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=3 | `envio.py` `_uma_vez`: a leitura está dentro do `with`, antes do fechamento; o `HTTPError` do `urlopen` sempre traz a resposta, e qualquer exceção fecha o registro no `except Exception` de `c_enviar` | nao | EXTERNAL_REVIEW_20261222-130554 |
| N2 | HIGH | REBATIDA_EVIDENCIA | rodada=3 | trocar o `localhost` no arquivo de hosts exige ser administrador do computador, que já lê tudo; e o endereço vem da configuração do projeto | nao | EXTERNAL_REVIEW_20261222-130554 |
| N3 | MED | REBATIDA_EVIDENCIA | rodada=3 | `compartilhar.py` `alarme_de_commit`: a pasta é nova a cada vez (`mkdtemp`, só do dono), as variáveis `GIT_*` são retiradas e a configuração global e a do sistema são ignoradas; e `git init` e `git add` não rodam gancho | nao | EXTERNAL_REVIEW_20261222-130554 |

Revisão do código, rodada 4 (autorizada pelo Roberto, acima do teto), sobre o commit ee8485fb: mesmos revisores e auditor; o 2º revisor aprovou, sem achado. O auditor rebateu o R1 e o R4; o desempate (claude) confirmou o R1, e o R4 foi conferido no código e procede.

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1 | HIGH | APLICADA | rodada=4 | `limpeza.py` `CAMINHO`: `D:/`, `~/Clientes`, `$HOME/` e `%USERPROFILE%`; `test_at003_outros_comecos_de_caminho` | nao | EXTERNAL_REVIEW_20261222-133836 |
| R2 | HIGH | APLICADA | rodada=4 | `compartilhar.py` `mostrar_link`: página em outro endereço é avisada à pessoa; recusar quebraria o contrato, que separa o endereço das funções do da página; `test_at014_pagina_em_outro_endereco_e_avisada` | nao | EXTERNAL_REVIEW_20261222-133836 |
| R3 | MED | APLICADA | rodada=4 | `limpeza.py` `OUTRAS_CHAVES`: olhada à frente com limite; `test_at003_prefixo_repetido_nao_trava` | nao | EXTERNAL_REVIEW_20261222-133836 |
| R4 | MED | APLICADA | rodada=4 | `envio.py` `com_prazo`: um só prazo para abrir, cabeçalho e corpo; `test_at008_resposta_que_pinga_tem_prazo_total` | nao | EXTERNAL_REVIEW_20261222-133836 |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=4 | `limpeza.py` `_parece_senha` exige letra e número, e `SENHA_DE_EXEMPLO` aceita o que está entre sinais de menor e maior com sublinhado; o marcador citado não é cortado | nao | EXTERNAL_REVIEW_20261222-133836 |
| N2 | MED | REBATIDA_EVIDENCIA | rodada=4 | o exemplo tem 6 caracteres, abaixo dos 8 que o AT-003 pede, e não é cortado; todo corte aparece no relato por arquivo, linha e tipo | nao | EXTERNAL_REVIEW_20261222-133836 |
| N3 | MED | REBATIDA_EVIDENCIA | rodada=4 | a conversa é com a dona do arquivo, na máquina dela; propor a troca do nome exige dizer qual nome é, e nada disso vai à biblioteca | nao | EXTERNAL_REVIEW_20261222-133836 |

Rodada D4 sobre o DESIGN com o contrato de aceite (autorizada pelo Roberto, acima do teto). O revisor não trouxe achado; o auditor trouxe 1, rebatido.

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=D4 | o contrato v1 define o 503 do `publicar` como "nada mudou"; queda depois de enviar, ou 5xx sem esse código, não se repete e vira "não sei se publicou" (DESIGN Decision 6, `test_at011_repete_so_o_que_nao_duplica`) | nao | EXTERNAL_REVIEW_20261222-133841 |
revisor2: dispensado rodada=D4 — sem superfície de risco
concluída: rodada=D4 design_sha256=d64a0985096a5dfac823981c1744b4e7f5272583702c305d8c5a9f3ebfbd921a EXTERNAL_REVIEW_20261222-133841

Revisão do código, rodada 5 (autorizada pelo Roberto, acima do teto), sobre o commit cf8e19aa: mesmos revisores e auditor; o 2º revisor aprovou, sem achado. O auditor rebateu o R1; o desempate (claude) confirmou o R1.

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1 | HIGH | APLICADA | rodada=5 | `recorte.py` `e_atalho`: a junção do Windows é recusada pela marca dela; `test_at005_juncao_do_windows_e_atalho` e, só no Windows, `test_at005_juncao_de_verdade` | nao | EXTERNAL_REVIEW_20261222-140354 |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=5 | o processo morto à força deixa o código do login num arquivo só do dono, e o plano guarda o caminho: o comando seguinte o usa ou apaga; sem a aprovação da pessoa ele não publica, e vence em 10 minutos | nao | EXTERNAL_REVIEW_20261222-140354 |
| N2 | HIGH | REBATIDA_EVIDENCIA | rodada=5 | o registro é da própria pessoa, no projeto dela; quem consegue pôr uma linha de 2 GB ali já escreve em todo o projeto; a variável que o achado cita não existe no código | nao | EXTERNAL_REVIEW_20261222-140354 |

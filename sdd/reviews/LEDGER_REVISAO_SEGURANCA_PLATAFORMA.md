# Ledger da revisão — SEGURANCA_PLATAFORMA

> Uma linha por achado decidido, de todas as rodadas da revisão adversarial desta frente. Conferido por
> `bash sdd/bin/ledger-revisao-lint.sh`. Critério da coluna `dano`: `sdd/review/CRITERIO_DANO.md`.

Engines: revisor codex (gpt-6.1-sol), 2º revisor claude (claude-opus-5-5), auditor openrouter deepseek-v4-flash.
Rodada D1, do DESIGN (US$ 0,5815): o revisor aprovou sem achados; o 2º revisor achou 2 médios e 2 leves, o auditor concordou com os 4 e trouxe 2 médios novos; os 6 aplicados no DESIGN.
Rodada 1, do código (US$ 6,7598): revisor codex (gpt-6.1-sol) 4 graves e 3 médios; 2º revisor claude (claude-fable-5-2) 2 médios e 7 leves; auditor deepseek concordou com 15, rebateu 1 (R4@claude) e trouxe 1 grave novo (N1). Consertos no commit c7dd290.
Rodada 2, do código (US$ 2,4571): revisor codex 4 graves e 2 médios; 2º revisor claude 1 médio e 2 leves; auditor deepseek concordou com os 9. Consertos no commit ff49d92.

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1@claude | MED | APLICADA | rodada=D1 | Decision 4 do DESIGN: `refazer_ate` obrigatório; campo ausente vira "relatório ilegível" | nao | EXTERNAL_REVIEW_20261213-125941 |
| R2@claude | MED | APLICADA | rodada=D1 | Decision 2 e Pattern 1: o skip diz quantas provas foram puladas | nao | EXTERNAL_REVIEW_20261213-125941 |
| R3@claude | LOW | APLICADA | rodada=D1 | Decision 7: o aviso do checar usa o texto do AT-009 | nao | EXTERNAL_REVIEW_20261213-125941 |
| R4@claude | LOW | APLICADA | rodada=D1 | Pattern 1: `TimeoutExpired` tratado, prazo de 120 s, duração registrada no BUILD_REPORT | nao | EXTERNAL_REVIEW_20261213-125941 |
| N1 | MED | APLICADA | rodada=D1 | Decision 4: sinal da Cloudflare por glob `wrangler.*` | nao | EXTERNAL_REVIEW_20261213-125941 |
| N2 | MED | APLICADA | rodada=D1 | Decision 4 e Error Handling: JSON inválido, não UTF-8 e erro de leitura viram "relatório ilegível" | nao | EXTERNAL_REVIEW_20261213-125941 |
| R1@codex | HIGH | APLICADA | rodada=1 | diagnostico.mjs: o erro do parseArgs não é repetido; teste: tests/seguranca_plataforma/at023.test.mjs::AT-005 token colado como argumento solto não aparece nem no stderr | sim | EXTERNAL_REVIEW_20261213-143208 |
| R2@codex | HIGH | APLICADA | rodada=1 | relatorio.mjs: nome de variável com valor de segredo (4+) mascarado; teste: tests/seguranca_plataforma/at023.test.mjs::AT-005 nome de variável que traz o valor de um segredo é mascarado | sim | EXTERNAL_REVIEW_20261213-143208 |
| R3@codex | HIGH | APLICADA | rodada=1 | diagnostico.mjs: a Vercel com a guarda [IPV4, EMAIL] e IPv6 nos nomes; teste: tests/seguranca_plataforma/at023.test.mjs::AT-005 IP ou e-mail copiado da conta da Vercel para a saída: o programa para (1) sem gravar | sim | EXTERNAL_REVIEW_20261213-143208 |
| R4@codex | HIGH | APLICADA | rodada=1 | leitura.mjs: o site num A/AAAA sem proxy entra em expostos; teste: tests/seguranca_plataforma/at023.test.mjs::AT-004 CF-06: o site num A sem proxy (e nenhum com proxy) deixa o servidor à vista | sim | EXTERNAL_REVIEW_20261213-143208 |
| R5@codex | MED | APLICADA | rodada=1 | relatorio.mjs: nomes da conta entre ‹dado› no Markdown; teste: tests/seguranca_plataforma/at021.test.mjs::AT-004 o texto aparece só entre delimitadores no stdout e no Markdown | nao | EXTERNAL_REVIEW_20261213-143208 |
| R6@codex | MED | APLICADA | rodada=1 | test_f63: token a partir de 20 caracteres; teste: tests/test_f63_seguranca_plataforma.py::test_at006_a_regra_pega_cada_tipo_de_vazamento | nao | EXTERNAL_REVIEW_20261213-143208 |
| R7@codex | MED | APLICADA | rodada=1 | ficha: pasta do relatório que é atalho vira ilegível; teste: tests/test_f63_seguranca_plataforma.py::test_at008_pasta_do_relatorio_e_um_atalho | nao | EXTERNAL_REVIEW_20261213-143208 |
| R1@claude | MED | APLICADA | rodada=1 | at010 e at020: relative(...).split(sep).join('/') | nao | EXTERNAL_REVIEW_20261213-143208 |
| R2@claude | MED | APLICADA | rodada=1 | test_f63: IP só de documentação, loopback e não especificado; host em qualquer TLD; isca nunca literal; teste: tests/test_f63_seguranca_plataforma.py::test_at006_isca_de_token_nunca_literal | nao | EXTERNAL_REVIEW_20261213-143208 |
| R3@claude | MED | APLICADA | rodada=1 | diagnostico.mjs: .gitignore com * na pasta do relatório, sem sobrescrever; teste: tests/seguranca_plataforma/at023.test.mjs::AT-004 a pasta do relatório traz um .gitignore que a tira do git, sem apagar um que já exista | sim | EXTERNAL_REVIEW_20261213-143208 |
| R4@claude | LOW | REBATIDA_ESCOPO | rodada=1 | a release roda na pasta da frente e o relatório é local por desenho (Decision 4, `--raiz` padrão `.`); levar a medida entre worktrees é estado de rondas: backlog da S6 (Ronda) | nao | EXTERNAL_REVIEW_20261213-143208 |
| R5@claude | LOW | APLICADA | rodada=1 | SKILL.md: o comando aponta para o scripts/ da pasta da skill, onde quer que esteja | nao | EXTERNAL_REVIEW_20261213-143208 |
| R6@claude | LOW | APLICADA | rodada=1 | ficha: RecursionError vira ilegível; teste: tests/test_f63_seguranca_plataforma.py::test_at008_json_fundo_demais | nao | EXTERNAL_REVIEW_20261213-143208 |
| R7@claude | LOW | APLICADA | rodada=1 | DESIGN: âncora da sabotagem do AT-006 trocada para FAIXAS_DOC | nao | EXTERNAL_REVIEW_20261213-143208 |
| R8@claude | LOW | APLICADA | rodada=1 | test_f63: a ponte pula com Node abaixo de 18.15 | nao | EXTERNAL_REVIEW_20261213-143208 |
| R9@claude | LOW | APLICADA | rodada=1 | catálogos e token-cloudflare.md sem o incidente, o caso real, o caminho do repositório privado e as referências internas (I-NN, INSUMO, Aula) | nao | EXTERNAL_REVIEW_20261213-143208 |
| N1 | HIGH | APLICADA | rodada=1 | executor.mjs: ambienteDaCli tira SEGURANCA_CF_TOKEN do processo da Vercel CLI; teste: tests/seguranca_plataforma/at023.test.mjs::AT-005 o token da Cloudflare nunca vai para o processo da Vercel CLI | sim | EXTERNAL_REVIEW_20261213-143208 |
| R1@codex | HIGH | APLICADA | rodada=2 | relatorio.mjs: IPv6 achado por candidato conferido com net.isIPv6 (::1, 2001:db8::, ::ffff:IPv4); teste: tests/seguranca_plataforma/at024.test.mjs::AT-005 Vercel: nome com IPv6 curto para o programa (1); nome com hora passa | sim | EXTERNAL_REVIEW_20261213-145719 |
| R2@codex | HIGH | APLICADA | rodada=2 | leitura.mjs e regras.mjs: o site num CNAME sem proxy entra no CF-06, salvo origem gerenciada; teste: tests/seguranca_plataforma/at024.test.mjs::AT-004 CF-06: o site num CNAME sem proxy acusa, salvo com origem gerenciada | sim | EXTERNAL_REVIEW_20261213-145719 |
| R3@codex | HIGH | APLICADA | rodada=2 | regras.mjs: CF-14 só conta regra sobre http.request.uri sem and, &&, not ou !; teste: tests/seguranca_plataforma/at024.test.mjs::AT-004 CF-14: condição a mais (IP, país) ou campo que não é o caminho não conta como bloqueio | sim | EXTERNAL_REVIEW_20261213-145719 |
| R4@codex | HIGH | APLICADA | rodada=2 | regras.mjs: frame-ancestors com curinga, esquema solto ou vazio não conta no CF-21; teste: tests/seguranca_plataforma/at024.test.mjs::AT-004 CF-21: frame-ancestors com curinga ou sem valor não protege; com none ou self protege | sim | EXTERNAL_REVIEW_20261213-145719 |
| R5@codex | MED | APLICADA | rodada=2 | test_f63: só com.cloudflare.* é pulado como identificador; teste: tests/test_f63_seguranca_plataforma.py::test_at006_a_regra_pega_cada_tipo_de_vazamento | nao | EXTERNAL_REVIEW_20261213-145719 |
| R6@codex | MED | APLICADA | rodada=2 | Node ≥ 20 em todo lugar (SKILL, checar.sh, ponte, guia, READMEs, AGENTS, DEFINE, DESIGN): o 18 saiu de suporte; teste: tests/test_f63_seguranca_plataforma.py::test_at009_node_antigo_avisa_e_node_novo_nao | nao | EXTERNAL_REVIEW_20261213-145719 |
| R1@claude | MED | APLICADA | rodada=2 | relatorio.mjs: hora HH:MM:SS não é IPv6 (isIPv6); teste: tests/seguranca_plataforma/at024.test.mjs::AT-005 IPv6 em forma curta (::1, 2001:db8::, ::ffff:IPv4) é achado; hora e nome com :: não são | nao | EXTERNAL_REVIEW_20261213-145719 |
| R2@claude | LOW | APLICADA | rodada=2 | parseArgs pede 18.3: resolvido pelo Node ≥ 20 (mesmo conserto do R6@codex) | nao | EXTERNAL_REVIEW_20261213-145719 |
| R3@claude | LOW | APLICADA | rodada=2 | test_f63: host e IPv4 seguidos de ponto final e IPv6 com IPv4 no fim são achados; teste: tests/test_f63_seguranca_plataforma.py::test_at006_a_regra_pega_cada_tipo_de_vazamento | nao | EXTERNAL_REVIEW_20261213-145719 |

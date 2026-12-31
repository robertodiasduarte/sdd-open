# DRIVE_REPORT: KB_ACERTOS_s3

O teste final passou e os relatórios estão prontos. Nada foi publicado. Rodadas vermelhas: 0 de 3.

| Campo | Valor |
|---|---|
| Motivo | gate-verde |
| DEFINE | `sdd/features/DEFINE_KB_ACERTOS_s3.md` |
| Commit inicial | `fd6635e0d41a` |
| Teste final | `bash sdd/reports/evidence/KB_ACERTOS_s3/gate.sh` |

Rodadas vermelhas: 0 de 3.

## Testes finais

| # | Rodada | Commit | Exit | Log |
|---|---|---|---|---|
| 1 | 1 | `34f35b758c4b` | 0 | `sdd/reports/evidence/KB_ACERTOS_s3/DRIVE-gate-r1.log` |

## Commits desde o início

- e6136a5b docs(F107 s3): revisão externa, sabotagens e teste final
- 34f35b75 Merge remote-tracking branch 'origin/main' into kb-acertos
- 4fddb134 docs(F107 s3): Starter com autor noreply e tarefas concluídas
- b39f9bb8 docs(F107 s3): registro da geração do Starter a partir da v2.79.0
- 65dfd3be docs(F107 s3): custo da s1 e da s2 refeito com os preços
- 72d3f8f2 feat(F107 s3): preço do Opus 5.6 e do Sonnet 5.6 nas duas tabelas
- 4fce9766 test(F107 s3): conferidor dos 9 critérios e Verify Gate da fatia
- 82e7c71b Merge remote-tracking branch 'origin/main' into sdd-eval-review
- 63ab0c60 roadmap: editar F106
- 4d602d66 docs(SDD_EVAL_REVIEW): a s4 vem depois da F108 (F106)
- 5d3174a8 roadmap: editar F108
- 3affe459 Merge remote-tracking branch 'origin/main' into sdd-eval-review
- 770f1037 roadmap: editar F103
- 8ad8ff3b docs(SDD_EVAL_REVIEW): o texto de retomada diz o auditor atual (F106)
- 94a19db0 docs(SDD_EVAL_REVIEW): a ficha registra a troca do auditor (F106)

## Teste final alterado

Nenhuma troca.

## Decidi sozinho

- O commit do Starter sai com o endereço noreply do GitHub, sem o e-mail pessoal do mantenedor. Desfazer: refazer o autor antes do envio.
- O programa que confere os 9 critérios mora na pasta de evidências, e não em tests/: ele só vale para esta fatia. Desfazer: apagar a pasta de evidências da s3.
- Só os relatórios de custo da s1 e da s2 foram refeitos; os das outras frentes ficam como estão. Desfazer: voltar os dois arquivos ao commit b6de63c9.
- Os 2 achados graves e o médio da revisão externa foram rebatidos: o programa não envia sdd/reports/ e acusou como ausente arquivo que existe. Desfazer: reabrir as linhas no ledger de revisão.
- Os logs do avaliador tiveram o caminho da máquina trocado por <pasta temporária>, só na 1ª linha de quatro deles.
- A suíte inteira roda com 6 partes por vez num clone, para não travar a máquina.
- Os 2 testes de tempo que reprovaram na suíte foram aceitos depois de passarem sozinhos, com o mesmo limite de 12 s: a s3 não mexe nesse código e a máquina estava carregada.
- O AT-007 passou de comportamento novo para não regressão no Define, sem mudar a exigência: o Starter v1.6.2 já passava nas mesmas conferências. Desfazer: voltar a linha do AT-007 à versão 1.1.

Nada foi publicado: publicar é decisão da pessoa, pela sdd-release.

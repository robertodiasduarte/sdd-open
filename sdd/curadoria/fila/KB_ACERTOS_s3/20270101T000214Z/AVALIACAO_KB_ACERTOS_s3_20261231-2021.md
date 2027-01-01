<<<AVALIACAO
feature: KB_ACERTOS_s3 · ciclo: 1 · commit avaliado: e6136a5b · Starter avaliado: 7ab714b (branch `f107-s3`)
veredito: PASS

Os 9 critérios passaram por execução. O gate da fatia deu verde, e sondas minhas, à parte do `conferir.py`, chegaram aos mesmos resultados; no AT-008 usei o próprio `conferir.py`, contra cópias que adulterei.

| AT | Sonda | Esperado | Observado | Resultado |
|---|---|---|---|---|
| todos | `bash sdd/bin/verify-gate.sh sdd/features/DEFINE_KB_ACERTOS_s3.md` | exit 0 | 9 ATs verdes; 55 partes, 0 com falha; 200 testes que já existiam; exit 0 | PASS |
| AT-001 | `custo-feature.sh X --saida -` num repositório temporário com as tabelas reais e 1 milhão de tokens de cada tipo por modelo | 32.2000, 16.1000 e "Modelos sem preço: nenhum." | 32.2000, 16.1000 (total 48.3000) e "nenhum." | PASS |
| AT-002 | linhas novas comparadas com `fonte-precos.md` e com a página oficial baixada agora | iguais, com endereço oficial e data 2026-12-31 | 4 linhas iguais; o SHA-256 da página (`04f664db…`) é o registrado em `fonte-precos.md` | PASS |
| AT-003 | mesma sonda do AT-001, com `claude-haiku-5-5` sozinho e ao lado do Opus 5.6 | `n/d` e modelo citado | `n/d` e "1 (claude · claude-haiku-5-5)" nos dois casos; com o Opus, total "32.2000 + n/d" | PASS |
| AT-004 | `cmp` das linhas de dados contra `git show v2.79.0:` | 7 linhas antigas iguais em cada tabela | iguais byte a byte, 7 e 7; o diff só acrescenta 2 linhas por tabela | PASS |
| AT-005 | totais do arquivo contra v2.79.0 (s1) e b6de63c9 (s2); relatório refeito com `--saida -`; conta à mão de tokens × tarifa | sem `n/d`, mesmos tokens | s1: 280 / 192199 / 22479858 / 1320368, nominal 18.9040. s2: 590801 / 748014 / 107786500 / 6460770, nominal ≈88.3397. Refazer dá os mesmos totais, e a conta à mão bate, salvo 0,0001 de arredondamento na s2 | PASS |
| AT-006 | geração nova da v2.79.0 sobre um clone baixado do GitHub na v1.6.2 | mesma árvore; só a `sdd-kb` muda | árvore git idêntica (`705d650d…`); `sdd-kb` 2.6.0; 22 skills iguais à v1.6.2 | PASS |
| AT-007 | passos de conferência do `auto-release.yml` do Starter, mais a montagem, num clone | todos exit 0 e 23 zips | 9 de 9 com rc=0; 23 zips; a `sdd-kb.zip` traz 2.6.0 | PASS |
| AT-008 | `SDD_STARTER_CLONE=<cópia adulterada> conferir.py AT006` | saída diferente de 0, dizendo o arquivo ou a tag | cópia sem mudança: rc=0. Rc=1 com o arquivo ou a tag citados em 5 casos: arquivo editado; editado com a soma do `GERADO.txt` refeita; arquivo a mais; só permissão; gerado de outra tag | PASS |
| AT-009 | `push-de-papel.py . --branch main <18 arquivos de origin/main...HEAD>`; última tag e última Release | `NAO_PUBLICA`; v2.79.0 a mais recente | `NAO_PUBLICA`; tag e Release mais recentes são a v2.79.0. Controle com `sdd/bin/custo-feature.sh` na lista: `PUBLICA` | PASS |

ACHADOS: nenhum defeito.

NAO_VERIFICADO:
- A Release nova do `sdd-starter` (23 zips, somas e atestado conferidos) ainda não existe. O DEFINE a condiciona ao envio; a mais recente é a v1.6.2.
- A CI do Starter roda em Ubuntu; eu rodei os mesmos passos no macOS.
- Não repeti as 9 sabotagens do Design. Só o AT-008 teve adulterações minhas.

OBSERVAÇÕES, sem efeito no veredito:
1. A branch está 1 commit atrás de `origin/main` (58e6eff7, só a ficha da F102).
2. A main do Starter no GitHub segue em 410a690 (v1.6.2), o ponto de partida da geração.
3. O `verify-gate.sh` que rodei acrescentou uma linha (23:19:37Z) a `sdd/traces/KB_ACERTOS_s3.jsonl`, arquivo que já estava modificado. Uma próxima geração do custo da s3 contará essa volta. Não editei outro arquivo do projeto.
4. A `docs-varredura.sh` está verde, mas contou 8855 arquivos antes e depois; não confirmei se ela lê arquivo ainda fora do git. Rode de novo depois de adicionar os `AVAL-*.log`. Quatro deles (custo, linhas, rel e starter) têm caminho da máquina na 1ª linha, como outros `AVAL` já versionados, e o DEFINE pede relatórios sem isso.
5. Os scripts das minhas sondas estão na pasta temporária da sessão e podem sumir; as saídas estão nos logs.

Evidências em sdd/reports/evidence/KB_ACERTOS_s3/: AVAL-gate.log, AVAL-custo.log (AT-001 e AT-003), AVAL-linhas.log (AT-002 e AT-004), AVAL-rel.log (AT-005), AVAL-starter.log (AT-006 a AT-008), AVAL-at009.log.
>>>

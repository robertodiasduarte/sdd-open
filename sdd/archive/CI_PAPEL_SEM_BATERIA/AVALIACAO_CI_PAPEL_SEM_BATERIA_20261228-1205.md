# Avaliação de contexto fresco: CI_PAPEL_SEM_BATERIA, ciclo 1

Bloco do avaliador, palavra por palavra; só os caminhos desta máquina foram encurtados.

<<<AVALIACAO
VEREDITO: PASS
feature: CI_PAPEL_SEM_BATERIA · ciclo: 1 · avaliado no commit 8174735f

Os commits que entraram durante a avaliação (4d17ef71 → 8174735f) não mudaram `scripts/`, `tests/`, `.github/`, `sdd/bin/`, `MANIFEST.txt` nem `.gitattributes`.

O PASS cobre os 8 ATs, provados por execução local. Ele não cobre duas coisas, detalhadas em NAO_VERIFICADO: a prova real no GitHub e o Verify Gate verde de ponta a ponta.

## Tabela por AT

As evidências são os `AVAL-*.log` em `sdd/reports/evidence/CI_PAPEL_SEM_BATERIA/`.

| AT | Sonda | Esperado | Observado | Resultado |
|----|-------|----------|-----------|-----------|
| AT-001 | Programa rodado sobre 25 gravações reais da fila (`before` = pai do commit). Pushes fabricados: cada lugar da lista, 6 commits, papel com commit vazio. `if`/`needs` lidos do YAML e avaliados | `sim`, 3 jobs de teste pulados, motivo impresso | 25 de 25 reais dão `sim`; os fabricados também. Com `sim` sobram 2 jobs (`documentos` e `entrada`), contra 20 na bateria inteira. O aviso traz o número de arquivos e de commits | PASS (`AVAL-programa`, `AVAL-cadeia`) |
| AT-002 | Comando do job `documentos`, lido do workflow, num clone raso. CPF válido e token falso em 9 caminhos: ROADMAP, TESE e as 7 pastas | vermelho nos 18 casos; verde sem eles | 18 de 18 com exit 1 e entrada `sim`; limpo dá exit 0; o trecho nunca foi impresso. O job não tem `needs`, `if` nem `continue-on-error` | PASS (`AVAL-varredura`) |
| AT-003 | Código em cada uma de 4 posições; posto e tirado; alterado e restaurado (o diff das pontas mostra só papel); merge que traz e merge que descarta código; papel junto de 8 arquivos de fora da lista; push real desta frente | `nao` | `nao` em todos | PASS (`AVAL-programa`) |
| AT-004 | `before` zerado, ausente, inexistente, em maiúsculas, de blob, com quebra de linha, igual ao sha; push forçado e recuo; commit vazio; clone raso; fora de repositório; `GITHUB_OUTPUT` impossível de gravar. 180 avaliações do `if` (3 jobs × 3 eventos × 4 resultados × 5 saídas) | roda tudo | `nao` em todos; saída impossível dá exit 1, ou seja, entrada vermelha, que roda tudo. 0 avaliações erradas em 180; só pula com push + success + `sim` | PASS (`AVAL-programa`, `AVAL-cadeia`; o caso do `GITHUB_OUTPUT` não está em log) |
| AT-005 | As mesmas 180 avaliações, mais o programa com 5 eventos que não são `push` | roda tudo | nenhum job pulado em `pull_request` ou `workflow_dispatch`; o programa responde `nao` | PASS (`AVAL-cadeia`, `AVAL-programa`) |
| AT-006 | 11 nomes parecidos (2 com quebra de linha); apagado; renomeado nos 3 sentidos; link; executável; submódulo; link que vira arquivo comum | `nao` | `nao` em todos; a quebra de linha sai escapada no aviso | PASS (`AVAL-programa`, `AVAL-passos-papel-trocado`) |
| AT-007 | Exceções da F87 e `DEFINE_*.md`, inclusive com outra caixa. Os 139 papéis neutros de hoje cruzados com MANIFEST, `check-attr` e `git archive`. Suíte inteira num clone com os 139 trocados e 7 novos, registrando cada abertura. Os outros passos do job `gate` no mesmo clone | exceções dão `nao`; 0 papel no pacote; nenhum teste depende do papel | exceções `nao`; 0 no MANIFEST, 0 sem `export-ignore`, 0 no archive. Os 9 passos do `gate` saem 0. Suíte: 4 falhas em 5111 testes, nenhuma por causa do papel (ver abaixo) | PASS (`AVAL-programa`, `AVAL-suite-papel-trocado`, `AVAL-passos-papel-trocado`) |
| AT-008 | `release.yml` e `bateria-da-main.py` comparados com a origin/main; YAML do `publish-gate.yml` comparado chave a chave; `test_f104` (34 testes) e a suíte | sem mudança no release; mesmas conferências; só leitura; sem cancelamento | release idêntico. Nos 3 jobs mudaram só `needs` e `if`; a varredura saiu do `gate` para o job próprio; `contents: read`; sem `concurrency`. 34 testes OK; F97 e `test_release_workflow` verdes na suíte | PASS (`AVAL-gate-parcial`, `AVAL-cadeia`, `AVAL-suite-papel-trocado`; as duas comparações com a origin/main não estão em log) |

**As 4 falhas da suíte (RESULTADO: VERMELHO, 3120 s, carga da máquina entre 36 e 65):**
- `test_checar.TestRemoto.test_login_do_editor_esperando` passou do limite de tempo: 12,5 s para um máximo de 12.
- Dois testes de `test_deploy_do_sha.Redisparo` falharam com "o teto de 0 min já passou".
- Esses três passaram quando refeitos sozinhos, uma vez no clone com papel trocado e uma vez no clone sem troca. Interrompi a repetição na 2ª rodada.
- `test_python_resolver.Limpeza` reprova igual nos dois clones, então não depende do papel. É compatível com a proteção do `rm` da sessão; não testei sem ela.

**Sabotagens minhas:** das 10 trocas no programa e no workflow, o `test_f104` acusou 8. As outras 2 são os achados A1 e A2.

## NAO_VERIFICADO
1. **Prova real no GitHub** (critério de sucesso 4 e premissa A-001): o `github.event.before` real, 2 jobs numa gravação da fila e menos de 5 minutos de máquina. Só dá para ver depois do push, no encerramento.
2. **Verify Gate completo:** rodei o `cmd` do DEFINE e tudo passou até o `test_f104`. Interrompi na suíte inteira, com 77 de 1280 unidades, porque outra suíte já rodava na máquina. Usei no lugar a suíte com papel trocado, que terminou vermelha pelas 4 falhas acima. O exit 0 do gate precisa vir da execução de vocês. Os três testes de tempo podem reprovar de novo com a máquina carregada.
3. **Windows e Linux:** só rodei no macOS.
Não há superfície visual: roteiro clicável N.A.

## ACHADOS
Nenhum bloqueia; os dois são LOW e tratam de cobertura de teste. O programa se comporta certo nos dois casos.

- **A1 · LOW:** nenhum teste protege o `--ignore-submodules=none`.
  Reprodução: num clone, apagar `"--ignore-submodules=none", ` de `scripts/papel-sem-bateria.py` e rodar `/usr/bin/python3 -B -m unittest discover -s tests -p test_f104_papel_sem_bateria.py`: exit 0.
  A opção faz diferença: num repositório com submódulo `ignore = all`, um push que troca o submódulo e o ROADMAP dá "roda a bateria inteira" com ela e "só papel da fila" sem ela (`AVAL-submodulo.log`).

- **A2 · LOW:** nenhum teste cobre um link que volta a ser arquivo comum (estado `T`, modo novo `100644`).
  Reprodução: num clone, trocar `estado in ("A", "M")` por `estado in ("A", "M", "T", "D")` e rodar o mesmo teste: exit 0.
  O programa atual responde `pular=nao` nesse caso (`AVAL-passos-papel-trocado.log`).

## Sobre os logs
- `AVAL-programa`, `AVAL-cadeia` e `AVAL-submodulo` são saída direta. Os outros cinco são recortes da saída (só problemas e totais, ou só as linhas da sonda), sem alterar as linhas; `AVAL-suite-papel-trocado` tem também comentários meus com `#`.
- Os scripts das sondas ficaram fora do projeto, em `<temporario>`.
- `docs-varredura.sh --pasta` sobre a pasta de evidência deu VERDE. Não editei código nem documento e não fiz commit; os `AVAL-*.log` estão sem versionar.
AVALIACAO>>>

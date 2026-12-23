# Ledger da revisão — SDD_DESIGN_CONFERIDO_s2

> Revisão do DESIGN: revisor `codex` (gpt-6.1-sol), auditor `openrouter:deepseek/deepseek-v4-flash`, desempate
> `claude` (claude-opus-5-5) no R1 (PROCEDE). Primeiro ledger com a coluna `classe` (a s2 a introduz; o lint aceita o
> cabeçalho de 8 colunas depois do Build desta fatia).

revisor2: dispensado rodada=D1 — sem superfície de risco
revisor2: dispensado rodada=D2 — sem superfície de risco
revisor2: dispensado rodada=D3 — sem superfície de risco
revisor2: dispensado rodada=D4 — sem superfície de risco
revisor2: dispensado rodada=1 — sem superfície de risco (regra antiga: 32 arquivos (limiar 8))
revisor2: dispensado rodada=2 — sem superfície de risco (regra antiga: 32 arquivos (limiar 8))
revisor2: dispensado rodada=3 — sem superfície de risco (regra antiga: 32 arquivos (limiar 8))

| achado | sev | veredito | rodada | evidência | dano | revisão | classe |
|---|---|---|---|---|---|---|---|
| R1 | HIGH | APLICADA | rodada=D1 | DESIGN v1.1, Decision 5: o hash sai dos bytes lidos antes e depois de `congelar()`; diferença ⇒ 64 sem pasta (o auditor rebateu, o desempate deu PROCEDE) | nao | EXTERNAL_REVIEW_20261222-152737 | contradiz-contexto |
| R2 | HIGH | APLICADA | rodada=D1 | DESIGN v1.1, Decision 5 e Pattern 2: `design_sha256 : <nome>=<hash>` por DESIGN; nome ausente no META conta como diferente | nao | EXTERNAL_REVIEW_20261222-152737 | contradiz-contexto |
| R1 | HIGH | APLICADA | rodada=D2 | DESIGN v1.2, Decision 5 e Pattern 2: a chave do hash no META é o caminho relativo à raiz, com `/`; dois `DESIGN_X.md` em pastas diferentes não se sobrescrevem (caso no AT-008) | nao | EXTERNAL_REVIEW_20261222-153339 | outro |
| R2 | HIGH | APLICADA | rodada=D2 | DESIGN v1.2, Decision 5: o hash sai do patch congelado (`pos_imagem`), que é o que o revisor recebe; nenhuma leitura do disco entra no hash (caso no AT-008) | nao | EXTERNAL_REVIEW_20261222-153339 | outro |
| R1 | HIGH | APLICADA | rodada=D3 | DESIGN v1.3, Pattern 2: `rsplit("=", 1)`, a chave com `=` volta inteira (caso no AT-008) | nao | EXTERNAL_REVIEW_20261222-154206 | outro |
| R2 | HIGH | APLICADA | rodada=D3 | DESIGN v1.3, Decision 5: a revisão do código não ganha o campo `design_sha256`, como no DEFINE (caso no AT-008) | nao | EXTERNAL_REVIEW_20261222-154206 | contradiz-contexto |
| N1 | HIGH | APLICADA | rodada=D3 | DESIGN v1.3, Decision 5 e Pattern 2: `chave_design` é a mesma fórmula nos dois scripts; teste com `./` e com o `loop` numa subpasta (AT-008) | nao | EXTERNAL_REVIEW_20261222-154206 | — |
| R1 | MED | APLICADA | rodada=D4 | DESIGN v1.4, Test Strategy (regressão): exit 0 sem exceção; a rodada válida é a do Terminal ou a da CI | nao | EXTERNAL_REVIEW_20261222-174143 | contradiz-contexto |
| R1 | MED | REBATIDA_EVIDENCIA | rodada=1 | `sdd/config.yaml` não está em commit nenhum (`git ls-files sdd/config.yaml` vazio): é o arquivo local da pasta, que nunca recebe `git add`; entrou só no diff congelado, que leva arquivo não rastreado | nao | EXTERNAL_REVIEW_20261222-181917 | — |
| R2 | MED | REBATIDA_EVIDENCIA | rodada=1 | o diff é congelado com `--no-renames` (`adversarial-review.sh:424` e `:431`): renomeação vira um bloco de exclusão e um de criação, cada um com `a/<chave> b/<chave>` | nao | EXTERNAL_REVIEW_20261222-181917 | — |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=1 | `raiz_de` está definida em `sdd-fluxo.sh:170`, no mesmo bloco Python (148 a 1073) do `loop`; os 7 testes `test_at008_*` passam por essa linha | nao | EXTERNAL_REVIEW_20261222-181917 | — |
| R1 | MED | APLICADA | rodada=2 | `pos_imagem` cortava as linhas com `bytes.splitlines`, que corta também no `\r` sozinho, e o git corta só no `\n`: o META gravava o hash errado e o `loop` não concluía; `linhas_lf` corta só no `\n`; teste: test_at008_hash_do_conteudo_do_patch_novo_modificado_sem_fim_de_linha_e_sem_mudanca (caso "CR sozinho no meio da linha", vermelho antes em `evidence/SDD_DESIGN_CONFERIDO_s2/REVISAO-r2-R1.antes.log`); o auditor discordou sem razão: o código usava `splitlines` nas linhas 742 e 744 | sim | EXTERNAL_REVIEW_20261223-063946 | — |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=3 | para arquivo novo o git escreve `diff --git a/<caminho> b/<caminho>` e só depois `new file mode` e `--- /dev/null` (conferido num repositório de teste); `pos_imagem` acha o bloco pelo `diff --git` e trata o `new file mode`; o caso "novo sem fim de linha" de test_at008_hash_do_conteudo_do_patch_novo_modificado_sem_fim_de_linha_e_sem_mudanca cria um DESIGN novo e passa | nao | EXTERNAL_REVIEW_20261223-084117 | — |
concluída: rodada=D4 design_sha256=bb12a46006b415c02de2622e6056e1cddd419c1d2c08b7f110a25ff0b2961468 EXTERNAL_REVIEW_20261222-174143

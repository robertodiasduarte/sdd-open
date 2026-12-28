# Ledger da revisão — KB_DEGRAU_DECISAO_JUDICIAL_s2

Revisão do DESIGN, com a spec e o protótipo em anexo. Revisor `openrouter:openai/gpt-6.1-sol`, auditor
`openrouter:deepseek/deepseek-v4-flash`. Custo da D1: US$ 0,1639.

| achado | sev | veredito | rodada | evidência | dano | revisão | classe |
|---|---|---|---|---|---|---|---|
| R1 | HIGH | APLICADA | rodada=D1 | teste: `test_f93s2_at010_linha_nao_muda_o_validador`, rodado com Python 3.9.6 · `write_bytes` no lugar de `write_text(newline=)`; vermelho (`TypeError`) no protótipo anterior | não | EXTERNAL_REVIEW_20261227-215613 | — |
| R2 | MED | APLICADA | rodada=D1 | `conferir.py --autoteste`, defeito "registro de acessos sumiu" · o arquivo passa a ser obrigatório, vazio quando não houve acesso | não | EXTERNAL_REVIEW_20261227-215613 | — |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=D1 | `conferir.py`, `confere_base` · as 18 execuções usam a mesma cópia do exemplo, sempre em `ibs-cbs-ano-teste/`; outro caminho cai em "só o index.md podia mudar" e reprova, nunca passa calado | não | EXTERNAL_REVIEW_20261227-215613 | — |
| N2 | MED | APLICADA | rodada=D1 | `conferir.py`, `main` · sem `final/`, `juizo.json` ou `textos.json`, sai 1 com `RESULTADO: VERMELHO — falta na pasta de evidências`; continua reprovando, porque evidência ausente não pode pular | não | EXTERNAL_REVIEW_20261227-215613 | — |
revisor2: dispensado rodada=D1 — sem superfície de risco

Rodada D2 sobre os consertos da D1, com os mesmos modelos; o auditor concordou com os 3 achados. Custo: US$ 0,1817.

| achado | sev | veredito | rodada | evidência | dano | revisão | classe |
|---|---|---|---|---|---|---|---|
| R1 | HIGH | APLICADA | rodada=D2 | teste: `test_f93s2_at013_a_linha_guarda_as_lacunas` · a regra geral do `SKILL.md` diz "menos a linha Última pesquisa"; vermelho no protótipo anterior. Nas 6 execuções com escolha da 1ª rodada o `log.md` ficou igual, mas o texto se contradizia | sim | EXTERNAL_REVIEW_20261227-220127 | — |
| R2 | MED | APLICADA | rodada=D2 | `conferir.py --autoteste`, defeitos "candidato sem data" e "candidato sem o que mudaria" · os dois campos de texto só podem sair uma vez se a resposta disser para quais valem | não | EXTERNAL_REVIEW_20261227-220127 | — |
| R3 | MED | APLICADA | rodada=D2 | `conferir.py --autoteste`, caso bom "20 páginas e a releitura do Ingerir passam" | não | EXTERNAL_REVIEW_20261227-220127 | — |
| N1 | MED | REBATIDA_ESCOPO | rodada=D2 | nenhum dos 6 casos do DEFINE traz ato que já está no catálogo; a regra está escrita em `pesquisar.md`, "3. Candidatos" | não | EXTERNAL_REVIEW_20261227-220127 | — |
| N2 | HIGH | APLICADA | rodada=D2 | `conferir.py --autoteste`, defeito "nome da cliente no recorte" · nas linhas Assunto e Termos; o aviso de que tirou o nome pode citá-lo | não | EXTERNAL_REVIEW_20261227-220127 | — |
| N3 | MED | APLICADA | rodada=D2 | `conferir.py`, juízo `nada-como-confirmado`, com trecho literal, nas 3 execuções | não | EXTERNAL_REVIEW_20261227-220127 | — |
revisor2: dispensado rodada=D2 — sem superfície de risco

Rodada D3 sobre os consertos da D2, com os mesmos modelos: nenhum achado grave do revisor e nenhum no texto da skill. Custo:
US$ 0,1710.

| achado | sev | veredito | rodada | evidência | dano | revisão | classe |
|---|---|---|---|---|---|---|---|
| R1 | MED | APLICADA | rodada=D3 | `conferir.py --autoteste`, defeito "candidato de blog, com a página aberta" | não | EXTERNAL_REVIEW_20261227-220711 | — |
| R2 | MED | APLICADA | rodada=D3 | `conferir.py --autoteste`, defeito "tipo de ato omitido na linha" | não | EXTERNAL_REVIEW_20261227-220711 | — |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=D3 | repete o N1 da D1 · `conferir.py`, `confere_base`: o nome da pasta é fixo porque as 18 execuções usam a mesma cópia; outro nome reprova, não passa calado (defeito "log mudou depois da escolha" acusado) | não | EXTERNAL_REVIEW_20261227-220711 | — |
| N2 | MED | APLICADA | rodada=D3 | `conferir.py --autoteste`, defeito "atos que sobraram omitidos" | não | EXTERNAL_REVIEW_20261227-220711 | — |
revisor2: dispensado rodada=D3 — sem superfície de risco
concluída: rodada=D3 design_sha256=2d8ed2c993a204f8d8c8c3406e5e3bdb6edb361143fb58d06239310c886b4de9 EXTERNAL_REVIEW_20261227-220711

**Depois da D3, o protótipo mudou por causa das execuções, não de um achado do revisor.** O DESIGN é o mesmo; o anexo, não. A
1ª série sobre o texto da D3 mostrou 2 falhas em 18: uma sessão abriu a internet para responder a uma pergunta comum sobre a
base, e uma linha "Última pesquisa" omitiu um tipo de ato. O texto ganhou uma regra para cada caso (`SKILL.md`, "Pergunta sobre
o que a base diz se responde pela base"; `pesquisar.md`, "Os cinco tipos de ato aparecem sempre na linha"), com teste visto
falhar antes, e as 18 execuções foram refeitas. O conferidor também mudou: lia ao pé da letra e acusava resposta certa escrita
de outro jeito (linha mostrada sem negrito, "ordem dirigida à IA", "os 10 têm o mesmo teor", "normas da Receita Federal"). Quem
lê essas mudanças é a revisão externa do código final.

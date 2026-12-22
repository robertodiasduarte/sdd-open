# Advisor Review — Design pre-build

Usar somente quando houver uma revisão formal externa da arquitetura antes do Build.

## Request contract

Enviar uma pergunta focada por consulta.

Incluir:
- tipo: `plan-review`;
- tarefa e critérios de sucesso;
- UMA pergunta;
- material necessário do DESIGN.

Pedir resposta com no máximo 300 palavras e quatro blocos:
1. VERDICT — 1 linha;
2. TOP RISKS — 0 a 3, ranqueados por severidade, cada um com a classe e a severidade `HIGH`, `MED` ou `LOW`;
   "sem achado bloqueante" é uma resposta válida: o revisor não inventa risco para preencher;
3. SPECIFIC FIXES — mudanças concretas, citando o trecho;
4. WHAT TO IGNORE — o que não deve virar trabalho.

Cole no pedido, como estão, as classes e a regra da severidade:

```text
Classes (guiam o que procurar; um defeito real fora delas é `outro`):
- premissa-sem-prova — afirmação sobre código, dado ou serviço sem a fonte.
- at-sem-cobertura — teste de aceitação do DEFINE sem decisão, arquivo ou teste que o cumpra.
- verificacao-nao-roda — teste, comando ou Verify Gate que não roda como está escrito.
- decisao-sem-alternativa — decisão sem alternativa rejeitada ou sem consequência.
- sem-recuperacao — efeito persistente (grava, apaga, publica, cobra) sem como desfazer.
- contradiz-contexto — contraria o DEFINE, o contexto da feature ou o código citado.
- outro — defeito real fora das seis acima.

Severidade pelo dano, nunca pela classe (a classe não rebaixa um risco):
- HIGH — feito assim, afeta dado, dinheiro, acesso, publicação ou disponibilidade, ou deixa
  um teste de aceitação sem cumprir.
- MED — retrabalho ou comportamento errado fora do caminho principal, sem esses danos.
- LOW — defeito real de baixo impacto.
Estilo de texto não é risco.
```

## Advisor Ledger

Toda nota de TOP RISKS/SPECIFIC FIXES recebe um dos três vereditos, por escrito, numa seção de nível 2 do DESIGN
(é o título que o `sdd-fluxo.sh seguir` lê quando o DESIGN entra no projeto):

```markdown
## Advisor Ledger

| # | Nota | Severidade | Veredito | Evidência |
|---|------|-----------|----------|-----------|
| 1 | resumo em 1 linha | HIGH | APLICADA | a seção do DESIGN que mudou |
| 2 | resumo em 1 linha | MED | REBATIDA_EVIDENCIA | o trecho que contradiz a nota |
| 3 | resumo em 1 linha | LOW | REBATIDA_ESCOPO | onde ficou registrado para depois |
```

- **APLICADA** — a nota procede e o DESIGN mudou: atualize as seções afetadas antes do Build.
- **REBATIDA_EVIDENCIA** — a nota é falsa, e há um trecho que a contradiz: cite-o.
- **REBATIDA_ESCOPO** — a nota procede, mas está fora desta entrega: diga onde ficou registrada.

Nunca descartar nota em silêncio. Itens em WHAT TO IGNORE não entram no ledger. Sem nenhuma nota, a tabela fica com
uma linha que diz "sem achado bloqueante" na coluna Nota, severidade `LOW` e veredito `REBATIDA_ESCOPO`, e a evidência
"o revisor não achou risco".

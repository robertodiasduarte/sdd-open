# Respostas gravadas da conferência do app publicado (F36)

Casos de teste de `sdd/bin/seguranca-app.sh`, servidos por um servidor local em `tests/test_f36_seguranca_app.py`.
Fora do pacote. Sem domínio e sem chave escrita: `{{CHAVE}}`, `{{MARCADOR}}` e `{{FORA}}` são montados na hora do teste
(LM-054). O `origem.json` traz os cabeçalhos do caso que deu origem à F36, sem o endereço.

Formato: `rotas` (caminho → status, cabeçalhos, corpo), `padrao` (a resposta de qualquer outro caminho) e, opcional,
`options` (`refletir`: devolve o `Origin` recebido; `credenciais`: acrescenta `Access-Control-Allow-Credentials: true`).
Os mesmos arquivos servem para conferir outra implementação das regras contra o veredito esperado em cada teste.

# Raio de impacto — F36S3 (release v2.36.2)

Três superfícies, na própria sessão, uma de cada vez (a frente roda sem subagente; brief
`.agents/skills/sdd-release/references/raio-de-impacto.md`), só leitura.

## 1. `sdd/bin/seguranca-app.sh` — relatório, linha do `--ficha` e exits

- consumidor: sdd/bin/seguranca-app.sh (linha_ficha) · ok — `nota: A+ (parcial)` continua casando `campo("nota")` e o teste `"parcial" in nota`; a linha nova `data: … · commit:` do ERRO DE USO é a que o `feito` já procurava (AT-008)
- consumidor: .agents/skills/sdd-release/references/seguranca.md:44 · ok — 0/1/3/64 seguem, 2 para; a publicação não para no 64
- consumidor: .agents/skills/sdd-release/references/seguranca.md:53 e :65 · ok — o `--ficha` sem 64 por estado do projeto está escrito
- consumidor: .agents/skills/sdd-release/SKILL.md:346 · ok — a linha vai para `## Falta`
- consumidor: docs/cli-conventions.md:81, docs/security.md:74/102/104, docs/pt-BR/security.md:74/102/104 · ok — atualizados na frente
- consumidor: sdd/bin/ficha-publicado.py · ok — o `--ficha` dele é outro (o arquivo da ficha), não chama o script
- invariante: INV-001 · ok (sem migration) · INV-002 · ok (o ledger da revisão passou no `ledger-revisao-lint.sh`)

## 2. `sdd/bin/lib/python.sh` — sondagem da versão com `-E -s`

- consumidor: os ~35 scripts de `sdd/bin/` e das skills que leem a biblioteca (`git grep -l lib/python.sh`) · ok — só a sondagem muda; o Python escolhido e o calço continuam iguais
- consumidor: `py -3` no Windows · ok — o lançador repassa `-E -s` ao Python; Python 2 aceita as duas opções (a sondagem continua dizendo "mais velho que 3.9")
- ressalva (não quebra): um Python que só roda com `PYTHONHOME` no ambiente deixa de passar na sondagem; não há caso conhecido no pacote, e o `SDD_PYTHON` continua valendo
- invariante: nenhuma toca o módulo

## 3. Textos do método — `references/seguranca.md`, `web/MODO_WEB.md`, versões das skills

- consumidor: tests/test_f36s3_consertos.py (AT-009), tests/test_f18_f20_textos.py e os 7 testes de versão fixa · ok — suíte verde (3.345 testes, GATE.log)
- consumidor: scripts/starter (LM-035) · ok — o texto novo do `MODO_WEB.md` não cita `sdd/bin/`; `test_gerar_starter` verde
- invariante: nenhuma toca os textos

Resultado: nenhum consumidor quebrado, nenhuma invariante violada.

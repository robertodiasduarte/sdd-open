# Raio de impacto da release (0b) — F36

Quatro agentes frescos, só de leitura, um por superfície (brief `.agents/skills/sdd-release/references/raio-de-impacto.md`).

| Superfície | Resultado | Tratamento |
|---|---|---|
| Catálogo (24 fichas e `## Sondas`) | 10 consumidores ok; INV-001 e INV-002 ok | — |
| Slots `security.app_url` e `security.app_dominios` | 26 consumidores ok; INV-001 e INV-002 ok | projeto antigo fica sem as chaves = conferência desligada (a ficha diz como ligar) |
| Linha `(segurança) gatilhos:` do DEFINE | **quebra**: gatilho escrito entre crases não era reconhecido e a ficha dizia "não vêm desta frente" sem aviso | `gatilhos_do_define` tira crase e negrito; a skill diz "sem crases"; `test_at010_gatilho_entre_crases_ou_negrito_tambem_vale` |
| Texto da `sdd-release` | **quebra**: o princípio "Uma parada só depois do OK" contradizia as duas paradas | princípio reescrito; `test_at010_textos_da_release_e_da_skill` confere a ausência; uso do `--ficha` com `--commit`; variantes ✅ e 🛑 no Fecho |

Fora do código, como pendência: o passo 12 da `sdd-define` cita só recusado e adiado na sessão `### Segurança`, sem a
linha de gatilhos (mudar a `sdd-define` pede versão nova e o `web/MODO_WEB.md`; fica para a próxima frente que a tocar).

# GOVERNANÇA: SDD_COMPARTILHAR

CONTAMINAÇÃO: sim — o ambiente anexou ao despacho uma cópia do pedido original da frente (roteiro do pipeline e regras de construção); a revisão foi feita só pelo arquivo do DEFINE.

| Feature | Data | Padrão do projeto | DEFINE |
|---|---|---|---|
| SDD_COMPARTILHAR | 2026-12-22 | uso = clientes também · multi_cnpj = não · IA grava sozinha = não · guarda = outro prazo — enquanto o repositório existir | sdd/features/DEFINE_SDD_COMPARTILHAR.md |

Usando o padrão do projeto: uso = clientes também, multi_cnpj = não, IA grava sozinha = não, responsável técnico = Roberto Dias Duarte — sem CRC: o SDD Open não faz escrituração, guarda = outro prazo — enquanto o repositório existir: o histórico do git, as tags e os anexos das Releases são o registro do produto, públicos e permanentes.

**Gatilhos encontrados:** dado pessoal / CPF / CNPJ — o conteúdo do aluno sai do computador para uma biblioteca lida por colegas, depois de tirar CPF, CNPJ, e-mail e telefone da cópia (linhas 32, 34, 43, 61 e 114; AT-003) · valor, só como dado de cliente a trocar na cópia (linha 48). Nenhum gatilho de saldo, lançamento, nota fiscal, tributo ou folha: a feature não calcula nem grava valor.

**Cobertura:** 20 itens: 0 já cobertos · 1 lacunas · 17 N.A. · 2 na 2ª camada

## Lacunas

### G05 — Log forense de segurança · severidade média

**O que muda no app:** cada envio deixa no computador do autor um registro do que saiu, quando, para qual biblioteca e com que resultado, sem o dado cortado e sem segredo.

**Por quê:** publicar é uma exportação de conteúdo que pode levar dado de cliente. O próprio DEFINE admite que o nome de cliente não é achado por programa e fica "sem garantia" (linha 144). Mesmo assim, o AT-007 apaga a cópia no fim, e nenhum AT manda guardar o selo, os nomes dos arquivos ou o resultado. Se um dado de cliente aparecer na biblioteca meses depois, o autor não consegue mostrar o que confirmou nem quais bytes enviou: o original não serve de prova, porque a cópia limpa é diferente dele. No caso do AT-011, em que a skill não sabe se publicou, também não sobra nada para comparar com a biblioteca. Um registro com o SHA-256 de cada arquivo enviado resolve isso sem guardar o conteúdo. **Base legal:** o catálogo não aponta base legal para este item — o fundamento técnico vale por si.

**Requisito (EARS):** **If** o registro local do envio não pode ser gravado, **then** the system **shall** recusar o envio, com 0 pedidos de rede em `enviar`, e dizer o motivo; e, em todo envio iniciado, **shall** manter fora da cópia e fora do git um registro com data e hora em UTC, tipo, título, endereço da biblioteca, selo, nome e SHA-256 de cada arquivo da cópia, quantidade de cortes por tipo e resultado (publicado, recusado, interrompido ou não se sabe), sem a permissão, sem o código do terminal e sem nenhum trecho cortado.

**Como provar:**

`prova_manual`:

1. Contra o servidor falso, publique um item com dado sintético: o registro ganha 1 linha com data em UTC, tipo, título, endereço, selo, arquivos com SHA-256, cortes por tipo e resultado "publicado".
2. Compare o SHA-256 do registro com o dos bytes que o servidor falso recebeu: são iguais, e a linha continua lá depois que a cópia foi apagada.
3. Repita com uma recusa do servidor, com uma interrupção e com queda no `publicar`: cada envio deixa o seu registro, com o resultado certo ("não se sabe" na queda).
4. Procure no registro a permissão, o código do terminal e o dado sintético cortado: 0 ocorrências. `git status` não mostra o registro.
5. Torne o local do registro não gravável e tente enviar: a skill recusa, diz o motivo, e o servidor falso conta 0 pedidos de `enviar`.

`prova_script`: o catálogo não traz script SQL para o G05, e a feature não tem banco. Se a lacuna for aplicada, os 5 passos podem virar casos de `tests/test_f80_compartilhar.py`, que o Verify Gate já roda.

**Decisão:** aplicar — pela recomendação do revisor, pelo agente do Define, no pipeline autônomo autorizado por Roberto Dias Duarte (2026-12-22)

## Já coberto

| Item | Onde no DEFINE (linha ou AT) |
|---|---|
| — | nenhum item coberto por inteiro |

## N.A.

| Item | Motivo |
|---|---|
| G01 — Lançamento que não se apaga | Sem lançamento contábil; os originais do aluno não são alterados (AT-001). |
| G02 — Partidas dobradas no banco | Sem débito, crédito nem banco. |
| G03 — Fechamento de período | Sem competência contábil. |
| G04 — Trilha de auditoria do negócio | Nenhuma ação muda dado contábil; o registro da exportação é tratado no G05. |
| G06 — Prova de que o log não foi editado | Hoje não há trilha a encadear; o registro pedido no G05 fica no computador do próprio autor e se confere pelo SHA-256 contra o item publicado. |
| G07 — Segregação de funções | Sem lançamento, aprovação nem alçada: o autor publica o próprio trabalho, com confirmação e autorização no navegador (AT-006, AT-007). |
| G08 — Documento-fonte imutável | Sem lançamento que aponte para documento de origem; o que sai é preso ao selo (AT-006, AT-007). |
| G09 — Aritmética exata | A feature não calcula nem grava valor em dinheiro; os valores da linha 48 são texto a trocar na cópia. |
| G10 — Importação idempotente | Sem importação de extrato ou nota; a nova tentativa de rede só acontece quando não duplica nada (AT-011). |
| G11 — Regra com vigência e memória de cálculo | Sem regra fiscal nem cálculo. |
| G12 — Conciliação com totais de controle | Sem lote financeiro a conciliar. |
| G13 — Isolamento entre clientes | N.A. por porte: multi_cnpj = não. |
| G15 — Backup com restauração testada | Sem base de dados; a cópia é descartável e os originais ficam intactos (AT-001). |
| G17 — IA sugere, humano confirma | N.A. por porte: IA grava sozinha = não. O agente só propõe trocas de texto na cópia, e a pessoa aprova (linhas 48 e 144; AT-006). |
| G18 — Registro da decisão da IA | N.A. por porte: IA grava sozinha = não; não há sugestão de lançamento. |
| G19 — Taxa de correção | N.A. por porte: IA grava sozinha = não. |
| G20 — Responsabilidade técnica | N.A. por porte: IA grava sozinha = não; não há fechamento a assinar. |

## 2ª camada

| Item | Por que ficou para depois |
|---|---|
| G14 — Retenção × proteção de dados | Não obrigatório nesta feature. Recomendado porque retirar item publicado está fora do escopo (linha 140), e o DEFINE não diz o que fazer se um dado de cliente for achado depois de publicado. Bastaria a skill dizer, antes da confirmação e no fim, que ela não retira o item e a quem pedir a retirada. |
| G16 — Certificado digital e segredos | Não obrigatório nesta feature. O AT-003 tira chave e senha da cópia, o AT-005 recusa extensão não aceita e o AT-009 prova que a permissão não fica gravada. Falta o registro de uso: nada anota quando a permissão foi usada, o que o registro do G05 supriria em parte. |

## Riscos aceitos

| Item | Quem | Quando | Por quê |
|---|---|---|---|
| — | — | — | nenhum: a única lacuna foi aplicada |

## Aplicado no DEFINE

| Lacuna | AT novo | AT reescrito |
|---|---|---|
| G05 | AT-013 | nenhum: nada no DEFINE contradizia o requisito |

Clarity Score: 15/15 antes, 15/15 depois.

---

> A skill recomenda; o profissional decide e responde.
>
> No Build, o passo *Aplicar a migration* da `sdd-build` prova por leitura (`information_schema`,
> `pg_policies`, `pg_trigger`) que o SQL criou o que estes itens exigem: os itens com `prova pós-build = sim`
> no catálogo têm o que conferir no banco depois de aplicada a migration.

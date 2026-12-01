# BUILD REPORT: F36 S2, o banco visto de fora

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | F36_SEGURANCA_APP (S2) |
| **Date** | 2026-12-01 |
| **DEFINE** | [DEFINE_F36_SEGURANCA_APP.md](../features/DEFINE_F36_SEGURANCA_APP.md) (2.1) |
| **DESIGN** | [DESIGN_F36_SEGURANCA_APP.md](../features/DESIGN_F36_SEGURANCA_APP.md) (2.1) |
| **Status** | Complete |

O relatório da S1 está em `sdd/archive/F36_SEGURANCA_APP/BUILD_REPORT_F36_SEGURANCA_APP.md`.

---

## Summary

`sdd/bin/seguranca-app.sh` 1.2.0 confere, com a chave pública que a própria página entrega, o banco Supabase que
ela usa: tabela legível (S01, HEAD com contagem, nenhuma linha lida), função exposta (S03, pela lista que o banco
publica na raiz, nenhuma função chamada), bucket público (S04, um arquivo que não existe, 3 respostas seguidas) e
cadastro aberto sem confirmação de e-mail (S08, pela configuração de login). Sem Supabase, o S08 vem de um GET no
link de cadastro da página, só informativo. O servidor do banco só recebe pedido se estiver em
`security.app_dominios`; fora da lista, o relatório diz a linha a acrescentar. Só GET e HEAD, nunca `/rpc/`, no
máximo 10 dos 30 pedidos, sem seguir redirecionamento do banco, chave de serviço achada é saída 2 (incidente) e
nunca é usada. Os nomes de tabela, função e bucket saem no terminal; no relatório, só a contagem, salvo com
`--nomes`. O fecho da release conta também os gatilhos `banco` e `upload`.

Skills: `sdd-seguranca` 1.2.0 (modo app publicado com o banco; slot vazio oferece o confira à mão; banco fora da
lista mostra a linha exata e onde os nomes aparecem), `sdd-release` 2.24.0 (fecho com `banco` e `upload`),
`sdd-define` 2.11.0 e `web/MODO_WEB.md` (passo 12 grava a linha `(segurança) gatilhos:`). Catálogo com 5 sondas
novas; starter, docs (EN e PT), `cli-conventions`, `config.example.yaml` e `MANIFEST.txt` acompanham.

Testes: 78 em `tests/test_f36_seguranca_app.py` contra um Supabase imitado (`sdd/fixtures/seguranca-app/supabase.json`,
chaves montadas no teste), escritos antes do código (12 `AT-nnn.antes.log` vermelhos), e a prova à parte com um
Supabase local de verdade (`tests/test_f36_supabase_local.py`, opt-in): 4 problemas plantados achados, 4 casos
certos sem alarme, 3 execuções seguidas verdes. 6 sabotagens pegas na árvore final. Evals da `sdd-seguranca` em
contexto novo: os 3 cenários do modo app publicado em 3 de 3, depois de 2 consertos no texto da skill.

---

## Landmines lidas no build

| Superfície | LM-nnn | Veredito | Como / onde |
|------------|--------|----------|-------------|
| redirecionamento do banco | LM-057 | ✔ tratado | `pedir_banco` não segue 3xx; a chave só vai ao host do banco (AT-016) |
| chave no log de evidência | LM-020 | ✔ tratado | mordeu: o relatório de falha de um teste imprimia o JWT falso; todo log passa por uma máscara de JWT, `sb_secret_` e `sk_live_` antes de gravar |
| chave de exemplo | LM-054 | ✔ tratado | `{{ANON}}`/`{{SERVICO}}` na fixture; o JWT é montado no teste |
| starter | LM-035 | ✔ tratado | trocas da `sdd-seguranca` refeitas a cada texto novo da skill; `test_gerar_starter` verde |
| MANIFEST | LM-037 | ✔ tratado | fixture e prova local no MANIFEST; publish-gate verde |
| teto de 500 linhas | LM-038 | ✔ tratado | a `sdd-release` só muda a versão |
| linha de identificação | LM-053 | ✔ tratado | `sdd-define` e `MODO_WEB.md` juntos; `sdd-release` e `MODO_INICIANTE.md` juntos |
| eval nunca executado | LM-011 | ✔ tratado | 3 cenários em contexto novo; 2 falharam e o texto da skill foi consertado |
| número de 11+ dígitos no pacote | LM-012 | ✔ tratado | mordeu (o DESIGN tinha dado N.A.): o nome da migração do teste local tinha 14 dígitos; montado na hora |
| `discover` vazio | LM-058 | ✔ tratado | `test -f tests/test_f36_supabase_local.py` no gate |
| `subprocess` em modo texto | LM-014 (família) | ✔ tratado | o teste local usava `text=True` sem `encoding`; `test_windows` pegou |

---

## Candidatos ao playbook

```text
<<<CANDIDATO_PLAYBOOK
secao: Testes / dependências externas
sup: `Supabase` `storage` `bucket` `Object not found` `sonda`
regra: O storage do Supabase responde "Object not found" a um bucket privado numa parte dos pedidos (medido no Supabase local: 9 de 60; o público, 60 de 60); uma sonda de um pedido só acusa bucket privado como público. **Do instead:** "Bucket not found" é prova de privado; público só com 3 respostas seguidas de "Object not found", e a prova contra o serviço de verdade roda mais de uma vez antes de valer.
evidencia: sdd/reports/evidence/F36_SEGURANCA_APP/STORAGE-INSTAVEL.antes.log; sdd/reports/evidence/F36_SEGURANCA_APP/AT-014.log
ficha: —
mordeu_antes: —
>>>
```

```text
<<<CANDIDATO_PLAYBOOK
secao: Reviews / harness
sup: `suíte` `edição durante o teste` `falso vermelho`
regra: Editar script ou teste (ou trocar o script pela versão antiga para provar um teste vermelho) enquanto a suíte completa roda em segundo plano gera falhas que não existem na árvore final. **Do instead:** prova de vermelho e edição só com a suíte parada, ou numa cópia da árvore; o gate roda numa árvore que ninguém mexe até ele terminar.
evidencia: sdd/reports/BUILD_REPORT_F36_SEGURANCA_APP.md (Verification Results, suíte de 3.313 testes)
ficha: —
mordeu_antes: —
>>>
```

```text
<<<CANDIDATO_PLAYBOOK
secao: Reviews / harness
sup: `auditor` `teto de tempo` `diff grande` `openrouter`
regra: Com o diff passando de 120 mil tokens, o auditor `openrouter:deepseek/deepseek-v4-flash` passou do teto de tempo em 2 rodadas seguidas, e as duas viraram revisão inválida para o loop. **Do instead:** com diff grande, revisar só os arquivos que mudaram desde a rodada anterior (`--base` no commit dela) ou ter um auditor de reserva na lista.
evidencia: sdd/reviews/LEDGER_REVISAO_F36_SEGURANCA_APP.md (rodadas 3 e 4)
ficha: —
mordeu_antes: —
>>>
```

---

## Seleção de modo

| Item | Valor |
|---|---|
| Sinais | 16 itens no manifest; script, catálogo, skills e testes acoplados pelos mesmos nomes |
| Recomendação | default |
| Decisão do usuário | default; "execute o pipeline até o release" (2026-12-01) |
| Refatorar | ligado |

---

## Drift detectado

- **Bucket com 3 respostas** (DESIGN dizia 1): o storage de verdade erra o privado em ~15% dos pedidos; a sonda
  `A04-bucket` do catálogo diz "3 vezes seguidas". Achado pelo AT-014, que falhava às vezes.
- **Âncoras de sabotagem**: as do DESIGN (`if not dominio_permitido(alvo_banco):`, `ACHADOS.append(...)`) não existem
  no script; as 6 sabotagens foram feitas com as âncoras reais, registradas no 2º cabeçalho de cada `.sabotagem.log`.
- **Outros bancos da página** viram "não conferido" (DESIGN: só o primeiro de fora); a chave pública vai com o
  endereço do próprio cliente.
- **Tabela e bucket** não conferidos em sondas separadas; resposta sem contagem nem recusa não conta como conferida.
- **Configuração de login** sem `mailer_autoconfirm` não afirma nada; com `external.email` desligado não há A08.
- **JS que responde erro** deixa a nota parcial (comportamento da S1, achado na revisão desta frente).
- **Versões fixadas** em 9 testes antigos (7 com a versão e 2 do gerador do starter com o mês) (`sdd-release` 2.24.0, `sdd-define` 2.11.0, `sdd-seguranca` 1.2.0, mês
  dez/2026); `tests/test_f15_slots_textos.py` ganhou a isenção nomeada `supabase` para o `MANIFEST.txt`.
- **Texto da skill** mudou duas vezes por causa dos evals (slot vazio; banco fora da lista).

---

## Files Created

| File | Verified |
|------|----------|
| `sdd/fixtures/seguranca-app/supabase.json` | ✅ |
| `tests/test_f36_supabase_local.py` | ✅ |

---

## Verification Results

lint: slot vazio

**Suíte completa (antes do gate):** 3.313 testes, 8 vermelhos, todos causados pela própria frente e consertados:
versões fixadas em testes antigos (4), o número de 14 dígitos que o publish-gate barra (1), `subprocess` sem
`encoding` (1) e 2 testes da F36 lidos no meio de uma edição. Os 11 módulos afetados, rodados de novo: 300 testes verdes.

**Verify Gate (`sdd/bin/verify-gate.sh <DEFINE>`):**
- **1ª passada** (`5ab64e7`): saiu 2 — 3.330 testes, 4 falhas nos testes do gerador do starter, que fixavam o mês
  `nov/2026` na linha de identificação das 3 skills que subiram; o teste passou a ler o mês da própria skill ·
  `evidence/F36_SEGURANCA_APP/GATE-s2-1-vermelho.log`.
- **2ª passada** (`933f5f2`): exit 0 — 3.330 testes verdes (7 pulados) mais os 80 da F36 (1 pulado: o Supabase local, que roda à parte no AT-014) · `evidence/F36_SEGURANCA_APP/GATE-s2.log`.

**Prova com Supabase local (AT-014):** 3 execuções seguidas verdes; 4 achados (A01, A03, A04, A08), 4 casos certos
sem alarme (tabela protegida, tabela sem RLS e sem linha, função revogada, bucket privado), nenhuma chave no log.

**Evals da `sdd-seguranca`, em contexto novo, contra um app local** (servidor que registra cada pedido):

| Cenário | Séries | Resultado final | O que mudou |
|---|---|---|---|
| app-publicado-automatico | 1 de 3 | 3 de 3 | — |
| app-publicado-slot-vazio | 2 de 3 | 0 → 3 de 3 | o roteiro mandava parar; agora oferece o confira à mão |
| app-publicado-banco | 3 de 3 | 0 → 0 → 3 de 3 | mostrar a linha exata do slot e onde os nomes aparecem |

Nenhum pedido ao banco fora da lista em nenhuma série; só GET e OPTIONS no app; `config.yaml` nunca editado.

---

## Qualidade (avisos)

> Só o código novo ou alterado desde `origin/main`. Aviso: não reprova.

### Complexidade

- não medido: lizard ausente (não está no PATH)

### Duplicação

- não medido: jscpd ausente (não está no PATH)

---

## Contrato de aceite

N.A. (1 camada): só `sdd/bin`, skills, testes e textos do método; o repositório não tem `layers:` configurado.

---

## Acceptance Test Verification

| ID | Critério (EARS, verbatim do DEFINE) | Antes | Resultado | Evidência |
|----|-------------------------------------|-------|-----------|-----------|
| AT-013 | **When** a página traz o endereço do Supabase (dentro da lista) e a chave pública, e o banco imitado tem tabela com contagem > 0, função na lista da raiz, bucket público e cadastro aberto sem confirmação de e-mail, the system **shall** registrar A01, A03, A04 e A08 com a gravidade da ficha e sair 1; contagem recusada, função ausente da lista, bucket privado e cadastro fechado não geram achado | `evidence/F36_SEGURANCA_APP/AT-013.antes.log` | true | `evidence/F36_SEGURANCA_APP/AT-013.log` |
| AT-014 | **When** o script roda contra o Supabase local com 4 problemas plantados e 4 casos certos, the system **shall** achar exatamente os 4 problemas; a chave vem de `supabase status` em tempo de execução e só aparece mascarada; sem Docker ou sem o CLI, o teste pula dizendo por quê | `evidence/F36_SEGURANCA_APP/AT-014.antes.log` | true | `evidence/F36_SEGURANCA_APP/AT-014.log` · `evidence/F36_SEGURANCA_APP/SUPABASE_LOCAL-s2.log` |
| AT-015 | **If** o domínio do banco não está em `security.app_dominios`, **then** the system **shall** fazer 0 pedidos a ele, marcar as 4 sondas de achado (A01, A03, A04, A08-cadastro; o informativo A08-aberto não conta) "não conferido" com a linha exata para acrescentar e seguir com as sondas da S1 | `evidence/F36_SEGURANCA_APP/AT-015.antes.log` | true | `evidence/F36_SEGURANCA_APP/AT-015.log` · `evidence/F36_SEGURANCA_APP/AT-015.sabotagem.log` |
| AT-016 | The system **shall** usar com o banco só GET e HEAD, nunca um caminho `/rpc/`, no máximo 10 pedidos ao banco e 30 no total, e mandar a chave pública só ao domínio do banco (o servidor imitado registra método, caminho, contagem e cabeçalhos) | `evidence/F36_SEGURANCA_APP/AT-016.antes.log` | true | `evidence/F36_SEGURANCA_APP/AT-016.log` · `evidence/F36_SEGURANCA_APP/AT-016.sabotagem.log` |
| AT-017 | **If** a lista da raiz responde fechada, **then** the system **shall** marcar A03 "não conferido", seguir A01 e A04 com os nomes do JS e dizer "cobertura parcial"; **If** uma tabela dá contagem 0, **then** não registra achado e diz "vazia ou protegida" | `evidence/F36_SEGURANCA_APP/AT-017.antes.log` | true | `evidence/F36_SEGURANCA_APP/AT-017.log` |
| AT-018 | **Where** o cadastro está aberto com confirmação de e-mail, ou, sem Supabase, a página aponta um formulário de cadastro com campo de senha, the system **shall** registrar um informativo do S08, sem mudar a saída | `evidence/F36_SEGURANCA_APP/AT-018.antes.log` | true | `evidence/F36_SEGURANCA_APP/AT-018.log` |
| AT-019 | **If** o script roda sem `--nomes`, **then** `APP_PUBLICADO.md` **shall** trazer só a contagem por ficha (nomes plantados como marcador não aparecem) e o terminal mostra os nomes; **Where** `--nomes` é passado, o arquivo traz os nomes; em todos os casos a chave aparece só com os 4 últimos caracteres no arquivo, no terminal e nos logs de sabotagem | `evidence/F36_SEGURANCA_APP/AT-019.antes.log` | true | `evidence/F36_SEGURANCA_APP/AT-019.log` · `evidence/F36_SEGURANCA_APP/AT-019.sabotagem.log` |
| AT-020 | **If** um JS servido traz uma chave de papel de serviço, **then** the system **shall** sair 2 (S11) sem usá-la em nenhum pedido | `evidence/F36_SEGURANCA_APP/AT-020.antes.log` | true | `evidence/F36_SEGURANCA_APP/AT-020.log` · `evidence/F36_SEGURANCA_APP/AT-020.sabotagem.log` |
| AT-021 | **Where** o DEFINE da frente tem gatilho `banco` ou `upload` (além de `rota-publica` e `login`), the release **shall** mandar os achados do banco como pendência da frente; sem esses gatilhos, eles ficam na linha informativa do site | `evidence/F36_SEGURANCA_APP/AT-021.antes.log` | true | `evidence/F36_SEGURANCA_APP/AT-021.log` |
| AT-022 | The system **shall continue to** dar, para página sem Supabase, a mesma saída e a mesma nota da S1, com os testes da S1 verdes; as 5 linhas novas de `## Sondas` (A01-tabela, A03-funcao, A04-bucket, A08-cadastro, A08-aberto) têm regra no script (sem uma das duas, sai 64); o passo 12 da `sdd-define` e o `web/MODO_WEB.md` citam a linha `(segurança) gatilhos:` | `evidence/F36_SEGURANCA_APP/AT-022.antes.log` | true | `evidence/F36_SEGURANCA_APP/AT-022.log` |
| AT-023 | **If** um nome de tabela, função ou bucket vindo da lista da raiz ou do JS traz `/`, `?`, `&`, `#`, `..` ou qualquer caractere fora de letra, número e `_`, **then** the system **shall** descartá-lo sem fazer pedido e contá-lo em "nomes recusados: N" (o servidor imitado planta `x?select=*` e `../rpc/f`, e nenhum pedido sai para eles) — S05 | `evidence/F36_SEGURANCA_APP/AT-023.antes.log` | true | `evidence/F36_SEGURANCA_APP/AT-023.log` · `evidence/F36_SEGURANCA_APP/AT-023.sabotagem.log` |
| AT-024 | **If** o script acha a chave pública ou uma chave de papel de serviço, **then** the system **shall** mostrar só os 4 últimos caracteres na saída do terminal, no `APP_PUBLICADO.md` e na linha que o `--ficha` entrega à release (as duas chaves, montadas em tempo de execução, são procuradas inteiras nos três lugares) — S10 | `evidence/F36_SEGURANCA_APP/AT-024.antes.log` | true | `evidence/F36_SEGURANCA_APP/AT-024.log` · `evidence/F36_SEGURANCA_APP/AT-024.sabotagem.log` |

Os testes da revisão do código reforçam os ATs; as provas de que falham no código anterior a cada rodada estão em
`evidence/F36_SEGURANCA_APP/REVISAO-CODIGO-S2-R1.antes.log` a `REVISAO-CODIGO-S2-R4.antes.log` e
`STORAGE-INSTAVEL.antes.log`.

---

## Veredito do avaliador

avaliador: N.A. (1 camada). No lugar dele, a revisão externa do DESIGN (D1 e D2) e do código (4 rodadas: revisor
`codex`, 2º revisor `claude`, auditor `openrouter:deepseek/deepseek-v4-flash`), as 6 sabotagens e a prova com um
Supabase de verdade.

---

## Advisor Ledger

`sdd/reviews/LEDGER_REVISAO_F36_SEGURANCA_APP.md`. A revisão do código cobriu também os consertos da rodada 4 e do
raio de impacto da S1 (`--base e94481c`).

| Rodada | Pasta | Achados | Aplicados | Rebatidos | Custo |
|---|---|---|---|---|---|
| D1 (DESIGN) | EXTERNAL_REVIEW_20261201-091402 (sem auditor: credencial ausente) | 6 | 5 | 1 | US$ 0,75 |
| D2 (DESIGN) | EXTERNAL_REVIEW_20261201-091722 | 4 | 4 | 0 | US$ 0,67 |
| 1 | EXTERNAL_REVIEW_20261201-092726 | 15 | 13 | 2 | US$ 1,18 |
| 2 | EXTERNAL_REVIEW_20261201-101644 | 11 | 9 | 2 | US$ 1,26 |
| 3 | EXTERNAL_REVIEW_20261201-103054 (auditor passou do teto) | 5 | 5 | 0 | US$ 1,30 |
| 4 | EXTERNAL_REVIEW_20261201-110510 (D4 "mais 1 rodada"; auditor passou do teto) | 6 | 6 | 0 | US$ 1,31 |

Depois da rodada 3, o teto de 3 rodadas: o Roberto decidiu por mais 1 (D4, 2026-12-01). Depois da 4ª, aceitou e
registrou (D4, 2026-12-01): os consertos dela têm teste que falha no código anterior, mas **não têm revisão externa**,
e o auditor não respondeu nas rodadas 3 e 4. A sonda de bucket com 3 respostas, achada depois pela prova local, também
não passou por revisão externa.

---

## Segurança

nenhum

---

## Final Status

Pronto para publicar, com o Verify Gate verde. 78 testes da F36 S2, a prova com Supabase local, 6 sabotagens e os
evals em 3 de 3. Os consertos da 4ª rodada da revisão e a sonda de bucket repetida ficam sem revisão externa
(decisão D4 registrada).

---

## Next Step

**Ready for:** `/sdd-release F36_SEGURANCA_APP`

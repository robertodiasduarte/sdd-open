# Ledger de release — `sdd/releases/{FEATURE}/{slice}_{versão-ou-data}.yaml`

O ledger é o **registro determinístico** do que foi publicado: vive no git, dentro do commit
atômico da release, um arquivo novo a cada release (append-only por construção — zero conflito
entre sessões paralelas). A ficha (`sdd/handoffs/HANDOFF_{F}.md`) é projeção narrativa disto;
se a ficha se perder, o ledger a reconstrói.

## Esquema

```yaml
feature_id: PAGAMENTO_PIX          # igual ao {F} dos artefatos e da ficha — nunca drifta
feature_codigo: F7.2               # a parte F<n>.<k> de `bash sdd/bin/roadmap.sh codigo {F}`; sem código (saída ≠ 0) ou sem o script, omitir
slice_id: s1                       # s1, s2, fix-1… (sem "s2 de s3": escopo muda)
versao: 1.4.0                      # se o projeto versiona; senão omitir
data: 2026-09-05
estado: shipado                    # shipado | parcial | pausa
veredito: PASS                     # PASS | CONCERNS | WAIVED (com o registro abaixo)
waived: null                       # ou: "classe=… · finding=… · motivo=… · por=… · data=…"
dod: "PIX aparece como opção no checkout e o webhook confirma em <10 s"
descricao: "Botão PIX no checkout + webhook de confirmação + reconciliação noturna"
deploy: no-op                      # no-op | real (o que subiu para produção)
trilha: completa                   # curta | completa — do sdd/bin/trilha.sh no pré-voo; ausente = completa
# aviso_investigacao: "AVISO: investigação: …"   # só na curta que toca o banco sem INVESTIGACAO_{F}.md (a linha do trilha.sh); opcional
review_externo: sdd/reports/reviews/EXTERNAL_REVIEW_20260905-101500 sha256=<64 hex> diversidade=vendor
                                   # a linha que `adversarial-review.sh --conferir` imprime, ou:
                                   # review_externo: dispensado — <motivo em uma frase>
revisao_design: concluída rodada=D2 design_sha256=<64 hex>
                                   # a linha que `sdd-fluxo.sh revisao-design <DEFINE>` imprime, ou:
                                   # revisao_design: dispensada — <motivo em uma frase>
avisos:                            # da Fase 0 que não abortaram — não podem evaporar
  - "teste de reconciliação vermelho pré-existente na baseline (waivable, não dispensado)"
```

O bloco `## Publicado` da ficha é a projeção deste arquivo: `python3 sdd/bin/ficha-publicado.py {F}` escreve uma
linha por ledger (data, slice, versão, estado, veredito, deploy, trilha e o SHA do commit que trouxe o ledger).

**Sem SHA dentro do arquivo**: o SHA é do próprio commit que contém o ledger (`git log --
sdd/releases/{F}/`).

## Por que não um `SHIPPED_{DATA}.md`

Já existem três camadas: o ledger (determinístico, git), a ficha (narrativa, git) e o
changelog (comunicação). Um quarto artefato narrativo é duplicação — foi exatamente o que
aposentou a fase "ship" separada no projeto de origem.

## `review_externo` (obrigatório)

Prova de que esta versão do código passou pela revisão adversarial (uma engine revisa, outra audita),
ou de que alguém decidiu publicar sem ela e disse por quê. `bash sdd/bin/adversarial-review.sh --ledger
<este arquivo>` confere a linha logo depois do commit atômico, na pasta da frente: ausente, malformada,
ou com um `sha256` que não é o do `META.txt` da revisão ⇒ a release aborta. A pasta da revisão é
ignorada pelo git: ela fica na máquina de quem publicou; o ledger guarda o caminho e o hash.

## `revisao_design` (obrigatório, F88)

Prova de que o DESIGN desta frente passou pela revisão por outro modelo quando ela era exigida
(`sdd-fluxo.sh review-design` 0 ou 64), ou de que alguém decidiu publicar sem ela e disse por quê.
`bash sdd/bin/sdd-fluxo.sh revisao-design sdd/features/DEFINE_{F}.md` imprime a linha, com um destes valores:

| Valor | Quando |
|---|---|
| `sem DESIGN` | a frente não tem `DESIGN_{F}.md` ao lado do DEFINE |
| `dispensável — <motivo>` | o `review-design` sai 1 (o motivo é o que ele imprime) |
| `concluída rodada=D<n> design_sha256=<hash>` | a última linha `concluída:` do ledger da revisão (`sdd/reviews/LEDGER_REVISAO_{F}.md`), sem HIGH aplicado ou sem veredito na rodada dela; vale de qualquer versão do DESIGN, e o comando imprime `⚠️ o DESIGN mudou depois da revisão (rodada D<n>)` quando o hash não é o do DESIGN de agora (o aviso vai para o bloco do OK) |
| `advisor-ledger` | sem conclusão, o `## Advisor Ledger` do DESIGN que o `seguir design` aceita (o modo web, os DESIGNs antigos e a revisão por sessão nova) |
| `dispensada — <motivo>` | escrito à mão, com o motivo da pessoa (3 caracteres ou mais), depois da pergunta D3 |

Revisão exigida sem nenhum desses registros ⇒ o comando sai 2. Com `--ledger <este arquivo>`, logo depois do commit
atômico, ele confere a linha: `dispensada — <motivo>` com motivo, ou o mesmo valor que ele imprimiria agora, sai 0;
linha ausente ou diferente sai 2, e a release aborta; arquivo ilegível sai 64. Ledger antigo sem a linha continua
válido: só a release nova a exige.

## Convenções

- `feature_id` em CAIXA_ALTA_COM_UNDERSCORE, o mesmo do DEFINE/DESIGN/BUILD_REPORT/HANDOFF.
- Um arquivo por release; nunca editar ledger antigo (o passado não muda).
- `feature_codigo` (F59 s2) sai da posição da feature na fila, sem a fatia (ela está em `slice_id`); fica de fora
  quando o `bash sdd/bin/roadmap.sh codigo` não sai 0, ou sem o script. Ledger antigo sem o campo continua válido. Se a
  fila for reordenada à mão, o `bash sdd/bin/roadmap.sh lint` avisa o código que descolou; o ledger não se edita.
- `estado: pausa` também é ledger: registra que a frente parou e por quê (`descricao`).

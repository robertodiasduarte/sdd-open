# GOVERNANÇA: F41_CUSTO_DA_FRENTE

| Feature | Data | Padrão do projeto | DEFINE |
|---|---|---|---|
| F41_CUSTO_DA_FRENTE (slice s3) | 2026-12-05 | uso = clientes também · multi_cnpj = não · IA grava sozinha = não · guarda = outro prazo — enquanto o repositório existir | /Users/robertoduarte/rdd-worktrees/sdd-open-f41-custo-da-frente/sdd/features/DEFINE_F41_CUSTO_DA_FRENTE.md |

Usando o padrão do projeto: uso = clientes também, multi_cnpj = não, IA grava sozinha = não, responsável técnico = Roberto Dias Duarte — sem CRC: o SDD Open não faz escrituração, guarda = outro prazo — enquanto o repositório existir: o histórico do git, as tags e os anexos das Releases são o registro do produto, públicos e permanentes.

**Gatilhos encontrados:** dinheiro / valor — custo em US$ (nominal e pago) regenerado, somado por fase, por modelo e na frente, e enviado no JSON do quadro (linhas 3-4, 22-28, 50-51, 57-61; AT-015, AT-018, AT-019, linhas 70, 73-74) · preço — os relatórios antigos recalculados com a tabela de `sdd/precos/` de hoje (linhas 23, 47; AT-013, linha 68) · dado pessoal, pelo sentido — quanto o aluno gastou sai no quadro publicado (linhas 31-32, 38-39, 86-88; AT-019, AT-020, linhas 74-75), e as marcas de fase (horário UTC de cada fase do trabalho de quem conduz a frente) passam a viver no git do repositório público (linha 49; AT-017, linha 72). Nenhum gatilho de lançamento contábil, nota fiscal, tributo ou folha.

**Cobertura:** 20 itens: 0 já cobertos · 2 lacunas · 14 N.A. · 4 na 2ª camada

## Lacunas

### G09 — Aritmética exata · severidade alta

**O que muda no app:** a seção nova `## Por fase` do `CUSTO_FRENTE_<ID>.md` passa a fechar por regra escrita — as linhas de fase somam o `**total**`, e as `↳ modelo` de cada fase somam a linha da fase, com o resíduo de arredondamento de cada relatório numa linha explícita — em vez de só copiar o total do `## Por modelo`.

**Por quê:** o AT-018 só exige que o `**total**` do `## Por fase` tenha "exatamente as células do `**total**` do `## Por modelo`"; um somador que copie o total de lá e escreva as fases como vierem passa nesse teste mesmo com as fases não somando o total. E elas não somam por construção: desde a s2, cada `CUSTO_<F>.md` arredonda cada fase uma vez e põe a diferença numa `↳ arredondamento` logo abaixo do `**total**` (a regra `residuo()` do `custo-feature.sh`, l.695-706), que não pertence a fase nenhuma; a lista de linhas do AT-018 (define, design, build, release, as outras, `sem fase`, `sem divisão por fase`, `revisão`, `sem modelo`) não diz para onde vão essas `↳ arredondamento` do total nem as `↳ arredondamento` de cada fase. Somadas as fases de N relatórios, a diferença cresce até 0,0001 por relatório e some em silêncio. O AT-015 agrava: a `revisão` copiada do relatório antigo é um valor já arredondado somado a fases recalculadas, e o resíduo dessa soma tem de aparecer, não ser absorvido. A Constraint "valores escritos somados sem novo arredondamento" (linha 144) está escrita, mas nenhum AT a prova pelo lado que falha. **Base legal:** o catálogo não aponta base legal para este item — o fundamento técnico vale por si.

**Requisito (EARS):** **If** as linhas de fase do `## Por fase` (com `sem fase`, `sem divisão por fase`, `revisão` e `sem modelo`) não somam o `**total**` escrito, ou as `↳ modelo` de uma fase não somam a linha da fase, pago ou nominal, **then** the system **shall** recusar fechar a diferença em silêncio: somar os valores escritos dos relatórios sem novo arredondamento, levar as `↳ arredondamento` de cada relatório para uma linha explícita de arredondamento (da fase ou do total, onde estavam), de modo que parcelas + resíduo = total, nunca tratar `n/d` ou `<0.000001` como zero, e nunca copiar o total do `## Por modelo` no lugar da soma.

**Como provar:** `prova_manual` adaptado: 1) monte 2 `CUSTO_<F>.md` fixture, no molde da s2, em que as fases arredondadas não somam o total e cada um tem uma `↳ arredondamento` sob o `**total**` (e um deles uma `↳ arredondamento` sob uma fase), e rode `custo-feature.sh --frente <ID>`: no `## Por fase`, a soma das linhas mais a linha de arredondamento é igual ao `**total**`, e as `↳ modelo` de cada fase mais a `↳ arredondamento` dela somam a linha da fase; 2) confira que esse `**total**` é igual ao do `## Por modelo` (o AT-018 de hoje); 3) ponha num deles uma `revisão` copiada pelo `--regenerar` (AT-015) e uma célula `<0.000001`: a soma continua fechando e nenhuma célula vira 0; 4) controle: relatórios cujas fases arredondam limpo fecham sem linha de arredondamento. Com o Verify Gate por comando do DEFINE (`unittest`, linha 124): o `prova_script` do catálogo para este item é SQL de leitura do catálogo do Postgres (`forma: catalogo`) e não se adapta — a feature não tem banco (linhas 113, 117). A prova por comando equivalente é um caso em `tests/test_f41_s3_custo_no_quadro.py` com os 4 cenários e a mesma inversão: só passa quando parcelas + resíduo = total nos cenários 1 e 3 **e** não há linha de arredondamento no 4; um mutante — escrever as fases somadas e copiar o `**total**` do `## Por modelo`, sem resíduo — tem de derrubar esse caso pelo nome.

**Decisão:** aplicada (Roberto, 2026-12-05)

### G10 — Importação idempotente · severidade alta

**O que muda no app:** rodar o `--regenerar` de novo sobre um relatório já regenerado, com as mesmas sessões, marcas e preços, devolve o mesmo relatório (salvo a linha da data): a `revisão` e as `Voltas do Verify Gate:` mantidas do relatório anterior entram uma vez só, e a linha `Mantido do relatório anterior: revisão.` não se repete.

**Por quê:** a Constraint "Idempotente: rodar `--regenerar` duas vezes dá o mesmo relatório, salvo a linha da data" (linha 145) está escrita, mas nenhum AT a exige com teste. O risco é concreto: na 2ª rodada, o "relatório anterior" do AT-015 já é o regenerado, cujo `**total**` já soma a `revisão` copiada; um Build que leia o total anterior e some a `revisão` de novo, ou que acrescente a linha `Mantido do relatório anterior` a cada rodada, passa em todos os ATs de hoje (todos rodam o `--regenerar` uma vez) e dobra a revisão na segunda. O SHOULD da linha 53 regenera os 18 relatórios antigos nesta s3, e o lote vai ser rodado mais de uma vez (conserto, rebase, nova marca recuperada); reprocessar a mesma entrada tem de deixar o mesmo resultado. **Base legal:** o catálogo não aponta base legal para este item — o fundamento técnico vale por si.

**Requisito (EARS):** **If** `custo-feature.sh <F> --regenerar --dir-sessoes <agente>=<pasta>` roda sobre um `CUSTO_<F>.md` que ele mesmo já regenerou, com as mesmas sessões, marcas e preços, **then** the system **shall** recusar acumular: gravar um relatório igual ao anterior salvo a linha "Gerado em", com a `revisão` (e as sub-linhas dela) e as `Voltas do Verify Gate:` contadas uma vez só no `**total**` e uma só linha `Mantido do relatório anterior: …`.

**Como provar:** `prova_manual` adaptado: 1) com um `CUSTO_<F>.md` antigo fixture que tem `revisão` com valor, sem `META.txt` e uma pasta de sessões fixture sem marca, rode `--regenerar`: sai a linha `sem divisão por fase` e `Mantido do relatório anterior: revisão.`; 2) anote o `**total**`; 3) rode o mesmo comando de novo: o arquivo só difere na linha da data, o `**total**` é o mesmo e há exatamente 1 linha `Mantido do relatório anterior`; 4) rode o `--frente <ID>` depois de cada rodada: o `CUSTO_FRENTE_<ID>.md` só difere na linha da data. Com o Verify Gate por comando do DEFINE (`unittest`, linha 124): o `prova_script` do catálogo para este item é SQL negativo sobre UNIQUE em tabela e não se adapta — a feature não tem banco (linhas 113, 117). A prova por comando equivalente é um caso em `tests/test_f41_s3_custo_no_quadro.py` com a mesma inversão: só passa quando, depois de 2 rodadas, os dois arquivos são iguais fora da linha da data **e** a contagem de `Mantido do relatório anterior` é exatamente 1; um mutante — somar a `revisão` copiada ao `**total**` lido do relatório anterior — tem de derrubar esse caso pelo nome.

**Decisão:** aplicada (Roberto, 2026-12-05)

## Já coberto

| Item | Onde no DEFINE (linha ou AT) |
|---|---|
| — | — |

## N.A.

| Item | Motivo |
|---|---|
| G01 — Lançamento que não se apaga | A feature não grava lançamento contábil; o `--regenerar` reescreve um relatório de custo versionado no git, cuja versão anterior fica no histórico, e sem dado novo o deixa intacto (AT-014). |
| G02 — Partidas dobradas no banco | Sem débito nem crédito contábil; a feature não tem banco (linha 117). |
| G03 — Fechamento de período | Sem competência nem lançamento a travar. |
| G04 — Trilha de auditoria do negócio | A feature não muda dado contábil; quem regenerou e quando fica no commit, e o que não se mediu de novo é dito no relatório (AT-015). |
| G05 — Log forense de segurança | Sem login nem leitura de dado de terceiro a registrar; o custo só sai do computador por decisão explícita do dono do projeto (`publicar_custo: sim`, AT-019), pelo comando de publicação que já existe (linha 113). |
| G06 — Prova de que o log não foi editado | Sem trilha de negócio própria a encadear; relatórios e, agora, marcas ficam no histórico do git (AT-017). |
| G07 — Segregação de funções | Sem lançamento nem aprovação contábil. |
| G08 — Documento-fonte imutável | Sem lançamento que aponte para documento de origem; a fonte das fases (as marcas) passa a ser versionada no git (AT-017). |
| G13 — Isolamento entre clientes | N.A. por porte: multi_cnpj = não. |
| G16 — Certificado digital e segredos | A feature não guarda nem lê segredo nem certificado: as marcas têm só horário, feature, fase e contadores; o envio usa o comando de publicação que já existe (linha 113). |
| G17 — IA sugere, humano confirma | N.A.: ia_grava_sozinha = não; nomes de modelo são dado contado, o script não chama modelo (LLM Prompts = false, linha 154). |
| G18 — Registro da decisão da IA | N.A.: sem IA que grave lançamento (ia_grava_sozinha = não). |
| G19 — Taxa de correção | N.A.: sem IA que grave lançamento (ia_grava_sozinha = não). |
| G20 — Responsabilidade técnica | N.A.: sem IA que grave lançamento (ia_grava_sozinha = não). |

## 2ª camada

| Item | Por que ficou para depois |
|---|---|
| G11 — Regra com vigência e memória de cálculo | Não obrigatório nesta feature. O `--regenerar` recalcula sessões antigas com a tabela de `sdd/precos/` de hoje (AT-013), e o relatório regenerado não grava qual preço, de que data, usou; se o preço mudou entre a sessão e a regeneração, o número muda sem rastro no próprio relatório. |
| G12 — Conciliação com totais de controle | Não obrigatório nesta feature. O total regenerado substitui o antigo sem linha que mostre a diferença entre os dois; só o diff do git a mostra. A `revisão` mantida (AT-015) e o `parcial` do JSON (AT-019) já são pendência explícita. |
| G14 — Retenção × proteção de dados | Não obrigatório nesta feature. As marcas de fase (horário UTC de cada fase do trabalho de quem conduz a frente) passam a ficar no git do repositório público, permanentes (AT-017), e o custo do aluno sai no quadro quando ele liga (AT-019); o aviso do AT-020 cobre a decisão do aluno, não a das marcas. |
| G15 — Backup com restauração testada | Não obrigatório nesta feature. A perda que motiva a s3 é de backup: o AT-017 põe as marcas no git, mas os `META.txt` da revisão (`sdd/reports/reviews/`) continuam fora dele e se perdem do mesmo jeito; o AT-015 contorna copiando a `revisão` do relatório antigo. |

## Riscos aceitos

| Item | Quem | Quando | Por quê |
|---|---|---|---|
| — | — | — | nenhum risco aceito: G09 e G10 aplicadas |

## Aplicado no DEFINE

- G09 → AT-018 reescrito: cada fase fecha com as `↳ modelo` dela mais o resíduo, as fases mais a linha `arredondamento` fecham com o `**total**`, e o `**total**` tem as células do `## Por modelo`.
- G10 → AT-023 novo: `--regenerar` rodado duas vezes dá o mesmo relatório, salvo a linha da data.

---

> A skill recomenda; o profissional decide e responde.
>
> No Build, o passo *Aplicar a migration* da `sdd-build` prova por leitura (`information_schema`,
> `pg_policies`, `pg_trigger`) que o SQL criou o que estes itens exigem: os itens com `prova pós-build = sim`
> no catálogo têm o que conferir no banco depois de aplicada a migration.

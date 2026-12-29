# BUILD REPORT: SDD_IRPF (F103 s1)

> A base `irpf-legislacao` ganha a conferência do que ainda pode mudar, o critério dos centavos e testes alinhados aos 12 critérios do
> DEFINE. Verify Gate verde em 2026-12-29, sobre 246 regras e 58 fichas; a s3 da F93 saiu na v2.75.0, e falta a release.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | SDD_IRPF |
| **Date** | 2026-12-28, com acréscimos em 2026-12-29 |
| **Author** | build-agent |
| **DEFINE** | [DEFINE_SDD_IRPF.md](../features/DEFINE_SDD_IRPF.md) (12 ATs) |
| **DESIGN** | [DESIGN_SDD_IRPF.md](../features/DESIGN_SDD_IRPF.md) (1.2) |
| **Status** | Complete |

---

## Summary

| Metric | Value |
|--------|-------|
| **Tasks Completed** | 10/10, mais 7 levas de consertos da revisão externa |
| **Files Created** | 2 novos e 13 alterados, sem contar documentos e evidência |
| **Build Time** | 1 dia (2026-12-28) |
| **Tests Passing** | suíte de 5140 testes, 1 falha conhecida (2026-12-28); 70 da F103 e 1.307 ligados às bases (2026-12-29) |
| **Agents Used** | 1, mais os revisores externos |

---

## Landmines lidas no build

| Superfície | LM-nnn | Veredito | Como / onde |
|------------|--------|----------|-------------|
| `unittest discover` sem teste sai 0 no Python 3.9 | LM-058 | ✔ tratado | o gate tem `test -f` e chama o `kb-frescor.py` direto |
| Leitor de link por regex | LM-062 | ✔ tratado | o script só exige um endereço `https://` na célula |
| Scanner da vitrine lê a pasta da skill | LM-078 | N.A. | nenhuma skill muda |

---

## Candidatos ao playbook

```text
<<<CANDIDATO_PLAYBOOK
secao: Reviews / harness
sup: `sabotagem.sh` `sdd/kb`
regra: a cópia do `sabotagem.sh` é a do `git archive`, que não leva `sdd/kb`: teste que lê a base falha nela sem a sabotagem e sai INCONCLUSIVO. **Do instead:** no `--cmd`, escolher com `-k` só os testes que não leem a base, e escrever isso no DESIGN.
evidencia: sdd/features/DESIGN_SDD_IRPF.md (revisão 1.1)
ficha: —
mordeu_antes: —
>>>
```

---

## Task Execution with Agent Attribution

| # | Task | Agent | Status | Duration | Notes |
|---|------|-------|--------|----------|-------|
| 1 | `tests/test_f103_kb_frescor.py` | (direct) | ✅ Complete | — | novo |
| 2 | `scripts/kb-frescor.py` | (direct) | ✅ Complete | — | novo |
| 3 | `tests/test_f103_irpf_base.py` | (direct) | ✅ Complete | — | alterado |
| 4 | `sdd/kb/irpf-legislacao/index.md` | (direct) | ✅ Complete | — | alterado |
| 5 | `sdd/kb/irpf-legislacao/rules/PAG-QUOTAS.md` | (direct) | ✅ Complete | — | alterado |
| 6 | `sdd/kb/irpf-legislacao/patterns/calcular-irrf-mensal.md` | (direct) | ✅ Complete | — | alterado |
| 7 | `sdd/kb/irpf-legislacao/fontes/CATALOGO.md` | (direct) | ✅ Complete | — | alterado |
| 8 | `sdd/kb/irpf-legislacao/fontes/registro-captura-2026-12-28.txt` | (direct) | ✅ Complete | — | alterado |
| 9 | `sdd/kb/irpf-legislacao/log.md` | (direct) | ✅ Complete | — | alterado |
| 10 | `MANIFEST.txt` | (direct) | ✅ Complete | — | alterado |

---

## Seleção de modo

| Item | Valor |
|---|---|
| Sinais | 10 arquivos acoplados: o teste, o script e a base mudam juntos |
| Recomendação | default: um autor só |
| Decisão do usuário | pipeline autônomo até a publicação (Roberto, 2026-12-28) |
| Refatorar | ligado; nada a refatorar além dos consertos da revisão |

revisão do DESIGN: dispensável (2 arquivo(s) novo(s), sem superfície de segurança no manifest)

---

## Drift detectado

| # | Onde | O que divergiu do DESIGN | Decisão | Ação |
|---|---|---|---|---|
| 1 | sabotagens | a cópia do pacote não leva `sdd/kb` | desvio aprovado [auto] | comandos com `-k` (DESIGN 1.1) |
| 2 | `alcance.json` | 10 regras cujo título nomeia dois rendimentos ficavam escondidas de quem marca só um | defeito, achado da revisão | 9 famílias novas e um teste que olha todas as regras |
| 3 | `DED-MENSAL-LISTA`, `ISEN-65-ANOS` | uma regra contradizia a outra sobre o simplificado mensal | defeito, achado da revisão | as duas acertadas, e a dúvida da lei no índice |
| 4 | centavos | a decisão de arredondar foi tomada antes de lidas a Lei 9.069/1995 e o manual do eSocial, que apontam para o corte | confirmado pelo Roberto em 2026-12-28, já com as duas fontes à vista | critério mantido, com a divergência escrita no índice |
| 5 | `TRAB-VERBAS-FORA`, `PAG-QUOTAS` | uma mandava deixar verba isenta fora da declaração; a outra dava zero quotas abaixo de R$ 50,00 | defeito, achado da revisão (rodada 4) | as duas acertadas, com teste |
| 6 | `DED-MENSAL-LISTA`, `NRES-PAIS-FAVORECIDO` e 9 páginas | uma esquecia o aposentado e o pensionista; a outra trazia 20% no lugar de 17%; as páginas omitiam a regra ou apontavam a errada | defeito, achado da revisão (rodada 6) e da releitura da base inteira | acertadas, com teste; os 17%, por decisão do Roberto |
| 7 | criptoativos até junho de 2026; Pronon e Pronas em 2026 | dois períodos sem regra, embora o DEFINE peça 2025 e 2026 completos | defeito, achado da revisão (rodada 7) e da busca por casos parecidos | 2 regras novas, com teste; decisão do Roberto |

---

## Files Created

| File | Lines | Agent | Verified | Notes |
| ---- | ----- | ----- | -------- | ----- |
| `tests/test_f103_kb_frescor.py` | 207 | (direct) | ✅ | novo |
| `scripts/kb-frescor.py` | 197 | (direct) | ✅ | novo |
| `tests/test_f103_irpf_base.py` | 575 | (direct) | ✅ | alterado |
| `sdd/kb/irpf-legislacao/index.md` | 131 | (direct) | ✅ | alterado |
| `sdd/kb/irpf-legislacao/rules/PAG-QUOTAS.md` | 26 | (direct) | ✅ | alterado |
| `sdd/kb/irpf-legislacao/patterns/calcular-irrf-mensal.md` | 41 | (direct) | ✅ | alterado |
| `sdd/kb/irpf-legislacao/fontes/CATALOGO.md` | 129 | (direct) | ✅ | alterado |
| `sdd/kb/irpf-legislacao/fontes/registro-captura-2026-12-28.txt` | 44 | (direct) | ✅ | alterado |
| `sdd/kb/irpf-legislacao/log.md` | 170 | (direct) | ✅ | alterado |
| `MANIFEST.txt` | 1179 | (direct) | ✅ | alterado |
| `sdd/kb/irpf-legislacao/alcance.json` | 333 | (direct) | ✅ | alterado, fora do manifest |
| `sdd/kb/irpf-legislacao/rules/DED-MENSAL-LISTA.md` | 26 | (direct) | ✅ | alterado, fora do manifest |
| `sdd/kb/irpf-legislacao/rules/ISEN-65-ANOS.md` | 26 | (direct) | ✅ | alterado, fora do manifest |
| `sdd/kb/irpf-legislacao/rules/TRAB-PLR.md` | 26 | (direct) | ✅ | alterado, fora do manifest |
| `sdd/kb/irpf-legislacao/rules/CLEAO-EXTERIOR.md` | 26 | (direct) | ✅ | alterado, fora do manifest |

---

## Verification Results

lint: slot vazio

### Testes

- Suíte completa, arquivo por arquivo: 173 arquivos, 5140 testes. Falhou 1, `test_python_resolver` (`Limpeza`), a falha já conhecida da proteção do
  `rm` dentro do Claude Code; o código dele não muda nesta fatia.
- Os 29 arquivos ligados às bases (1.101 testes) rodaram sobre o texto final, verdes. Os demais rodaram durante os consertos da
  revisão, que só mudaram a base, o `kb-frescor.py` e os 2 testes da F103. O CI roda tudo de novo na release.
- Em 2026-12-29, com a main da v2.76.0 e os consertos da rodada 6 e da releitura: os arquivos ligados às bases, 1.305 testes, nenhuma falha. O restante
  da suíte (4.073 testes) rodou sobre o commit 25b305d3, com 2 falhas: a já conhecida do `rm` e uma por tempo em `test_checar`, que passou sozinha.
- Depois da rodada 7, com as duas regras novas: os arquivos ligados às bases, 1.307 testes, nenhuma falha.
- `publish-gate` em modo `ci`, na cópia do pacote: verde. No modo da publicação, fica para a release.
- 2 sabotagens, as duas acusadas (`evidence/SDD_IRPF/AT-010.sabotagem.log` e `AT-012.sabotagem.log`).

---

## Qualidade (avisos)

> Só o código novo ou alterado desde `origin/main` (bfc1f09). Aviso: não reprova.

### Complexidade

- não medido: lizard ausente (não está no PATH) — para medir, instale com `python3 -m pip install lizard` e rode de novo

### Duplicação

- não medido: jscpd ausente (não está no PATH) — para medir, instale com `npm install -g jscpd` e rode de novo

---

## Advisor Ledger

**INV-005, formas que o `kb-frescor.py` lê** (cada linha tem teste em `tests/test_f103_kb_frescor.py`):

| Dado | Passa | Recusa |
|---|---|---|
| data da conferência | `2027-03-05` | data impossível, `05/03/2027`, `20270305`, traço, vazio, futura, além do prazo |
| pessoa | nome e sobrenome, inclusive parecido com marca (`Claudete Dias`, `Maria Pia`) | vazio, traço, `PENDENTE`, `A conferir`, `N/A`, `Equipe SDD`, nome de IA |
| fonte | endereço `https://` completo | vazio, texto sem endereço, `http://`, `https://` sozinho |
| resultado | `sem mudança`, `mudou: <o quê>` | vazio, traço, `ok`, `mudou`, `mudou:` sem texto, `sem mudanças relevantes` |
| entrada do log | `## [data] lint` com o assunto e a pessoa | outra data, outra operação, sem o assunto, sem a pessoa |
| `reconferir_em` da ficha | data de hoje ou futura, ou `null` | vencida, ilegível, sem valor, campo com outro nome |

**Ledger da revisão:** `sdd/reviews/LEDGER_REVISAO_SDD_IRPF.md`. 8 rodadas sobre o código (US$ 6,38 pagos; US$ 55,12 a preço de tabela, com a parte do `claude`, que sai da assinatura), 55 achados: 34 aplicados e 21 rebatidos
com evidência. O decisor saiu PRONTO nas rodadas 3, 4, 5 e 8. Revisor `openrouter:openai/gpt-6.1-sol`, 2º revisor e desempate `claude`, auditor
`openrouter:deepseek/deepseek-v4-flash`. As duas regras da rodada 7 foram lidas pela rodada 8, a da versão final.

---

## Segurança

nenhum

---

## Issues Encountered

| # | Issue | Resolution | Time Impact |
|---|-------|------------|-------------|
| 1 | `kb-frescor.py` sem o começo padrão dos scripts (saída no Windows) | acusado por `test_f16w2_saida`, corrigido | pequeno |
| 2 | as duas sabotagens saíram INCONCLUSIVO | testes escolhidos com `-k` | pequeno |

---

## Blockers (if any)

| Blocker | Required Action | Owner |
|---------|-----------------|-------|
| as 4 conferências, de 2026-12-29, valem até 2027-01-05 | publicar até lá ou refazê-las | Roberto |

---

## Contrato de aceite (C2) e avaliador de contexto fresco (C1)

**Camadas do manifest:** 1 (textos da base, com um script e testes)
**Contrato de aceite (passo 1.5 da `sdd-build`):** N.A. (1 camada)
avaliador: N.A. (1 camada)

---

## Acceptance Test Verification

O `Antes` roda os testes desta fatia na `origin/main`, que não tem a base. O AT-011 já estava verde nela: é o critério do que não pode mudar.

| ID | Critério (EARS, verbatim do DEFINE) | Antes | Resultado | Evidência |
|----|-------------------------------------|-------|-----------|-----------|
| AT-001 | **When** a suíte lê `sdd/kb/irpf-legislacao`, the system **shall** achar 246 regras cujos prefixos são exatamente os 21 fixados no Brainstorm, a base registrada no `_index.yaml` com `perfil: normativo`, e o `validate_kb.py` **shall** sair 0 | `evidence/SDD_IRPF/AT-001.antes.log` | true | `evidence/SDD_IRPF/AT-001.log` |
| AT-002 | Todo link relativo da base **shall** apontar para arquivo que existe, e toda tabela ou caso citado entre crases também | `evidence/SDD_IRPF/AT-002.antes.log` | true | `evidence/SDD_IRPF/AT-002.log` |
| AT-003 | **If** uma regra não casa com nenhuma família do `alcance.json`, um prefixo se repete, um valor sai das listas de residência ou de rendimentos, ou o motivo não cita trecho do título, **then** a conferência do alcance **shall** reprovar citando a regra ou a família (fixture negativa) | `evidence/SDD_IRPF/AT-003.antes.log` | true | `evidence/SDD_IRPF/AT-003.log` |
| AT-004 | **If** um arquivo da base contém caminho absoluto de máquina, o nome do repositório privado da plataforma ou CPF/CNPJ válido, **then** a conferência **shall** reprovar citando o arquivo (fixture negativa) | `evidence/SDD_IRPF/AT-004.antes.log` | true | `evidence/SDD_IRPF/AT-004.log` |
| AT-005 | O `index.md` e o `alcance.json` **shall** trazer a mesma data-base e `PENDENTE DE REVISÃO`, e o `log.md` **shall** não ter entrada `revisar` | `evidence/SDD_IRPF/AT-005.antes.log` | true | `evidence/SDD_IRPF/AT-005.log` |
| AT-006 | Toda regra do exercício 2026 **shall** ter vigência de 2025-01-01 a 2025-12-31 (o ano-calendário do rendimento), e o `index.md` **shall** listar a declaração do exercício 2027 como não coberta enquanto nenhuma regra a trouxer | `evidence/SDD_IRPF/AT-006.antes.log` | true | `evidence/SDD_IRPF/AT-006.log` |
| AT-007 | **When** os 13 casos oficiais e o exemplo do preço condicionado são calculados com as tabelas da base, the system **shall** chegar ao resultado publicado ou escrito na regra, ao centavo | `evidence/SDD_IRPF/AT-007.antes.log` | true | `evidence/SDD_IRPF/AT-007.log` |
| AT-008 | Toda regra com `conflito_com` **shall** aparecer em "Conflitos entre fontes" do índice, com o que a base adota | `evidence/SDD_IRPF/AT-008.antes.log` | true | `evidence/SDD_IRPF/AT-008.log` |
| AT-009 | **If** a fonte principal de uma regra é guia ou página da Receita, ou ato cuja ficha não diga que obriga a administração e está vigente, **then** a regra **shall** ter status `premissa` ou `nao-confirmado`; toda solução de consulta, decisão judicial e ato da PGFN do catálogo **shall** ter ficha classificada por pessoa, salvo a Solução de Divergência Cosit 9/2012 | `evidence/SDD_IRPF/AT-009.antes.log` | true | `evidence/SDD_IRPF/AT-009.log` |
| AT-010 | **If** a base vai ser publicada e algum assunto provisório listado no `index.md` (liminar dos lucros de 2025, MP das apostas, instrução da tributação mínima, instrução do exercício 2027) não tem registro próprio de conferência com data real, não futura e de até 7 dias, quem conferiu (pessoa), fonte consultada e resultado ("sem mudança" ou o que mudou), ou há ficha com `reconferir_em` vencido, **then** o gate **shall** reprovar citando o assunto e o que falta (fixtures de data fixa dos dois lados); cada conferência nova **shall** entrar também no fim do `log.md` | `evidence/SDD_IRPF/AT-010.antes.log` | true | `evidence/SDD_IRPF/AT-010.log` · `evidence/SDD_IRPF/AT-010.sabotagem.log` |
| AT-011 | The system **shall continue to** passar os testes das bases e dos revisores NBC e RTC sem mudança neles, e o funil dos dois **shall continue to** não listar regra de `irpf-legislacao` | `evidence/SDD_IRPF/AT-011.antes.log` | true | `evidence/SDD_IRPF/AT-011.log` |
| AT-012 | **If** a base não diz como o valor calculado vai ao centavo e em qual quota entra o centavo que sobra, com a fonte oficial lida ou, na falta dela, em "Pontos que as normas lidas não resolvem" do `index.md` com o critério adotado (arredondar o valor final do imposto, meio centavo para cima; sobra na primeira quota), **then** a conferência da base **shall** reprovar; **if** um caso é calculado em ponto flutuante ou com outro critério, **then** o teste **shall** reprovar (base de R$ 5.350,50 na tabela mensal desde mai./2025 ⇒ R$ 562,66, e não R$ 562,65; R$ 1.000,00 em 3 quotas ⇒ R$ 333,34 + 333,33 + 333,33) | `evidence/SDD_IRPF/AT-012.antes.log` | true | `evidence/SDD_IRPF/AT-012.log` · `evidence/SDD_IRPF/AT-012.sabotagem.log` |

**Verify Gate (`sdd/bin/verify-gate.sh <DEFINE>`):** exit 0 · `evidence/SDD_IRPF/GATE.log`, depois que o Roberto confirmou
as 4 conferências.

---

## Final Status

### Overall: ✅ COMPLETE

- [x] As 10 tarefas do manifest concluídas
- [x] Todo `true` com evidência lida
- [x] Revisão externa do código: PRONTO
- [x] Verify Gate verde, com as 4 conferências confirmadas pelo Roberto
- [x] s3 da F93 publicada (v2.75.0) e base passada pelo modo Pesquisar
- [ ] Publicação: revisão da versão final e `sdd-release`

---

## Next Step

Revisar a versão final e `sdd-release`, até 2027-01-05 ou com as 4 conferências refeitas.

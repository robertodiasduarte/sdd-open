# DESIGN: Grupos lentos de testes do Windows longe do teto de tempo (F105)

> As 9 classes mais lentas rodam em partes de até 2 testes, e as 16 fatias são montadas pelos segundos medidos das 57 classes
> que mais demoram; o resto da suíte conta como hoje, pelo número de testes.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | TETO_TESTES_WINDOWS |
| **Código** | F105.1 |
| **Date** | 2027-01-02 |
| **Author** | design-agent |
| **DEFINE** | [DEFINE_TETO_TESTES_WINDOWS.md](./DEFINE_TETO_TESTES_WINDOWS.md) |
| **Status** | Ready for Build |

---

## Architecture Overview

```text
tests/test_*.py
   │ unidades(): classe ──► partes de até GRUPO testes (8), ou o limite da classe em GRUPO_DA_CLASSE (2 nas 9 lentas)
   ▼
(parte, alvos, nº de testes)
   │ peso(): nº de testes × segundos por teste da classe (SEGUNDOS_DA_CLASSE; fora da lista, SEGUNDOS_COMUM)
   ▼
fatiar(): a mais pesada primeiro, na fatia mais leve (sem mudança)
   ▼
--fatia 1/16 … 16/16 ──► publish-gate.yml e release.yml (sem mudança)
   │ artefatos resumo.tsv + duração de cada fatia
   ▼
sdd/reports/evidence/TETO_TESTES_WINDOWS/DEPOIS/ ──► conferir.py windows
```

---

## Components

| Component | Purpose | Technology |
|-----------|---------|------------|
| `GRUPO_DA_CLASSE` | quantos testes cabem numa parte de cada classe lenta | dicionário no script |
| `SEGUNDOS_DA_CLASSE` e `peso()` | quanto cada parte deve demorar no Windows | dicionário e função no script |
| `conferir.py` | contagem de testes antes e depois, e julgamento da execução no Windows | Python 3.9, biblioteca padrão |

---

## Key Decisions

### Decision 1: Dividir e dar peso às classes lentas, em vez de só dividir

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2027-01-02 |

**Context:** `fatiar()` distribui pelo número de testes. Uma parte de 2 testes de 100 s pesa menos que uma de 8 testes de 1 s, e
toda divisão embaralha as 16 fatias.

**Premissas:**
- o log de cada parte marca todo comando de 10 s ou mais — origem: codigo `tests/apoio.py:332` · estado: conferida
- o custo de um teste é a soma dos comandos marcados mais uma parte igual do tempo que sobra — origem: dados, 12 execuções do publish-gate (e07254c2 a cc107a79) · estado: pendente; quem decide é a medição no Windows

**Choice:** partes de até 2 testes nas 9 classes e peso em segundos nas 57 classes cujo teste leva 30 s ou mais.

**Rationale:** simulação com a divisão real do script e os tempos das 12 execuções. "Suíte mudando" repete a conta 60 vezes com até
12 classes inventadas a mais, para ver se o resultado é sorte:

| Opção | Pior grupo | Pior fatia, suíte de hoje | Pior fatia, suíte mudando (mediana / pior) |
|---|---|---|---|
| como está | acima de 600 s | 42 min | 41 / 61 min |
| só dividir em 4 | 526 s | 36 min | 38 / 46 min |
| só dividir em 3 | 451 s | 42 min | 39 / 49 min |
| só dividir em 2 | 377 s | 34 min | 36 / 42 min |
| dividir em 2 e dar peso só às 8 classes acima de 400 s | 377 s | 32 min | 34 / 39 min |
| **dividir em 2 e dar peso às 57 classes de 30 s ou mais** | **341 s** | **29 min** | **29 / 30 min** |

Só dividir em 2 passa raspando na suíte de hoje e deixa de passar com alguns testes novos. Com o peso, a pior fatia das 12
execuções fica em 29 min, para um critério de 35. Tirando da tabela a execução que está sendo prevista, uma de cada vez, a pior
fatia fica em 31 min.

**Alternatives Rejected:**
1. Só dividir — o resultado das fatias é sorte (tabela acima)
2. Peso por teste, e não por classe — ganha menos de 1 min e pede uma lista de 200 a 400 testes
3. Gerar a lista sozinho, a partir da última execução — a divisão mudaria a cada execução, e a mesma entrada precisa dar as mesmas fatias

**Consequences:**
- a lista envelhece: classe lenta nova entra à mão, com o tempo do `resumo.tsv`
- 33 processos a mais na suíte inteira (1466 partes, eram 1433)

---

### Decision 2: O peso é tempo em segundos, pelo pior tempo medido

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2027-01-02 |

**Context:** o peso precisa de uma unidade que alguém consiga conferir e atualizar.

**Premissas:**
- fora da lista, um teste leva em média cerca de 2 s no Windows, pelo pior tempo — origem: dados, as mesmas 12 execuções · estado: conferida

**Choice:** segundos por teste: para cada teste, o pior das 12 execuções; para a classe, a média dos testes dela. Classe fora da
lista vale 3 s por teste. `unidades()` continua devolvendo o número de testes, e a tela continua mostrando esse número.

**Rationale:** o pior tempo é o que estoura o teto. Com 3 s para o teste comum, a previsão de execuções que a tabela não viu teve o
menor pior caso (31 min; com 2 s, 34; com 4 s, 33).

**Alternatives Rejected:**
1. Peso em "testes equivalentes" — ninguém confere esse número olhando um `resumo.tsv`
2. Mediana das execuções — dimensiona pelo dia bom

**Consequences:** o número não prevê o tempo da fatia, só compara uma parte com a outra.

---

### Decision 3: A conferência da evidência mora junto dela, fora do pacote

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2027-01-02 |

**Context:** a conferência lê o git e a evidência desta frente; não serve ao projeto do aluno.

**Premissas:**
- `sdd/**` fica fora do pacote, menos as pastas liberadas — origem: codigo `.gitattributes` · estado: conferida

**Choice:** `sdd/reports/evidence/TETO_TESTES_WINDOWS/conferir.py`, com os verbos `autoteste`, `contagem` e `windows`.

**Rationale:** não entra no `MANIFEST.txt` nem no tarball, e fica ao lado dos dados que julga.

**Alternatives Rejected:**
1. Script em `scripts/` — iria para o pacote uma conferência que só vale para esta frente

**Consequences:** quem mudar `tests/` depois da medição precisa medir de novo para o Verify Gate passar (AT-005).

---

## File Manifest

| # | File | Action | Purpose | Agent | Dependencies |
|---|------|--------|---------|-------|--------------|
| 1 | `scripts/testes-por-modulo.py` | Modify | partes de até 2 nas 9 classes, `SEGUNDOS_DA_CLASSE`, `SEGUNDOS_COMUM`, `peso()` e o uso dele no `main` | (general) | None |
| 2 | `tests/test_testes_por_modulo.py` | Modify | classe `ClassesLentas`: AT-003 e AT-007 | (general) | 1 |
| 3 | `sdd/reports/evidence/TETO_TESTES_WINDOWS/conferir.py` | Create | AT-001, AT-002, AT-004, AT-005 e AT-006 | (general) | 1 |

**Total Files:** 3

---

## Tarefas em palavras simples

| # | O que muda | Pronto quando |
|---|---|---|
| 1 | Os testes mais demorados rodam em partes menores, e o trabalho se divide melhor entre as 16 máquinas. | A lista de cada máquina sai igual toda vez, e nenhum teste fica de fora. |
| 2 | Um aviso automático protege a divisão nova. | Desfazer a divisão de uma das classes demoradas faz o teste reprovar e dizer qual é. |
| 3 | Uma conferência diz se a execução real no Windows ficou dentro do tempo combinado. | Ela aprova uma execução boa e recusa cada tipo de execução ruim, com o motivo. |

---

## Recuperação

N.A. — nada é gravado fora do repositório; desfazer é reverter o commit.

---

## Landmines aplicáveis

| Landmine (⛔) | Fonte | Veredito | Como / Por quê |
|---------------|-------|----------|----------------|
| gate que só confere texto | LM-001 | ✔ tratado | o teste monta a divisão de verdade; `conferir.py autoteste` tem um caso bom e um ruim por motivo |
| gate que roda numa cópia sem `.git` | LM-006 | ✔ tratado | o teste do pacote não usa git; quem usa é o `conferir.py`, que roda no repositório |
| número com 11 dígitos | LM-012 | ✔ tratado | a evidência cita o commit com 12 caracteres, nunca o id da execução |
| `subprocess` sem `encoding` no Windows | LM-014 | ✔ tratado | todo `subprocess` novo passa `encoding="utf-8", errors="replace"` |
| arquivo novo sem linha no MANIFEST | LM-037 | N.A. | nenhum arquivo novo entra no pacote |
| `os.name` em teste | LM-042 | ✔ tratado | o teste novo não pergunta a plataforma |
| CRLF em evidência do Windows | LM-048 | ✔ tratado | os `resumo.tsv` são normalizados para LF antes do commit, e a conferência lê os dois |
| teste rodado pelo nome parecido | LM-111 | ✔ tratado | a evidência por AT usa o id inteiro |
| `test_python_resolver` com a guarda de `rm` | LM-090 | N.A. | esse módulo não entra no Verify Gate |

---

## Contrato de aceite

N.A. (1 camada)

---

## Agent Assignment Rationale

N.A. — sem agente especialista; cada tarefa vai a um agente novo, pelo brief do drive.

---

## Code Patterns

**Padrão do código:** `scripts/testes-por-modulo.py:53` (`GRUPO_DA_CLASSE`, F87 s3) e `tests/test_f87_revisoes_automaticas.py:730`
(carregar o script pelo caminho e pedir `unidades()`).

### Pattern 1: tabelas e peso em `scripts/testes-por-modulo.py`

Troca o `GRUPO_DA_CLASSE` de hoje e o comentário dele. `SEGUNDOS_DA_CLASSE`, `SEGUNDOS_COMUM` e `peso()` vêm logo depois.

```python
# Classes cujos testes são lentos demais para partes de GRUPO: no Windows, cada uma já teve parte perto ou acima de 400 s,
# para um teto de 600 s (F87 s3 e F105). Com 2 testes por parte, a pior fica em cerca de 340 s. Só elas mudam, para não
# aumentar os processos do resto da suíte.
GRUPO_DA_CLASSE = {
    "test_claude_adapter.Projeto": 2,
    "test_f17c_gerador.ModoWeb": 2,
    "test_f17c_textos.ModoWebGerado": 2,
    "test_f22_upgrade.ComRegistro": 2,
    "test_f22_upgrade.SemRegistro": 2,
    "test_f51_assinatura.AT006_NaoConferida": 2,
    "test_gerar_starter.Gera": 2,
    "test_gerar_starter.SkillDeModo": 2,
    "test_sdd_open.Projeto": 2,
}
# Segundos por teste no Windows das classes lentas (30 s ou mais), pelo pior tempo de 12 execuções do publish-gate de
# 31/12/2026 a 02/01/2027 (F105). Serve só para repartir as fatias: pelo número de testes, as partes lentas caíam juntas e
# uma fatia chegou a 44 dos 45 min. Para atualizar: segundos ÷ testes da parte, no resumo.tsv dos artefatos.
SEGUNDOS_DA_CLASSE = {
    "test_alarme.TestCopiaGerada": 44,
    "test_apoio_ambiente.Ambiente": 70,
    "test_claude_adapter.Projeto": 52,
    "test_contexto_lint.Sabotagem": 35,
    "test_drive.SelfTest": 78,
    "test_f13_textos.Instalacao": 160,
    "test_f16w2_processos.Contagem": 46,
    "test_f17b_passo0.Gerador": 40,
    "test_f17c_gerador.ModoWeb": 75,
    "test_f17c_passo0.ExemploNoStarter": 70,
    "test_f17c_textos.ModoWebGerado": 54,
    "test_f17c_textos.UmJeitoSoDePasta": 64,
    "test_f19_textos.NoProjeto": 45,
    "test_f21_textos.NoProjeto": 51,
    "test_f22_upgrade.ComRegistro": 100,
    "test_f22_upgrade.SemRegistro": 74,
    "test_f22_versao.AvisoNoDoctor": 33,
    "test_f22_versao.HooksDeOutraWorktree": 40,
    "test_f22_versao.StarterSemOAviso": 66,
    "test_f26_marca_starter.Marca": 37,
    "test_f26_marca_starter.OpenSemMarca": 44,
    "test_f30_starter.AT008Starter": 66,
    "test_f30_textos_s2.AT015Starter": 66,
    "test_f30_textos_s3.AT022Starter": 70,
    "test_f33s2_roadmap_ligacao.AT008_Starter": 64,
    "test_f33s3_roadmap_quadro.AT006_Starter": 63,
    "test_f41_custo_da_frente.AT005SemRegressao": 262,
    "test_f51_assinatura.AT004_Conferida": 84,
    "test_f51_assinatura.AT005_Reprovada": 64,
    "test_f51_assinatura.AT006_NaoConferida": 96,
    "test_f55_assinatura_instalacao.AT001_InstalarPelosDocumentos": 66,
    "test_f55_assinatura_instalacao.AT002_AtualizarPelosDocumentos": 35,
    "test_f55_assinatura_instalacao.AT005_InitConfere": 102,
    "test_f55_assinatura_instalacao.AT006_Reprova": 47,
    "test_f55_assinatura_instalacao.AT007_NaoConferida": 38,
    "test_f55_assinatura_instalacao.AT008_VeioDaMainComArquivosIguais": 159,
    "test_f55_assinatura_instalacao.AT009_VeioDaMainComArquivosNaoPublicados": 58,
    "test_f55_assinatura_instalacao.AT011_NaoRegressao": 34,
    "test_f55_assinatura_verificar.AT001_LinhaGravadoNoRegistro": 39,
    "test_f55_assinatura_verificar.AT006_VerificarComDiferenca": 36,
    "test_f55_assinatura_verificar.AT008_VerificarReprovado": 34,
    "test_f60_chave_secreta.AT002Publicacao": 34,
    "test_f63_seguranca_plataforma.AT003GabaritoCloudflare": 43,
    "test_f63_seguranca_plataforma.AT004ComportamentosPortados": 44,
    "test_f73_upgrade_atrasado.PacoteAtrasado": 112,
    "test_f73_upgrade_atrasado.SaltoDaV2472": 120,
    "test_f87_motor_comum.Adaptadores": 66,
    "test_f88_s3_interfaces_recuperacao.AT007Gerado": 63,
    "test_gerar_starter.CaminhoDoIniciante": 64,
    "test_gerar_starter.Gera": 81,
    "test_gerar_starter.Lint": 56,
    "test_gerar_starter.SkillDeModo": 103,
    "test_gerar_starter.Trava": 65,
    "test_prompt_drift_scan.AutoTeste": 42,
    "test_sdd_open.Hooks": 37,
    "test_sdd_open.Projeto": 77,
    "test_testes_por_modulo.SuiteReal": 30,
}
SEGUNDOS_COMUM = 3   # por teste, na classe fora da lista: a média medida é cerca de 2; com 3 a previsão errou menos


def peso(unidade: str, testes: int) -> int:
    """Quanto a unidade deve demorar no Windows, em segundos. Uma parte pesa pela classe dela."""
    return testes * SEGUNDOS_DA_CLASSE.get(unidade.split("[", 1)[0], SEGUNDOS_COMUM)
```

No `main`, só a chamada do `fatiar` muda; `pesos` continua sendo o número de testes, que a tela mostra:

```python
        escolhidos = fatiar([(u, peso(u, pesos[u])) for u in nomes], n)[fatia - 1]
```

A ajuda do topo do arquivo diz hoje que as fatias saem do número de testes: atualize a linha de `--fatia` ("as fatias saem do
tempo esperado de cada unidade, sempre iguais") e a frase das partes ("mais de 12 testes" já estava errada: são mais de 8, ou o
limite da classe em `GRUPO_DA_CLASSE`).

### Pattern 2: `ClassesLentas` em `tests/test_testes_por_modulo.py`

Nomes de teste obrigatórios (a evidência por AT os cita):

| Teste | O que confere |
|---|---|
| `test_at003_classe_lenta_em_partes_de_ate_2` | na suíte real, cada uma das 9 classes, escritas por extenso no teste, sai em partes de até 2 testes; a mensagem diz a classe |
| `test_at003_classe_lenta_tem_tempo_medido` | cada uma das 9 está em `SEGUNDOS_DA_CLASSE`, acima de `SEGUNDOS_COMUM` |
| `test_at003_tabelas_so_citam_classe_que_existe` | todo nome das 2 tabelas é uma classe da suíte real |
| `test_at003_as_16_fatias_reais_pesam_parecido` | pelo comando (`--lista --fatia i/16`), a fatia mais pesada não passa de 1,10 vez a média (pelo número de testes, fica em cerca de 1,18 na suíte com esta classe, e era 1,35 antes dela) |
| `test_at007_peso_so_para_a_classe_da_lista` | `peso()` de classe da lista, de parte `[1de3]` e de classe fora dela |
| `test_at007_a_tela_mostra_testes_e_nao_peso` | numa pasta falsa com uma classe da lista, ela fica sozinha na fatia e a tela diz `1 teste(s)` |

A lista das 9 classes fica escrita no teste, e não lida do script: lida de lá, tirar uma classe da tabela tiraria a classe do
teste. Carregue o script e as unidades reais uma vez só, no `setUpClass`, com `testNamePatterns` em `None`, como na F87.

### Pattern 3: `conferir.py`

- `contagem`: extrai o commit 42a5967c inteiro com `git archive` numa pasta temporária e lê os ids com o unittest, um processo por
  árvore. Falha se some id; se há id novo fora de `test_testes_por_modulo` que também não está na main
  (`git merge-base HEAD origin/main`); se um teste aparece em duas partes ou em nenhuma; se as 16 fatias, pedidas 2 vezes ao script,
  não somam a suíte ou mudam de uma vez para a outra; se `.github/workflows/` mudou desde a base da main; ou se o job
  `testes-windows` de `publish-gate.yml` e de `release.yml` não tem 600, 45 e 16.
- `windows [PASTA]` (padrão `DEPOIS/`, ao lado): `COMMIT.txt` (12 caracteres), `fatias.tsv` (`fatia`, `conclusao`, `segundos`) e
  `fatia-01.tsv` a `fatia-16.tsv` (os `resumo.tsv`). Limites: 400 s por grupo e 2100 s por fatia, inclusive. Os grupos de cada
  fatia têm de ser os que `--lista --fatia i/16` dá agora. Mudança desde o commit medido: `git diff` contra a árvore de trabalho e
  arquivo novo ainda fora do git, nos 2 caminhos do AT-005.
- `autoteste`: 1 caso bom (nos limites exatos) e 1 ruim por motivo, cada um conferido pela frase do motivo; os de mudança depois do
  commit rodam num repositório temporário de verdade.
- Saída: uma linha `AT-00n ✅` ou `AT-00n ❌ <motivo>` por AT e `RESULTADO: VERDE` ou `RESULTADO: VERMELHO`; exit 0, 1 ou 64 (uso).
- Os processos que não dependem um do outro rodam ao mesmo tempo, até 4: a conferência inteira em menos de 1 min.

---

## Data Flow

```text
1. --fatia i/16 no Windows ──► resumo.tsv por fatia
2. a sessão que conduz baixa os 16, normaliza para LF e grava DEPOIS/ com o commit medido
3. conferir.py windows compara com a divisão de agora, com os limites e com o git
```

---

## Integration Points

| External System | Integration Type | Authentication |
|-----------------|-----------------|----------------|
| GitHub Actions (publish-gate) | leitura de artefatos e horários pela CLI `gh`, só pela sessão que conduz | a da própria CLI |

---

## Interfaces entre camadas

N.A. — 1 camada

---

## Testing Strategy

| Test Type | Scope | Files | Tools | Coverage Goal |
|-----------|-------|-------|-------|---------------|
| Unit | AT-003 e AT-007 | `tests/test_testes_por_modulo.py` | unittest | os 6 testes da tabela acima |
| Regressão | AT-002 | `tests/test_f87_revisoes_automaticas.py` (`Divisao`), `tests/test_testes_por_modulo.py` (`SuiteReal`) | unittest | os que já existem |
| Conferência | AT-001, AT-002, AT-005 e AT-006 | `conferir.py contagem` e `autoteste` | Python | 1 caso por motivo |
| Execução real | AT-004 | `conferir.py windows` | publish-gate no Windows | 16 fatias |

**Sabotagens:**

| AT | Arquivo | Trocar | Por | O que o teste deve acusar |
|---|---|---|---|---|
| `AT-003` | `scripts/testes-por-modulo.py` | `    "test_f22_upgrade.ComRegistro": 2,` | `` | a classe voltou a partes de mais de 2 testes |
| `AT-003` | `scripts/testes-por-modulo.py` | `fatiar([(u, peso(u, pesos[u])) for u in nomes], n)` | `fatiar([(u, pesos[u]) for u in nomes], n)` | uma fatia real pesa mais que 1,10 vez a média |

---

## Error Handling

| Error Type | Handling Strategy | Retry? |
|------------|-------------------|--------|
| classe da lista renomeada ou apagada | o teste `test_at003_tabelas_so_citam_classe_que_existe` reprova e diz o nome | No |
| evidência ausente ou incompleta | `conferir.py windows` sai 1 com o que falta | No |
| commit medido que não existe no clone | `conferir.py windows` sai 1 com esse motivo | No |

---

## Configuration

N.A. — nenhuma chave nova

---

## Segurança

1. **Onde mora cada segredo:** N.A. — nenhum segredo novo
2. **Quem vê e quem muda cada tabela (RLS):** N.A. — sem banco
3. **Credencial de cada agente ou integração:** N.A. — os scripts não acessam a rede
4. **Cabeçalhos e CORS do host:** N.A. — sem página
5. **Itens aplicados no Define:** nenhum

---

## Desempenho

N.A. — sem banco de dados

---

## Observability

N.A. — o `resumo.tsv` de cada fatia já existe

---

## Advisor Ledger

| # | Nota | Severidade | Veredito | Evidência |
|---|---|---|---|---|

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2027-01-02 | design-agent | Initial version |

---

## Next Step

**Ready for:** `/sdd-build sdd/features/DESIGN_TETO_TESTES_WINDOWS.md`

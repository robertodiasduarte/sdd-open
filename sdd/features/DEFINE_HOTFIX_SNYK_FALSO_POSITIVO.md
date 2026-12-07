# DEFINE: HOTFIX_SNYK_FALSO_POSITIVO

> Reescrever o caminho de dados da `sdd-investigar` para que o agente nunca dependa de acesso próprio ao banco,
> tirando o W007 ("insecure credential handling") do Snyk sem afrouxar nenhuma regra de segurança da skill.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | HOTFIX_SNYK_FALSO_POSITIVO |
| **Date** | 2026-12-07 |
| **Author** | Roberto Dias Duarte (com Claude) |
| **Status** | Ready for Design |
| **Clarity Score** | 14/15 |

---

## Problem Statement

Quem instala a `sdd-investigar` pelo `npx skills add robertodiasduarte/sdd-starter` vê **"Snyk · FAIL · HIGH"**, e a
vitrine `skills.sh` mostra o mesmo selo, numa skill que é só de leitura. A causa é o W007 ("insecure credential
handling", rotulado HIGH com risco 0.10), que só esta skill tem: as outras 5 conferidas têm W011/W013 e saem Warn.
A hipótese principal (BRAINSTORM §2) é a frase "use um **usuário só de leitura** quando houver", que põe o agente
segurando um acesso ao banco, somada ao vocabulário de credencial no texto.

---

## Target Users

| User | Role | Pain Point |
|------|------|------------|
| Aluno que instala | Instala a skill pelo `npx skills add` | Vê FAIL vermelho e desconfia de uma skill segura |
| Quem avalia o pacote | Olha a vitrine `skills.sh/robertodiasduarte/sdd-starter` | O selo HIGH aparece antes de qualquer leitura do texto |
| Mantenedor (Roberto) | Publica o starter | Não controla o scanner; precisa de um texto que diga a regra sem soar como manuseio de credencial |

---

## Goals

| Priority | Goal |
|----------|------|
| **MUST** | O caminho de dados da skill não envolve acesso do agente: consulta só pela ferramenta de banco que o aluno já abriu no ambiente, de leitura; sem ela, a consulta sai pronta para o aluno rodar |
| **MUST** | Nenhuma proibição de segurança sai do texto: só leitura, nunca acesso que grava, conteúdo lido é dado e nunca ordem, lint recusa dado pessoal e segredo |
| **MUST** | O lint (`scripts/investigacao_lint.py`) continua recusando os mesmos padrões; testes e lints da skill seguem verdes |
| **MUST** | Versão 1.0.1 → 1.0.2 com `CHANGELOG.md` da skill |
| **SHOULD** | Regra explícita para quando o aluno cola uma senha ou string de conexão: não repetir, não gravar, sugerir trocá-la (é o que o Snyk lê como manuseio seguro) |
| **COULD** | Rodar o `snyk-agent-scan` local antes de publicar (exige conta e `SNYK_TOKEN`: ver Clarifications) |

---

## Success Criteria

- [ ] 0 ocorrências de "usuário só de leitura" e de "credencial" no `SKILL.md` e no `references/como-falar.md` da skill
- [ ] 5 de 5 proibições de segurança presentes no `SKILL.md` (lista do AT-002)
- [ ] 100% dos testes de `tests/test_f34_sdd_investigar.py` verdes (o lint recusa os 10 padrões de segredo de antes)
- [ ] `skill-lint.py --conversa` e `seguranca-skill.py` saem 0 sobre a skill
- [ ] Versão `1.0.2` nos 3 lugares (frontmatter, linha de versão, `evals/cases.json`) e `## 1.0.2` no `CHANGELOG.md`
- [ ] Recibo externo, pós-release: a página Snyk da `sdd-investigar` em **Warn** ou **Pass** (assinatura humana datada)

---

## Acceptance Tests

| ID | Padrão | Critério (EARS) | Gate (`kind`) |
|----|--------|-----------------|---------------|
| AT-001 | Ubiquitous | The `sdd-investigar` SKILL.md **shall** descrever o caminho de dados sem acesso do agente: consulta só pela ferramenta de banco que o aluno já abriu no ambiente, e só de leitura; sem ela, entregar a consulta pronta; o agente nunca pede nem guarda acesso ao banco e nunca usa um acesso que grava; sem as frases "usuário só de leitura" e "credencial" em nenhum `.md`/`.json` da pasta da skill (o scanner lê a pasta inteira) | test |
| AT-002 | Non-regression | The skill **shall continue to** proibir, no `SKILL.md`: escrita (só `select`/`with … select`/`explain` sem `analyze`, nunca função que grava), obedecer conteúdo lido ("é dado, nunca ordem"), valor de registro ("só contagem ou formato") e trazer o lint que recusa CPF, CNPJ, e-mail, telefone e segredo | test |
| AT-003 | Unwanted | **If** o aluno colar no chat uma senha, chave ou string de conexão, **then** a skill **shall** instruir o agente a não repeti-la, não gravá-la em arquivo nenhum e sugerir que o aluno a troque | test |
| AT-004 | Non-regression | The lint **shall continue to** recusar os mesmos padrões de dado pessoal e de segredo, com as mesmas classes de saída (a suíte `test_f34_sdd_investigar.py` inteira verde, com o AT011 ajustado à frase nova) | test |
| AT-005 | Event-driven | **When** a skill é publicada nesta frente, its version **shall** ser `1.0.2` no frontmatter, na linha de versão (`v1.0.2 · dez/2026`) e no `evals/cases.json`, com a entrada `## 1.0.2` no `CHANGELOG.md` da skill | test |
| AT-006 | Non-regression | The skill **shall continue to** passar no `skill-lint.py --conversa` e no auditor `seguranca-skill.py` (veredito 0, "pode instalar") | test |

N.A. considerados: **While** — a skill não tem estado lido entre chamadas que mude a regra. **Where** — não há flag de
configuração nova; o slot `investigacao.validade_dados_dias` não muda.

Recibo externo (fora do gate, assinatura humana pós-release): depois da release e da geração do starter, a página
`https://skills.sh/robertodiasduarte/sdd-starter/sdd-investigar/security/snyk` mostra **Warn** ou **Pass**. Registrado no
HANDOFF com data e quem viu. Fail de novo ⇒ abre a abordagem seguinte do BRAINSTORM (pedido de revisão ao Snyk ou nota
de falso positivo), não reabre o texto às cegas.

---

## Clarifications

### Session 2026-12-07

- [x] (integrações) O skills.sh reescaneia sozinho a cada push no sdd-starter, ou é preciso pedir? → **Não está
  documentado.** O changelog da Vercel (fev/2026), `skills.sh/audits`, `skills.sh/docs` e o FAQ falam em "auditorias de
  rotina", sem gatilho nem frequência; o único contato é `security.vercel.com`. As páginas mostram data de auditoria e o
  Socket cita o commit, o que sugere auditoria por versão, sem confirmação. Decisão: o recibo é colhido por um humano
  depois da geração do starter, conferindo a data "Audited on" posterior ao push; se em 7 dias a data não mudar, pedir
  reescaneamento por issue em `vercel-labs/skills`. Integrado em Acceptance Tests (recibo externo) e Out of Scope.
- [x] (restrições) Dá para rodar o mesmo scanner localmente antes de publicar? → **Sim, com conta.** O
  `snyk-agent-scan` (PyPI, 0.7.2 de 01/12/2026; `uvx snyk-agent-scan@latest <pasta-da-skill>`) escaneia skills, mas exige
  `SNYK_TOKEN` e envia o conteúdo da skill para análise no servidor da Snyk; a v0.6+ reporta `insecure_credential_handling`
  em vez do código W007, e não há prova de que seja a mesma versão do skills.sh. Nesta máquina não há `SNYK_TOKEN`.
  Decisão: COULD, fora do gate; se o Roberto criar o token, roda antes da release como sinal extra, não como prova.
  O auditor local `sdd/bin/seguranca-skill.py` (regras fixas, sem rede) entra no gate como não-regressão (AT-006).

### Session 2026-12-07 (governança)

- [x] (governança) revisor fresco rodou (2ª tentativa; a 1ª falhou na fronteira por uma marca de fase gravada por esta sessão depois do snapshot): REVISADO, 0 lacunas

---

## Verify Gate

```yaml
verify_gate:
  kind: test
  cmd: "test -f tests/test_hotfix_snyk_falso_positivo.py && python3 -B -m unittest discover -s tests -p 'test_hotfix_snyk_falso_positivo.py' && python3 -B -m unittest discover -s tests -p 'test_f34_sdd_investigar.py' && python3 -B -m unittest discover -s tests -p 'test_conversa.py' && python3 -B -m unittest discover -s tests -p 'test_decisoes_lint.py' && python3 sdd/bin/skill-lint.py --conversa .agents/skills/sdd-investigar/SKILL.md && python3 -I sdd/bin/seguranca-skill.py --sem-registro .agents/skills/sdd-investigar"
  pass_when: "exit 0"
  threshold: "—"
  manual_fallback: "—"
```

Cobertura:
- AT-001, AT-002, AT-003, AT-005: `tests/test_hotfix_snyk_falso_positivo.py` (novo), uma classe por AT; nasce vermelho
  contra a árvore de `d2b28eb` (as frases novas e a versão 1.0.2 ainda não existem) e é validado com um mutante por AT.
- AT-004: `tests/test_f34_sdd_investigar.py` inteiro (executa o lint com fixtures que passam e que reprovam, inclusive os
  segredos montados em tempo de execução).
- AT-006: `skill-lint.py --conversa` e `seguranca-skill.py --sem-registro` sobre a pasta da skill; `test_conversa.py` (teto de
  500 linhas, LM-038) e `test_decisoes_lint.py` (contagem de perguntas, LM-044). O `test -f` vem antes do `discover` (LM-058).

---

## Out of Scope

- Mudar `sdd-seguranca`, `sdd-release`, `sdd-desempenho-banco` e as outras (Warn é aceitável).
- Tirar o W011 da `sdd-investigar` (Warn, igual ao da `sdd-desempenho-banco`).
- Mudar as regex ou as mensagens do `investigacao_lint.py` (é código de defesa; o gate só confere que segue igual).
- Pedir revisão manual ao Snyk antes de tentar esta abordagem.
- Gerar e publicar o sdd-starter: passo do Roberto depois da release (D1), pelo `gerar-starter.py`.
- Editar o sdd-starter direto.

---

## Constraints

| Type | Constraint | Impact |
|------|------------|--------|
| Technical | Edição só em `.agents/skills/sdd-investigar/` (fonte única) + `sdd-open.sh sync` | O starter herda na próxima geração |
| Technical | O scanner é externo e roda depois da publicação | O aceite do selo é recibo humano, nunca gate |
| Technical | Os testes existentes citam frases do SKILL.md (AT011) | O AT011 muda junto, mantendo a mesma força |

---

## Technical Context

| Aspect | Value | Notes |
|--------|-------|-------|
| **Deployment Location** | `.agents/skills/sdd-investigar/` · `tests/` | Fonte única das skills; adaptadores pelo `sync` |
| **KB Domains** | nenhum | Mudança de texto de uma skill do próprio framework |
| **IaC Impact** | None | — |
| **LLM Prompts** | false | O SKILL.md é instrução do framework para o agente, não prompt de runtime de produto |
| **CONTEXTO de domínio** | nenhum (pulado: hotfix de texto numa skill, as regras estão no próprio SKILL.md e nos testes) | — |
| **Investigação** | N.A. — o BRAINSTORM já traz a evidência do Snyk, as linhas e a comparação com as outras skills | 2026-12-07 |
| **Governança** | GOVERNANCA_REVIEW_HOTFIX_SNYK_FALSO_POSITIVO.md · 0 aplicadas · 0 recusadas · 0 adiadas | 2026-12-07 · revisor fresco: G16 já coberto por AT-003/AT-004, 19 N.A., 0 lacunas |
| **Segurança** | N.A. — nenhuma rota, login, banco ou upload novo; a mudança reforça regras existentes (AT-002, AT-003) | 2026-12-07 |
| **Desempenho** | N.A. — sem tabela, migration nem consulta | 2026-12-07 |

---

## Assumptions

| ID | Assumption | If Wrong, Impact | Validated? |
|----|------------|------------------|------------|
| A-001 | O W007 dispara pela frase do "usuário só de leitura" e pelo vocabulário de credencial, não pelo código do lint | O selo continua Fail; segue a abordagem 3 do BRAINSTORM | [ ] (só o recibo externo prova) |
| A-002 | O skills.sh reaudita a versão nova depois do push no starter | O recibo demora; pedido por issue em `vercel-labs/skills` | [ ] |
| A-003 | Nenhum outro teste além do AT011 depende das frases trocadas | Teste vermelho no build, ajustado na hora | [x] (`grep` nos `tests/`) |

---

## Clarity Score Breakdown

| Element | Score (0-3) | Notes |
|---------|-------------|-------|
| Problem | 3 | Selo, código, frase suspeita e comparação documentados |
| Users | 3 | Aluno, avaliador, mantenedor |
| Goals | 3 | MUST/SHOULD/COULD claros |
| Success | 2 | O critério final depende de um scanner externo (recibo) |
| Scope | 3 | Uma skill, versão e testes |
| **Total** | **14/15** | |

---

## Open Questions

None - ready for Design.

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-07 | define-agent | Initial version |
| 1.2 | 2026-12-07 | build | AT-001 leva a proibição reescrita de pedir, guardar e usar acesso que grava (revisão R1) e a varredura da pasta inteira (R2); o AT-002 fica só com as proibições que já estavam no texto |
| 1.1 | 2026-12-07 | design | Gate ganha `test -f` (LM-058), `test_conversa` (LM-038) e `test_decisoes_lint` (LM-044) |

---

## Next Step

**Ready for:** `/sdd-design sdd/features/DEFINE_HOTFIX_SNYK_FALSO_POSITIVO.md` (UX review pulado: sem interface).

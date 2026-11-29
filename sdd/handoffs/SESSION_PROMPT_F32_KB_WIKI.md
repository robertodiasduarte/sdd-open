# Prompt de abertura — F32 KB Wiki (sdd-kb 2.2.5 → 2.3.0)

> Cole o bloco abaixo na primeira mensagem da sessão aberta **dentro** de
> `/Users/robertoduarte/rdd-worktrees/sdd-open-f32-kb-wiki` (branch `feat/f32-kb-wiki`, nascida de
> `origin/main` = `1ec42b5`, v2.29.1).

---

Frente **F32 KB Wiki** do sdd-open: levar a skill `sdd-kb` da 2.2.5 para a 2.3.0 com o **ciclo de manutenção**
do gist "LLM Wiki" do Karpathy (https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f), sem adotar
o modelo de autoria dele ("o LLM escreve tudo"). A responsabilidade pelo conteúdo continua sendo do profissional.

**Estado:** só documentado, em 28/11. Nada implementado. Dois arquivos **não commitados** nesta worktree:

1. `sdd/features/ESCOPO_KB_WIKI.md` — **o escopo desta frente.** Lacunas medidas, tabela adota/não adota,
   mudanças M1–M6 (M1 `log.md` · M2 Ingerir com plano de impacto · M3 Arquivar resposta · M4 lint de órfão,
   link quebrado e log · M5 Revisar a base (semântico, só lista) · M6 revisão por arquivo), manifest de
   arquivos, ATs de rascunho AT-001 a AT-010 e riscos.
2. `sdd/features/PLANO_DOC_FEATURES_SDD.md` — **não é desta frente.** É o plano da frente seguinte
   (documentação por área das features do SDD, Opção A + A+ com piloto "Faixas"). Está aqui só para não se
   perder. Não implementar nada dele agora. Quando a F32 publicar, ele abre a própria frente: as fases F1, F3
   e F4 no repositório privado (por worktree em `~/rdd-worktrees/`) e as fases F2 e F5 no sdd-open.
   Decidir na release da F32 se ele entra no PR desta frente como documento ou vai para a frente nova.

**Fatos medidos que o escopo usa (não remedir sem motivo):**
- O check de órfão **exclui `rules/`**: na base real normativa do projeto privado,
  as regras não têm link a partir do `index.md`. Elas são alcançadas pelo ID no `RULE_MAP.md`.
  Na base real geral, todos os arquivos são alcançáveis. As duas têm 0 link quebrado.
  Elas são a prova de compatibilidade do AT-008 (rodar o `validate_kb.py` novo nelas antes de publicar, só leitura).
- `gate.sh` hoje: 4 casos aceitos e 12 rejeitados. O escopo propõe 16 rejeitados e 1 aceito novo (`rules/` sem link).
- Testes do pacote: `tests/test_sdd_kb.py`, `tests/test_sdd_kb_normativo.py`, `tests/test_kb_dominios.py`.
  CI: `python3 -B -m unittest discover -s tests -p 'test_*.py'` (`.github/workflows/publish-gate.yml`).

**Comece assim:**
1. Leia `## Sempre` de `sdd/playbook.md` e o `ESCOPO_KB_WIKI.md` inteiro.
2. Registre a linha **F32 KB Wiki** (🔨) em *Estado das frentes* de `sdd/features/PLANO_F4_F15_CONSOLIDADO.md`
   (é a fonte única das frentes; F31 é a última).
3. Rode a `sdd-brainstorm` para fechar as 4 decisões em aberto da §6 do escopo, uma por vez:
   (1) `fontes/` no perfil geral? (2) gatilho do modo Revisar (90 dias ou por perfil)? (3) órfão `FAIL` ou
   `WARN` na 1ª versão? (4) chegada ao starter pela geração a partir da tag (F17), sem remendo à mão.
4. Depois: `sdd-define` (os ATs da §5 são o rascunho; AT-010 é cenário de conversa) → `sdd-design` →
   `sdd-build` → `sdd-release`, tudo nesta worktree.

**Regras que mordem aqui:**
- A fonte é `.agents/skills/sdd-kb/`. As cópias em `.claude/skills/` e as outras são geradas
  (`sdd-open.sh sync`). Ler moldes e exemplos sempre de `.agents/skills/`.
- Bases que já existem sem `log.md` têm de continuar passando (o log ausente gera só `WARN`).
- Não tocar no repositório privado a não ser para ler as duas bases reais. É o espelho, só leitura.

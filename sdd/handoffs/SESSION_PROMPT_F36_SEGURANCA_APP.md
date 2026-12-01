# Prompt de retomada — F36 Conferência automática do app publicado

Cole numa sessão aberta **dentro** da worktree `~/rdd-worktrees/sdd-open-f36-seguranca-app`
(branch `f36-seguranca-app`, nascida de `origin/main` = `4239d6c`).

---

Estamos na F36 do SDD Open: tornar automático, mais fácil, didático e mais completo o modo **app publicado** da skill
`sdd-seguranca`. Hoje esse modo é 100% à mão, cobre 5 itens (S13, S14, S15, S08, S07) e a `sdd-release` grava em toda
ficha uma linha fixa `/sdd-seguranca app <URL>`, sem olhar o DEFINE.

1. Leia `sdd/features/ESCOPO_F36_SEGURANCA_APP.md` inteiro: problema, caso de origem anonimizado, a ferramenta-fonte das
   regras (seção 3), decisões tomadas (R1, R2) e abertas (D1–D12), fatias S1–S4 e critérios A1–A10.
2. Leia `.agents/skills/sdd-seguranca/SKILL.md`, `references/CATALOGO_SEGURANCA.md` (contrato de 13 linhas por ficha),
   `sdd/bin/seguranca-varredura.sh` (padrão de script a seguir) e `.agents/skills/sdd-release/references/seguranca.md`
   (o fecho com a linha fixa).
3. Rode a `sdd-brainstorm` sobre o escopo. Comece por **D2** (mudar a regra "a skill não abre a URL") e **D7** (onde
   moram as regras de sonda sem quebrar o contrato do catálogo); são as que mudam o desenho.
4. Já decidido, não reabrir: **R1** — as regras vão para Python no Open, sem chamar a ferramenta da plataforma privada.

**Repositório público:** do projeto privado só entram a forma dos achados e contagens. Nenhum nome, domínio, caminho
ou trecho de código privado. A ferramenta-fonte é consultada pelo autor na hora de portar e reescrita, não copiada.

**Antes do Build:** registrar a F36 no `sdd/ROADMAP.md` pela `roadmap-gravar.sh`, com OK.

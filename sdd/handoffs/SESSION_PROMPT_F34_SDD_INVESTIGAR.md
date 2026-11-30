# Prompt de abertura — F34 Investigação da frente (`sdd-investigar`)

> Cole o bloco abaixo na primeira mensagem da sessão aberta **dentro** de
> `~/rdd-worktrees/sdd-open-f34-sdd-investigar` (branch `f34-sdd-investigar`, nascida de `origin/main` = `3a831c2`,
> v2.32.0). Esta sessão roda brainstorm, define, design, build e release; nenhuma fase roda fora daqui.

---

Frente **F34 Investigação da frente** do sdd-open: uma etapa opcional **antes do Brainstorm**, análoga à KB e à
engenharia reversa, em que o agente investiga o **próprio sistema** (código e dados, só leitura) antes de alterar um
comportamento que já existe. O documento é **temporário**: vale só para a frente em que nasce e morre na release. Os
três objetivos do Roberto: **facilitar a vida do aluno**, **padronizar a investigação** e **não deixar o aluno esquecer
de investigar antes de alterar**.

**Estado:** só documentado, em 29/11. Nada implementado. Os documentos abaixo estão nesta pasta **sem commit**:

1. `sdd/features/ESCOPO_F34_SDD_INVESTIGAR.md`, **o escopo**: problema (1), caso de origem anonimizado com os 7
   achados e as 5 falhas da investigação sem método (2), o que o Open já tem, medido em `3a831c2` (3), decisões
   tomadas R1 a R5 (4), proposta (5), decisões em aberto D1 a D11 (6), rascunho de critérios A1 a A11 (7), riscos
   (8), fora do escopo (9) e o paralelo com a F33 (10).
2. Este prompt.

**Fatos medidos que o escopo usa (não remedir sem motivo):**
- Já existe o **cartógrafo** (`sdd-define` passo 1.5, `references/cartografo.md`, `sdd/bin/contexto-lint.sh`,
  `sdd/contexto/<slug>.md`). Ele mapeia as regras que o **código** de um domínio impõe, de forma permanente e dentro do
  Define. Não olha dados, variantes, contornos nem a pergunta da frente. A F34 **complementa**, não substitui: a
  pergunta 1 cita o mapa quando ele está válido.
- A `sdd-engenharia-reversa-saas` 1.2.2 é o molde: etapa antes do Brainstorm, classes de evidência, ID por achado,
  postura só de leitura. Mas é para SaaS de terceiros.
- A `copiar-docs.sh` da `sdd-new-session` só conhece BRAINSTORM, DEFINE, DESIGN e UX_REVIEW, e **copia**, não move.
- O `sdd-archive.py` não conhece `ENGENHARIA_REVERSA_` (lacuna já existente, D11) nem o prefixo novo.
- O Open ainda **não tem** `sdd/ROADMAP.md`: a fila da F33 S2 não foi adotada no próprio repositório (D10).
- A trilha curta (`sdd/bin/trilha.sh`, sem DEFINE) é justamente onde se altera sem investigar.

**Decisões já tomadas (Roberto, 29/11):** R1 temporário por frente; R2 os três objetivos; R3 frente própria, não
fatia da F33; R4 só as fases de papel correm em paralelo à F33; R5 a proposta da seção 5 é o ponto de partida.

> ⛔ **O BUILD DA F34 SÓ COMEÇA DEPOIS QUE A F33 TERMINAR** (decisão do Roberto, 29/11).
> - **Pode rodar agora:** `sdd-brainstorm`, `sdd-define`, `sdd-ux-review` e `sdd-design` (só documentos).
> - **Não pode rodar antes:** `sdd-build`, `sdd-drive` e `sdd-release`, nem nenhuma alteração em skill, script,
>   modelo ou teste desta frente.
> - **"A F33 terminou"** quer dizer:
>   1. a última fatia dela foi publicada pela `sdd-release`;
>   2. o papel de cada release dela (ledger, evidências, curadoria) está no `main` do GitHub;
>   3. a linha da F33 em *Estado das frentes* (ou na fila) está como encerrada.
> - **Como conferir:** `git log origin/main` e a ficha `sdd/handoffs/HANDOFF_F33_ROADMAP.md` na `main`.
> - **Se não estiver terminada:** pare depois do Design, escreva na ficha da F34 "aguardando o fim da F33" e não
>   comece o Build, nem a pedido do `sdd-drive` ou do encadeamento automático.
> - **Quando terminar:** antes do 1º passo do Build, rebaseie esta branch sobre o `origin/main` atualizado e confira
>   se o Design ainda vale para a `sdd-new-session` e a `sdd-release` que a F33 deixou. Se mudou, passe pela
>   `sdd-iterate` antes de codar.

**Comece assim:**
1. Commite os dois documentos num primeiro commit da branch (só documentos).
2. Leia `## Sempre` de `sdd/playbook.md`, o `ESCOPO_F34_SDD_INVESTIGAR.md` inteiro e, para o molde, o
   `PROTOCOLO_ENGENHARIA_REVERSA.md` e o `ENGENHARIA_REVERSA_TEMPLATE.md` da `sdd-engenharia-reversa-saas`, e o
   `references/cartografo.md` da `sdd-define`.
3. Registre a linha **F34 Investigação da frente** (🔨) em *Estado das frentes* de
   `sdd/features/PLANO_F4_F15_CONSOLIDADO.md`, na branch desta frente (regra da F26). Pela fila, só depois da D10.
4. Rode a `sdd-brainstorm` para fechar as decisões D1 a D11 da seção 6, **uma por vez**, começando pela **D1 (vai para
   o git?)**, pela **D2 (o DEFINE trava?)** e pela **D4 (onde nasce e como atravessa)**: as outras dependem delas.
   Confirme também as 7 perguntas (5.2) e as classes (5.3); cada uma que cair muda o desenho.
5. Depois: `sdd-define` (A1 a A11 são o rascunho dos ATs) → `sdd-design` → **⛔ pare e confira se a F33 terminou**
   → `sdd-build` → `sdd-release`, tudo nesta pasta. Fatias prováveis, a confirmar: **S1** o artefato (skill, molde, lint com validade e só leitura, cópia e
   arquivamento) e **S2** a ligação (linha do DEFINE e gate, ofertas no Brainstorm e no Define, pré-voo do Build,
   alerta na trilha curta, resumo de etapa, tabela de fases).

**Regras que mordem aqui:**
- **Repositório público.** Do projeto privado de origem, só a forma dos achados e contagens: nenhum nome de tabela,
  função, produto, caminho ou pessoa. O critério A11 roda no privado **só de leitura**, e só contagens voltam para cá.
- **Só leitura de verdade.** Nada de transação, fixture ou gate contra o banco de produção de ninguém. A investigação
  nunca escreve.
- **Dado pessoal nunca entra no documento:** só contagens. O lint procura CPF, e-mail e telefone.
- **Temporário de verdade:** nada da investigação vira documento permanente, exceto candidatos ao playbook ou ao
  `sdd/contexto`, pelo mecanismo que já existe.
- **Não virar cerimônia:** opcional, com gatilho, prazo curto e pulo a uma linha de distância, registrado.
- **Build só depois do fim da F33** (o aviso ⛔ acima). As duas mexem na `sdd-new-session` e na `sdd-release`;
  construir em cima de uma F33 ainda aberta obrigaria a refazer a F34 no rebase. Os IDs `LM-nnn` do playbook colidem
  entre sessões paralelas: a curadoria da F34 confere antes de gravar.
- A fonte das skills é `.agents/skills/`; as cópias em `.claude/skills/` e nos outros agentes são geradas
  (`sdd-open.sh sync`). A tabela de fases mora em `AGENTS.md.tmpl`. O starter recebe pela geração a partir da tag
  (F17), sem remendo à mão.
- Scripts em bash 3.2 mais python3 da biblioteca padrão, passando na suíte do Windows (F16W).
- Os documentos desta frente moram na `main` e ficam fora do pacote pelo `export-ignore` (F26).

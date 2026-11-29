# Prompt de abertura — F33 Roadmap (ordem de execução de frentes, features e fatias)

> Cole o bloco abaixo na primeira mensagem da sessão aberta **dentro** de
> `~/rdd-worktrees/sdd-open-f33-roadmap` (branch `feat/f33-roadmap`, nascida de `origin/main` = `1ec42b5`,
> v2.29.1). Esta sessão roda brainstorm, define, design, build e release; nenhuma fase roda fora daqui.

---

Frente **F33 Roadmap** do sdd-open: dar ao SDD Open o controle da ordem de execução **acima** de uma feature
(frentes, features e fatias), com três respostas por comando: "o que eu faço agora?", "o que está aberto e
esquecido?" e "o plano escrito ainda é verdade?". Hoje o Open controla bem o que acontece dentro de uma feature
(Verify Gate, ledger, ficha, `sdd-drive`) e nada acima dela.

**Estado:** só documentado, em 29/11. Nada implementado. Os documentos abaixo estão no 1º commit da branch
`feat/f33-roadmap` (`6700f94`), sem push. Arquivos desta worktree:

1. `sdd/features/ESCOPO_F33_ROADMAP.md` — **o escopo.** Problema, o que foi medido (seção 2), resumo da pesquisa
   (3), decisões tomadas e propostas (4), desenho (5), as 8 decisões em aberto (6), rascunho de critérios A1 a
   A11 (7), riscos (8) e fora do escopo (9). O **anexo A** é a frente seguinte (smoke com Playwright): não é desta.
2. `sdd/features/PESQUISA_F33_ROADMAP.md` — dez ferramentas lidas na fonte (Spec Kit, BMAD v6 e v7, OpenSpec,
   Kiro, Task Master, Beads, Backlog.md, GSD, Agent OS, Conductor, ccpm, Shape Up), com URL de cada afirmação.
3. `sdd/reports/evidence/F33_ROADMAP/prototipo-derivar.py` e `prototipo-derivar.open.txt` — protótipo descartável
   de medição e a saída dele no Open. Não é o `roadmap.sh`: não reaproveitar sem teste.

**Fatos medidos que o escopo usa (não remedir sem motivo):**
- A tabela *Estado das frentes* de `sdd/features/PLANO_F4_F15_CONSOLIDADO.md` (a fonte única das frentes, à mão)
  não tem linha para a F25 nem para a F32, não tem nenhuma linha de futuro, e diz "atualizado em 2026-11-19" com
  linhas de 25/11.
- Derivar tudo do disco não basta. No Open: 42 features, 11 com último ledger `shipado`, 3 `parcial`, 27 com
  documento e sem ledger (estão publicadas: o ledger só existe da F16W2 em diante). No projeto privado que usa o
  Open: 84 features, 26 com último ledger `parcial`, 36 de 49 worktrees sem feature que case pelo nome.
- A ligação frente › feature › fatia só existe nos nomes, em três formatos: id próprio de feature
  (`F23B2_MODELO_POR_PAPEL`), `slice_id` no ledger (`F30`: s1, s2, s3) e o mesmo `slice_id` em várias versões (s2
  da F30 em cinco ledgers). O ledger não tem campo de frente.
- O `Status` da ficha é texto livre (mais de dez grafias no privado); o único sinal de máquina é o `estado` do
  ledger (`shipado | parcial | pausa`).

**Decisões já tomadas (Roberto, 29/11):** o controle entra no Open como esta frente (R1) e vem antes do smoke com
Playwright (R2). Do smoke, já decidido para a frente seguinte: Playwright do Node como padrão, que o aluno pode
trocar.

**Comece assim:**
1. Leia `## Sempre` de `sdd/playbook.md`, o `ESCOPO_F33_ROADMAP.md` inteiro e a síntese do
   `PESQUISA_F33_ROADMAP.md`.
2. Registre a linha **F33 Roadmap** (🔨) em *Estado das frentes* de `sdd/features/PLANO_F4_F15_CONSOLIDADO.md`,
   na branch desta frente (regra da F26). Aproveite e registre que a F25 e a F32 estão sem linha: não as invente,
   diga no Brainstorm.
3. Rode a `sdd-brainstorm` para fechar as decisões D1 a D8 da seção 6 do escopo, **uma por vez**, começando pela
   **D1 (convenção de fatia)** e pela **D3 (quem escreve a fila, e onde)**: as outras dependem delas. Confirme
   também as propostas P1 a P12 da seção 4.2; cada uma que cair muda o desenho da seção 5.
4. Depois: `sdd-define` (os critérios A1 a A11 da seção 7 são o rascunho dos ATs; A11 roda no privado **só de
   leitura** e só contagens entram no repositório) → `sdd-design` → `sdd-build` → `sdd-release`, tudo nesta
   worktree. Duas fatias propostas: **S1** só leitura (molde da fila, `sdd/bin/roadmap.sh` com `estado`,
   `proximo` e `lint`, testes, docs EN e pt-BR, contrato) e **S2** ligação (skill `sdd-roadmap`, chamadas na
   `sdd-new-session`, `sdd-release`, `sdd-handoff` e `sdd-checar-ambiente`, geração para o starter, e a troca da
   tabela *Estado das frentes* pelo `sdd/ROADMAP.md` do próprio Open).

**Regras que mordem aqui:**
- **A fila não guarda status.** Qualquer campo de estado escrito à mão repete o problema da tabela de hoje. Fase,
  fatias publicadas e "em andamento" são derivados na hora (é a regra do `sdd/templates/fragments/RESUMO_ETAPA.md`).
- **Nenhuma atualização depende de instrução em prosa para o agente.** O que as skills fazem com a fila é chamada
  de script com exit code. É a queixa nº 1 das outras ferramentas (GSD #1627, BMAD #2043 e #2936).
- **Sem `sdd/ROADMAP.md`, nada muda** para quem usa o pacote: nenhum aviso, nenhuma pergunta, nenhuma parada.
- **Casar worktree com feature pelo nome não serve** (o protótipo errou 2 de 2 no Open). O Design precisa de um
  vínculo declarado.
- A fonte das skills é `.agents/skills/`; as cópias em `.claude/skills/` e nos outros agentes são geradas
  (`sdd-open.sh sync`). O starter recebe pela geração a partir da tag (F17), sem remendo à mão.
- Scripts em bash 3.2 mais python3 da biblioteca padrão, como o `sdd/bin/slot.sh`, e passando na suíte do Windows
  (F16W).
- Os documentos desta frente moram na `main` e ficam fora do pacote pelo `export-ignore` (F26). Arquivo novo do
  **pacote** (o `roadmap.sh`, o molde da fila, a skill) precisa das duas linhas no `.gitattributes` e de entrada no
  `MANIFEST.txt`, senão reprova no G3 do publish-gate.
- O repositório é **público**. Do projeto privado entram só contagens: nenhum nome de feature, caminho, aluno ou
  domínio de lá. Confira com o publish-gate **sobre o pacote**, como o CI faz:
  `P="$(bash scripts/montar-pacote.sh)" && PUBLISH_GATE_MODE=ci bash scripts/publish-gate.sh "$P"`.
  Rodado direto na pasta da frente, ele reprova até a `main` limpa, por causa dos documentos de outras frentes.
- A F32 está com o PR #49 aberto (v2.30.0). Se ela publicar antes, rebaseie e use o próximo número de versão;
  confira a versão com `git ls-remote --tags origin` antes de escolher.

# INSUMO — F63 Segurança da plataforma (Vercel e Cloudflare) dentro do SDD Open

> Aberta em 13/12/2026. É a fatia **S4** da frente VERCEL_CLOUDFLARE_SECURITY do projeto RDD, agora executada no
> SDD Open. Ponto de partida para `/sdd-brainstorm` (ou `/sdd-define`, se o Brainstorm for dispensado).

## Decisão que abre a frente

**D-1 (Roberto, 13/12/2026):** a skill `seguranca-plataforma` passa a fazer parte do SDD Open. Ela deixa de ser só um
artefato da Biblioteca da RDD. Essa decisão **substitui** a de 13/12, que mantinha a skill fora do núcleo e levava
ao SDD Open só os avisos da S4.

## O que já existe (fonte)

- Skill publicada na RDD em `skills-aluno/seguranca-plataforma/` do repositório `wordpressrdd`: S1 (Vercel,
  `83f4957b5`) e S3 (Cloudflare, `1e9c69133`). Ela tem 19 arquivos fora de `tests/`, 165 testes (`node --test`),
  catálogos `catalogo-vercel.json` e `catalogo-cloudflare.json`, CLI só de leitura com lista fechada e nota 0–10 por
  plataforma.
- Documentos: `sdd/archive/VERCEL_CLOUDFLARE_SECURITY/` (S1) e `.../s3/` (S3), ficha
  `sdd/handoffs/HANDOFF_VERCEL_CLOUDFLARE_SECURITY.md` e insumo `sdd/features/INSUMO_VERCEL_CLOUDFLARE_SECURITY.md`,
  todos no repositório da RDD.
- O que a S4 entregava no plano antigo: avisos no fim da `sdd-release` e na `sdd-seguranca`, cobrindo as duas
  plataformas. O gatilho da S6 (Ronda) na `sdd-new-session` ia junto.

## Restrições que já se sabe

1. **O repositório do SDD Open é público.** As fixtures da S3 (`tests/fixtures/cloudflare/robertodiasduarte/`) são
   a configuração real da zona da RDD, sem IP, sem e-mail e sem token, mas ainda com nomes DNS, regras e
   expressões. Elas **não** podem vir para cá. O SDD Open precisa de fixtures sintéticas, com um gabarito próprio.
2. A regra do repositório vale: skill nova nasce em `.agents/skills/` e as cópias são geradas por `sdd-open.sh sync`.
3. Pacote com limite de arquivos e assinatura das skills (F51/F54), e lista do pacote conferida (F58).
4. Ajuste que nasce no Open e depois chega à RDD por atualização do pacote (memória
   `feedback_ajuste_em_skill_do_starter_vai_para_o_open`). A cópia em `skills-aluno/` da RDD vira derivada ou sai.

## Perguntas para o Brainstorm

1. Qual o nome dentro do Open: `sdd-seguranca-plataforma` (fase própria) ou um modo da `sdd-seguranca`?
2. Onde a skill entra no fluxo: publicação (`sdd-release`), `sdd-checar-ambiente`, `sdd-new-session` (Ronda, S6),
   ou só sob demanda?
3. O que acontece com a cópia da RDD em `skills-aluno/` e com o envio à Biblioteca?
4. O gabarito sintético: que zona e que time fictícios, com qual nota calculada à mão?
5. Como fica a ordem das fatias (S6 Ronda e S7 Contas e chaves) agora que a S4 vem para o Open?

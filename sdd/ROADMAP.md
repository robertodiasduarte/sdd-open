# Roadmap do SDD Open

> A ordem das frentes. Posição = ordem; o estado não se escreve: `bash sdd/bin/roadmap.sh estado` o mostra.
> A fila só muda por `bash sdd/bin/roadmap-gravar.sh` (skill sdd-roadmap), com OK antes do envio.

formato: 1
corte: v2.31.1

## F33 Roadmap
- features: F33_ROADMAP, F33S2_ROADMAP_LIGACAO, F33S3_ROADMAP_QUADRO
- branch: f33-s3-roadmap
- proxima: S3 (quadro, JSON, publicar, apetite; Anexo B do ESCOPO_F33_ROADMAP)
- por que: sem a fila, eu me perco na ordem das outras frentes
- decisao: encerrada 2026-11-30, Anexo B entregue: S1 v2.31.1, S2 v2.32.0, S3 v2.33.1

## F34 Investigação da frente
- depois de: F33
- features: F34_SDD_INVESTIGAR
- branch: f34-sdd-investigar
- por que: aberta em 29/11; só as fases de papel correm agora, o Build espera o fim da F33
- decisao: encerrada 2026-11-30, v2.34.0 publicada (13654df); veredito CONCERNS, A11 parcial: o contestador vai para a F37

## F35 Smoke com Playwright
- depois de: F33
- features: F35_SMOKE_PLAYWRIGHT
- por que: decisão R2 de 29/11, vem depois do roadmap (anexo A do ESCOPO_F33_ROADMAP)

## F23 Economia mensurável
- features: F23_ECONOMIA_MENSURAVEL, F23B2_MODELO_POR_PAPEL, F23B3_CADEIA_REVISAO
- proxima: Grupo A (A1 a A4)
- por que: em espera desde 17/11 ("talvez nem precise"); reavaliar antes de abrir

## F36 Conferência automática do app publicado
- features: F36_SEGURANCA_APP, F36S3_SEGURANCA_APP_CONSERTOS, F36S4_AUDITAR_SKILLS, F36S5_SEGURANCA_APP_DIDATICO, F36S6_SEGURANCA_APP_CONTINUO
- branch: f36-seguranca-app
- proxima: S3 (consertos: 8 defeitos do seguranca-app.sh da revisão de 01/12 e a revisão externa dispensada na v2.36.0) em andamento; depois S5 (didático: achado em 4 linhas do catálogo, verde enganoso, nota A a F, comparação com a rodada anterior, o que sobra à mão em passos); S4 (auditor de skills de terceiros) adiada sem data em 01/12, com o brainstorm parado na 2ª pergunta: riscos 1 a 4 (ler segredos, mandar dados para fora, comando perigoso, ordem escondida ao agente; permissão demais e mudança depois de instalada ficam de fora), auditor por script de regras fixas (nunca o agente julgando), quem roda ainda aberto (recomendado: o aluno antes de instalar e aviso leve da sdd-checar-ambiente para skill nova ou alterada); S6 (contínuo: rodada periódica do site, S07 ativo opcional, consultas a terceiros opcionais) pendente, sem data
- por que: escopo de 30/11: modo app publicado todo à mão e linha fixa como bug; a S1 independe da F35

## F37 Contestador da investigação
- features: F37_INVESTIGAR_CONTESTADOR
- depois de: F34
- por que: a A11 da F34 achou a pergunta 4 parcial (escritor indireto e contorno de gatilho por outro campo); contestador e busca pelo nome da coluna sozinho, provados num outro caso às cegas

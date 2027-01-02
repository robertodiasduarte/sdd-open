# Roadmap do SDD Open

> A ordem das frentes. Posição = ordem; o estado não se escreve: `bash sdd/bin/roadmap.sh estado` o mostra.
> A fila só muda por `bash sdd/bin/roadmap-gravar.sh` (skill sdd-roadmap), com OK antes do envio.

formato: 1
corte: v2.31.1

## F56 Testes do Mac dentro do tempo e documentos sem a suíte inteira
- features: CI_MAC_FATIADO
- proxima: /sdd-define, fechando antes as perguntas abertas da ficha
- por que: o job do Mac estoura os 75 min no publish-gate e ficou a 1m18s de travar a release da v2.46.1
- prioridade: alta
- esforco: girafa

## F62 Roadmap que não perde detalhe: fatia planejada, anexo e decisão datada
- features: ROADMAP_SEM_PERDA_DE_DETALHE
- por que: numa sessão de investigação intensa (13/12), o desenho de uma fatia ficou sem commit, a ordem das fatias foi escrita em 5 lugares e uma investigação teve de ser copiada à mão para 3 frentes
- prioridade: alta
- esforco: elefante
- branch: f62-roadmap-sem-perda-de-detalhe

## F73 Projeto atrasado chega à versão atual
- features: UPGRADE_PROJETO_ATRASADO
- branch: f73-upgrade-projeto-atrasado
- proxima: /sdd-brainstorm na worktree; depois sdd-drive até pronto para publicar
- por que: projeto instalado antes da v2.55 não tem o verbo decisao nem o aviso de versão; a RDD, na v2.47.2, é a prova
- apetite: 16 h
- prioridade: alta
- esforco: girafa

## F60 Chave secreta barrada no commit e antes de publicar
- features: CHAVE_SECRETA_NO_COMMIT
- por que: a sb_secret_ do Supabase passa pela S11 e pelo segredos.py sem aviso, e o alarme de commit não procura chave de API (investigação RDD INVESTIGACAO_SEGURANCA_AMEACAS_AGENTICAS, D-2, 13/12)
- prioridade: alta
- esforco: girafa
- proxima: /sdd-new-session e /sdd-define: commit, publicação e roteiro de troca de chave
- branch: f60-chave-secreta-barrada
- decisao: encerrada 2026-12-17, v2.60.0 publicada: commit e publicação recusam chave secreta, com roteiro de troca de chave; veredito CONCERNS, pendências em sdd/handoffs/HANDOFF_CHAVE_SECRETA_NO_COMMIT.md

## F98 Teste de Ctrl-C estável com a máquina carregada
- features: HOTFIX_F75_SINAL_SOB_CARGA
- proxima: /sdd-new-session e /sdd-define: provar a causa do sinal perdido antes de consertar
- por que: o teste de Ctrl-C da F75 falha com a máquina carregada; desde a F97 só a execução da tag publica, e uma queda dele deixa a versão sem Release até alguém repetir
- apetite: 6 h
- prioridade: alta
- esforco: formiga
- decisao: encerrada 2026-12-24, consertado no commit 9bb0e535 (main, publish-gate verde): o roda_pty repete o sinal se o script não terminar em 1 s; 0 de 90 travamentos sob carga, contra 28 antes

## F100 O deploy espera os testes? lê a condição do job que publica
- features: DEPLOY_ESPERA_LE_CONDICAO
- proxima: /sdd-new-session e /sdd-define a partir dos quatro casos medidos na ficha
- por que: o deploy-espera-testes.py diz sim para uma condição que publica com teste vermelho, e não para uma que exige o teste verde
- apetite: 8 h
- prioridade: média
- esforco: formiga

## F89 Gate da release que distingue cada resultado
- features: RELEASE_GATE
- proxima: /sdd-new-session e /sdd-define a partir do §7.1 do anexo plano-eval-v3
- por que: a release lê o gate com --strict e trata todo 64 como DEFINE antigo: gate quebrado publica com aviso
- apetite: 8 h
- prioridade: alta
- esforco: formiga

## F92 Lint da fila reconhece fatia com sufixo _sN
- features: LINT_FATIA_SUFIXO
- proxima: /sdd-define direto (conserto pequeno)
- por que: obrigatória por defeito: o lint acusa fatia _sN como feature sem frente e induz a ligá-la como feature, o que troca o código
- apetite: 4 h
- prioridade: alta
- esforco: formiga

## F68 Contas e chaves essenciais: MFA, recuperação e troca de chave
- features: CONTAS_E_CHAVES
- proxima: /sdd-brainstorm; antes da Ronda (F67), sem depender dela
- por que: contas e chaves são o risco mais concreto do app publicado (MFA, chave vazada); S7 da RDD, decisão do Roberto 13/12: vem depois da Ronda
- prioridade: alta
- esforco: girafa

## F61 Agente de código sem acesso aos segredos e .mcp.json conferido
- features: AGENTE_DO_ALUNO_SEGURO
- por que: ataques de 2026 (ARTEX, worms do npm, injeção em agentes) miram o agente de código; nada confere o .mcp.json do projeto, o acesso do agente ao .env nem a espera por versão nova de pacote (investigação RDD, D-4, 13/12)
- prioridade: alta
- esforco: girafa
- proxima: /sdd-brainstorm; parte mínima, antes da Ronda (F67) rodar sozinha

## F69 Isolamento entre usuários: um usuário não lê o dado de outro
- features: ISOLAMENTO_ENTRE_USUARIOS
- proxima: /sdd-new-session e /sdd-brainstorm
- por que: a falha que mais expõe dado de cliente e que nenhum scanner de fora vê; RLS ligada não prova isolamento (revisão independente de 14/12 da investigação de segurança da RDD)
- prioridade: alta
- esforco: girafa

## F70 Limites de gasto que bloqueiam: teto por usuário e operação cara desligável
- features: LIMITES_DE_GASTO
- proxima: /sdd-new-session e /sdd-brainstorm
- por que: um robô numa rota sem limite gera conta de IA, banco ou hospedagem em horas; alerta de cobrança avisa, não bloqueia (revisão independente de 14/12)
- prioridade: alta
- esforco: girafa

## F91 Sessão no navegador e script de terceiro na revisão de segurança
- features: SESSAO_NAVEGADOR_REVISAO_SEGURANCA
- proxima: /sdd-brainstorm com o anexo PROPOSTA; antes da Ronda (F67)
- por que: obrigatória por segurança: a revisão aprova o app que guarda a sessão no armazenamento do navegador e não confere script de outro site
- apetite: 24 h
- prioridade: alta
- esforco: girafa

## F96 sdd-seguranca enxerga o que a varredura Daybreak achou
- features: SDD_SEGURANCA_DAYBREAK
- proxima: /sdd-new-session e /sdd-define de P1 (ficha S25) com P2, P3 e P5; ver o anexo AVALIACAO_DAYBREAK
- por que: num projeto real, a skill não pegou com sinal útil nenhum dos 14 achados de um scanner externo
- apetite: 40 h
- prioridade: alta
- esforco: elefante

## F67 Ronda de segurança: a nota da plataforma ao abrir a frente
- features: RONDA_SEGURANCA
- depois de: F63
- proxima: revisão externa das regras da Cloudflare; /sdd-brainstorm depois das frentes de prevenção; começa chamada à mão
- por que: a F63 pôs a sdd-seguranca-plataforma no Open, mas só a pedido; a ronda mostra a nota ao abrir a frente (S6 da RDD, decisão do Roberto 13/12); começa pela revisão externa dos consertos da F63 não revisados de fora
- prioridade: alta
- esforco: girafa

## F71 Chave-isca: aviso quando alguém tenta usar uma chave roubada
- features: CHAVE_ISCA
- depois de: F67
- proxima: /sdd-brainstorm depois da Ronda (F67)
- por que: saiu da F68 (decisão do Roberto 14/12): revela vazamento que nenhuma conferência vê; pode esperar os controles preventivos
- prioridade: média
- esforco: girafa

## F72 Espera por versão nova de pacote, com exceção para correção urgente
- features: ESPERA_VERSAO_PACOTE
- depois de: F67
- proxima: /sdd-brainstorm depois da Ronda (F67)
- por que: saiu da F61 (decisão do Roberto 14/12): worms do npm de 2026 roubam chaves nas primeiras horas de uma versão envenenada
- prioridade: média
- esforco: formiga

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

## F42 Quadro publicado sem falha silenciosa
- features: F42_QUADRO_TOKEN_ARQUIVO
- por que: o quadro na plataforma ficou velho por várias releases sem aviso; o token no perfil do terminal falha e passa pela IA
- prioridade: alta
- esforco: girafa
- branch: f42-quadro-token-arquivo
- decisao: encerrada 2026-12-04, v2.41.0 publicada (d5a63a7): token do quadro num arquivo do usuário e envio sem falha silenciosa; veredito CONCERNS, revisão final dispensada pelo Roberto, pendências na ficha da frente

## F41 Custo da frente
- features: F41_CUSTO_DA_FRENTE
- por que: cada frente registra tokens, modelos e custo teórico; hoje o custo é só por feature e sai n/d sem preço dos modelos 5.5
- prioridade: média
- esforco: girafa
- proxima: s3: custo no quadro (regenerar relatórios antigos, fase e modelo no JSON)
- decisao: encerrada 2026-12-06, s1 a s4 publicadas (v2.43.0 a v2.44.1): custo por frente, por fase e por modelo, no quadro se o projeto ligar; o preço por faixa de tamanho do prompt fica para outra frente

## F50 ID de lição com 4 caracteres alfanuméricos
- features: PLAYBOOK_ID_4_CARACTERES
- proxima: /sdd-investigar: todo lugar que fixa LM-[0-9]{3}
- por que: o playbook de um projeto chegou ao LM-999 e o lote não aceita mais lição nova
- prioridade: alta
- esforco: girafa
- branch: f50-playbook-id-4-caracteres

## F55 Assinatura conferida na instalação e na atualização
- features: ASSINATURA_NA_INSTALACAO, ASSINATURA_INSTALACAO, ASSINATURA_VERIFICAR
- proxima: 2ª etapa (ASSINATURA_VERIFICAR) em pipeline autônomo até o release
- por que: quem segue o guia instala e atualiza pela main, e a assinatura não é conferida
- prioridade: alta
- esforco: girafa
- branch: f55-assinatura-na-instalacao
- decisao: encerrada 2026-12-12, as duas etapas publicadas: v2.47.1 (instalação e atualização pela versão publicada, assinatura conferida) e v2.52.1 (frase 🔏/⚠️ e comando verificar); veredito CONCERNS; v2.47.0 e v2.52.0 ficaram sem Release

## F66 Assinatura e versão à vista em toda skill
- features: ASSINATURA_EM_TODA_SKILL
- branch: f66-assinatura-em-toda-skill
- proxima: /sdd-brainstorm: frequência da linha e se a consulta de versão vai à rede em toda skill
- por que: a prova de assinatura só aparece em 7 das 27 skills e o aviso de versão desatualizada em 2; um projeto 7 versões atrás rodou skills antigas sem nenhum aviso
- apetite: 16 h
- prioridade: alta
- esforco: girafa
- decisao: encerrada 2026-12-14, v2.55.1 publicada: toda skill abre com a linha da assinatura, do SDD Open em dia e da cópia da skill; veredito PASS; a v2.55.0 ficou sem Release (cache no Windows, consertado na v2.55.1); projeto anterior à v2.55.0 só ganha a abertura depois do 1º upgrade

## F35 Smoke com Playwright
- depois de: F33
- features: F35_SMOKE_PLAYWRIGHT
- por que: decisão R2 de 29/11, vem depois do roadmap (anexo A do ESCOPO_F33_ROADMAP)

## F23 Economia mensurável
- features: F23_ECONOMIA_MENSURAVEL, F23B2_MODELO_POR_PAPEL, F23B3_CADEIA_REVISAO, F23A1_CONTRATO_FERRAMENTA
- proxima: Grupo A encerrado na A1 (21/12): A3 e A4 não serão feitas, as frentes de eval cobrem; resta decidir a 10ª geração do starter e o destino das pendências da B2 e da B3, ou encerrar a frente
- por que: Grupo A retomado em 06/12: A1 (contrato de ferramenta) publicada na v2.45.0 e v2.45.1; starter v1.5.36 (20ª geração) publicado em 07/12; medição paga acima de US$ 20 nominais pede proposta de teto antes
- decisao: encerrada 2026-12-21, B1, B3, B2 e A1 publicadas; Grupo A encerrado na A1; pendências fora da frente (meta do avaliador na F90, o resto no handoff)

## F36 Conferência automática do app publicado
- features: F36_SEGURANCA_APP, F36S3_SEGURANCA_APP_CONSERTOS, F36S4_AUDITAR_SKILLS, F36S5_SEGURANCA_APP_DIDATICO, F36S6_SEGURANCA_APP_CONTINUO, F36S7_SKILLS_ALERTAS_SNYK
- por que: escopo de 30/11: modo app publicado todo à mão e linha fixa como bug; a S1 independe da F35
- decisao: encerrada 2026-12-06, S1 a S7 publicadas (v2.35.0 a v2.40.1); a S7 (alertas Snyk das skills) saiu na v2.40.1 em 03/12; casos de borda do leitor de segredos, S07 ativo e consultas a terceiros ficam para frente própria

## F37 Contestador da investigação
- features: F37_INVESTIGAR_CONTESTADOR
- depois de: F34
- por que: a A11 da F34 achou a pergunta 4 parcial (escritor indireto e contorno de gatilho por outro campo); contestador e busca pelo nome da coluna sozinho, provados num outro caso às cegas

## F38 Ficha da frente
- features: F38_FICHA_DA_FRENTE
- branch: aprimorar-kanban
- por que: ficha por frente (objetivo, benefícios, funções), prioridade e esforço; o quadro publicado mostra só o resumo
- decisao: encerrada 2026-12-03, v2.38.0 publicada: ficha da frente, prioridade e esforço na fila

## F39 Consertos do auditor de skills e da conferência do app
- features: F39_CONSERTOS_SEGURANCA_SKILL_APP, F39_CONSERTOS_SEGURANCA
- por que: a revisão do upgrade v2.38.0 da plataforma achou 7 defeitos, 2 graves no auditor de skills de terceiros
- prioridade: alta
- esforco: girafa
- branch: f39-consertos-seguranca
- decisao: encerrada 2026-12-03, v2.39.2 publicada: consertos do auditor de skills e da conferência do app; veredito CONCERNS, pendências na ficha da frente

## F40 Datas da frente e investigação inicial no quadro
- features: F40_QUADRO_DATAS_INVESTIGACAO
- branch: f40-quadro-datas
- por que: o quadro não mostra quando a frente entrou e terminou, nem a investigação feita antes de começar
- prioridade: média
- esforco: girafa

## F44 Nota de segurança na release
- features: F44_NOTA_SEGURANCA_RELEASE
- por que: o motor da nota (F43) só roda se o aluno pedir; a release é o único passo por onde todo aluno passa antes de ir ao ar
- prioridade: média
- esforco: girafa

## F46 Conferência da fila da curadoria sem falso recuso
- features: F24_RELEASE_ENXUTA
- branch: fix-conferir-entrada-sugestao-log
- por que: o lote da curadoria recusava quase toda entrada da fila por sugestão que muda com o playbook e por log barrado pelo .gitignore; conserto publicado na v2.44.3
- prioridade: alta
- esforco: formiga

## F47 Snyk sem falso Fail na sdd-investigar
- features: HOTFIX_SNYK_FALSO_POSITIVO
- branch: hotfix-snyk-falso-positivo
- proxima: /sdd-define a partir do BRAINSTORM_HOTFIX_SNYK_FALSO_POSITIVO
- por que: o skills.sh mostra Snyk FAIL/HIGH (W007) na instalação de uma skill só de leitura
- prioridade: alta
- esforco: formiga
- decisao: encerrada 2026-12-07, v2.45.2 publicada: a sdd-investigar 1.0.2 deixa de pôr o agente com acesso ao banco e ganha a regra da senha colada; veredito CONCERNS; pendente o recibo do Snyk (página em Warn ou Pass depois de gerar o starter), na ficha da frente

## F48 Teste do token da F42 sem corrida no eco
- features: F48_TESTE_TOKEN_SEM_CORRIDA
- proxima: esperar o eco ficar desligado antes de digitar (ou ler o estado do tty), sem afrouxar o assertNotIn
- por que: o teste test_at001_grava_sem_eco… da F42 digita o token ao ler o pedido, mas o script só desliga o eco depois: no runner lento do macOS o token aparece na saída e derruba o job do piso, que bloqueia a release (visto na v2.45.2, HOTFIX_SNYK_FALSO_POSITIVO)
- prioridade: alta
- esforco: formiga
- decisao: encerrada 2026-12-17, feita dentro da F75, por decisão do Roberto: v2.60.1 publicada; o teste espera a exibição do terminal desligar antes de digitar, sem afrouxar o assertNotIn

## F49 Snyk sem Fail na sdd-build, sdd-desempenho-banco e sdd-define
- features: F49_SNYK_OUTRAS_SKILLS
- depois de: F47
- proxima: esperar o selo da sdd-investigar 1.0.2 (recibo da F47) e, com a cota do snyk-agent-scan, testar com e sem cada trecho citado antes de reescrever; sem afrouxar nenhuma regra
- por que: o skills.sh (Snyk, 2026-12-07) dá Fail em mais 3 skills do starter: sdd-build W007 (manda ler o .env e rodar supabase status), sdd-desempenho-banco W007 (compara a variável da string de conexão) e sdd-define E004 CRITICAL (a regra do handoff final que proíbe citar outras skills); a Snyk marca W007 mesmo com risco 0,10, e uma simulação com 2 juízes de IA não reproduziu os controles, então só o scanner da Snyk serve de teste
- prioridade: média
- esforco: girafa

## F51 Assinatura das skills publicadas
- features: ASSINATURA_SKILLS
- branch: f51-assinatura-skills
- proxima: /sdd-define, fechando antes as perguntas abertas da ficha; provar num repositório de teste a Release imutável com a softprops/action-gh-release
- por que: hoje a Release publica só o hash, que não prova quem publicou; o aluno não tem como confirmar a origem de uma skill
- prioridade: média
- esforco: girafa
- decisao: encerrada 2026-12-09, v2.46.1 publicada (9e1d385) e Starter v1.6.0 (483795e): Releases com atestado de origem, conferência no upgrade e texto do aluno; veredito CONCERNS; a v2.46.0 ficou sem Release (teste do Windows); Release imutável aguarda o OK do Roberto

## F54 Assinatura das skills by RDD
- features: ASSINATURA_SKILLS_BY_RDD
- depois de: F51
- proxima: /sdd-define depois da release da F51, reusando a receita e o texto do aluno
- por que: as skills by RDD publicam só o hash; a F51 assina o sdd-open e o Starter, e esta aplica a mesma receita ao skills-by-rdd
- prioridade: média
- esforco: formiga
- branch: f54-assinatura-skills-by-rdd
- decisao: encerrada 2026-12-09, skills-by-rdd v1.12.0 publicada (f3581ac): Releases com atestado de origem e imutáveis, texto do aluno no README e nas notas; 12 de 12 zips conferidos sem login; veredito CONCERNS

## F52 Tabela que pode virar prova: log forense e ledger na governança
- features: PROVA_LOG_FORENSE_LEDGER
- proxima: /sdd-investigar do que está não verificado (valor jurídico de cada âncora, com fonte); depois /sdd-define
- por que: a governança só olha o razão; as tabelas que decidem uma disputa (documento recebido, aviso enviado, entrega, aceite) passam sem recomendação
- prioridade: média
- esforco: girafa

## F53 Carteira de frentes: cada frente é um investimento
- features: CARTEIRA_DE_FRENTES
- proxima: fatias 1 (v2.49.0) e 2, a tese (v2.51.0), publicadas; fatia 3 = orçado × realizado, quando houver alunos com frentes publicadas há 30 dias (prompt de retomada na ficha)
- por que: o aluno não sabe priorizar: a prioridade é etiqueta sem conferência e nada mede o retorno de uma frente
- prioridade: alta
- esforco: elefante
- branch: f53-carteira-de-frentes
- decisao: encerrada 2026-12-12, fatias 1 (v2.49.0, a conta da frente) e 2 (v2.51.0, a tese do projeto) publicadas; veredito CONCERNS; a fatia 3 (orçado × realizado) fica para quando houver alunos com frentes publicadas há 30 dias, com o teste dos 5 alunos antes (prompt na ficha)

## F57 Trava de segredo nos logs de evidência
- features: TRAVA_SEGREDO_EVIDENCIA
- por que: a LM-020 mordeu 2 vezes; promoção aceita no lote de 2026-12-10
- prioridade: média
- esforco: formiga

## F58 Lista do pacote conferida no início do gate
- features: MANIFEST_NO_INICIO_DO_GATE
- por que: a LM-037 mordeu 2 vezes; promoção aceita no lote de 2026-12-10
- prioridade: média
- esforco: formiga

## F59 Código de catálogo: frente, feature e fatia
- features: CODIGO_DE_CATALOGO
- branch: f59-codigo-de-catalogo
- por que: ID de frente é texto livre e feature não tem código: renomear desliga o histórico
- prioridade: média
- esforco: girafa
- decisao: encerrada 2026-12-11, s1 (v2.48.0) e s2 (v2.50.0) publicadas; código da frente, da feature e da fatia

## F63 Segurança da plataforma: diagnóstico Vercel e Cloudflare no SDD Open
- features: SEGURANCA_PLATAFORMA
- branch: f63-seguranca-plataforma
- proxima: /sdd-brainstorm sdd/features/INSUMO_F63_SEGURANCA_PLATAFORMA.md
- por que: a skill seguranca-plataforma da RDD (S1 Vercel, S3 Cloudflare, publicadas 13/12) passa a fazer parte do SDD Open, decisão do Roberto 13/12; hoje o aluno não tem como conferir a plataforma onde o app roda
- prioridade: alta
- esforco: girafa
- decisao: encerrada 2026-12-13, v2.54.2 publicada: a skill sdd-seguranca-plataforma (Vercel e Cloudflare, só leitura) no SDD Open; veredito CONCERNS; v2.54.0 e v2.54.1 ficaram sem Release; os consertos da rodada 4 e o do prazo, não revisados de fora, vão para a Ronda de segurança

## F64 Configuração do projeto guiada: diagnóstico e gravação conferida
- features: CONFIGURAR_PROJETO
- proxima: /sdd-new-session e /sdd-brainstorm: decidir onde mora a descrição dos parâmetros
- por que: o aluno não tem onde ver, de uma vez, o que está configurado, o que ficou vazio e o que cada vazio faz o método pular; descobre só na Release
- prioridade: alta
- esforco: girafa

## F65 Ajuda do SDD Open: dúvidas com fonte citada e mapa do método
- features: AJUDA
- proxima: /sdd-new-session e /sdd-brainstorm: decidir de onde a skill lê o conteúdo
- por que: o conteúdo já existe no guia do aluno, mas o aluno não chega a ele de dentro do agente, que responde sobre o pacote de memória; a dúvida espera o grupo ou a aula
- prioridade: alta
- esforco: girafa

## F74 Aviso de assinatura no código-fonte do SDD Open
- features: AVISO_ASSINATURA_CODIGO_FONTE
- branch: aviso-assinatura-codigo-fonte
- proxima: pipeline autônomo: investigar, definir e construir até pronto para publicar
- por que: toda skill avisa que a assinatura não foi conferida no próprio código-fonte do SDD Open, onde ela não se aplica, e o conserto sugerido não serve ali
- prioridade: média
- esforco: formiga
- decisao: encerrada 2026-12-17, v2.59.0 publicada: no código-fonte do SDD Open, a abertura diz que a assinatura não se aplica; veredito CONCERNS, pendências em sdd/handoffs/HANDOFF_AVISO_ASSINATURA_CODIGO_FONTE.md

## F75 Chave fora da tela e testes que não quebram na virada do dia
- features: CHAVE_SEM_ECO_E_TESTES_DE_DATA
- proxima: /sdd-new-session; reproduzir os dois defeitos com teste que falha antes do conserto
- por que: a chave do OpenRouter pode aparecer na tela ao ser colada, e 12 testes reprovam quando a suíte atravessa a meia-noite, o que segurou a Release v2.59.0
- apetite: 8 h
- prioridade: alta
- esforco: formiga
- decisao: encerrada 2026-12-17, v2.60.1 publicada: a chave do OpenRouter e o token do quadro não aparecem na tela, e os testes da F62 passam na virada do dia; F48 incluída; veredito CONCERNS, pendências em sdd/handoffs/HANDOFF_CHAVE_SEM_ECO_E_TESTES_DE_DATA.md

## F76 A prova do vermelho entende os testes em Node
- features: GATE_BASELINE_NODE_TEST
- proxima: /sdd-new-session; escrever o caso que sai inconclusivo hoje e consertar o gate-baseline.sh
- por que: a conferência responde inconclusivo quando o teste em Node reprovou de verdade
- apetite: 8 h
- prioridade: média
- esforco: formiga

## F77 Prova de que cada teste pega o erro
- features: PROVA_DE_SABOTAGEM_POR_CRITERIO
- proxima: /sdd-brainstorm: o que fica isento e se a primeira versão barra ou só avisa
- por que: teste que só procura um texto passa mesmo com o código quebrado
- prioridade: média
- esforco: girafa

## F78 Cartão de retomada: onde estou na frente, na fatia e na tarefa
- features: CARTAO_RETOMADA
- proxima: /sdd-brainstorm da s2, liberada pelo Roberto em 2027-01-02 (DEC-2)
- por que: o aluno é interrompido no meio da frente (cliente, e-mail) e, ao voltar, não lembra o que é a frente, em que fatia e tarefa estava nem o que seria feito
- prioridade: alta
- esforco: girafa
- branch: f78-cartao-de-retomada

## F79 Revisor das Normas Brasileiras de Contabilidade (sdd-nbc)
- features: SDD_NBC
- branch: sdd-nbc-s2
- por que: o aluno contador não tinha como conferir o DEFINE contra as NBC; a s1 deu a revisão (v2.62.0) e a s2 mantém as bases em dia com o CFC
- prioridade: alta
- esforco: girafa
- decisao: encerrada 2026-12-21, v2.62.0 (s1) e v2.63.0 (s2) publicadas: revisão das NBC no DEFINE e atualização periódica da base mãe com aviso ao aluno; veredito CONCERNS, pendências em sdd/handoffs/HANDOFF_SDD_NBC.md

## F80 Compartilhar pelo agente: publicar KB, engenharia reversa, Brainstorm e Define na biblioteca do grupo
- features: SDD_COMPARTILHAR
- proxima: /sdd-brainstorm: o contrato da biblioteca, o login por link de aprovação e a limpeza de dado privado numa cópia
- por que: o aluno termina a KB e a especificação e não tem como publicá-las sem sair do agente; só a equipe publica, à mão
- prioridade: alta
- esforco: girafa
- decisao: encerrada 2026-12-23, a skill sdd-compartilhar saiu na v2.69.1 e as lições do lote de curadoria na v2.71.2; veredito CONCERNS, pendências em sdd/handoffs/HANDOFF_SDD_COMPARTILHAR.md; a abertura da biblioteca depende da plataforma e do OK do Roberto

## F81 Hotfix: RULE_MAP da sdd-kb não afirma "em vigor" sem conferir
- features: HOTFIX_KB_RULE_MAP_EM_VIGOR
- branch: hotfix-kb-rule-map-em-vigor
- proxima: /sdd-define na worktree hotfix-kb-rule-map-em-vigor; depois /sdd-drive e /sdd-release
- por que: Issue 51: o RULE_MAP escreve "em vigor" para regra premissa, nao-confirmado ou que ainda não começou; quem lê só o mapa aplica regra não conferida
- prioridade: alta
- esforco: formiga
- decisao: encerrada 2026-12-19, publicada na v2.62.1 (sdd-kb 2.3.4); issue 51 respondida e fechada

## F82 Hotfix: report-lint acha os documentos de feature arquivada
- features: HOTFIX_REPORT_LINT_ARQUIVO
- branch: hotfix-report-lint-arquivo
- proxima: /sdd-define na worktree hotfix-report-lint-arquivo; depois /sdd-drive e /sdd-release
- por que: Issue 50: depois do arquivamento em sdd/archive, o report-lint não acha a avaliação citada e reprova a release seguinte da mesma feature, sem dispensa
- prioridade: alta
- esforco: formiga
- decisao: encerrada 2026-12-19, publicada na v2.62.2 (report-lint acha a família arquivada); issue 50 respondida e fechada

## F84 release.yml aceita disparo manual
- features: RELEASE_DISPARO_MANUAL
- proxima: /sdd-define: workflow_dispatch no release.yml, só na ponta da main, e o deploy-do-sha.sh redisparando por ele
- por que: a release da v2.62.1 travou: o conserto só de teste não disparou o release.yml, que não aceita workflow_dispatch, e precisou de uma linha artificial no CHANGELOG; rerun de run antigo publica código velho
- prioridade: média
- esforco: formiga

## F86 Aviso de versão nova no SDD Starter
- features: STARTER_AVISO_VERSAO
- proxima: /sdd-brainstorm: como a skill do starter, sem o sdd/bin do Open, confere a última Release (anônima, com teto de tempo, desligável) e avisa na 1ª resposta
- por que: o gerador do starter tira a linha de abertura (F66) e o aluno do .zip não sabe que há versão nova, a não ser que vá olhar a Release; na F79 s2, a sdd-nbc-review 1.1.0 traz regras NBC novas que só chegam a quem baixar de novo
- prioridade: média
- esforco: girafa

## F87 Revisor da reforma tributária do consumo (sdd-rtc-review)
- features: SDD_RTC
- branch: sdd-rtc-review
- proxima: s6: quando saírem as NTs ajustadas e a decisão do STF, retomar a atualização das bases (PLANO.md, 5 lotes); depois s5, o robô mensal
- por que: o aluno contador não tem como conferir o DEFINE contra CBS, IBS, IS e os documentos fiscais da reforma; a sdd-nbc-review deixa os temas tributários de fora
- prioridade: alta
- esforco: elefante

## F88 Design conferido pela máquina: lint, revisão registrada e contratos coerentes
- features: SDD_DESIGN_CONFERIDO
- por que: o DESIGN chega ao Build com faltas que a máquina poderia achar, e a revisão do DESIGN se perde em 'não registrada'
- prioridade: alta
- esforco: elefante
- branch: f88-sdd-design-conferido
- decisao: encerrada 2026-12-24, s1, s2 e s3 publicadas: s1 na v2.66.0, s2 na v2.71.2 (a tag v2.71.0 não virou Release), s3 na v2.72.1 (a tag v2.72.0 não virou Release); veredito CONCERNS nas 3, com as pendências na ficha

## F90 Eval: medir prompt, laço e skill antes de publicar
- features: EVAL
- depois de: F89
- proxima: /sdd-new-session e /sdd-define da s1 a partir do §7.2 do anexo plano-eval-v3
- por que: o SDD Open planeja o eval e não o executa: prompt e skill publicam sem medida
- prioridade: alta
- esforco: elefante

## F45 Nota de segurança no quadro
- features: F45_NOTA_SEGURANCA_QUADRO
- depois de: F44
- por que: a nota só aparece no terminal e no GitHub; o quadro da frente não mostra se a segurança do app está em dia
- prioridade: baixa
- esforco: girafa

## F83 Issue de origem na frente e issues sem frente na revisão semanal
- features: ISSUE_NA_FRENTE
- proxima: /sdd-brainstorm só quando um aluno pedir ou houver a contagem de quem recebe issue; começar pelo campo de issue na linha da frente
- por que: A issue 50 ficou 18 dias sem resposta e a fila não guarda a issue de origem de uma frente; benefício para alunos ainda não medido (quantos recebem issue?)
- prioridade: baixa
- esforco: formiga

## F85 test_python_resolver passa dentro do Claude Code
- features: HOTFIX_PYTHON_RESOLVER_RM_GUARD
- proxima: /sdd-define: o teste isola o PATH do rm, ou pula com motivo quando detecta a guarda
- por que: test_python_resolver.Limpeza.test_calco_velho_sai_e_o_novo_fica reprova só na sessão do Claude Code (a guarda de rm no PATH) e vira aviso conhecido em toda release; no CI e com o PATH do sistema passa
- prioridade: baixa
- esforco: formiga

## F93 Jurisprudência, CARF, soluções de consulta e FAQ oficial nas bases normativas
- features: KB_DEGRAU_DECISAO_JUDICIAL, KB_DEGRAU_DECISAO_JUDICIAL_s2, KB_DEGRAU_DECISAO_JUDICIAL_s3, KB_DEGRAU_DECISAO_JUDICIAL_s4
- por que: a sdd-kb só cataloga norma: decisão judicial, CARF e FAQ não têm tipo, solução de consulta superada passa por certa, decisão provisória fica como confirmado (caso real: STF, ADI 8.053 e 8.071, catalogada como constituicao) e nenhum passo da skill pesquisa os atos
- prioridade: alta
- esforco: girafa
- branch: kb-atos-interpretativos
- decisao: encerrada 2026-12-29, s1 a s4 publicadas (v2.73.0 a v2.76.0): a sdd-kb cataloga e pesquisa atos, e as bases RTC e NBC foram corrigidas; sobras com destino na F107, na F103 e na F87

## F94 Conferência de versões aponta o teste preso ao número antigo
- features: VERSAO_ANTIGA_NOS_TESTES
- por que: a LM-061 mordeu 3 vezes; promoção aceita no lote de 2026-12-23
- prioridade: média
- esforco: formiga

## F95 Relatório cobra mudança de abordagem na 2ª reprovação do mesmo critério
- features: ABORDAGEM_NA_2A_REPROVACAO
- por que: a LM-005 mordeu 3 vezes; promoção aceita no lote de 2026-12-23
- prioridade: média
- esforco: formiga

## F97 Uma bateria de testes por publicação
- features: CI_UMA_BATERIA
- branch: ci-uma-bateria
- por que: metade das máquinas e da fila por publicação, com a mesma proteção
- prioridade: média
- esforco: formiga
- decisao: encerrada 2026-12-24, v2.71.3 publicada: uma bateria de testes por publicação; prova real na v2.72.2 (main parou verde na entrada, a tag testou e publicou); veredito CONCERNS, pendências na ficha HANDOFF_CI_UMA_BATERIA.md e na F99

## F99 Conferência da publicação reconhece a main que parou
- features: DEPLOY_DO_SHA_MAIN_PARADA
- proxima: /sdd-new-session e /sdd-define; conferir antes o estado da F84, que mexe no mesmo script
- por que: desde a F97 a execução da main pode terminar verde sem publicar, e o deploy-do-sha.sh a lê como no ar
- apetite: 6 h
- prioridade: média
- esforco: formiga

## F101 Arremates da F88: leitores do DESIGN e do custo
- features: SDD_ARREMATES_F88
- proxima: /sdd-define a partir da ficha (pendências 10 a 14 da F88)
- por que: 5 pendências pequenas que a F88 deixou anotadas; nenhuma quebra consumidor hoje
- prioridade: baixa
- esforco: formiga

## F102 Atualização semanal do SDD Open
- features: ATUALIZACAO_SEMANAL
- proxima: /sdd-brainstorm na worktree: rotina semanal no GitHub que abre pull request com o upgrade; combinar com a F72
- por que: o aviso de versão nova só aparece quando alguém abre uma skill e ninguém executa a atualização: a RDD ficou 10 versões atrás (v2.62.1 → v2.72.2) até 25/12
- prioridade: média
- esforco: girafa

## F103 Revisor do IRPF no DEFINE (sdd-irpf-review)
- features: SDD_IRPF
- branch: kb-irpf
- proxima: s4: a declaração do exercício 2027, na worktree kb-irpf, começando pelo Define. Espera a Receita publicar a instrução normativa e o Perguntas e Respostas de 2027. A s3 saiu na v2.78.0, e o sdd-starter 1.6.2, de 2026-12-31, já leva a revisão. Antes de publicar mudança na base, refazer as 4 conferências do index.md se passar de 2027-01-05. Reconferir a liminar dos lucros de 2025 até 2027-03-01
- por que: o aluno contador não tem como conferir o DEFINE contra as regras do IRPF; a sdd-nbc-review e a sdd-rtc-review deixam o imposto de renda da pessoa física de fora
- esforco: elefante
- depois de: F93

## F104 Conferência do main não roda em commit só de roadmap
- features: CI_PAPEL_SEM_BATERIA
- branch: ci-papel-sem-bateria
- por que: em 27/12 14 pushes de roadmap (F93 e F103) dispararam 14 publish-gate de cerca de 18 tarefas cada, ocuparam a cota de jobs da conta e seguraram o deploy do site da RDD por mais de 20 minutos; 13 foram canceladas à mão
- apetite: 4 h
- prioridade: alta
- esforco: formiga
- decisao: encerrada 2026-12-28, Push só de papel da fila passou de 18 tarefas para 2 no GitHub; código continua com a bateria inteira. Publicada na main em bd92aabd, sem tag.

## F105 Grupo lento de testes do Windows longe do teto de tempo
- features: TETO_TESTES_WINDOWS
- proxima: /sdd-new-session e /sdd-define: medir os grupos acima de 400 s no Windows e dividir os lentos pelo GRUPO_DA_CLASSE
- por que: um grupo de testes leva até 569 s de um teto de 600 s no Windows; estourou em 28/12 sem teste reprovado e pode segurar a publicação de uma versão
- apetite: 2 h
- prioridade: alta
- esforco: formiga
- branch: teto-testes-windows

## F106 Eval dos revisores externos (sdd-eval-review)
- features: SDD_EVAL_REVIEW
- proxima: nenhuma: frente encerrada; para medir um modelo novo, siga sdd/evals/SDD_EVAL_REVIEW/ROTEIRO.md
- por que: trocar o modelo de um revisor hoje depende de teste à mão: em 10 diffs, os modelos baratos quase não reencontraram os defeitos conhecidos, e nada no método mede isso
- esforco: elefante
- branch: sdd-eval-review
- decisao: encerrada 2027-01-02, s1 a s4 publicadas: 40 casos, 60 achados e 60 pares medem revisor, auditor, desempate e leitor; o auditor passou a ser o qwen3.7-plus; roteiro curto para medir modelo novo; as sobras estão em HANDOFF_SDD_EVAL_REVIEW.md

## F107 Acertos das bases NBC, da sdd-kb e do Starter
- features: KB_ACERTOS
- proxima: nenhuma: frente encerrada; as oito sobras estão na ficha HANDOFF_KB_ACERTOS.md, e retomar uma delas pede frente nova
- por que: a F93 deixou acertos pequenos já conferidos; sem uma frente, eles se perdem e o Starter continua com as versões antigas
- prioridade: baixa
- esforco: girafa
- branch: kb-acertos
- decisao: encerrada 2027-01-01, s1 a s3 publicadas (v2.77.1, v2.79.0 e Starter v1.6.3): bases NBC ajustadas, sdd-kb 2.6.0, preços do Opus 5.6 e do Sonnet 5.6 na tabela; oito sobras pequenas anotadas em HANDOFF_KB_ACERTOS.md

## F108 Revisores econômicos: gastar menos sem enfraquecer a revisão
- features: REVISORES_ECONOMICOS
- proxima: nenhuma: frente encerrada; retomar a trava e a reserva paga se houver novo gasto sem aviso, ou se cuidar dos revisores tomar 3 ou mais vezes por mês
- por que: quem tem um agente só não vê o caminho mais barato, e um revisor pago no comando passa por cima da configuração sem avisar
- esforco: girafa
- branch: revisores-economicos
- decisao: encerrada 2027-01-01, a s1 (o conserto da sugestão de revisores) saiu na v2.79.1; a trava do modelo pago e a reserva paga ficaram guardadas, com as decisões na ficha, porque a conta deu não fazer

## F109 Hotfix: CPF mantido vale só para o número autorizado
- features: HOTFIX_CPF_MANTIDO
- branch: hotfix-cpf-mantido
- proxima: /sdd-define na worktree hotfix-cpf-mantido, resolvendo as perguntas abertas da ficha
- por que: a decisão de manter um CPF na sdd-irpf-review vale para outro CPF de mesmo final, e o novo segue para a IA sem decisão; junto, o printf com grep -q do verify-gate.sh, que falha com texto grande
- prioridade: alta
- esforco: formiga
- decisao: encerrada 2027-01-02, publicada na v2.79.3; as duas pendências estão na ficha HANDOFF_HOTFIX_CPF_MANTIDO

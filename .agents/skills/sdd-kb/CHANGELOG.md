# Changelog — sdd-kb

## 2.6.0 — dez/2026

O exemplo de NF-e passa a dizer o que a nota técnica diz, a tabela de atos cita o artigo oficial, e a ficha avisa quando parece ter
um CPF sem pontuação (F107).

- **Exemplo normativo corrigido.** Quem copiou o exemplo confira a própria base:

  | Onde | Antes | Depois |
  |---|---|---|
  | `UB12-10-EXC1` | "ajuste ou devolução (`finNFe` 2 ou 4)"; "a ausência gera apenas aviso" | nota complementar (`finNFe` 2) ou de devolução (`finNFe` 4); a falta do grupo não gera a rejeição 1115 |
  | `UB12-10-CRT3` | rejeição 1115 em produção a partir de 2026-08-03 | rejeição 1115 em homologação, a partir de 2026-07-01; produção sem data |
  | `quick-reference.md`, conceito e caso | produção em 2026-08-03 e, para Simples e MEI, em 2027-01-04 | rejeição em produção "implementação futura", sem data; o caso é de homologação |
  | `quick-reference.md` e conceito | nada sobre a obrigação de preencher | CRT 3 preenche o grupo nos fatos geradores desde 2026-08-03, data que não vale para o Simples nem para o MEI; nota autorizada sem o grupo não está regular só por isso |

  Fonte: NT 2025.002-RTC v1.51, a que o exemplo já citava, p. 7 e 42, lida em 2026-12-30: as datas de produção estão riscadas no
  texto. A v1.61 repete a exceção (p. 51). A obrigação de preencher é do Ato Conjunto RFB/CGIBS nº 4/2026, art. 1º, I e § 1º, lido em
  2026-12-30 e agora no catálogo do exemplo.
- **Quem cada ato obriga, com o artigo.** `references/normativo.md`, antes: "Regimento Interno do CARF" e "IN RFB 2.058/2021", sem
  artigo e com a nota "não relido na fonte oficial". Depois: arts. 99, 123, § 4º, e 129 do Regimento (Portaria MF 1.634/2023) e arts. 33,
  I, e 39, § 2º, da IN, lidos em 2026-12-30 na consulta de normas da Receita Federal. O valor de `vincula` não mudou em nenhuma linha.
- **CPF sem pontuação na ficha do ato:** 11 dígitos seguidos com dígitos verificadores de CPF geram `WARN`, sem reprovar, nem com
  `--strict`. Número de processo ou de ato não gera aviso, nem número dentro de endereço, com ou sem `https:`. Limite: o
  programa reconhece processo e ato por uma lista de nomes e de formas de escrever; o que está fora dela ainda pode gerar o aviso, que nunca reprova. E um CPF sem a
  palavra "CPF" antes, na mesma oração que o nome de um processo ("recurso do contribuinte nº"), pode passar calado. CPF e CNPJ com pontuação continuam reprovando.
- Aviso nas referências: lacuna escrita com "pendente de revisão" na linha "Última pesquisa" faz o `--strict` recusar uma base
  assinada.
- Dois casos novos em `evals/cases.json`, com execução: o teto de 20 páginas por rodada e a recusa da oferta de pesquisa.
- **Compatibilidade:** nenhuma base que passava deixa de passar; o esquema das regras e o RULE_MAP não mudam.

## 2.5.0 — dez/2026

Modo Pesquisar: com o sim da pessoa, a skill procura atos e normas em site oficial e mostra candidatos antes de gravar (F93).

- `references/pesquisar.md`, novo: as nove regras do modo, onde procurar cada tipo de ato (com o acesso automático testado em
  27/12/2026) e o formato da lista. É o quinto modo de `references/manutencao.md`.
- Antes de buscar, a skill mostra o recorte (assunto, tributo, período, tipos de ato, sites), sem dado de cliente, e espera
  a resposta. Até 10 candidatos e 20 páginas abertas por rodada.
- A lista separa "Encontrado", "Procurado e não encontrado" e "Não consegui acessar". Ato visto só no resumo do buscador não
  é candidato. Site que recusa acesso automático não é contornado: a pessoa baixa o documento.
- O que a pessoa aceita segue para o Ingerir, com plano de impacto e aprovação próprios. Sem internet, a entrega é o roteiro
  do que procurar e onde.
- Pergunta comum sobre a base se responde pela base, sem abrir site nem buscar.
- A oferta sai uma vez, ao criar uma base normativa. O molde do índice normativo ganha a linha "Última pesquisa", gravada só
  depois da escolha da pessoa e com as lacunas, inclusive, com a data delas, as de pesquisas anteriores ainda abertas.
- Cinco casos novos em `evals/cases.json`.
- **Compatibilidade:** nenhum script mudou. Base sem a linha "Última pesquisa" continua válida e sem aviso novo; o `log.md` não
  ganha operação, então a base pesquisada nesta versão abre também na 2.4.0.

## 2.4.0 — dez/2026

Decisão judicial, decisão administrativa, solução de consulta e orientação oficial entram na base com a força que têm (F93).

- Três tipos de fonte novos: `decisao-judicial`, `decisao-administrativa` e `orientacao-oficial` (perguntas e respostas,
  comunicado, notícia de órgão público). A documentação passa a separar as normas, em ordem de força, dos atos que
  interpretam ou afastam norma.
- **Ficha do ato** em `fontes/fichas/<id>.md` (molde `FICHA_TEMPLATE.md`): quem o ato obriga, se ainda vale, quem o
  classificou e quando. Obrigatória para decisão judicial e administrativa; solução de consulta sem ficha só gera `WARN`.
- **Teto do status:** `confirmado` só sobre norma ou sobre ato que obriga a administração tributária e está vigente. Ato
  provisório, com recurso pendente, que só vale entre as partes ou só obriga julgadores, e orientação oficial: no máximo `premissa`. Regra
  aberta sobre ato superado reprova.
- Decisão que suspende ou afasta uma regra reprova enquanto a regra não declarar o conflito.
- Campo `apoio` na regra: fontes que a reforçam, na célula Fonte do RULE_MAP. Regra sem `apoio` gera a mesma linha de antes.
- CPF ou CNPJ formatado na ficha reprova; número de processo passa.
- **Compatibilidade:** base sem os tipos novos, sem `fontes/fichas/` e sem `apoio` dá o mesmo resultado da 2.3.4, e não
  precisa regerar o RULE_MAP. Base com solução de consulta ganha um aviso por solução sem ficha. **O caminho de volta não
  existe:** a `sdd-kb` anterior reprova base com tipo novo (`degrau ... unknown`) e com `apoio` (o RULE_MAP diverge); quem
  divide a base com outra pessoa atualiza as duas instalações.
- `gate.sh`: 10 aceitas e 26 rejeitadas (eram 7 e 17).

## 2.3.4 — dez/2026

- RULE_MAP: regra sem data final (`vigencia.ate: null`) sai com a célula Vigência "`<de>` → sem termo final", para
  todo status e toda data de início. O mapa não olhava o `status` nem o `de` e dizia que a regra valia hoje até
  para `premissa`, `nao-confirmado` e regra que só começa no futuro (issue #51). O gerador continua sem ler o relógio:
  o mesmo mapa vale hoje e amanhã.
- RULE_MAP: uma linha de legenda fixa, entre o título e a tabela, avisa que a célula não afirma que a regra vale numa
  data e que `premissa` e `nao-confirmado` não se aplicam sem ressalva escrita. O `kb-dominios.py` continua lendo só
  as linhas da tabela.
- `validate_kb.py`: a mensagem de `data_fato` fora da vigência mostra o mesmo "sem termo final", e a de `ate` inválido
  diz para usar null quando não há data final.
- **Toda KB normativa existente precisa regerar o RULE_MAP depois de atualizar:** até lá o validador reprova com
  `RULE_MAP.md: missing or differs` e mostra o comando,
  `python3 .agents/skills/sdd-kb/scripts/kb_normativo.py rule-map sdd/kb/<slug>`. O esquema da regra não muda.
- No Windows o `rule-map` grava o RULE_MAP com `\r\n`; o `--check` e o validador aceitam os dois finais de linha, e o
  Git normaliza para `\n` no commit quando o projeto usa `eol=lf`.

## 2.3.3 — dez/2026

- Abertura: logo depois da versão, a skill repete a linha do `sdd/bin/abertura.sh`: a assinatura, se o SDD Open do projeto está em dia e se a cópia carregada é a do projeto (F66).

## 2.3.2 — dez/2026

- Código de frente, fatia, tarefa ou decisão sempre com uma frase curta do que é, toda vez que aparece (F62, s2, AT-005, D-4).

## 2.3.1 — nov/2026

- O check de link quebrado deixa de ler como prosa o bloco de código indentado (4 espaços ou tab, depois de linha em
  branco, fora de lista): um link de exemplo ali não reprova mais a base. Dentro de uma lista o mesmo recuo continua o
  item, e o link ali segue conferido.

## 2.3.0 — nov/2026

Ciclo de manutenção da base (F32), inspirado no "LLM Wiki" de Andrej Karpathy, sem o modelo de autoria dele: a IA
propõe e redige, o profissional aprova antes de gravar.

- **Check novo que pode reprovar uma base que passava:** arquivo de `concepts/`, `patterns/` ou `reference/` que nenhum
  link alcança a partir do `index.md` (órfão) e link relativo para arquivo que não existe agora saem com `FAIL`.
  Conserto: um link no `index.md` (ou num arquivo que ele alcança), corrigir o caminho, ou tirar o arquivo da base.
  `rules/` e `fontes/` ficam fora do órfão; o modo Adotar lista cada um.
- `log.md` só de acréscimo (`assets/LOG_TEMPLATE.md`): o validador confere o formato e que as datas não descem; log
  ausente é só aviso.
- Seção "Alterado desde a última revisão" nos dois moldes de índice: itens são aviso; `--strict` reprova a base normativa.
- Revisão vencida (90 dias no normativo, 180 no geral, sem `revisar` nem `lint` no log) é aviso. `SDD_KB_HOJE`
  fixa a data de hoje para testes.
- Modos Ingerir, Arquivar, Revisar e Adotar em `references/manutencao.md`; `fontes/` opcional no perfil geral, sem dado
  de cliente; cenários em `evals/cases.json`.
- `gate.sh`: 7 aceitas e 17 rejeitadas (eram 4 e 12).

## 2.2.2 — nov/2026

- `scripts/gate.sh` volta a ter o bit de execução (o starter o tinha até a v1.5.16; a cópia gerada pega o modo
  da tag). Todo uso documentado continua sendo `bash scripts/gate.sh`.

## 2.2.1 — out/2026

- A pergunta de exemplo de `references/como-falar.md` leva a marca da classe da decisão
  (`[D2 · muda o produto]`), conferida pelo `sdd/bin/sdd-decisoes-lint.sh` (F9, fluxo encadeado).

## 2.2.0 — out/2026

Entrada no sdd-open como 17ª skill, portada do starter (2.1.0, commit `17c69c4`).

- A base mora num caminho fixo: `sdd/kb/_index.yaml` e `sdd/kb/<slug>/`. Os comandos que a skill manda rodar
  usam o caminho do projeto: `python3 .agents/skills/sdd-kb/scripts/validate_kb.py sdd/kb/<slug>`.
- A `sdd-define` só aceita no campo "KB Domains" nomes de `ls sdd/kb/`, ou `nenhum`
  (`sdd/bin/kb-dominios.py`), e lista os testes do RULE_MAP dos domínios normativos citados.
- `validate_kb.py --strict` também reprova regra com `implementacao` e sem `teste`, ou com `teste` cujo
  arquivo não existe a partir da raiz do projeto (a pasta acima de `sdd/kb/`).
- `scripts/gate.sh` reescrito: roda igual no pacote e no projeto do aluno, monta os casos numa pasta
  temporária a partir dos exemplos (4 aceitos, 12 rejeitados pelo motivo certo) e recusa rodar da cópia
  gerada pelo `sync`. Saída no padrão do sdd-open (`RESULTADO:` e `→`).
- Camada "Como falar com o aluno" no formato do sdd-open: o bloco comum das outras skills, a linha de
  identificação antes do Status e `references/como-falar.md` com pergunta de decisão (recomendada
  primeiro, **não sei**, sem **Outro**).
- O validador não grava `__pycache__` dentro da skill.
- Os testes ficam em `tests/` do pacote, fora da skill.

## 2.1.0 — out/2026

- Seção "Como falar com o aluno": 5 etapas com nome fixo (Domínio · Entender × fazer · Escrever · Fonte e
  índice · Revisão do profissional); toda resposta com status, o que foi feito, agora, decisão com opções
  e próximo passo; sem citar as próprias instruções. Glossário e exemplo em `references/como-falar.md`.
- O aviso de revisão do profissional continua obrigatório e não vira pergunta.
- Procedimento, validador e limites de tamanho não mudam.

## 2.0.1 — out/2026

- A `description` do SKILL.md volta a caber no teto de 1024 caracteres do padrão Agent Skills (tinha 1042 desde a 2.0.0). O upload do `.zip` no ChatGPT e no claude.ai recusava a skill com "field 'description' in SKILL.md must be at most 1024 characters". Conteúdo da skill inalterado.

## 2.0.0 — out/2026

**Perfil normativo**, para bases de legislação e normas que alimentam agentes e software.

- O passo 1 pergunta se o domínio tem regra que vale por período e qual é a data-base; a resposta vira `perfil: normativo | geral` no registro do domínio.
- Novos tipos no perfil normativo: `rules/` (regra atômica com vigência, fonte, status, implementação e teste), `fontes/CATALOGO.md` (degrau normativo, versão, data de captura, SHA-256), `tabelas/AAAA-MM-DD/` (valores por vigência) e `casos/` (entrada → resultado esperado).
- `RULE_MAP.md` gerado por `scripts/kb_normativo.py rule-map` — regra → fonte com localizador → status → conflito → implementação → teste → severidade → código.
- Hierarquia normativa em `references/sourcing.md`: regra sustentada só por doutrina ou prática própria não pode ser `confirmado`. "A data do arquivo e o nome não provam vigência."
- Conflito entre fontes é primitiva: `conflito_com` na regra e seção obrigatória no `index.md`.
- `validate_kb.py`: checagens do perfil normativo (vigência com data real do calendário, fonte catalogada, SHA-256 do arquivo local, tabela × pasta, sobreposição de tabelas, caso dentro da vigência, RULE_MAP sem deriva, "Vale para:" em conceitos e receitas); `--strict` reprova base normativa `PENDENTE DE REVISÃO`; aviso "parece normativo" para domínio geral com marcadores de norma.
- `references/kb-protocol.md` documenta os tipos de apoio que o acervo já usava: `reference`, `spec` e o registro.
- Aviso de responsabilidade reforçado: a base normativa diz, no `index.md`, que não é aconselhamento tributário.
- Perfil `geral` (o padrão) inalterado: os domínios existentes continuam passando ou reprovando exatamente como na 1.0.1.

## 1.0.1 — out/2026

- `validate_kb.py` deixa de acusar como placeholder o JSON e as expressões dentro de código (bloco cercado ou `inline`); dentro de código só `{{MAIUSCULA}}` conta. No acervo de referência: de 1.188 para 5 acusos.
- `gate.sh` exige também fixtures boas e passa a rodar no CI.

## 1.0.0 — out/2026

- Primeira versão pública.

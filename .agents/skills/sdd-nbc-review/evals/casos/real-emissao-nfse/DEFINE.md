# DEFINE: Emissão de NFS-e com o certificado do cliente e movimento contábil

> O cliente emite a própria NFS-e pela extensão, com o certificado A1 dele assinado por um programa local no Windows, e entrega o movimento contábil por uma pasta; notas, PDF e movimento ficam juntos no portal.

## Metadata

| Attribute | Value |
|---|---|
| **Feature** | EMISSAO_NFSE_CONTABIL |
| **Date** | 2026-12-07 |
| **Author** | SDD Define by RDD |
| **Status** | Ready for Design |
| **Clarity Score** | 14/15 |

---

## Problem Statement

O cliente do escritório só consegue emitir NFS-e preenchendo à mão o site do Emissor Nacional, ou pedindo ao escritório, que hoje emite pelo ERP do escritório com outro certificado; e o movimento contábil do mês chega ao escritório por canais soltos. O resultado são notas emitidas fora do portal e um fechamento que depende de cobrar arquivos do cliente.

---

## Target Users

| User | Role | Pain Point |
|---|---|---|
| Cliente do escritório | Prestador de serviço com Windows e certificado A1 da empresa instalado; emite até 100 NFS-e por mês | Emitir pelo site é manual e frágil; não tem como emitir com o próprio certificado fora do site |
| Escritório | Recebe notas e movimento, fecha a contabilidade | Não vê no mesmo lugar as notas emitidas pelo cliente e o movimento contábil do mês |

---

## Goals

| Priority | Goal |
|---|---|
| **MUST** | G1 — Emitir NFS-e de empresa do Simples Nacional pela API Sefin, com a DPS montada pela extensão e assinada pelo programa local no Windows com o A1 do próprio cliente; a alíquota do Simples é digitada pelo cliente em cada nota; uma nota por vez, só depois da confirmação do resumo |
| **MUST** | G1b — A DPS leva o grupo IBS/CBS conforme o leiaute vigente; a primeira emissão real só é aceita como prova com o grupo aceito pela API Sefin |
| **MUST** | G2 — Nunca emitir em dobro: número da DPS reservado pelo servidor; envio sem resposta consulta a DPS antes de reenviar com o mesmo número |
| **MUST** | G3 — Só emitir para empresa vinculada e aprovada ao login, com certificado do mesmo CNPJ do prestador, conferido antes do envio |
| **MUST** | G4 — O certificado e a senha nunca saem do computador do cliente; o programa local só atende a extensão Captura XML |
| **MUST** | G5 — A NFS-e autorizada vai direto para o portal, com início e fim da emissão no log forense |
| **SHOULD** | G6 — PDF da nota (DANFSe) no portal |
| **SHOULD** | G7 — Movimento contábil: pasta por empresa, mês pela subpasta `AAAA-MM` (ou mês do envio), arquivos recebidos e organizados no portal sem leitura do conteúdo |
| **COULD** | G8 — Rejeição do Sistema Nacional explicada em português, com o que corrigir |

---

## Success Criteria

- [ ] Uma NFS-e real, emitida pela extensão com o A1 do próprio cliente, é autorizada em produção e aparece no portal com XML e PDF.
- [ ] Em 100% dos cenários simulados de envio sem resposta, a extensão consulta a DPS antes de reenviar e o resultado tem 0 notas em dobro.
- [ ] Certificado de CNPJ diferente do prestador é recusado antes do envio em 100% dos casos simulados.
- [ ] Arquivos de movimento colocados numa pasta aparecem no portal na empresa e no mês certos, com 0 duplicatas depois de duas varreduras.
- [ ] Com a API Sefin respondendo normalmente, uma emissão leva no máximo 60 segundos do clique em Confirmar até a nota no portal, sem contar o tempo na janela de seleção de certificado.
- [ ] `npm run typecheck` e `npm test` terminam com exit 0, incluindo os testes novos da emissão e do movimento.

---

## Acceptance Tests

| ID | Pattern | Criterion (EARS) | Gate (`kind`) |
|---|---|---|---|
| AT-201 | Event-driven | **When** o cliente confirma o resumo de uma nota de empresa vinculada e aprovada, the extension **shall** pedir ao programa local que assine a DPS e a envie à API Sefin, e gravar a NFS-e autorizada no portal | test |
| AT-202 | State-driven | **While** o cliente não confirmou o resumo, the extension **shall** não pedir assinatura nem enviar nada à API Sefin | test |
| AT-203 | Event-driven | **When** uma emissão começa, the system **shall** reservar no servidor um número de DPS ainda não usado para o CNPJ e gravar no log forense quem, quando (UTC), CNPJ e número antes de enviar | test |
| AT-204 | Unwanted | **If** o envio à API Sefin fica sem resposta, **then** the extension **shall** consultar a DPS pelo mesmo identificador antes de qualquer reenvio e, se a nota existir, gravá-la no portal sem reenviar | test |
| AT-205 | Unwanted | **If** o CNPJ do certificado escolhido difere do CNPJ do prestador, **then** the extension **shall** recusar a emissão antes do envio, com a mensagem informando os dois CNPJ | test |
| AT-206 | Unwanted | **If** o programa local não está instalado ou não responde, **then** the extension **shall** não enviar nada e exibir o aviso com o link do instalador | test |
| AT-207 | Unwanted | **If** o cliente fecha a janela de seleção de certificado, **then** the extension **shall** encerrar a emissão sem enviar e permitir nova tentativa com o mesmo número | test |
| AT-208 | Unwanted | **If** a API Sefin rejeita a DPS, **then** the extension **shall** exibir o código e o motivo em português e não gravar nota no portal | test |
| AT-209 | Unwanted | **If** o login tenta emitir para CNPJ não vinculado e aprovado, **then** the system **shall** recusar a reserva de número e a gravação, sem chamar a API Sefin | test |
| AT-210 | Ubiquitous | The programa local **shall** atender só a extensão Captura XML (ID fixo), não gravar certificado nem senha, conectar-se apenas aos endereços oficiais da Sefin e do ADN e devolver apenas o XML assinado, o CNPJ do certificado e a resposta da API | test |
| AT-211 | Event-driven | **When** uma NFS-e é gravada no portal, the portal **shall** oferecer o PDF da nota (DANFSe) | manual-ux |
| AT-212 | Event-driven | **When** o cliente coloca um arquivo de movimento (OFX, PDF, imagem, Excel, CSV ou TXT) na pasta de movimento de uma empresa, the extension **shall** enviá-lo ao portal na empresa da pasta e no mês da subpasta `AAAA-MM`, ou no mês do envio quando não houver subpasta | test |
| AT-216 | Unwanted | **If** a alíquota do Simples digitada está vazia, não é número decimal ou está fora da faixa aceita pelo leiaute da DPS, **then** the extension **shall** bloquear o resumo e indicar o campo, sem montar a DPS | test |
| AT-217 | Ubiquitous | The extension **shall** montar toda DPS com o grupo IBS/CBS conforme o leiaute vigente e **shall** não enviar DPS sem esse grupo | test |
| AT-218 | Unwanted | **If** a resposta da API Sefin não chega em 60 segundos, **then** the extension **shall** parar de esperar, informar que está conferindo a nota e consultar a DPS pelo mesmo identificador (AT-204), sem reenviar | test |
| AT-213 | Unwanted | **If** um arquivo de movimento tem tipo fora da lista ou mais de 10 MB, **then** the extension **shall** não enviá-lo e listá-lo como recusado com o motivo | test |
| AT-214 | Non-regression | The extension **shall continue to** capturar os XML das pastas fiscais e baixar NFS-e pela API do ADN (NFSE_CERTIFICADO_UX) | test |
| AT-215 | Event-driven | **When** uma NFS-e real é emitida pela extensão com o A1 do próprio cliente em produção, the system **shall** mostrá-la no portal com XML e PDF | manual-ux |

---

## Clarifications

### Session 2026-12-07

- [x] (done signal) Verify Gate → manual-ux com roteiro de 5 frases (testes automáticos, emissão real com IBS/CBS em até 60 s, certificado de outro CNPJ, movimento, não regressão); aprovado pelo usuário ("sim, pode gravar")

- [x] (data model) Regimes tributários atendidos e origem da alíquota → B: só Simples Nacional; o cliente digita a alíquota do Simples em cada nota (o risco do valor é do cliente); integrado em G1, AT-216, Out of Scope e Assumptions
- [x] (NFRs) Tempo máximo de uma emissão → B: até 60 segundos do Confirmar à nota no portal; integrado em Success Criteria e AT-218
- [x] (constraints) IBS/CBS obrigatório para o Simples em 2027 → A: entra na primeira versão; a prova real (AT-215) só vale com o grupo aceito; integrado em G1b, AT-217, Constraints e Assumptions

### Session 2026-12-07 (Design)

- [x] (integrations) Quem envia a DPS à Sefin → B (decisão do usuário no Design): o programa local assina **e** envia, para o cliente escolher o certificado uma vez só; o programa passa a acessar a rede, só os endereços oficiais da Sefin e do ADN; integrado em AT-201, AT-210 e A-203

---

## Verify Gate

```yaml
verify_gate:
  kind: manual-ux
  cmd: "N/A (manual-ux)"
  pass_when: "checklist signed"
  threshold: "—"
  manual_fallback: "Eu rodei npm run typecheck e npm test e vi os dois terminarem sem erro, incluindo os testes simulados da emissão (sem resposta, certificado de outro CNPJ, programa ausente, rejeição, alíquota inválida, grupo IBS/CBS) e do movimento. Eu instalei o programa de assinatura no Windows, abri Emitir NFS-e numa empresa do Simples vinculada, preenchi a nota com a alíquota, conferi o resumo, cliquei em Confirmar, escolhi o A1 da empresa na janela do Windows e vi a nota autorizada em até 60 segundos, no portal com XML e PDF e com o grupo IBS/CBS no XML. Eu escolhi o certificado de outro CNPJ e vi a emissão recusada antes do envio, com os dois CNPJ na mensagem. Eu coloquei um extrato OFX, uma planilha e um PDF em pasta-de-movimento/2026-12 e vi os três no portal na empresa certa e em dezembro de 2026, sem duplicar na varredura seguinte. Eu baixei NFS-e pelo ADN e enviei XML de uma pasta fiscal e vi os dois funcionarem como antes."
```

---

## Out of Scope

- Programa local para Mac; certificado A3 (token).
- Cancelar e substituir NFS-e (continuam no site; o cancelamento chega pelo download).
- Emissão em lote, repetir a nota do mês anterior, cadastro de tomadores e serviços.
- Leitura do conteúdo do movimento (OFX, somas, conferência).
- Procuração na emissão; certificado `.pfx` do cliente no servidor.
- Regimes Lucro Presumido e Lucro Real (ISS, retenções por município); alíquota do Simples calculada ou publicada pelo escritório (RBT12).

---

## Constraints

| Type | Constraint | Impact |
|---|---|---|
| Technical | A DPS exige assinatura XMLDSig com a chave do certificado; o Chrome não a expõe; só o programa local assina | Instalador Windows obrigatório |
| Technical | Extensão com ID fixo e `host_permissions` com a API Sefin, além dos 3 domínios atuais | Muda a regra de 3 domínios da NFSE_CERTIFICADO_UX (teste dos 3 domínios) |
| Technical | Migrations no projeto compartilhado `<ref-do-projeto>`, schema `captura_xml`, com auditoria de schema e confirmação de nome e ref | Numeração, log e movimento passam por migration |
| Timeline | Grupo IBS/CBS obrigatório na NFS-e do Simples a partir de 2027 (nota do Obsidian "NFS-e - Regras do Sistema Nacional"); sem aceite real no ERP do escritório até hoje | A primeira versão só é entregue com o grupo aceito em produção |
| Other | XML real, CPF e dado de certificado nunca entram no repositório | Amostras fora do repositório, via `.env` |

---

## Technical Context

| Aspect | Value | Notes |
|---|---|---|
| **Deployment Location** | `extension/src/`, programa local Windows (novo), `supabase/functions/`, `supabase/migrations/`, `portal/src/` | Atravessa extensão, programa local, servidor e portal |
| **KB Domains** | `kb/chrome-extensoes`, `kb/nfse-nacional-emissor-web`; Obsidian `emissao-nfse-portal-nacional` | Regras da DPS do ERP do escritório comprovadas em produção |
| **IaC Impact** | Modify existing | Tabelas e funções novas no schema `captura_xml`; bucket do movimento |
| **LLM Prompts** | false | Nenhum modelo de linguagem, prompt ou agente em tempo de execução |

---

## Assumptions

| ID | Assumption | If Wrong, Impact | Validated? |
|---|---|---|---|
| A-201 | A assinatura RSA-SHA1 + C14N aceita pelo ERP do escritório em produção vale para a DPS assinada no Windows | Ajustar algoritmo no programa local | no |
| A-202 | `HEAD`/`GET /dps/{id}` informa se a nota foi gerada, para o certificado do prestador | Sem consulta, risco de nota em dobro | no |
| A-203 | O programa local consegue abrir a conexão com certificado (mTLS) com a Sefin usando a chave do A1 no repositório do Windows, sem exportá-la | O envio volta para o Chrome, com duas janelas de certificado | no |
| A-205 | A faixa aceita para a alíquota do Simples na DPS está no XSD 1.01 / regras do ERP do escritório | O teste da alíquota precisa de outra faixa | no |
| A-206 | Os valores do grupo IBS/CBS de uma NFS-e do Simples podem ser derivados do serviço e do regime, sem o cliente digitar campos de IBS/CBS | A tela ganha campos de IBS/CBS para o cliente | no |
| A-204 | No Windows, o A1 usado no Chrome está no repositório de certificados do usuário | O programa não acha o certificado | no |

---

## Clarity Score Breakdown

| Element | Score (0-3) | Notes |
|---|---:|---|
| Problem | 3 | Dor, usuário e impacto claros |
| Users | 3 | Cliente e escritório com dor definida |
| Goals | 3 | Recorte tributário: só Simples, alíquota digitada |
| Success | 3 | Critérios com alvo observável (60 s, 0 duplicatas, 100% dos simulados); gate com roteiro |
| Scope | 3 | Out of Scope claro; IBS/CBS dentro |
| **Total** | **14/15** | |

Minimum to proceed: **12/15**.

---

## Open Questions

None - ready for Design.

---


## Next Step

Execute o **SDD Design by RDD**.

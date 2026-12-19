# DEFINE — SAF-T Consultoria

## 1. Contexto

O projeto nasce num escritório de contabilidade e consultoria em Portugal.

Os clientes já enviavam ficheiros **SAF-T (PT) de faturação/vendas** para importação no software de contabilidade e posterior registo contabilístico das vendas.

Antes do projeto, esse ficheiro não era utilizado de forma sistemática para produzir:

- dashboards de gestão;
- indicadores consultivos;
- análise automática;
- relatórios sujeitos a revisão e aprovação.

O objetivo foi transformar um ficheiro já existente no processo contabilístico numa nova capacidade de serviço.

---

## 2. Problema

Criar manualmente uma análise mensal de gestão a partir do SAF-T exigiria:

1. receber o ficheiro;
2. validar empresa e período;
3. tratar os dados;
4. calcular indicadores;
5. organizar vendas, clientes, produtos/serviços e recebimentos;
6. interpretar;
7. redigir;
8. apresentar;
9. rever;
10. aprovar.

Os riscos identificados incluíam:

- erro humano nos cálculos;
- utilização de períodos incorretos;
- cruzamento de dados entre organizações;
- interpretação inconsistente;
- exposição de dados;
- uso de IA sobre dados não validados;
- envio ao cliente sem revisão profissional.

---

## 3. Decisão principal

> **A IA não calcula os indicadores.**

Os cálculos são feitos em backend de forma determinística.

A IA recebe apenas dados estruturados e calculados e é usada como camada de interpretação.

---

## 4. Objetivo funcional

Implementar o fluxo:

**SAF-T → validação → dados estruturados → Gold → IA → dashboard → revisão → aprovação → cliente**

---

## 5. Personas

### 5.1 Utilizador interno

Contabilista ou consultor autorizado a:

- autenticar-se;
- selecionar organização;
- carregar SAF-T;
- acompanhar processamento;
- consultar indicadores;
- ler a análise;
- marcar como revista;
- aprovar.

### 5.2 Cliente

Pode consultar apenas análises autorizadas.

Não deve aceder a:

- drafts;
- prompts;
- logs;
- payloads;
- informação técnica;
- funções de revisão/aprovação.

---

## 6. Requisitos funcionais

### RF01 — Autenticação
Áreas protegidas exigem sessão autenticada.

### RF02 — Organização
O utilizador trabalha apenas com organizações autorizadas.

### RF03 — Upload
O utilizador interno pode carregar XML SAF-T de faturação/vendas.

### RF04 — Storage privado
O ficheiro é guardado em bucket privado.

### RF05 — Importação
Cada upload gera ou associa um registo de importação.

### RF06 — Validação
O sistema valida empresa, período, consistência e duplicação quando aplicável.

### RF07 — Estados de processamento
Estados suportados:

- `received`
- `validating`
- `processing`
- `completed`
- `error`
- `duplicate`

### RF08 — Camada Gold
Indicadores são calculados no backend.

### RF09 — IA
A IA recebe payload Gold já calculado.

### RF10 — Dashboard
Apresentação executiva com:

- vendas líquidas;
- documentos de venda;
- ticket médio vendas;
- recebimentos;
- clientes identificados;
- peso consumidor final;
- TOP 10 Clientes;
- produtos/serviços;
- concentrações;
- valor médio dos recebimentos.

### RF11 — Revisão humana
A análise nasce em `draft`.

### RF12 — Aprovação sequencial

`draft → reviewed → approved`

### RF13 — Cliente
O cliente só pode consultar conteúdo aprovado.

---

## 7. Requisitos não funcionais

### RNF01 — Segurança no backend
Ocultar botões não substitui autorização.

### RNF02 — Isolamento por organização
Dados não devem cruzar organizações.

### RNF03 — Rastreabilidade
Guardar ligação entre:

- organização;
- período;
- modelo;
- prompt version;
- source payload.

### RNF04 — Prudência
A IA não inventa:

- números;
- causas;
- tendências;
- riscos;
- oportunidades.

### RNF05 — Simplicidade
O dashboard deve ser compreendido em poucos segundos.

### RNF06 — Eficiência
Evitar:

- polling desnecessário;
- chamadas duplicadas;
- IA para cálculos determinísticos.

---

## 8. Fora do âmbito do MVP

Não faz parte desta versão:

- previsão de vendas;
- rentabilidade sem custos/margens;
- inferência de dívida;
- inferência de liquidez;
- comparação temporal avançada;
- aprovação automática;
- edição colaborativa;
- workflow de rejeição;
- SAF-T de stocks/inventários.

---

## 9. Baseline, meta e resultado

O serviço não existia antes do projeto.

Logo, o baseline não é “X horas manuais”.

O baseline é **capacidade zero**.

| Métrica | Baseline | Meta MVP | Resultado |
|---|---:|---:|---:|
| Serviço estruturado de análise SAF-T | 0 | 1 MVP | 1 MVP funcional |
| Fluxo SAF-T → Gold → IA | 0 | 1 | 1 implementado |
| Dashboard executivo | 0 | ≥1 | 1 caso real de teste |
| Análise consultiva | 0 | ≥1 | 1 análise real de teste |
| Revisão/aprovação digital | inexistente | obrigatória | validada |
| Cliente condicionado a approved | inexistente | obrigatório | implementado |

---

## 10. Critérios de sucesso

O MVP é considerado funcional quando:

1. existe login real;
2. é possível carregar SAF-T;
3. existe processamento real;
4. os indicadores Gold são apresentados;
5. existe análise consultiva;
6. existe dashboard;
7. existe revisão;
8. existe aprovação;
9. o cliente só acede a conteúdo autorizado.

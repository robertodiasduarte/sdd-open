# Estudo da sdd-nbc-review como molde da sdd-rtc-review

Data: 2026-12-20. Leitura só, de origin/main do sdd-open (sdd-nbc-review 1.0.1).

## O que a sdd-nbc-review faz (e a RTC herda)

- Base de origem em `sdd/kb/nbc-*` do Open; semente `semente/nbc-kb.json` gerada dela; `instalar` copia para o projeto
  na 1ª vez e nunca sobrescreve (regra nova só é avisada).
- Escopo do projeto em `sdd/NBC_ESCOPO.md` (porte, setor, ano); sem escopo, exit 3 e as perguntas.
- Funil: só as regras do escopo (tabela ALCANCE por fonte + vigência no ano); é a única lista citável.
- Revisor fresco (subagente ou sessão nova) com brief de 5 campos; um veredito por AT (de acordo, divergente,
  incompleto, fora da base) e requisito que falta só nas bases que algum AT toca.
- Fronteira: foto antes e depois; escrita fora do relatório descarta a revisão.
- `conferir` determinístico: citação fora do funil, AT sem veredito, força errada, N.A. com termo do alarme.
- Força "Confira antes de aceitar" para regra premissa ou base PENDENTE DE REVISÃO.
- Decisão do aluno achado a achado: aplicar, recusar com motivo, adiar; quem e quando em UTC; nunca "aplicar todos".
- Linha fixa: "A skill recomenda; o contador decide e responde."
- Avulsa, depois do Define. Temas tributários (CBS, IBS) ficam explicitamente fora.
- Eval: 10 DEFINEs com gabarito; o caso `real-creditos-cbs` (créditos de CBS e RAD) sai com 23 ATs fora da base na
  NBC e serve de primeiro caso positivo da RTC.

## Onde a RTC difere

1. Disparo automático (vale para a NBC também), no fim da sdd-define.
2. Escopo não aplicável: só alerta; o aluno pode pedir a revisão manual.
3. Todo achado exige decisão antes do Design, inclusive "não aplicar".
4. Achados em 3 tipos: correção, aprimoramento, recomendação.
5. Escopo com mais dimensões: regime (regular, Simples, Simples com IBS/CBS por fora, MEI), regimes específicos e
   diferenciados, documentos fiscais emitidos, período de operação (data, não só ano: a regra muda várias vezes de
   2026 a 2033).
6. Conflito entre fontes: as bases registram 32 conflitos; achado sobre regra com conflito mostra as leituras e o
   aluno escolhe a interpretação, registrada.
7. Base que envelhece rápido (NT quase mensal): a atualização da base de origem faz parte do produto.
8. Base de origem: os domínios `reforma-tributaria-consumo` e `rtc-documentos-fiscais`, escritos em 19/12/2026 no
   projeto da plataforma, data-base 2026-12-19, PENDENTE DE REVISÃO; vão para `sdd/kb/rtc-*` do Open.

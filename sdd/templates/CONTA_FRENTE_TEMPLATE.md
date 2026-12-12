# Conta da frente {{CODIGO}}

<!-- A conta da frente: uma por frente, em sdd/contas/<ID>.md na branch padrão. Grave só pelo gravador:
     bash sdd/bin/roadmap-gravar.sh incluir … --conta <arquivo>        (frente nova; {{CODIGO}} vira o código)
     bash sdd/bin/roadmap-gravar.sh conta <ID> --de <arquivo>          (trocar a conta)
     Confira antes: bash sdd/bin/carteira.sh conferir <arquivo>. Veja o resultado: bash sdd/bin/carteira.sh conta --de <arquivo>.
     Uma chave por linha, "- chave: valor", sem repetir. Número com vírgula ou ponto decimal, sem separador de milhar.
     "nao sei" vale nas perguntas de número. O quadro publicado nunca lê este arquivo, mas ele fica no git: se o
     repositório for público, qualquer pessoa vê o valor da hora e os reais. Prefira responder em horas.
     Em quem_faz, escreva o cargo, nunca o nome da pessoa. -->

- formula: 1
- data: AAAA-MM-DD
- tipo: conta
- quem_faz: <o cargo e como se faz hoje>
- vezes_mes: <quantas vezes por mês, ou nao sei>
- minutos_vez: <minutos de cada vez, ou nao sei>
- valor_hora: <reais por hora, ou nao sei>
- manter_reais: <reais por mês para manter: ferramenta, IA, revisão; 0 vale>
- manter_horas: <horas por mês para manter: exceções e acompanhamento; 0 vale>
- esforco: <formiga, girafa ou elefante>
- veredito: <o que o carteira.sh conta devolveu>
- escolha: <o que o aluno decidiu: fazer agora, fatiar, estacionar ou nao fazer>

<!-- Chaves opcionais e alternativas:
     - reais_vez: <reais que entram ou deixam de sair a cada vez>        (no lugar de minutos_vez)
     - multa_valor: <valor da multa> e - multa_vezes_ano: <vezes num ano> (no lugar de vezes_mes e minutos_vez)
     - implantacao_horas: <horas para construir, se o aluno souber>      (sem ela: formiga 8, girafa 24, elefante 60)
     - motivo: <uma frase>  (obrigatório quando a escolha difere do veredito, e quando a escolha é nao fazer)
     - tese_trecho: <a frase da tese que a frente contraria, copiada palavra por palavra, 3 palavras ou mais>
       e - tese_porque: <por que a frente a contraria, numa frase>  (as duas juntas, só quando o agente alerta; o
       veredito fica no máximo em estacionar, e o gravador confere o trecho contra sdd/TESE.md)
     Frente obrigatória (lei, segurança ou defeito em algo já publicado): só formula, data, tipo: obrigatoria,
     obrigatoria: lei|seguranca|defeito, descricao: <numa frase>, veredito: obrigatoria e escolha: obrigatoria. -->

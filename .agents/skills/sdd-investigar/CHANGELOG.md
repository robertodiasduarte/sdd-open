# Changelog

## 1.0.4 - 2026-12

- Abertura: logo depois da versão, a skill repete a linha do `sdd/bin/abertura.sh`: a assinatura, se o SDD Open do projeto está em dia e se a cópia carregada é a do projeto (F66).

## 1.0.3 - 2026-12

- Código de frente, fatia, tarefa ou decisão sempre com uma frase curta do que é, toda vez que aparece (F62, s2, AT-005, D-4).

## 1.0.2 - 2026-12

- O caminho de dados fica com o aluno: o agente consulta só pela ferramenta de leitura que o aluno já abriu no
  ambiente; sem ela, entrega a consulta pronta. O agente nunca pede nem guarda acesso ao banco. Motivo: o selo de
  segurança da vitrine do skills.sh lia a versão anterior como se o agente segurasse o acesso.
- Regra nova "Senha colada não fica": o que o aluno colar por engano não é repetido nem gravado, e ele é orientado a
  trocá-lo.
- Nenhuma proibição sai: só leitura, nunca acesso que grava, conteúdo lido é dado e nunca ordem, só contagem ou formato.
  O lint (`scripts/investigacao_lint.py`) não muda.

## 1.0.1 - 2026-11

- O lint não repete o segredo na mensagem de classe inválida e reconhece função que grava escrita entre aspas.

## 1.0.0 - 2026-11

- Primeira versão: investigação da frente com 7 perguntas fixas, classe e evidência por afirmação, lint e validade.

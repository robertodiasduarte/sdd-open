# Nota do app — como o motor mede

`bash sdd/bin/seguranca-motor.sh` dá uma nota de 0 a 10 ao app, medida no próprio projeto, sem chamar nenhum serviço.
A nota sai de uma régua em código (`REGUA_VERSAO = "r1"` em `sdd/bin/seguranca-motor.py`), nunca do agente.
Ela mede o que foi testado; não garante que o app esteja livre de falhas.

## Como rodar

```bash
bash sdd/bin/seguranca-motor.sh                      # rodada de estudo, na sua máquina
bash sdd/bin/seguranca-motor.sh --saida /tmp/nota    # grava em outra pasta
bash sdd/bin/seguranca-motor.sh --ajuda
```

Arquivos gravados (padrão `sdd/reports/seguranca/`):

| Arquivo | O que é |
|---|---|
| `RELATORIO.md` | o relatório para ler; o anterior vira `RELATORIO.anterior.md` (o "antes · agora") |
| `resumo.json` | o contrato `rdd.seguranca.resumo/1`, para outro programa ler |
| `evidencia-camada-1.json`, `evidencia-camada-2.json` | o que cada camada viu, sem o valor de nenhuma chave |

Saída: `0` sem achado grave · `1` achados graves (crítico ou alto) · `3` inconclusivo (nenhuma camada testada) ·
`64` uso errado.

## As duas camadas

| Camada | O que confere | Precisa de |
|---|---|---|
| 1 | o histórico inteiro do git (chave salva em qualquer commit), as dependências com falha conhecida, o código que vai ao navegador (`NEXT_PUBLIC_*`, `VITE_*`, chave secreta em `.js`/`.ts` de tela) e o `.env` versionado ou fora do `.gitignore` | git; `gitleaks` e `osv-scanner` quando houver |
| 2 | o banco montado a partir de `supabase/migrations` num Postgres temporário desta máquina, lido pelo catálogo: tabela sem RLS, política `true` para visitante ou qualquer login, escrita liberada ao visitante, função com o poder do dono sem `search_path` fixo | Postgres (`initdb` e `pg_ctl`) |

O Postgres temporário não abre porta de rede (só um arquivo de socket numa pasta temporária) e some no fim. As
migrations rodam com um papel sem superusuário: uma migration que tente rodar comando no computador falha por falta de
permissão, em vez de executar. O mínimo do Supabase (papéis, `auth.uid()`, `storage`) vem de
`sdd/bin/seguranca-motor/supabase-stub.sql`, do pacote do SDD Open.

Pior caso de propósito: toda tabela nova nasce com permissão total para o visitante e para quem tem login (o padrão
antigo do Supabase). Quem não quer o achado de escrita do visitante revoga a escrita na própria migration.

## Cobertura: o que não rodou baixa o teto

Cada camada sai num de quatro estados. O que não foi testado nunca vira "sem problema": baixa o teto da nota.

| Estado | Quando | Desconto no teto |
|---|---|---|
| ✅ testado | a camada rodou inteira | 0 |
| ⚠️ parcial | parte rodou (ex.: sem `osv-scanner`, ou uma migration não aplicou) | 1,0 |
| ⛔ não testado | a ferramenta falta, falhou ou passou do tempo | 2,5 |
| ➖ não se aplica | não há o que conferir (ex.: sem `supabase/migrations`) | 2,5 |

Com as duas camadas fora (não testado ou não se aplica), não há nota: a saída é `3`. Cada camada fora vem com o motivo e o
comando que resolve (instalar o `gitleaks`, o `osv-scanner` ou o Postgres; conferir a migration que falhou).

## A régua r1

Em décimos inteiros, sem conta com vírgula:

1. **Base** = 10 menos o peso de cada achado vezes a contagem dele (a contagem para de pesar em 3):
   crítico 3,0 · alto 1,5 · médio 0,5 · baixo 0,1.
2. **Teto** = 10 menos os descontos da cobertura (tabela acima).
3. **Trava**: com algum crítico, a nota não passa de 2,0; com algum alto (e nenhum crítico), não passa de 5,0.
4. **Nota** = a menor das três, nunca abaixo de 0.

| Achado | Camada | Gravidade |
|---|---|---|
| Chave secreta no histórico do git | 1 | crítico |
| Chave secreta em código que vai ao navegador | 1 | crítico |
| Arquivo `.env` no repositório | 1 | alto |
| Arquivo `.env` fora do `.gitignore` | 1 | alto |
| Dependência com falha conhecida | 1 | alto |
| Tabela sem regra por linha (RLS) | 2 | crítico |
| Política aberta (`true`) para visitante ou para qualquer login | 2 | crítico |
| Visitante sem login com permissão de escrita | 2 | alto |
| Função com o poder do dono sem caminho de busca fixo | 2 | alto |

"O que corrigir primeiro" no relatório é a ordem que mais sobe a nota, achado a achado, com a nota que se alcança depois
de cada conserto.

## Contextos: estudo e oficial

| `--contexto` | 1ª linha do relatório | Exceções do repositório |
|---|---|---|
| `local` (padrão) | Rodada de estudo (na sua máquina) — não é a rodada oficial | valem (`.gitleaksignore`, allowlist do `gitleaks.toml`, `osv-scanner.toml`, comentário `gitleaks:allow`); o relatório diz quantas a rodada oficial vai ignorar |
| `actions-oidc` | Rodada oficial (GitHub Actions) | não valem: só a configuração do motor; as exceções são contadas no `resumo.json` |

A rodada de estudo serve para consertar antes; a nota que vale é a oficial. Uma exceção que esconde um achado na sua
máquina não esconde na rodada oficial.

## O que o motor nunca faz

- **Nunca grava o valor de uma chave.** O `gitleaks` roda com `--redact`, e o motor descarta da evidência o trecho
  achado, o e-mail, o autor e a mensagem do commit. O relatório diz o arquivo, o commit e a regra; o valor, não.
- **Nunca chama serviço.** Sem rede, a não ser a que o `gitleaks` e o `osv-scanner` fazem por conta própria (o
  `osv-scanner` consulta a base pública de falhas).
- **Nunca diz que o app está livre de falhas.** O relatório traz a frase de limite logo abaixo da nota.

## Consertos mais comuns

| Achado | Conserto (o relatório traz o comando) |
|---|---|
| Chave no histórico | é incidente: `references/INCIDENTE.md`, passo 1. Troque a chave no painel do serviço; apagar o arquivo não tira a chave dos commits antigos |
| Chave em código do navegador | mova a chamada para o servidor (função de borda) e troque a chave |
| `.env` versionado ou fora do `.gitignore` | `git rm --cached .env`, acrescente `.env*` ao `.gitignore` e troque as chaves que estavam nele |
| Dependência com falha | atualize o pacote que o relatório cita para uma versão sem a falha |
| Tabela sem RLS | `alter table <t> enable row level security;` e uma política por operação, restrita ao dono da linha |
| Política `true` | troque a condição por uma que compare o dono da linha com `auth.uid()` |
| Escrita do visitante | `revoke insert, update, delete on <t> from anon;` na migration |
| Função sem `search_path` | `alter function <f> set search_path = '';` (e nomes com o esquema dentro dela) |

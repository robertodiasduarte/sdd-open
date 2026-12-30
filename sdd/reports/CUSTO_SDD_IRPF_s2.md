# Custo — SDD_IRPF_s2

> Gerado por `sdd/bin/custo-feature.sh` em 2026-12-30 15:07 UTC. Só números: nenhum texto das sessões. Valores em US$; `n/d` = sem registro ou sem preço, nunca zero. O tempo ativo do total é o das sessões (o da revisão fica na linha dela).

| Fase | Execuções | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ | Tempo ativo |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| define | 1 | 54 | 42133 | 5947670 | 219176 | 0.0000 | n/d | 0h06m29s |
| ↳ modelo claude · claude-opus-5-6 | — | 54 | 42133 | 5947670 | 219176 | 0.0000 | n/d | — |
| design | 1 | 28 | 60794 | 3428748 | 446964 | 0.0000 | n/d | 0h08m26s |
| ↳ modelo claude · claude-opus-5-6 | — | 28 | 60794 | 3428748 | 446964 | 0.0000 | n/d | — |
| build | 1 | 330 | 312730 | 30376448 | 3185005 | 0.0000 | n/d | 0h42m46s |
| ↳ modelo claude · claude-opus-5-6 | — | 330 | 312730 | 30376448 | 3185005 | 0.0000 | n/d | — |
| release | 1 | 248 | 137431 | 28350159 | 1322927 | 0.0000 | n/d | 0h41m36s |
| ↳ modelo claude · claude-opus-5-6 | — | 248 | 137431 | 28350159 | 1322927 | 0.0000 | n/d | — |
| sem fase | 0 | 842 | 445315 | 92013740 | 3514857 | 0.0000 | n/d | 1h53m34s |
| ↳ modelo claude · claude-opus-5-6 | — | 842 | 445315 | 92013740 | 3514857 | 0.0000 | n/d | — |
| revisão | 10 | 8948499 | 363703 | 0 | 0 | 9.0822 | 81.9852 | 1h08m52s |
| ↳ modelo claude · claude-fable-5-2 | — | 2975501 | 146012 | 0 | 0 | 0.0000 | 54.7726 | — |
| ↳ modelo claude · claude-opus-5-5 | — | 1929632 | 88888 | 0 | 0 | 0.0000 | 18.1304 | — |
| ↳ modelo openrouter · deepseek/deepseek-v4-flash | — | 2118542 | 91250 | 0 | 0 | 0.1908 | 0.1908 | — |
| ↳ modelo openrouter · openai/gpt-6.1-sol | — | 1924824 | 37553 | 0 | 0 | 8.8914 | 8.8914 | — |
| **total** | 14 | 8950001 | 1362106 | 160116765 | 8688929 | 9.0822 | 81.9852 + n/d | 3h32m53s |

Voltas do Verify Gate: 7 (verde na 3ª).
Leitores de sessão: claude LIDO · codex SEM REGISTRO.
Fora da conta: 2 (sem preço: claude · claude-opus-5-6 (cache, precos-cache.tsv); sem preço: claude · claude-opus-5-6 (entrada e saída, precos.tsv)).
Modelos sem preço: 1 (claude · claude-opus-5-6) — copie o preço da página oficial do fornecedor para sdd/precos/, com a URL e a data.

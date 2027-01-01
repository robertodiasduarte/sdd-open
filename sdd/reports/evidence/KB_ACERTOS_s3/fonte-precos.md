# Página oficial de preços da Anthropic: linhas usadas na s3 da F107

- Endereço: https://platform.claude.com/docs/en/about-claude/pricing (baixado o texto em `pricing.md`, HTTP 200)
- Lida em: 2026-12-31
- SHA-256 do arquivo baixado: `04f664dbf11c8bcafb8317f951666f3b4d736c542b754cb82b47c92933d7d5c2`

Linhas copiadas à letra (o número antes dos dois-pontos é a linha do arquivo):

```text
15:| Model | Base input tokens | 5m cache writes | 1h cache writes | Cache hits and refreshes | Output tokens |
23:| Claude Opus 5.6 | $4 / MTok | $5 / MTok | $8 / MTok | $0.20 / MTok<sup>2</sup> | $20 / MTok |
32:| Claude Sonnet 5.6 | $2 / MTok | $2.50 / MTok | $4 / MTok | $0.10 / MTok<sup>2</sup> | $10 / MTok |
38:| Claude Haiku 5.5 (for prompts up to 100,000 tokens) | $0.10 / MTok | $0.125 / MTok | $0.20 / MTok | $0.01 / MTok | $0.50 / MTok |
39:| Claude Haiku 5.5 (for prompts over 100,000 tokens) | $0.50 / MTok | $0.625 / MTok | $1 / MTok | $0.05 / MTok | $2.50 / MTok |
44:*<sup>2 Cache hits and refreshes on Claude Opus 5.6, Claude Opus 5.5, Claude Sonnet 5.6, and Claude Sonnet 5.5 are priced at 0.05x the base input price.</sup>*
```

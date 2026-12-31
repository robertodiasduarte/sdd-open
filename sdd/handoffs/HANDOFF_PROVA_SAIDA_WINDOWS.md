# HANDOFF: PROVA_SAIDA_WINDOWS

## Ficha

| Attribute | Value |
|-----------|-------|
| **Feature** | PROVA_SAIDA_WINDOWS |
| **Objetivo** | A prova dos revisores (F106) imprimir em UTF-8 no Windows também quando outro programa a importa |
| **Status** | ✅ publicado; sem versão própria |
| **Verify Gate** | sem DEFINE; o da F106 s2 saiu 0 com `--strict` |

## Publicado

<!-- publicado:inicio (gerado por sdd/bin/ficha-publicado.py a partir de sdd/releases/; não edite à mão) -->
- 2026-12-31 · fix-1 · shipado · CONCERNS · deploy no-op · trilha curta · 6651a19a
<!-- publicado:fim -->

## Falta

- 🐛 Nada em aberto. O conserto saiu incompleto: tirou o ajuste do bloco `__main__`, que a guarda `test_f16w2_saida` exige, e a `main` reprovou. O `38518499` (v2.78.2) devolveu o ajuste. Causa: só os testes da F106 rodaram antes do envio, não a suíte inteira. Curadoria: 0 deltas (sem documentos).

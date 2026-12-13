// Relatório das duas plataformas: uma nota por painel, lado a lado, a menor primeiro (Decision 4 da S3).
// Cada parte já foi montada e conferida sozinha; aqui só se junta o texto, sem recalcular nota.
import { NOME_DA_PLATAFORMA, escreverMarkdown, escreverResumo, marcarDado, notaBr } from './relatorio.mjs';

export const FRASE_DAS_DUAS_NOTAS = 'São duas porque são dois painéis: comece pela menor.';

// partes: [{ relatorio, catalogo }]; a ordem de entrada desempata (Vercel antes da Cloudflare).
export function ordenarPelaMenorNota(partes) {
  return partes.map((parte, i) => ({ ...parte, i })).sort((a, b) => a.relatorio.nota - b.relatorio.nota || a.i - b.i);
}

const descerUmNivel = (markdown) => markdown.split('\n').map((l) => (l.startsWith('#') ? `#${l}` : l)).join('\n');

export function escreverMarkdownCombinado(partes) {
  const ordem = ordenarPelaMenorNota(partes);
  const nomes = ordem.map((p) => NOME_DA_PLATAFORMA[p.catalogo.plataforma]);
  const linhas = [`# Nota de segurança da plataforma — ${nomes.join(' e ')}`, '', '| Plataforma | Nota | Itens conferidos |', '|---|---|---|'];
  for (const p of ordem) {
    const { relatorio: r } = p;
    linhas.push(`| ${NOME_DA_PLATAFORMA[p.catalogo.plataforma]} (\`${r.app}\`) | **${notaBr(r.nota)} de 10**${r.teto_aplicado ? ' (teto 5)' : ''} | ${r.cobertura.lidos} de ${r.cobertura.total} |`);
  }
  linhas.push('', FRASE_DAS_DUAS_NOTAS, '');
  for (const p of ordem) linhas.push(descerUmNivel(escreverMarkdown(p.relatorio, p.catalogo, { comPlataformaNoPasso: true })));
  return linhas.join('\n');
}

export function escreverResumoCombinado(partes) {
  const ordem = ordenarPelaMenorNota(partes);
  const notas = ordem.map(({ catalogo, relatorio: r }) => `${catalogo.plataforma} ${notaBr(r.nota)} (${r.cobertura.lidos} de ${r.cobertura.total})`).join(' · ');
  const linhas = [`NOTAS ${notas} · ${FRASE_DAS_DUAS_NOTAS}`];
  for (const p of ordem) linhas.push(`PLATAFORMA ${p.catalogo.plataforma} ${marcarDado(p.relatorio.app)}`, p.resumo ?? escreverResumo(p.relatorio));
  return linhas.join('\n');
}

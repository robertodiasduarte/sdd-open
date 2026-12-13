// Roteiro: passos em ordem de prioridade do catálogo; a nota é recalculada a cada passo (simulação cumulativa).
import { calcularNota } from './nota.mjs';

const ACAO_POR_ESTADO = { falta: 'aplicar', nao_lido: 'conferir', plano_nao_tem: 'mudar_plano' };
const umaCasa = (n) => Math.round(n * 10) / 10;

export function montarRoteiro(itens, catalogo) {
  const porId = new Map(catalogo.itens.map((c) => [c.id, c]));
  const pendentes = itens.filter((i) => i.valido && i.estado !== 'feito');
  const planoPendente = pendentes.some((i) => i.id === 'PLANO');
  // O Pro libera o recurso, mas não o configura: o item vira passo próprio depois do PLANO e só pontua quando feito.
  // Item que pede plano acima do Pro (OWASP, Enterprise) continua como "mudar_plano".
  const liberadosPeloPlano = planoPendente
    ? pendentes.filter((i) => i.estado === 'plano_nao_tem' && porId.get(i.id).plano === 'pro').map((i) => i.id) : [];
  const passos = [...pendentes].sort((a, b) => porId.get(a.id).prioridade - porId.get(b.id).prioridade);

  let simulado = itens.map((i) => ({ ...i }));
  let notaAnterior = calcularNota(simulado).nota;
  return passos.map((passo, n) => {
    const libera = passo.id === 'PLANO' ? liberadosPeloPlano : [];
    simulado = simulado.map((i) => (i.id === passo.id ? { ...i, estado: 'feito' } : i));
    const notaApos = calcularNota(simulado).nota;
    const ficha = porId.get(passo.id).ficha;
    const etapa = {
      ordem: n + 1,
      id: passo.id,
      nome: passo.nome,
      acao: liberadosPeloPlano.includes(passo.id) ? 'aplicar' : ACAO_POR_ESTADO[passo.estado] ?? 'aplicar',
      caminho_painel: ficha.caminho_painel,
      como_fazer: ficha.como_fazer,
      pode_quebrar: ficha.custo,
      desfazer: ficha.desfazer,
      sobe: umaCasa(notaApos - notaAnterior),
      nota_apos: notaApos,
      libera,
      // Só a Cloudflare: os passos da Vercel guardam as chaves da S1, byte a byte.
      ...(catalogo.plataforma === 'cloudflare' ? {
        plataforma: 'cloudflare',
        ...(ficha.risco_alto ? { risco_alto: ficha.risco_alto } : {}),
        ...(ficha.teste_depois ? { teste_depois: ficha.teste_depois } : {}),
      } : {}),
    };
    notaAnterior = notaApos;
    return etapa;
  });
}

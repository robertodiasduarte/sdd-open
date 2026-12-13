// Nota de segurança da plataforma: 0 a 10, pesos 3/2/1, teto 5 enquanto faltar algum item essencial.
import { TETO_SEM_ESSENCIAL } from './estados.mjs';

const arredondar = (pontos, total) => (total === 0 ? 0 : Math.round((pontos * 100) / total) / 10);

export function calcularNota(itens) {
  const validos = itens.filter((i) => i.valido);
  const total = validos.reduce((s, i) => s + i.peso, 0);
  const pontos = validos.filter((i) => i.estado === 'feito').reduce((s, i) => s + i.peso, 0);
  const notaSemTeto = arredondar(pontos, total);
  const essenciaisPendentes = validos.filter((i) => i.nivel === 'essencial' && i.estado !== 'feito').map((i) => i.id);
  const tetoAplicado = essenciaisPendentes.length > 0 && notaSemTeto > TETO_SEM_ESSENCIAL;
  const lidos = validos.filter((i) => i.estado !== 'nao_lido');
  const porFonte = {};
  for (const i of lidos) porFonte[i.fonte] = (porFonte[i.fonte] ?? 0) + 1;
  return {
    pontos,
    total,
    nota: essenciaisPendentes.length > 0 ? Math.min(notaSemTeto, TETO_SEM_ESSENCIAL) : notaSemTeto,
    nota_sem_teto: notaSemTeto,
    teto_aplicado: tetoAplicado,
    teto_ativo: essenciaisPendentes.length > 0,
    essenciais_pendentes: essenciaisPendentes,
    cobertura: { lidos: lidos.length, total: validos.length, por_fonte: porFonte },
  };
}

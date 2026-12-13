import { test } from 'node:test';
import assert from 'node:assert/strict';
import { diagnosticarProjeto } from './apoio.mjs';
import { calcularNota } from '../../.agents/skills/sdd-seguranca-plataforma/scripts/lib/nota.mjs';

// Gabarito do time-exemplo (data 12/12/2026). app-interno vai com as respostas de respostas-app-interno.json.
const GABARITO = [
  { projeto: 'app-interno', tipo: 'interno', nota: 8.5, semTeto: 8.5, cobertura: [24, 25], pontos: { feitos: 50, total: 59 }, passo: ['VC-10', 'aplicar'] },
  { projeto: 'portal-cliente', tipo: 'cliente', nota: 5, semTeto: 7.0, cobertura: [16, 22], pontos: { feitos: 39, total: 56 }, passo: ['AC-08', 'conferir'] },
  { projeto: 'site-publico', tipo: 'publico', nota: 3.5, semTeto: 3.5, cobertura: [14, 20], pontos: { feitos: 18, total: 52 }, passo: ['VC-09', 'aplicar'] },
];

for (const g of GABARITO) {
  test(`AT-002 ${g.projeto} (${g.tipo}, 12/12) dá ${g.nota} com cobertura ${g.cobertura.join('/')}, ${g.pontos.feitos} de ${g.pontos.total} pontos e 1º passo ${g.passo[0]}`, async () => {
    const { codigo, relatorio } = await diagnosticarProjeto(g.projeto);
    assert.equal(codigo, 0);
    assert.equal(relatorio.tipo, g.tipo);
    assert.equal(relatorio.plano, 'pro');
    assert.equal(relatorio.nota, g.nota);
    assert.equal(calcularNota(relatorio.itens).nota_sem_teto, g.semTeto);
    assert.deepEqual([relatorio.cobertura.lidos, relatorio.cobertura.total], g.cobertura);
    assert.deepEqual(relatorio.pontos, g.pontos);
    assert.deepEqual([relatorio.roteiro[0].id, relatorio.roteiro[0].acao], g.passo);
  });
}

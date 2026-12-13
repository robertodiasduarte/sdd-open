import { test } from 'node:test';
import assert from 'node:assert/strict';
import { copiarFixture, diagnosticar, diagnosticarProjeto, comPlano } from './apoio.mjs';

const PROJETO = 'portal-cliente';

test('AT-004 releitura com --anterior mostra nota nova, anterior e delta por item', async () => {
  // Antes: o portal-cliente no Hobby e sem respostas. Depois: no Pro, com as perguntas essenciais respondidas.
  const { relatorio: antes } = await diagnosticar(await copiarFixture(PROJETO, { teams: comPlano('hobby') }), PROJETO);
  const respostas = { 'AC-08': 'sim', 'VC-12': 'sim', 'VC-22': 'sim' };
  const { relatorio: depois, markdown } = await diagnosticar(await copiarFixture(PROJETO), PROJETO, { respostas, anterior: JSON.parse(JSON.stringify(antes)) });
  assert.equal(depois.comparacao.nota_anterior, antes.nota);
  assert.ok(depois.nota > antes.nota);
  assert.equal(depois.comparacao.delta, Math.round((depois.nota - antes.nota) * 10) / 10);
  const mudaram = depois.comparacao.mudancas.map((m) => m.id).sort();
  assert.ok(mudaram.includes('AC-08') && mudaram.includes('PLANO'), mudaram.join(','));
  assert.ok(mudaram.includes('VC-22'), 'no Pro, o teto de gasto deixa de ser "plano não tem"');
  assert.match(markdown, new RegExp(`Antes ${antes.nota.toFixed(1).replace('.', ',')} → agora`));
});

test('AT-004 sem --anterior não há comparação', async () => {
  const { relatorio } = await diagnosticarProjeto(PROJETO);
  assert.equal(relatorio.comparacao, undefined);
});

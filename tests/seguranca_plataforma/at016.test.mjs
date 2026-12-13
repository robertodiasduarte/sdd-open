import { test } from 'node:test';
import assert from 'node:assert/strict';
import { escreverMarkdown } from '../../.agents/skills/sdd-seguranca-plataforma/scripts/lib/relatorio.mjs';
import { diagnosticarZona, itemCf, envelope, comFases, REGRA_WAF } from './apoio-cloudflare.mjs';

// A zona fictícia já está no Free; o Pro é feito numa cópia.
const pro = {
  zona: (atual) => envelope(atual.result.map((z) => ({ ...z, plan: { ...z.plan, legacy_id: 'pro', name: 'Pro Website' } }))),
  bots: (atual) => envelope({ ...atual.result, fight_mode: false, sbfm_definitely_automated: 'managed_challenge' }),
};

test('AT-004 Free para clientes: PLANO falta, OWASP "seu plano não tem" com a alternativa, nota até 5', async () => {
  const { relatorio, catalogo } = await diagnosticarZona();
  assert.equal(relatorio.plano, 'free');
  assert.equal(itemCf(relatorio, 'PLANO').estado, 'falta');
  const owasp = itemCf(relatorio, 'CF-12');
  assert.equal(owasp.estado, 'plano_nao_tem');
  const alternativa = catalogo.itens.find((i) => i.id === 'CF-12').alternativa;
  assert.ok(alternativa && owasp.detalhe.includes(alternativa));
  assert.ok(relatorio.nota <= 5);
  const md = escreverMarkdown(relatorio, catalogo);
  assert.match(md, /💲 seu plano não tem \| Regras da OWASP/);
  const plano = relatorio.roteiro.find((p) => p.id === 'PLANO');
  assert.deepEqual(plano.libera, ['CF-12']);
});

test('AT-004 Free para app interno também pede o Pro', async () => {
  const { relatorio } = await diagnosticarZona({ tipo: 'interno' });
  assert.equal(itemCf(relatorio, 'PLANO').estado, 'falta');
  assert.equal(itemCf(relatorio, 'CF-12').estado, 'plano_nao_tem');
});

test('AT-004 Free para site público: PLANO feito e itens de plano pago fora da nota', async () => {
  const { relatorio } = await diagnosticarZona({ tipo: 'publico' });
  assert.equal(itemCf(relatorio, 'PLANO').estado, 'feito');
  const owasp = itemCf(relatorio, 'CF-12');
  assert.equal(owasp.estado, 'nao_vale');
  assert.equal(owasp.valido, false);
});

test('AT-004 no Free, robôs pelo fight_mode e WAF gratuito ligado contam como feito', async () => {
  const { relatorio } = await diagnosticarZona();
  assert.equal(itemCf(relatorio, 'CF-18').estado, 'feito');
  assert.equal(itemCf(relatorio, 'CF-11').estado, 'feito');
});

test('AT-004 no Pro: PLANO feito, OWASP passa a ser lido (falta sem a regra, feito com ela) e o WAF gratuito sozinho não basta', async () => {
  const semRegras = await diagnosticarZona({ fixture: { alterar: pro } });
  assert.equal(semRegras.relatorio.plano, 'pro');
  assert.equal(itemCf(semRegras.relatorio, 'PLANO').estado, 'feito');
  assert.equal(itemCf(semRegras.relatorio, 'CF-12').estado, 'falta');
  assert.equal(itemCf(semRegras.relatorio, 'CF-11').estado, 'falta');
  assert.equal(itemCf(semRegras.relatorio, 'CF-18').estado, 'feito', 'no Pro os robôs vêm do sbfm');
  const owasp = { ...REGRA_WAF, id: 'regra-owasp', action_parameters: { id: 'gerenciado02' } };
  const comRegras = await diagnosticarZona({ fixture: { alterar: { ...pro, ...comFases({ 'fase-managed': [REGRA_WAF, owasp] }) } } });
  assert.equal(itemCf(comRegras.relatorio, 'CF-11').estado, 'feito');
  assert.equal(itemCf(comRegras.relatorio, 'CF-12').estado, 'feito');
});

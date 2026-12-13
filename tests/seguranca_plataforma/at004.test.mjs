import { test } from 'node:test';
import assert from 'node:assert/strict';
import { copiarFixture, diagnosticar, diagnosticarProjeto, item } from './apoio.mjs';

const SO_INTERNO = ['VC-02', 'VC-07', 'AC-07'];

for (const [projeto, tipo] of [['portal-cliente', 'cliente'], ['site-publico', 'publico']]) {
  test(`AT-004 ${tipo}: VC-02, VC-07 e AC-07 fora da nota e do roteiro`, async () => {
    const { relatorio } = await diagnosticarProjeto(projeto);
    assert.equal(relatorio.tipo, tipo);
    for (const id of SO_INTERNO) {
      assert.equal(item(relatorio, id).valido, false, id);
      assert.equal(item(relatorio, id).estado, 'nao_vale', id);
      assert.ok(!relatorio.roteiro.some((p) => p.id === id), `${id} no roteiro`);
    }
  });
}

test('AT-004 interno: VC-02, VC-07 e AC-07 entram como máximo (peso 1)', async () => {
  const { relatorio } = await diagnosticarProjeto('app-interno');
  for (const id of SO_INTERNO) {
    assert.equal(item(relatorio, id).valido, true, id);
    assert.equal(item(relatorio, id).peso, 1, id);
  }
  assert.equal(relatorio.pontos.total, 59);
});

test('AT-004 público: robôs de IA (VC-16) saem da nota', async () => {
  const { relatorio } = await diagnosticarProjeto('site-publico');
  assert.equal(item(relatorio, 'VC-16').valido, false);
});

test('AT-004 interno: a regra "só a rede do escritório" do app-interno conta como VC-07 feito', async () => {
  const { relatorio } = await diagnosticarProjeto('app-interno');
  assert.equal(item(relatorio, 'VC-07').estado, 'feito');
});

// Base sem Trusted IPs e sem regra por IP: o portal-cliente lido como app interno.
const PROJETO = 'portal-cliente';

test('AT-004 interno: regra do firewall que nega IP fora da lista conta como VC-07 feito', async () => {
  const pasta = await copiarFixture(PROJETO, { rules: (r) => ({ ...r, rules: [{ name: 'só escritório',
    conditionGroup: [{ conditions: [{ type: 'ip_address', op: 'inc', neg: true, value: ['203.0.113.0/24'] }] }],
    action: { mitigate: { action: 'deny' } } }] }) });
  const { relatorio } = await diagnosticar(pasta, PROJETO, { tipo: 'interno' });
  assert.equal(item(relatorio, 'VC-07').estado, 'feito');
});

test('AT-004 interno: sem regra por IP e sem Trusted IPs, VC-07 falta', async () => {
  const { relatorio } = await diagnosticar(await copiarFixture(PROJETO), PROJETO, { tipo: 'interno' });
  assert.equal(item(relatorio, 'VC-07').estado, 'falta');
});

test('AT-004 interno: regra que bloqueia um IP específico (condição sem negação) não conta como VC-07', async () => {
  const pasta = await copiarFixture(PROJETO, { rules: (r) => ({ ...r, rules: [{ name: 'bloqueia um IP',
    conditionGroup: [{ conditions: [{ type: 'ip_address', op: 'eq', value: '198.51.100.7' }] }],
    action: { mitigate: { action: 'deny' } } }] }) });
  const { relatorio } = await diagnosticar(pasta, PROJETO, { tipo: 'interno' });
  assert.notEqual(item(relatorio, 'VC-07').estado, 'feito');
});

test('AT-004 interno: regra por IP limitada a uma rota não conta como VC-07 (não vale para o app inteiro)', async () => {
  const pasta = await copiarFixture(PROJETO, { rules: (r) => ({ ...r, rules: [{ name: 'só /admin',
    conditionGroup: [{ conditions: [{ type: 'path', op: 'pre', value: '/admin' }, { type: 'ip_address', op: 'inc', neg: true, value: ['203.0.113.0/24'] }] }],
    action: { mitigate: { action: 'deny' } } }] }) });
  const { relatorio } = await diagnosticar(pasta, PROJETO, { tipo: 'interno' });
  assert.notEqual(item(relatorio, 'VC-07').estado, 'feito');
});

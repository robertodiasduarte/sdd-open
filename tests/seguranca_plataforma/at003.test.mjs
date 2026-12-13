import { test } from 'node:test';
import assert from 'node:assert/strict';
import { copiarFixture, diagnosticar, item, comPlano } from './apoio.mjs';

// O time-exemplo está no Pro; aqui a cópia do portal-cliente passa para o Hobby.
const PROJETO = 'portal-cliente';
const noHobby = (alterar = {}) => copiarFixture(PROJETO, { teams: comPlano('hobby'), ...alterar });
const RESPOSTAS_TUDO_SIM = { 'AC-08': 'sim', 'VC-12': 'sim', 'VC-11': 'sim', 'AC-05': 'sim', 'AC-06': 'sim' };

for (const tipo of ['cliente', 'interno']) {
  test(`AT-004 Hobby + ${tipo}: PLANO falta, VC-17 e VC-22 plano_nao_tem, teto ativo`, async () => {
    const { relatorio } = await diagnosticar(await noHobby(), PROJETO, { tipo });
    assert.equal(relatorio.plano, 'hobby');
    assert.equal(item(relatorio, 'PLANO').estado, 'falta');
    assert.equal(item(relatorio, 'VC-17').estado, 'plano_nao_tem');
    assert.equal(item(relatorio, 'VC-22').estado, 'plano_nao_tem');
    assert.equal(relatorio.teto_aplicado, true);
    assert.ok(relatorio.nota <= 5);
  });
}

test('AT-004 Hobby + tudo o mais feito: a nota fica presa em 5,0', async () => {
  const { relatorio } = await diagnosticar(await noHobby(), PROJETO, { respostas: RESPOSTAS_TUDO_SIM });
  assert.ok(relatorio.nota === 5, `nota ${relatorio.nota}`);
  assert.equal(relatorio.teto_aplicado, true);
  assert.deepEqual(relatorio.essenciais_pendentes, ['PLANO', 'VC-22'], 'só o que o Hobby não tem fica pendente');
});

test('AT-004 Hobby + público: PLANO conta como feito', async () => {
  const { relatorio } = await diagnosticar(await noHobby(), PROJETO, { tipo: 'publico' });
  assert.equal(item(relatorio, 'PLANO').estado, 'feito');
});

test('AT-004 site público no Hobby com tudo feito não fica preso no teto; VC-22 sai da nota', async () => {
  const { relatorio } = await diagnosticar(await noHobby(), PROJETO, { tipo: 'publico', respostas: RESPOSTAS_TUDO_SIM });
  assert.equal(item(relatorio, 'VC-22').estado, 'nao_vale');
  assert.equal(relatorio.teto_aplicado, false);
  assert.ok(relatorio.nota > 5, `nota ${relatorio.nota}`);
});

import { test } from 'node:test';
import assert from 'node:assert/strict';
import { rm } from 'node:fs/promises';
import { mkdtempSync, cpSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { copiarFixture, diagnosticar, diagnosticarProjeto, item, rodarCli, SCOPE, DATA, TEAM_ID, FIXTURES_VERCEL, ARQUIVO_RESPOSTAS } from './apoio.mjs';
import { criarExecutorCli, montarComando } from '../../.agents/skills/sdd-seguranca-plataforma/scripts/lib/executor.mjs';

// Base: portal-cliente (cliente, sem respostas), salvo onde o teste diz outro projeto.
const PROJETO = 'portal-cliente';
const CTX = { scope: SCOPE, app: PROJETO, teamId: TEAM_ID };
const saidaNova = () => mkdtempSync(join(tmpdir(), 'seg-plat-'));

test('AT-005 firewall com not_found: VC-15, VC-16, VC-17 nao_lido, nunca feito', async () => {
  const pasta = await copiarFixture(PROJETO, { firewall: { __erro__: 'not_found', mensagem: 'Seawall Config not found' } });
  const { relatorio } = await diagnosticar(pasta, PROJETO);
  for (const id of ['VC-15', 'VC-16', 'VC-17']) assert.equal(item(relatorio, id).estado, 'nao_lido', id);
  assert.equal(relatorio.cobertura.lidos, 13, 'os 3 itens do firewall saem da cobertura de 16');
});

test('AT-005 firewall ligado mas leitura falha: nao_lido não vira feito', async () => {
  const pasta = await copiarFixture(PROJETO, { rules: { __erro__: 'erro', mensagem: 'timeout' } });
  const { relatorio } = await diagnosticar(pasta, PROJETO);
  assert.equal(item(relatorio, 'VC-14').estado, 'nao_lido');
  assert.equal(item(relatorio, 'VC-18').estado, 'nao_lido');
});

test('AT-005 lista de regras com item inválido (null) vira nao_lido, nunca feito', async () => {
  const pasta = await copiarFixture(PROJETO, { rules: (r) => ({ ...r, rules: [null] }) });
  const { relatorio } = await diagnosticar(pasta, PROJETO);
  assert.equal(item(relatorio, 'VC-14').estado, 'nao_lido');
  assert.equal(item(relatorio, 'VC-18').estado, 'nao_lido');
});

test('AT-005 app interno sem Trusted IPs e com leitura das regras falhando: VC-07 nao_lido, não falta', async () => {
  const pasta = await copiarFixture('app-interno', { rules: { __erro__: 'erro', mensagem: 'timeout' } });
  const { relatorio } = await diagnosticar(pasta, 'app-interno');
  assert.equal(item(relatorio, 'VC-07').estado, 'nao_lido');
});

test('AT-005 resposta ausente (comando que saiu ≠ 0): itens da leitura nao_lido e pontuam 0', async () => {
  const pasta = await copiarFixture('app-interno');
  await rm(join(pasta, 'envs.json'), { force: true });
  const { relatorio } = await diagnosticar(pasta, 'app-interno');
  for (const id of ['VC-08', 'VC-09', 'VC-10']) assert.equal(item(relatorio, id).estado, 'nao_lido', id);
  const { relatorio: inteiro } = await diagnosticarProjeto('app-interno');
  assert.ok(relatorio.nota < inteiro.nota);
});

test('AT-005 sem login: sai com código 3 e os passos de entrar', async () => {
  const pasta = await copiarFixture(PROJETO, { whoami: { __erro__: 'not_authorized', mensagem: 'not logged in' } });
  const r = await diagnosticar(pasta, PROJETO);
  assert.equal(r.codigo, 3);
  assert.match(r.mensagem, /vercel login/);
});

test('AT-005 sem CLI no computador: o programa sai com código 3 e ensina a instalar', () => {
  const r = rodarCli(['--tipo', 'cliente', '--scope', SCOPE, '--projeto', PROJETO, '--saida', join(tmpdir(), 'seg-plat-nao-usar')], { PATH: '/caminho-sem-vercel' });
  assert.equal(r.codigo, 3);
  assert.match(r.stderr, /npm install -g vercel/);
});

test('AT-005 checagem da Vercel que falha deixa VC-09 nao_lido, nunca feito', async () => {
  const pasta = await copiarFixture(PROJETO, { 'security-check': { __erro__: 'erro', mensagem: 'timeout' } });
  const { relatorio } = await diagnosticar(pasta, PROJETO);
  assert.equal(item(relatorio, 'VC-09').estado, 'nao_lido');
});

test('AT-005 CLI que sai 0 com corpo de erro vira leitura falha', async () => {
  const executor = criarExecutorCli({ processo: (_b, _a, _o, cb) => cb(null, '{"error":{"code":"not_found","message":"x"}}', '') });
  const r = await executor.rodar(montarComando('firewall', CTX), CTX);
  assert.equal(r.ok, false);
  assert.equal(r.erro, 'corpo_de_erro');
});

for (const [arquivo, conteudo, ids] of [
  ['envs', {}, ['VC-08', 'VC-10']],
  ['rules', { managed: [] }, ['VC-14', 'VC-18']],
  ['vulns', { outra: 'coisa' }, ['VC-24']],
  ['teams', { teams: [{ slug: 'outro-time', plan: 'pro', current: true }] }, ['PLANO']],
]) {
  test(`AT-005 resposta em formato inesperado (${arquivo}) vira nao_lido`, async () => {
    const pasta = await copiarFixture(PROJETO, { [arquivo]: conteudo });
    const { relatorio } = await diagnosticar(pasta, PROJETO);
    for (const id of ids) assert.equal(item(relatorio, id).estado, 'nao_lido', id);
  });
}

test('AT-005 --fixture apontando direto para a amostra dá a mesma nota do gabarito', () => {
  const r = rodarCli(['--tipo', 'interno', '--scope', SCOPE, '--projeto', 'app-interno', '--data', DATA,
    '--respostas', ARQUIVO_RESPOSTAS, '--fixture', join(FIXTURES_VERCEL, 'app-interno'), '--saida', saidaNova()]);
  assert.equal(r.codigo, 0, r.stderr);
  assert.match(r.stdout, /^NOTA 8,5 de 10/m);
  assert.match(r.stdout, /^COBERTURA 24\/25/m);
});

test('AT-005 erro inesperado sai com código 2, não com o 1 de segredo', async () => {
  const pasta = await copiarFixture(PROJETO);
  const r = rodarCli(['--tipo', 'cliente', '--scope', SCOPE, '--projeto', PROJETO, '--data', DATA,
    '--fixture', pasta, '--saida', join(pasta, 'teams.json')]);
  assert.equal(r.codigo, 2, r.stderr);
  assert.match(r.stderr, /Nada foi gravado/);
});

test('AT-005 variável sem tipo na resposta vira nao_lido, não feito', async () => {
  const pasta = await copiarFixture(PROJETO, { envs: { envs: [{ key: 'DB_PASSWORD', target: ['production'] }] } });
  const { relatorio } = await diagnosticar(pasta, PROJETO);
  for (const id of ['VC-08', 'VC-09', 'VC-10']) assert.equal(item(relatorio, id).estado, 'nao_lido', id);
});

test('AT-005 CLI instalada mas whoami falha: código 3 sem mandar reinstalar', async () => {
  const pasta = await copiarFixture(PROJETO, { whoami: { __erro__: 'erro', mensagem: 'rede' } });
  const r = rodarCli(['--tipo', 'cliente', '--scope', SCOPE, '--projeto', PROJETO, '--data', DATA, '--fixture', pasta]);
  assert.equal(r.codigo, 3);
  assert.match(r.stderr, /não consegui confirmar a conta/);
  assert.doesNotMatch(r.stderr, /npm install/);
});

test('AT-005 teamId fora do formato: só a leitura do projeto vira nao_lido e o diagnóstico termina', async () => {
  const pasta = await copiarFixture(PROJETO, { teams: (t) => ({ teams: t.teams.map((x) => ({ ...x, id: 'team_x&decrypt=true' })) }) });
  const { codigo, relatorio } = await diagnosticar(pasta, PROJETO);
  assert.equal(codigo, 0);
  assert.equal(item(relatorio, 'VC-03').estado, 'nao_lido');
  assert.equal(item(relatorio, 'AC-01').estado, 'feito', 'as outras leituras seguem valendo');
});

test('AT-005 --scope que não é slug de time: plano nao_lido e AVISO com o motivo', () => {
  const r = rodarCli(['--tipo', 'cliente', '--scope', 'time-x', '--projeto', PROJETO, '--data', DATA,
    '--fixture', join(FIXTURES_VERCEL, PROJETO), '--saida', saidaNova()]);
  assert.equal(r.codigo, 0, r.stderr);
  assert.match(r.stdout, /AVISO o --scope "time-x" não é o slug de nenhum time/);
});

test('AT-005 vulnerabilidade sem severidade vira nao_lido, não feito (VC-24)', async () => {
  const pasta = await copiarFixture(PROJETO, { vulns: { vulnerabilities: [{ id: 'x', status: 'open' }] } });
  const { relatorio } = await diagnosticar(pasta, PROJETO);
  assert.equal(item(relatorio, 'VC-24').estado, 'nao_lido');
});

test('AT-005 leitura dos times que falha não imprime o texto da CLI como AVISO', () => {
  const pasta = mkdtempSync(join(tmpdir(), 'seg-plat-teams-'));
  cpSync(join(FIXTURES_VERCEL, PROJETO), pasta, { recursive: true });
  writeFileSync(join(pasta, 'teams.json'), JSON.stringify({ __erro__: 'erro', mensagem: 'texto da CLI ISCA_TEAMS_77' }));
  const r = rodarCli(['--tipo', 'cliente', '--scope', SCOPE, '--projeto', PROJETO, '--data', DATA,
    '--fixture', pasta, '--saida', saidaNova()]);
  assert.equal(r.codigo, 0, r.stderr);
  assert.ok(!r.stdout.includes('ISCA_TEAMS_77') && !r.stderr.includes('ISCA_TEAMS_77'));
});

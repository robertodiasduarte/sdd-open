import { test } from 'node:test';
import assert from 'node:assert/strict';
import { criarExecutorCli, criarExecutorFixture, validarComando, montarComando, comandoDoSistema, CHAVES_DE_LEITURA } from '../../.agents/skills/sdd-seguranca-plataforma/scripts/lib/executor.mjs';
import { diagnosticar, diagnosticarProjeto, copiarFixture, SCOPE, TEAM_ID } from './apoio.mjs';

const APP = 'portal-cliente';
const CTX = { scope: SCOPE, app: APP, teamId: TEAM_ID };
const PROIBIDOS = [
  ['--scope', SCOPE, 'project', 'protection', 'enable', APP],
  ['--scope', SCOPE, 'project', 'protection', 'disable', APP, '--sso'],
  ['--scope', SCOPE, 'firewall', 'rules', 'add', '--project', APP],
  ['--scope', SCOPE, 'firewall', 'publish', '--project', APP],
  ['--scope', SCOPE, 'firewall', 'discard', '--project', APP],
  ['--scope', SCOPE, 'firewall', 'attack-mode', 'enable', '--project', APP],
  ['--scope', SCOPE, 'env', 'pull', '.env', '-p', APP],
  ['--scope', SCOPE, 'env', 'rm', 'X', '-p', APP],
  ['--scope', SCOPE, 'project', 'update', APP],
  ['--scope', SCOPE, 'remove', APP],
  ['--scope', SCOPE, 'api', `/v9/projects/${APP}?teamId=${TEAM_ID}`, '-X', 'PATCH', '--raw'],
  ['--scope', SCOPE, 'api', `/v9/projects/${APP}?teamId=${TEAM_ID}`, '-X', 'GET', '--raw', '-F', 'name=x'],
  ['--scope', SCOPE, 'api', `/v10/projects/${APP}/env`, '-X', 'GET', '--raw'],
  ['--scope', 'outro-time;whoami', 'whoami'],
];

test('AT-004 todo comando de escrita é recusado sem abrir processo e fica registrado', async () => {
  let abertos = 0;
  const executor = criarExecutorCli({ processo: (_b, _a, _o, cb) => { abertos += 1; cb(null, '{}', ''); } });
  for (const args of PROIBIDOS) {
    assert.equal(validarComando(args, CTX).ok, false, args.join(' '));
    const r = await executor.rodar(args, CTX);
    assert.equal(r.recusado, true, args.join(' '));
  }
  assert.equal(abertos, 0);
  assert.equal(executor.recusas.length, PROIBIDOS.length);
});

test('AT-004 os 10 modelos de leitura passam e montar com texto inválido falha', () => {
  assert.equal(CHAVES_DE_LEITURA.length, 10);
  for (const chave of CHAVES_DE_LEITURA) assert.equal(validarComando(montarComando(chave, CTX), CTX).ok, true, chave);
  assert.throws(() => montarComando('protection', { ...CTX, app: 'x; vercel env pull' }));
  assert.throws(() => montarComando('apagar', CTX));
});

test('AT-004 leitura normal não registra recusa nem chama nada fora da lista', async () => {
  const { relatorio, executor } = await diagnosticarProjeto(APP);
  assert.equal(relatorio.recusas.length, 0);
  assert.ok(executor.chamadas.every((c) => CHAVES_DE_LEITURA.includes(c)));
});

test('AT-004 recusa de comando aparece no relatorio.json e no relatorio.md', async () => {
  const executor = criarExecutorFixture(await copiarFixture(APP));
  const r = await executor.rodar(['--scope', SCOPE, 'firewall', 'attack-mode', 'enable', '--project', APP], CTX);
  assert.equal(r.recusado, true);
  const { relatorio, markdown, json } = await diagnosticar(null, APP, { executor });
  assert.equal(relatorio.recusas.length, 1);
  assert.match(JSON.parse(json).recusas[0].comando, /attack-mode enable/);
  assert.match(markdown, /attack-mode enable/);
});

test('AT-004 no Windows o comando vai pelo cmd.exe com vercel.cmd e os mesmos argumentos', () => {
  const args = montarComando('whoami', CTX);
  assert.deepEqual(comandoDoSistema('vercel', args, 'win32'), { arquivo: 'cmd.exe', argumentos: ['/d', '/s', '/c', 'vercel.cmd', ...args] });
  assert.deepEqual(comandoDoSistema('vercel', args, 'darwin'), { arquivo: 'vercel', argumentos: args });
});

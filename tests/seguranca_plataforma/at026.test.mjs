// Consertos da revisão externa do Build da F63 (rodada 4): cada prova falha no código anterior.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { mkdtemp, readFile, readdir } from 'node:fs/promises';
import { join } from 'node:path';
import { tmpdir } from 'node:os';
import { copiarFixture, rodarCli, SCOPE, DATA } from './apoio.mjs';
import { TOKEN_ISCA } from './apoio-cloudflare.mjs';
import { REGRAS_CLOUDFLARE } from '../../.agents/skills/sdd-seguranca-plataforma/scripts/lib/cloudflare/regras.mjs';

test('AT-005 segredo de 3 caracteres de variável cifrada não sai no nome de outra variável', async () => {
  const valor = ['Q', '7z'].join('');
  const pasta = await copiarFixture('portal-cliente', {
    envs: (e) => ({ envs: [...e.envs,
      { key: 'DB_PIN', type: 'encrypted', value: valor, target: ['production'] },
      { key: `NEXT_PUBLIC_${valor}_SECRET`, type: 'plain', value: 'x', target: ['production'] }] }),
  });
  const saida = join(await mkdtemp(join(tmpdir(), 'seg-plat-3-')), 'rel');
  const r = rodarCli(['--tipo', 'cliente', '--scope', SCOPE, '--projeto', 'portal-cliente', '--fixture', pasta, '--data', DATA, '--saida', saida]);
  const gravados = await Promise.all((await readdir(saida).catch(() => [])).map((f) => readFile(join(saida, f), 'utf8')));
  for (const texto of [r.stdout, r.stderr, ...gravados]) assert.ok(!texto.includes(valor), 'o valor nunca sai');
});

test('AT-005 token colado em --ficha não volta no erro', () => {
  const r = rodarCli(['--ficha', TOKEN_ISCA]);
  assert.equal(r.codigo, 64);
  assert.ok(!r.stdout.includes(TOKEN_ISCA) && !r.stderr.includes(TOKEN_ISCA));
  assert.match(rodarCli(['--ficha', 'XX-99']).stderr, /ficha não encontrada: XX-99/);
});

test('AT-004 CF-14: bloquear só o .env (ou só o wp-config) não conta como os dois', () => {
  const regra = (action, expression) => ({ ativa: true, action, expression, descricao: '', executa: null, cabecalhos: null,
    desligaPorOverride: false, pulaORestoDaFase: false });
  const base = [regra('block', '(http.request.uri.path eq "/xmlrpc.php")'), regra('managed_challenge', '(http.request.uri.path eq "/wp-login.php")')];
  const cf14 = (...extras) => REGRAS_CLOUDFLARE['CF-14']({ estado: { fases: { custom: [...base, ...extras] } } }).estado;
  assert.equal(cf14(regra('block', '(http.request.uri.path contains ".env")')), 'falta');
  assert.equal(cf14(regra('block', '(http.request.uri.path contains "wp-config")')), 'falta');
  assert.equal(cf14(regra('block', '(http.request.uri.path contains ".env")'), regra('block', '(http.request.uri.path contains "wp-config")')), 'feito');
});

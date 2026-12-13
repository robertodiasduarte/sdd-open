// Consertos da revisão externa do Build da F63 (rodada 3): cada prova falha no código anterior.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { mkdtemp, readFile, readdir, symlink } from 'node:fs/promises';
import { spawnSync } from 'node:child_process';
import { join } from 'node:path';
import { tmpdir } from 'node:os';
import { copiarFixture, rodarCli, SCOPE, DATA, RAIZ_SKILL } from './apoio.mjs';
import { ZONA, envelope, diagnosticarZona, itemCf } from './apoio-cloudflare.mjs';
import { REGRAS_CLOUDFLARE } from '../../.agents/skills/sdd-seguranca-plataforma/scripts/lib/cloudflare/regras.mjs';

test('AT-005 variável malformada no meio da lista não deixa sem máscara o valor das que vêm depois', async () => {
  const valor = ['Zq9', 'w4'].join('');
  const pasta = await copiarFixture('portal-cliente', {
    envs: (e) => ({ envs: [{ key: 'QUEBRADA', value: 'x', target: ['production'] }, ...e.envs,
      { key: 'DB_PASSWORD', type: 'plain', value: valor, target: ['production'] }] }),
    rules: (r) => ({ ...r, rules: [{ name: `libera ${valor}`, action: { mitigate: { action: 'log' } } }] }),
  });
  const saida = await mkdtemp(join(tmpdir(), 'seg-plat-malformada-'));
  const r = rodarCli(['--tipo', 'cliente', '--scope', SCOPE, '--projeto', 'portal-cliente', '--fixture', pasta, '--data', DATA, '--saida', saida]);
  const gravados = await Promise.all((await readdir(saida)).map((f) => readFile(join(saida, f), 'utf8')));
  for (const texto of [r.stdout, r.stderr, ...gravados]) assert.ok(!texto.includes(valor), 'o valor nunca sai');
});

const regra = (campos) => ({ ativa: true, action: 'block', expression: 'true', descricao: '', executa: null, cabecalhos: null,
  desligaPorOverride: false, pulaORestoDaFase: false, ...campos });

test('AT-004 CF-14: regra que nega o caminho (ne, !=) não é bloqueio do caminho', () => {
  const custom = (xmlrpc) => [regra({ expression: xmlrpc }),
    regra({ action: 'managed_challenge', expression: '(http.request.uri.path eq "/wp-login.php")' }),
    regra({ expression: '(http.request.uri.path contains ".env" or http.request.uri.path contains "wp-config")' })];
  const cf14 = (xmlrpc) => REGRAS_CLOUDFLARE['CF-14']({ estado: { fases: { custom: custom(xmlrpc) } } }).estado;
  assert.equal(cf14('(http.request.uri.path eq "/xmlrpc.php")'), 'feito');
  assert.equal(cf14('(http.request.uri.path ne "/xmlrpc.php")'), 'falta');
  assert.equal(cf14('(http.request.uri.path != "/xmlrpc.php")'), 'falta');
});

test('AT-004 CF-16: atalho (bookmark) no Access não é login na frente do site; self-hosted é', async () => {
  const comApps = (apps) => ({ fixture: { alterar: { access: () => envelope(apps) } }, tipo: 'interno' });
  const atalho = await diagnosticarZona(comApps([{ type: 'bookmark', domain: `painel.${ZONA}` }]));
  assert.equal(itemCf(atalho.relatorio, 'CF-16').estado, 'falta');
  const proprio = await diagnosticarZona(comApps([{ type: 'self_hosted', domain: `painel.${ZONA}/admin` }]));
  assert.equal(itemCf(proprio.relatorio, 'CF-16').estado, 'feito');
});

test('AT-004 CF-22: o roteiro liga o envio na Cloudflare antes de o servidor exigir, e desfaz na ordem inversa', async () => {
  const catalogo = JSON.parse(await readFile(join(RAIZ_SKILL, 'references', 'catalogo-cloudflare.json'), 'utf8'));
  const { ficha } = catalogo.itens.find((i) => i.id === 'CF-22');
  assert.ok(ficha.como_fazer.indexOf('Ligue a opção na Cloudflare') >= 0);
  assert.ok(ficha.como_fazer.indexOf('Ligue a opção na Cloudflare') < ficha.como_fazer.indexOf('exigi-lo'));
  assert.ok(ficha.desfazer.indexOf('exigência no servidor') < ficha.desfazer.indexOf('desligue a opção'));
});

test('AT-005 chamado por um link simbólico, o diagnóstico roda (não sai 0 calado)', { skip: process.platform === 'win32' && 'link simbólico pede privilégio no Windows' }, async () => {
  const pasta = await mkdtemp(join(tmpdir(), 'seg-plat-link-'));
  const link = join(pasta, 'diagnostico.mjs');
  await symlink(join(RAIZ_SKILL, 'scripts', 'diagnostico.mjs'), link);
  const r = spawnSync(process.execPath, [link, '--tipo', 'cliente', '--opcao-inventada', 'x'], { encoding: 'utf8' });
  assert.equal(r.status, 64, r.stderr);
  assert.match(r.stderr, /opção desconhecida/);
});

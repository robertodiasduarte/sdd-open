// Consertos da revisão externa do Build da F63 (rodada 1): cada prova falha no código anterior.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { mkdtemp, readFile, readdir, writeFile } from 'node:fs/promises';
import { join } from 'node:path';
import { tmpdir } from 'node:os';
import { copiarFixture, rodarCli, SCOPE, DATA } from './apoio.mjs';
import { ZONA, FIXTURE_ZONA, DATA_CF, TOKEN_ISCA, envelope, diagnosticarZona, itemCf } from './apoio-cloudflare.mjs';
import { criarExecutorCli, ambienteDaCli } from '../../.agents/skills/sdd-seguranca-plataforma/scripts/lib/executor.mjs';

const rodarVercel = (pasta, saida, projeto = 'portal-cliente') =>
  rodarCli(['--tipo', 'cliente', '--scope', SCOPE, '--projeto', projeto, '--fixture', pasta, '--data', DATA, '--saida', saida]);

test('AT-005 token colado como argumento solto não aparece nem no stderr', () => {
  const env = { ...process.env };
  delete env.SEGURANCA_CF_TOKEN;
  const r = rodarCli(['--plataforma', 'cloudflare', '--tipo', 'cliente', '--zona', ZONA, '--fixture-cloudflare', FIXTURE_ZONA,
    '--data', DATA_CF, TOKEN_ISCA], env);
  assert.equal(r.codigo, 64, r.stderr);
  assert.ok(!r.stdout.includes(TOKEN_ISCA) && !r.stderr.includes(TOKEN_ISCA), 'o erro de uso não repete o argumento');
});

test('AT-005 opção desconhecida é citada pelo nome, sem o valor', () => {
  const r = rodarCli(['--tipo', 'cliente', '--opcao-inventada', 'valor-qualquer-123']);
  assert.equal(r.codigo, 64);
  assert.match(r.stderr, /opção desconhecida: --opcao-inventada/);
  assert.ok(!r.stderr.includes('valor-qualquer-123'));
});

test('AT-005 nome de variável que traz o valor de um segredo é mascarado', async () => {
  const pasta = await copiarFixture('portal-cliente', {
    envs: (e) => ({ envs: [...e.envs,
      { key: 'DB_PASSWORD', type: 'plain', value: 'Xk7q2', target: ['production'] },
      { key: 'NEXT_PUBLIC_Xk7q2_SECRET', type: 'plain', value: 'x', target: ['production'] }] }),
  });
  const saida = await mkdtemp(join(tmpdir(), 'seg-plat-nome-'));
  const r = rodarVercel(pasta, saida);
  assert.equal(r.codigo, 0, r.stderr);
  const json = await readFile(join(saida, 'relatorio.json'), 'utf8');
  const md = await readFile(join(saida, 'relatorio.md'), 'utf8');
  for (const texto of [r.stdout, r.stderr, json, md]) assert.ok(!texto.includes('Xk7q2'));
});

test('AT-005 IP ou e-mail copiado da conta da Vercel para a saída: o programa para (1) sem gravar', async () => {
  const email = ['contato', '@', 'empresa.example'].join('');
  for (const nome of [`regra de ${email}`, 'libera 192.0.2.44', 'libera 2001:db8::7']) {
    const pasta = await copiarFixture('portal-cliente', {
      rules: (r) => ({ ...r, rules: [{ name: nome, action: { mitigate: { action: 'log' } } }] }),
    });
    const saida = await mkdtemp(join(tmpdir(), 'seg-plat-ip-'));
    const r = rodarVercel(pasta, saida);
    assert.equal(r.codigo, 1, `${nome}: ${r.stderr}`);
    assert.deepEqual(await readdir(saida), []);
  }
});

test('AT-004 CF-06: o site num A sem proxy (e nenhum com proxy) deixa o servidor à vista', async () => {
  const semProxy = (atual) => envelope(atual.result.map((r) => (r.type === 'A' || r.type === 'CNAME' ? { ...r, proxied: false } : r)));
  const r = await diagnosticarZona({ fixture: { alterar: { dns: semProxy } } });
  assert.equal(r.codigo, 0, r.mensagem);
  const cf06 = itemCf(r.relatorio, 'CF-06');
  assert.equal(cf06.estado, 'falta');
  assert.ok(cf06.nomes_da_conta.some((n) => n.includes(ZONA)));
});

test('AT-004 CF-06: registro de outro nome sem proxy (e-mail, painel) não acusa o site', async () => {
  const comMail = (atual) => envelope([...atual.result, { id: 'registro99', type: 'A', name: `mail.${ZONA}`, content: '192.0.2.99', proxied: false }]);
  const r = await diagnosticarZona({ fixture: { alterar: { dns: comMail } } });
  assert.equal(itemCf(r.relatorio, 'CF-06').estado, 'feito');
});

test('AT-005 o token da Cloudflare nunca vai para o processo da Vercel CLI', async () => {
  assert.ok(!('SEGURANCA_CF_TOKEN' in ambienteDaCli({ SEGURANCA_CF_TOKEN: TOKEN_ISCA, PATH: '/bin' })));
  const vistos = [];
  const processo = (_arquivo, _args, opcoes, fim) => { vistos.push(opcoes.env); fim(null, '{}', ''); };
  const anterior = process.env.SEGURANCA_CF_TOKEN;
  process.env.SEGURANCA_CF_TOKEN = TOKEN_ISCA;
  try {
    await criarExecutorCli({ processo }).ler('versao', {});
  } finally {
    if (anterior === undefined) delete process.env.SEGURANCA_CF_TOKEN; else process.env.SEGURANCA_CF_TOKEN = anterior;
  }
  assert.equal(vistos.length, 1);
  assert.ok(!('SEGURANCA_CF_TOKEN' in vistos[0]));
  assert.equal(vistos[0].FORCE_COLOR, '0');
});

test('AT-004 só a pasta que o programa cria ganha o .gitignore; pasta que já existia fica como estava', async () => {
  const pasta = await copiarFixture('portal-cliente');
  const saida = join(await mkdtemp(join(tmpdir(), 'seg-plat-git-')), 'seguranca-plataforma');
  const r = rodarVercel(pasta, saida);
  assert.equal(r.codigo, 0, r.stderr);
  assert.equal(await readFile(join(saida, '.gitignore'), 'utf8'), '*\n');
  // --saida . num projeto: um * ali tiraria do git o projeto inteiro
  const projeto = await mkdtemp(join(tmpdir(), 'seg-plat-git2-'));
  assert.equal(rodarVercel(pasta, projeto).codigo, 0);
  assert.ok(!(await readdir(projeto)).includes('.gitignore'));
  const comArquivo = await mkdtemp(join(tmpdir(), 'seg-plat-git3-'));
  await writeFile(join(comArquivo, '.gitignore'), 'meu\n');
  assert.equal(rodarVercel(pasta, comArquivo).codigo, 0);
  assert.equal(await readFile(join(comArquivo, '.gitignore'), 'utf8'), 'meu\n');
});

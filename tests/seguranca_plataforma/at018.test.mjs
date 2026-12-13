import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFile, readdir, mkdtemp } from 'node:fs/promises';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { copiarFixture, rodarCli, SCOPE, DATA } from './apoio.mjs';
import { FIXTURE_ZONA, ZONA, TOKEN_ISCA, ARGS_DO_GABARITO } from './apoio-cloudflare.mjs';
import { FRASE_DAS_DUAS_NOTAS } from '../../.agents/skills/sdd-seguranca-plataforma/scripts/lib/relatorio-combinado.mjs';

// Combinado do gabarito: portal-cliente (Vercel 5,0) com a zona escritorio-modelo.example (Cloudflare 4,9).
const PROJETO = 'portal-cliente';
const env = { ...process.env, SEGURANCA_CF_TOKEN: TOKEN_ISCA };

async function rodar(plataforma) {
  const saida = await mkdtemp(join(tmpdir(), 'seg-plat-duas-'));
  const args = ['--tipo', 'cliente', '--scope', SCOPE, '--projeto', PROJETO, '--fixture', await copiarFixture(PROJETO),
    '--data', DATA, '--saida', saida];
  if (plataforma) args.push('--plataforma', plataforma, '--zona', ZONA, '--fixture-cloudflare', FIXTURE_ZONA, ...ARGS_DO_GABARITO);
  const r = rodarCli(args, env);
  assert.equal(r.codigo, 0, r.stderr);
  const ler = (nome) => readFile(join(saida, nome), 'utf8');
  return { ...r, saida, ler, arquivos: (await readdir(saida)).sort() };
}

test('AT-003 combinado: Cloudflare 4,9 vem primeiro e Vercel 5,0 depois, na tabela, no resumo e nas seções', async () => {
  const duas = await rodar('vercel,cloudflare');
  assert.match(duas.stdout, /^NOTAS cloudflare 4,9 \(22 de 26\) · vercel 5,0 \(16 de 22\) · São duas/m);
  const plataformas = duas.stdout.split('\n').filter((l) => l.startsWith('PLATAFORMA ')).map((l) => l.split(' ')[1]);
  assert.deepEqual(plataformas, ['cloudflare', 'vercel']);
  const md = await duas.ler('relatorio.md');
  const linhasDaTabela = md.split('\n').filter((l) => /^\| (Vercel|Cloudflare) /.test(l));
  assert.deepEqual(linhasDaTabela.map((l) => l.split(' ')[1]), ['Cloudflare', 'Vercel']);
  assert.ok(md.indexOf('## Nota de segurança da plataforma — Cloudflare') < md.indexOf('## Nota de segurança da plataforma — Vercel'));
  assert.match(md, /^# Nota de segurança da plataforma — Cloudflare e Vercel$/m);
});

test('AT-004 as duas plataformas gravam um JSON por plataforma e o da Vercel é igual ao da leitura só da Vercel', async () => {
  const soVercel = await rodar(null);
  const duas = await rodar('vercel,cloudflare');
  assert.deepEqual(duas.arquivos, ['.gitignore', 'relatorio-cloudflare.json', 'relatorio.json', 'relatorio.md']);
  assert.equal(await duas.ler('relatorio.json'), await soVercel.ler('relatorio.json'));
  const vercel = JSON.parse(await duas.ler('relatorio.json'));
  const cloudflare = JSON.parse(await duas.ler('relatorio-cloudflare.json'));
  assert.equal(vercel.plataforma, undefined);
  assert.equal(vercel.nota, 5);
  assert.equal(cloudflare.plataforma, 'cloudflare');
  assert.equal(cloudflare.app, ZONA);
  assert.equal(cloudflare.nota, 4.9);
  assert.deepEqual(Object.keys(cloudflare).filter((k) => k !== 'plataforma'), Object.keys(vercel));
  assert.notDeepEqual(cloudflare.cobertura, vercel.cobertura);
});

test('AT-004 Markdown do combinado traz a frase das duas notas e a plataforma em cada passo', async () => {
  const duas = await rodar('vercel,cloudflare');
  const md = await duas.ler('relatorio.md');
  assert.ok(md.includes(FRASE_DAS_DUAS_NOTAS));
  assert.match(md, /^#### Vercel · 1\. /m);
  assert.match(md, /^#### Cloudflare · 1\. /m);
});

test('AT-004 sem --plataforma continua sendo só a Vercel, sem linha PLATAFORMA', async () => {
  const soVercel = await rodar(null);
  assert.deepEqual(soVercel.arquivos, ['.gitignore', 'relatorio.json', 'relatorio.md']);
  assert.ok(!soVercel.stdout.includes('PLATAFORMA '));
  assert.match(await soVercel.ler('relatorio.md'), /^# Nota de segurança da plataforma — Vercel$/m);
});

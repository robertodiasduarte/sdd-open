import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFile, readdir, mkdtemp, mkdir, writeFile, rename, rm } from 'node:fs/promises';
import { join } from 'node:path';
import { tmpdir } from 'node:os';
import { gravarRelatorio } from '../../.agents/skills/sdd-seguranca-plataforma/scripts/diagnostico.mjs';
import { somarDias } from '../../.agents/skills/sdd-seguranca-plataforma/scripts/lib/relatorio.mjs';
import { rodarCli, SCOPE, copiarFixture, diagnosticarProjeto, FIXTURES_VERCEL } from './apoio.mjs';

const PROJETO = 'portal-cliente';
const CHAVES = ['versao_catalogo', 'app', 'tipo', 'plano', 'nota', 'teto_aplicado', 'cobertura', 'data', 'refazer_ate', 'itens', 'roteiro'];

test('AT-004 relatorio.json com as chaves fixas e refazer_ate = data + 90 dias; relatorio.md com nota, cobertura e refaça até', async () => {
  const saida = join(tmpdir(), `seg-plat-at008-${process.pid}`);
  const r = rodarCli(['--tipo', 'cliente', '--scope', SCOPE, '--projeto', PROJETO, '--fixture', await copiarFixture(PROJETO), '--data', '2026-12-12', '--saida', saida]);
  assert.equal(r.codigo, 0, r.stderr);
  const json = JSON.parse(await readFile(join(saida, 'relatorio.json'), 'utf8'));
  for (const chave of CHAVES) assert.ok(chave in json, `falta ${chave}`);
  assert.deepEqual(Object.keys(json.cobertura).sort(), ['lidos', 'por_fonte', 'total']);
  assert.equal(json.data, '2026-12-12');
  assert.equal(json.refazer_ate, '2027-03-12');
  const md = await readFile(join(saida, 'relatorio.md'), 'utf8');
  assert.match(md, /Nota de segurança da plataforma/);
  assert.match(md, /5,0 de 10/);
  assert.match(md, /16 de 22 itens conferidos/);
  assert.match(md, /Refaça até:\*\* 12\/03\/2027/);
});

test('AT-004 refazer_ate atravessa fim de ano e ano bissexto', () => {
  assert.equal(somarDias('2027-12-15', 90), '2028-03-14');
  assert.equal(somarDias('2026-01-01', 90), '2026-04-01');
});

test('AT-004 com essencial pendente e nota abaixo de 5, o relatório não diz que a nota está presa em 5', async () => {
  const { markdown, relatorio } = await diagnosticarProjeto('site-publico');
  assert.ok(relatorio.nota < 5);
  assert.doesNotMatch(markdown, /presa em 5/);
  assert.match(markdown, /não passa de 5/);
});

test('AT-004 falha ao gravar o segundo arquivo devolve o par anterior inteiro e não deixa temporário', async () => {
  const saida = await mkdtemp(join(tmpdir(), 'seg-plat-grava-'));
  await writeFile(join(saida, 'relatorio.json'), 'json velho');
  await writeFile(join(saida, 'relatorio.md'), 'md velho');
  let trocas = 0;
  const renameQueFalha = async (de, para) => {
    if (de.endsWith('.tmp') && ++trocas === 2) throw Object.assign(new Error('disco cheio'), { code: 'ENOSPC' });
    return rename(de, para);
  };
  await assert.rejects(gravarRelatorio(saida, [['relatorio.json', 'json novo'], ['relatorio.md', 'md novo']], { writeFile, rename: renameQueFalha, rm }));
  assert.equal(await readFile(join(saida, 'relatorio.json'), 'utf8'), 'json velho');
  assert.equal(await readFile(join(saida, 'relatorio.md'), 'utf8'), 'md velho');
  assert.deepEqual((await readdir(saida)).sort(), ['relatorio.json', 'relatorio.md']);
});

test('AT-004 data que não existe e relatório anterior sem itens saem com código 64', async () => {
  const base = ['--tipo', 'cliente', '--scope', SCOPE, '--projeto', PROJETO, '--fixture', join(FIXTURES_VERCEL, PROJETO)];
  assert.equal(rodarCli([...base, '--data', '2026-02-29']).codigo, 64);
  assert.equal(rodarCli([...base, '--data', '2026-13-45']).codigo, 64);
  const anterior = join(await mkdtemp(join(tmpdir(), 'seg-plat-ant-')), 'r.json');
  await writeFile(anterior, JSON.stringify({ nota: 3, itens: 'x' }));
  assert.equal(rodarCli([...base, '--data', '2026-12-12', '--anterior', anterior]).codigo, 64);
});

test('AT-004 pasta com o nome do relatório não é movida nem apagada: o programa recusa e ela fica intacta', async () => {
  const pasta = await mkdtemp(join(tmpdir(), 'seg-plat-dir-'));
  await mkdir(join(pasta, 'relatorio.md'));
  await writeFile(join(pasta, 'relatorio.md', 'documento-do-aluno.txt'), 'meu');
  await assert.rejects(gravarRelatorio(pasta, [['relatorio.json', '{}'], ['relatorio.md', '# novo']]), /não é um arquivo/);
  assert.equal(await readFile(join(pasta, 'relatorio.md', 'documento-do-aluno.txt'), 'utf8'), 'meu');
  assert.deepEqual((await readdir(pasta)).sort(), ['relatorio.md']);
});

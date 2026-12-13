import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readdir, readFile } from 'node:fs/promises';
import { join, relative, extname, sep } from 'node:path';
import { copiarFixture, diagnosticar, diagnosticarProjeto, comPlano, RAIZ_SKILL, rodarCli } from './apoio.mjs';
import { carregarCatalogo } from '../../.agents/skills/sdd-seguranca-plataforma/scripts/diagnostico.mjs';

const CAMPOS_DA_FICHA = ['o_que_e', 'no_escritorio', 'ligar_quando', 'custo', 'risco', 'recomendacao', 'caminho_painel', 'como_fazer', 'desfazer'];
const LIMITE_DE_ARQUIVOS = 120;

async function listar(pasta) {
  const saida = [];
  for (const e of await readdir(pasta, { withFileTypes: true })) {
    const caminho = join(pasta, e.name);
    if (e.isDirectory()) saida.push(...await listar(caminho)); else saida.push(caminho);
  }
  return saida;
}

test('AT-004 roteiro do gabarito (portal-cliente) começa pelas perguntas essenciais, com sobe, pode_quebrar e desfazer', async () => {
  const { relatorio } = await diagnosticarProjeto('portal-cliente');
  assert.deepEqual(relatorio.roteiro.slice(0, 3).map((p) => p.id), ['AC-08', 'VC-12', 'VC-22']);
  for (const p of relatorio.roteiro) {
    for (const campo of ['sobe', 'nota_apos', 'pode_quebrar', 'desfazer', 'caminho_painel', 'como_fazer']) {
      assert.ok(p[campo] !== undefined && p[campo] !== '', `${p.id} sem ${campo}`);
    }
  }
  assert.equal(relatorio.roteiro.at(-1).nota_apos, 10);
});

test('AT-004 no Hobby o PLANO é o 1º passo e libera o teto de gasto (VC-22), que vira passo próprio', async () => {
  const { relatorio } = await diagnosticar(await copiarFixture('portal-cliente', { teams: comPlano('hobby') }), 'portal-cliente');
  const plano = relatorio.roteiro[0];
  assert.equal(plano.id, 'PLANO');
  assert.deepEqual(plano.libera, ['VC-22']);
  assert.equal(plano.nota_apos, 5);
  const vc22 = relatorio.roteiro.find((p) => p.id === 'VC-22');
  assert.equal(vc22.acao, 'aplicar');
  assert.equal(relatorio.roteiro.at(-1).nota_apos, 10);
});

test('AT-004 catálogo: todo item com os 9 campos da ficha, conferido_em e fonte', async () => {
  const catalogo = await carregarCatalogo();
  const ids = new Set();
  for (const i of catalogo.itens) {
    assert.ok(!ids.has(i.id), `id repetido ${i.id}`); ids.add(i.id);
    for (const campo of CAMPOS_DA_FICHA) assert.ok(String(i.ficha?.[campo] ?? '').trim(), `${i.id} sem ${campo}`);
    assert.match(i.conferido_em, /^\d{4}-\d{2}-\d{2}$/, i.id);
    assert.ok(i.fonte.trim(), `${i.id} sem fonte`);
    assert.ok(['essencial', 'recomendado', 'maximo'].includes(i.nivel), i.id);
  }
  for (const f of catalogo.fora_da_nota) assert.ok(f.orientacao && f.fonte && f.conferido_em, f.id);
});

test('AT-004 bundle publicável: ≤ 120 arquivos, sem acento, sem .xlsx e sem citação órfã no SKILL.md', async () => {
  const arquivos = (await listar(RAIZ_SKILL)).map((a) => relative(RAIZ_SKILL, a).split(sep).join('/'));
  assert.ok(arquivos.length <= LIMITE_DE_ARQUIVOS, `${arquivos.length} arquivos`);
  for (const a of arquivos) {
    assert.match(a, /^[A-Za-z0-9._/-]+$/, `nome fora do ASCII: ${a}`);
    assert.notEqual(extname(a).toLowerCase(), '.xlsx', a);
  }
  // No Open, o SKILL.md cita os arquivos entre crases (`references/...`), não como link.
  const skill = await readFile(join(RAIZ_SKILL, 'SKILL.md'), 'utf8');
  const citados = [...new Set(skill.match(/(?:references|scripts)\/[A-Za-z0-9._/-]*[A-Za-z0-9]/g) ?? [])];
  assert.ok(citados.length > 0, 'SKILL.md não cita nenhum arquivo');
  for (const c of citados) assert.ok(arquivos.includes(c), `SKILL.md cita ${c}, que não existe`);
});

test('AT-004 a ordem do roteiro vem da prioridade, não da posição no catálogo', async () => {
  const catalogo = await carregarCatalogo();
  const embaralhado = { ...catalogo, itens: [...catalogo.itens].reverse() };
  const { relatorio } = await diagnosticarProjeto('portal-cliente', { catalogo: embaralhado });
  assert.deepEqual(relatorio.roteiro.slice(0, 2).map((p) => p.id), ['AC-08', 'VC-12']);
  const prioridade = new Map(catalogo.itens.map((i) => [i.id, i.prioridade]));
  const ordem = relatorio.roteiro.map((p) => prioridade.get(p.id));
  assert.deepEqual(ordem, [...ordem].sort((x, y) => x - y));
});

test('AT-004 ficha que não existe no catálogo sai com código 64', () => {
  const r = rodarCli(['--ficha', 'XX-99']);
  assert.equal(r.codigo, 64);
  assert.match(r.stderr, /ficha não encontrada: XX-99/);
});

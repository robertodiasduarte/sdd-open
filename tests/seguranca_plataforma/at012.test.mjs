import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readdir, readFile, mkdtemp } from 'node:fs/promises';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { calcularNota } from '../../.agents/skills/sdd-seguranca-plataforma/scripts/lib/nota.mjs';
import { diagnosticarZona, rodarCliCloudflare, itemCf, envelope, ZONA, CONTEXTO_DO_GABARITO, ARGS_DO_GABARITO } from './apoio-cloudflare.mjs';

// Gabarito da zona: cliente, origem própria, cabeçalhos fora do código, site sem WordPress (13/12/2026).
const gabarito = (opcoes = {}) => diagnosticarZona({ contexto: CONTEXTO_DO_GABARITO, ...opcoes });

test('AT-003 gabarito da zona: nota 4,9 (sem teto também 4,9), cobertura 22/26', async () => {
  const { codigo, relatorio } = await gabarito();
  assert.equal(codigo, 0);
  assert.equal(relatorio.plataforma, 'cloudflare');
  assert.equal(relatorio.app, ZONA);
  assert.equal(relatorio.plano, 'free');
  assert.equal(relatorio.nota, 4.9);
  assert.equal(calcularNota(relatorio.itens).nota_sem_teto, 4.9);
  assert.equal(relatorio.teto_aplicado, true);
  assert.deepEqual(relatorio.pontos, { feitos: 31, total: 63 });
  assert.deepEqual({ lidos: relatorio.cobertura.lidos, total: relatorio.cobertura.total }, { lidos: 22, total: 26 });
  assert.deepEqual([...relatorio.essenciais_pendentes].sort(), ['CF-04', 'CF-13', 'CF-21', 'CF-23', 'PLANO']);
});

test('AT-003 gabarito da zona: o 1º passo é aplicar o PLANO, que libera o OWASP (CF-12)', async () => {
  const { relatorio } = await gabarito();
  const primeiro = relatorio.roteiro[0];
  assert.equal(primeiro.id, 'PLANO');
  assert.equal(primeiro.acao, 'aplicar');
  assert.deepEqual(primeiro.libera, ['CF-12']);
  assert.equal(primeiro.plataforma, 'cloudflare');
});

test('AT-004 CF-02a e CF-02b feitos, AC-05 fora da nota, AC-04 feito (o token tem validade)', async () => {
  const { relatorio, catalogo } = await gabarito();
  assert.equal(itemCf(relatorio, 'CF-02a').estado, 'feito');
  assert.equal(itemCf(relatorio, 'CF-02b').estado, 'feito');
  assert.equal(itemCf(relatorio, 'AC-05'), undefined);
  assert.ok(catalogo.fora_da_nota.some((f) => f.id === 'AC-05'));
  assert.equal(itemCf(relatorio, 'AC-04').estado, 'feito');
});

test('AT-004 reescrita automática de HTTPS desligada reprova só o CF-02b', async () => {
  const { relatorio } = await gabarito({ fixture: { alterar: {
    settings: (atual) => envelope(atual.result.map((s) => (s.id === 'automatic_https_rewrites' ? { ...s, value: 'off' } : s))),
  } } });
  assert.equal(itemCf(relatorio, 'CF-02a').estado, 'feito');
  assert.equal(itemCf(relatorio, 'CF-02b').estado, 'falta');
});

test('AT-004 CF-10 sem candidato fica nao_lido sem nomes; com NS de fora e CNAME para fora lista os candidatos, só pelo nome', async () => {
  const semCandidato = itemCf((await gabarito()).relatorio, 'CF-10');
  assert.equal(semCandidato.estado, 'nao_lido');
  assert.deepEqual(semCandidato.nomes_da_conta, []);
  const { relatorio } = await gabarito({ fixture: { alterar: { dns: (atual) => envelope([...atual.result,
    { id: 'registro07', type: 'NS', name: ZONA, content: 'ns1.provedor-antigo.example', proxied: false },
    { id: 'registro08', type: 'CNAME', name: `autodiscover.${ZONA}`, content: 'autodiscover.example.com', proxied: true },
    { id: 'registro09', type: 'CNAME', name: `loja.${ZONA}`, content: 'lojas.example.com', proxied: true },
  ], { result_info: { total_count: atual.result.length + 3 } }) } } });
  const cf10 = itemCf(relatorio, 'CF-10');
  assert.equal(cf10.estado, 'nao_lido');
  assert.deepEqual(cf10.nomes_da_conta, [`${ZONA} (NS)`, `autodiscover.${ZONA} (CNAME)`, `loja.${ZONA} (CNAME)`]);
});

test('AT-004 estado de cada item do gabarito da zona', async () => {
  const { relatorio } = await gabarito();
  const esperado = {
    PLANO: 'falta', 'CF-01': 'feito', 'CF-02a': 'feito', 'CF-03': 'feito', 'CF-04': 'nao_lido', 'CF-06': 'feito',
    'CF-11': 'feito', 'CF-13': 'falta', 'CF-14': 'nao_vale', 'CF-18': 'feito', 'CF-21': 'falta', 'CF-23': 'nao_lido',
    'AC-01': 'feito', 'AC-04': 'feito', 'CF-02b': 'feito', 'CF-05': 'feito', 'CF-07': 'falta', 'CF-08': 'feito',
    'CF-09': 'falta', 'CF-10': 'nao_lido', 'CF-12': 'plano_nao_tem', 'CF-17': 'falta', 'CF-19': 'falta', 'CF-24': 'falta',
    'AC-06': 'nao_lido', 'CF-22': 'falta', 'CF-25': 'feito', 'CF-16': 'nao_vale',
  };
  assert.deepEqual(Object.fromEntries(relatorio.itens.map((i) => [i.id, i.estado])), esperado);
});

test('AT-004 SSL em full (não strict) reprova CF-01 e baixa a nota sem teto', async () => {
  const { relatorio } = await gabarito({ fixture: { alterar: {
    settings: (atual) => envelope(atual.result.map((s) => (s.id === 'ssl' ? { ...s, value: 'full' } : s))),
  } } });
  assert.equal(itemCf(relatorio, 'CF-01').estado, 'falta');
  assert.equal(calcularNota(relatorio.itens).nota_sem_teto, 4.4);
});

test('AT-004 pelo programa: grava relatorio-cloudflare.json e relatorio.md, sem relatorio.json da Vercel', async () => {
  const saida = await mkdtemp(join(tmpdir(), 'seg-plat-cf-saida-'));
  const r = rodarCliCloudflare(['--saida', saida, ...ARGS_DO_GABARITO]);
  assert.equal(r.codigo, 0, r.stderr);
  assert.deepEqual((await readdir(saida)).sort(), ['.gitignore', 'relatorio-cloudflare.json', 'relatorio.md']);
  const json = JSON.parse(await readFile(join(saida, 'relatorio-cloudflare.json'), 'utf8'));
  assert.equal(json.nota, 4.9);
  assert.match(r.stdout, /^PLATAFORMA cloudflare ‹dado›escritorio-modelo\.example‹\/dado›$/m);
  assert.match(r.stdout, /^NOTA 4,9 de 10/m);
  assert.match(r.stdout, /^COBERTURA 22\/26/m);
  assert.match(r.stdout, /^PRIMEIRO PASSO PLANO/m);
  assert.match(r.stdout, /^TOKEN conferido · dono usuario · até 01\/03\/2027$/m);
  const md = await readFile(join(saida, 'relatorio.md'), 'utf8');
  assert.match(md, /^# Nota de segurança da plataforma — Cloudflare$/m);
  assert.match(md, /^- \*\*Zona:\*\* `escritorio-modelo\.example`/m);
});

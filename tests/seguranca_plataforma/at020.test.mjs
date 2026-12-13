import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readdir, readFile } from 'node:fs/promises';
import { join, relative, extname, sep } from 'node:path';
import { carregarCatalogoCloudflare } from '../../.agents/skills/sdd-seguranca-plataforma/scripts/diagnostico.mjs';
import { REGRAS_CLOUDFLARE } from '../../.agents/skills/sdd-seguranca-plataforma/scripts/lib/cloudflare/regras.mjs';
import { ehLeitura } from '../../.agents/skills/sdd-seguranca-plataforma/scripts/lib/cloudflare/token.mjs';
import { TIPOS_DE_APP, PESO_POR_NIVEL } from '../../.agents/skills/sdd-seguranca-plataforma/scripts/lib/estados.mjs';
import { RAIZ_SKILL, FIXTURES, rodarCli } from './apoio.mjs';

const CAMPOS_DA_FICHA = ['o_que_e', 'no_escritorio', 'ligar_quando', 'custo', 'risco', 'recomendacao', 'caminho_painel', 'como_fazer', 'desfazer'];
const LIMITE_DE_ARQUIVOS = 120;
const catalogo = await carregarCatalogoCloudflare();

async function listar(pasta) {
  const saida = [];
  for (const e of await readdir(pasta, { withFileTypes: true })) {
    const caminho = join(pasta, e.name);
    if (e.isDirectory()) saida.push(...await listar(caminho)); else saida.push(caminho);
  }
  return saida;
}

test('AT-004 todo item do catálogo da Cloudflare tem a ficha de 9 campos, data, fonte, vale_para e plano', () => {
  assert.equal(catalogo.plataforma, 'cloudflare');
  const prioridades = new Set();
  for (const item of catalogo.itens) {
    for (const campo of CAMPOS_DA_FICHA) assert.ok(String(item.ficha?.[campo] ?? '').trim(), `${item.id} sem ${campo}`);
    assert.match(item.conferido_em, /^\d{4}-\d{2}-\d{2}$/, item.id);
    assert.ok(String(item.fonte ?? '').trim(), `${item.id} sem fonte`);
    assert.ok(item.vale_para.length && item.vale_para.every((t) => TIPOS_DE_APP.includes(t)), item.id);
    assert.ok(item.plano, `${item.id} sem plano`);
    assert.ok(item.nivel in PESO_POR_NIVEL, item.id);
    assert.ok(!prioridades.has(item.prioridade), `${item.id} repete a prioridade`);
    prioridades.add(item.prioridade);
    if (item.fonte_leitura === 'api') assert.ok(REGRAS_CLOUDFLARE[item.id], `${item.id} lido pela API sem regra`);
  }
  for (const f of catalogo.fora_da_nota) assert.ok(f.orientacao && f.conferido_em && f.fonte, f.id);
});

test('AT-004 CF-17 cita os limites oficiais do Free e do Pro com a fonte; CF-16 fica nao_verificado sem número de usuários', () => {
  const cf17 = catalogo.itens.find((i) => i.id === 'CF-17');
  const texto17 = JSON.stringify(cf17);
  assert.match(texto17, /Free/);
  assert.match(texto17, /Pro/);
  assert.match(texto17, /\d/);
  assert.match(cf17.fonte, /developers\.cloudflare\.com/);
  const cf16 = catalogo.itens.find((i) => i.id === 'CF-16');
  assert.equal(cf16.situacao, 'nao_verificado');
  assert.doesNotMatch(JSON.stringify(cf16.ficha), /\d+\s*usuári/);
});

test('AT-004 a lista de permissões do token é só de leitura e cobre as 3 políticas', () => {
  const { permissoes } = catalogo.token;
  assert.equal(permissoes.length, 11);
  for (const p of permissoes) assert.ok(ehLeitura(p.api), p.api);
  assert.deepEqual([...new Set(permissoes.map((p) => p.politica))].sort(), ['conta', 'usuario', 'zona']);
  assert.equal(catalogo.token.variavel, 'SEGURANCA_CF_TOKEN');
});

test('AT-004 bundle segue publicável: até 120 arquivos, nomes sem acento e nenhum .xlsx', async () => {
  const arquivos = (await listar(RAIZ_SKILL)).map((a) => relative(RAIZ_SKILL, a).split(sep).join('/'));
  assert.ok(arquivos.length <= LIMITE_DE_ARQUIVOS, `${arquivos.length} arquivos`);
  for (const a of arquivos) {
    assert.match(a, /^[\x20-\x7e]+$/, `nome com acento: ${a}`);
    assert.notEqual(extname(a), '.xlsx', a);
  }
  for (const novo of ['references/catalogo-cloudflare.json', 'references/token-cloudflare.md', 'scripts/lib/cloudflare/api.mjs']) {
    assert.ok(arquivos.includes(novo), `falta ${novo}`);
  }
  const skill = await readFile(join(RAIZ_SKILL, 'SKILL.md'), 'utf8');
  for (const citado of skill.match(/references\/[A-Za-z0-9._-]+/g) ?? []) assert.ok(arquivos.includes(citado), `SKILL.md cita ${citado}`);
});

// Faixas reservadas para documentação (RFC 5737 e RFC 3849).
const IPV4_DE_DOCUMENTACAO = /^(192\.0\.2|198\.51\.100|203\.0\.113)\.\d{1,3}$/;
const ID_FICTICIO = /^([a-f])\1{27}[0-9a-f]{4}$/;

test('AT-004 as fixtures versionadas só têm dado fictício: IP de documentação, e-mail @example.com, nenhum valor com formato de token', async () => {
  const arquivos = await listar(FIXTURES);
  assert.ok(arquivos.length > 0);
  for (const arquivo of arquivos) {
    const texto = await readFile(arquivo, 'utf8');
    const nome = relative(FIXTURES, arquivo);
    for (const ip of texto.match(/\b(?:\d{1,3}\.){3}\d{1,3}\b/g) ?? []) assert.match(ip, IPV4_DE_DOCUMENTACAO, `IP fora da faixa de documentação em ${nome}`);
    for (const ip of texto.match(/\b[0-9a-f]{1,4}(?::[0-9a-f]{0,4}){2,7}\b/gi) ?? []) assert.match(ip, /^2001:db8:/i, `IPv6 fora da faixa de documentação em ${nome}`);
    for (const email of texto.match(/[^\s@"']+@[^\s@"']+\.[a-z]{2,}/gi) ?? []) assert.match(email, /@example\.com$/, `e-mail fora de example.com em ${nome}`);
    for (const id of texto.match(/\b[0-9a-f]{32}\b/g) ?? []) assert.match(id, ID_FICTICIO, `id de 32 fora do formato fictício em ${nome}`);
    assert.doesNotMatch(texto, /(?<![A-Za-z0-9_-])[A-Za-z0-9_-]{40}(?![A-Za-z0-9_-])/, `valor com formato de token em ${nome}`);
    assert.doesNotMatch(texto, /\d{11,}/, `sequência longa de dígitos em ${nome}`);
  }
});

test('AT-004 o catálogo da Cloudflare não traz IP nem e-mail (o texto das fichas passa pela guarda da saída)', async () => {
  const texto = await readFile(join(RAIZ_SKILL, 'references', 'catalogo-cloudflare.json'), 'utf8');
  assert.doesNotMatch(texto, /\b(?:\d{1,3}\.){3}\d{1,3}\b/);
  assert.doesNotMatch(texto, /[^\s@"]+@[^\s@"]+\.[a-z]{2,}/i);
});

test('AT-004 --ficha de um id dos dois catálogos (AC-01) segue a plataforma pedida; sem ela, a da Vercel', () => {
  assert.match(rodarCli(['--ficha', 'AC-01', '--plataforma', 'cloudflare']).stdout, /conta da Cloudflare/);
  assert.match(rodarCli(['--ficha', 'AC-01']).stdout, /conta da Vercel/);
  assert.match(rodarCli(['--ficha', 'CF-01']).stdout, /CF-01/);
});

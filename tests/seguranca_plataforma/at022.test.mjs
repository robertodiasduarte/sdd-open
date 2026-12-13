import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFile, mkdtemp } from 'node:fs/promises';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { REGRAS_CLOUDFLARE } from '../../.agents/skills/sdd-seguranca-plataforma/scripts/lib/cloudflare/regras.mjs';
import { lerDns } from '../../.agents/skills/sdd-seguranca-plataforma/scripts/lib/cloudflare/leitura.mjs';
import { montarContexto } from '../../.agents/skills/sdd-seguranca-plataforma/scripts/diagnostico.mjs';
import { calcularNota } from '../../.agents/skills/sdd-seguranca-plataforma/scripts/lib/nota.mjs';
import { diagnosticarZona, rodarCliCloudflare, itemCf, envelope, comFases, comCabecalhosCompletos, idFicticio, REGRA_WAF, ZONA } from './apoio-cloudflare.mjs';

const estados = (relatorio, ids) => Object.fromEntries(ids.map((id) => [id, itemCf(relatorio, id).estado]));
const comHsts = (idade) => ({ settings: (atual) => envelope(atual.result.map((s) => (s.id === 'security_header'
  ? { ...s, value: { strict_transport_security: { ...s.value.strict_transport_security, max_age: idade } } } : s))) });

test('AT-004 origem gerenciada tira da nota o certificado da origem, a trava de origem e as portas', async () => {
  const { relatorio } = await diagnosticarZona({ contexto: montarContexto({ origem: 'gerenciada' }) });
  assert.deepEqual(estados(relatorio, ['CF-04', 'CF-22', 'CF-23']), { 'CF-04': 'nao_vale', 'CF-22': 'nao_vale', 'CF-23': 'nao_vale' });
  assert.ok(['CF-04', 'CF-22', 'CF-23'].every((id) => itemCf(relatorio, id).valido === false));
  const propria = await diagnosticarZona({ contexto: montarContexto({ origem: 'propria' }) });
  assert.deepEqual(estados(propria.relatorio, ['CF-04', 'CF-22', 'CF-23']), { 'CF-04': 'nao_lido', 'CF-22': 'falta', 'CF-23': 'nao_lido' });
});

test('AT-004 cabeçalhos no código tiram o CF-21; site sem WordPress tira o CF-14; sem declaração os dois valem', async () => {
  const declarado = await diagnosticarZona({ contexto: montarContexto({ cabecalhosNoCodigo: 'sim', wordpress: 'nao' }) });
  assert.deepEqual(estados(declarado.relatorio, ['CF-21', 'CF-14']), { 'CF-21': 'nao_vale', 'CF-14': 'nao_vale' });
  // Na zona fictícia falta o Permissions-Policy e só há a regra do .env: os dois itens valem e faltam.
  const naoSei = await diagnosticarZona({ contexto: montarContexto({ cabecalhosNoCodigo: 'nao_sei', wordpress: 'nao_sei' }) });
  assert.deepEqual(estados(naoSei.relatorio, ['CF-21', 'CF-14']), { 'CF-21': 'falta', 'CF-14': 'falta' });
  assert.ok(['CF-21', 'CF-14'].every((id) => itemCf(naoSei.relatorio, id).valido === true));
});

test('AT-004 pelo programa: --origem gerenciada sobe a nota sem teto porque CF-04, CF-22 e CF-23 saem', async () => {
  const saida = await mkdtemp(join(tmpdir(), 'seg-plat-cf-saida-'));
  const propria = rodarCliCloudflare(['--saida', saida, '--origem', 'propria']);
  assert.equal(propria.codigo, 0, propria.stderr);
  const antes = JSON.parse(await readFile(join(saida, 'relatorio-cloudflare.json'), 'utf8'));
  const r = rodarCliCloudflare(['--saida', saida, '--origem', 'gerenciada']);
  assert.equal(r.codigo, 0, r.stderr);
  const json = JSON.parse(await readFile(join(saida, 'relatorio-cloudflare.json'), 'utf8'));
  assert.deepEqual(json.essenciais_pendentes, ['PLANO', 'CF-13', 'CF-14', 'CF-21']);
  assert.ok(calcularNota(json.itens).nota_sem_teto > calcularNota(antes.itens).nota_sem_teto);
  assert.equal(rodarCliCloudflare(['--saida', saida, '--origem', 'talvez']).codigo, 64);
});

test('AT-004 CF-06: A sem proxy com o mesmo IP de um com proxy reprova; outro IP sem proxy não', async () => {
  const exposto = await diagnosticarZona({ fixture: { alterar: { dns: (atual) => {
    const a = atual.result.find((r) => r.type === 'A');
    return envelope([...atual.result, { ...a, id: 'registro31', name: `direto.${ZONA}`, proxied: false }]);
  } } } });
  const cf06 = itemCf(exposto.relatorio, 'CF-06');
  assert.equal(cf06.estado, 'falta');
  assert.deepEqual(cf06.nomes_da_conta, [`direto.${ZONA}`]);
  const correio = await diagnosticarZona({ fixture: { alterar: { dns: (atual) => envelope([...atual.result,
    { id: 'registro32', type: 'A', name: `mail.${ZONA}`, content: 'origem-correio', proxied: false }]) } } });
  assert.equal(itemCf(correio.relatorio, 'CF-06').estado, 'feito');
});

test('AT-004 CF-06 compara em memória e devolve só nomes', () => {
  const lista = new Set();
  const r = lerDns([
    { type: 'A', name: 'a.zona.example', content: '198.51.100.9', proxied: true },
    { type: 'A', name: 'b.zona.example', content: '198.51.100.9', proxied: false },
    { type: 'A', name: 'c.zona.example', content: '198.51.100.10', proxied: false },
  ], lista, 'zona.example');
  assert.deepEqual(r.expostos, ['b.zona.example']);
  assert.ok(!JSON.stringify(r).includes('198.51.100'));
});

test('AT-004 CF-05 na fronteira: 15552000 s é feito, 1 s a menos é falta', async () => {
  const noLimite = await diagnosticarZona({ fixture: { alterar: comHsts(15552000) } });
  assert.equal(itemCf(noLimite.relatorio, 'CF-05').estado, 'feito');
  const abaixo = await diagnosticarZona({ fixture: { alterar: comHsts(15551999) } });
  assert.equal(itemCf(abaixo.relatorio, 'CF-05').estado, 'falta');
});

test('AT-004 CF-21: com os 4 cabeçalhos é feito; uma regra posterior que os remove faz o item cair para falta', async () => {
  const completo = await diagnosticarZona({ fixture: { alterar: { 'fase-headers': comCabecalhosCompletos } } });
  assert.equal(itemCf(completo.relatorio, 'CF-21').estado, 'feito');
  const comRemocao = { 'fase-headers': (atual) => {
    const base = comCabecalhosCompletos(atual).result;
    return envelope({ ...base, rules: [...base.rules, {
      id: idFicticio('b', 2), action: 'rewrite', expression: 'true', enabled: true,
      action_parameters: { headers: { 'X-Frame-Options': { operation: 'remove' }, 'Referrer-Policy': { operation: 'remove' } } } }] });
  } };
  const { relatorio } = await diagnosticarZona({ fixture: { alterar: comRemocao } });
  assert.equal(itemCf(relatorio, 'CF-21').estado, 'falta');
  assert.match(JSON.stringify(itemCf(relatorio, 'CF-21')), /X-Frame-Options/);
});

test('AT-004 CF-21 da zona fictícia: falta só o Permissions-Policy (o nosniff vem da zona)', async () => {
  const { relatorio } = await diagnosticarZona();
  assert.deepEqual(itemCf(relatorio, 'CF-21').nomes_da_conta, ['Permissions-Policy']);
});

test('AT-004 CF-06: registro A sem conteúdo é formato inesperado (nao_lido), nunca feito', async () => {
  const { relatorio, codigo } = await diagnosticarZona({ fixture: { alterar: { dns: (atual) => envelope(atual.result.map((r, i) => (r.type === 'A' && i === atual.result.findIndex((x) => x.type === 'A') ? { ...r, content: '', proxied: false } : r))) } } });
  assert.equal(codigo, 0);
  assert.equal(itemCf(relatorio, 'CF-06').estado, 'nao_lido');
});

test('AT-004 CF-21: os cabeçalhos numa regra com condição (só /admin) não contam; regra para todas as requisições conta', async () => {
  const comCondicao = { 'fase-headers': (atual) => {
    const base = comCabecalhosCompletos(atual).result;
    return envelope({ ...base, rules: base.rules.map((r) => ({ ...r, expression: '(http.request.uri.path eq "/admin")' })) });
  } };
  const { relatorio } = await diagnosticarZona({ fixture: { alterar: comCondicao } });
  assert.equal(itemCf(relatorio, 'CF-21').estado, 'falta');
  const paraTodas = await diagnosticarZona({ fixture: { alterar: { 'fase-headers': comCabecalhosCompletos } } });
  assert.equal(itemCf(paraTodas.relatorio, 'CF-21').estado, 'feito', 'a fixture usa expression true');
});

test('AT-004 CF-21: regra posterior com condição que enfraquece X-Frame-Options derruba o item para falta', async () => {
  const enfraquece = { 'fase-headers': (atual) => {
    const base = comCabecalhosCompletos(atual).result;
    return envelope({ ...base, rules: [...base.rules, {
      id: idFicticio('e', 2), action: 'rewrite', expression: '(http.request.uri.path eq "/legado")', enabled: true,
      action_parameters: { headers: { 'X-Frame-Options': { operation: 'set', value: 'ALLOWALL' } } } }] });
  } };
  const { relatorio } = await diagnosticarZona({ fixture: { alterar: enfraquece } });
  assert.equal(itemCf(relatorio, 'CF-21').estado, 'falta');
});

test('AT-004 CF-11 só conta o WAF que vale para todo o site: condição, override que desliga ou skip antes derrubam', async () => {
  const comRegras = (regras) => comFases({ 'fase-managed': regras });
  const casos = {
    condicao: [{ ...REGRA_WAF, expression: '(http.request.uri.path eq "/loja")' }],
    override: [{ ...REGRA_WAF, action_parameters: { ...REGRA_WAF.action_parameters, overrides: { enabled: false } } }],
    skip: [{ id: idFicticio('a', 3), action: 'skip', expression: 'true', enabled: true, action_parameters: { ruleset: 'current' } }, REGRA_WAF],
  };
  for (const [nome, regras] of Object.entries(casos)) {
    const { relatorio } = await diagnosticarZona({ fixture: { alterar: comRegras(regras) } });
    assert.equal(itemCf(relatorio, 'CF-11').estado, 'falta', nome);
  }
  const { relatorio } = await diagnosticarZona({ fixture: { alterar: comRegras([REGRA_WAF]) } });
  assert.equal(itemCf(relatorio, 'CF-11').estado, 'feito');
});

const ID_GRATUITO = idFicticio('f');
const regra = (campos) => ({ ativa: true, action: 'execute', expression: 'true', descricao: '', executa: null, cabecalhos: null,
  desligaPorOverride: false, pulaORestoDaFase: false, ...campos });
const SKIP_TUDO = regra({ action: 'skip', pulaORestoDaFase: true });

test('AT-004 CF-11 no Free: conjunto gratuito desligado por override ou skip antes não vale como ligado', () => {
  const estado = (managed) => ({ plano: 'free', fases: { managed }, gerenciados: { [ID_GRATUITO]: 'Cloudflare Free Managed Ruleset' } });
  const cf11 = (managed) => REGRAS_CLOUDFLARE['CF-11']({ estado: estado(managed) }).estado;
  assert.equal(cf11([]), 'feito');
  assert.equal(cf11([regra({ executa: ID_GRATUITO, desligaPorOverride: true })]), 'falta');
  assert.equal(cf11([SKIP_TUDO]), 'falta');
});

test('AT-004 CF-14: regra de WordPress depois de um skip para todas as requisições não conta', () => {
  const wp = [regra({ action: 'block', expression: '(http.request.uri.path eq "/xmlrpc.php")' }),
    regra({ action: 'managed_challenge', expression: '(http.request.uri.path eq "/wp-login.php")' }),
    regra({ action: 'block', expression: '(http.request.uri.path contains "wp-config" or http.request.uri.path contains ".env")' })];
  const cf14 = (custom) => REGRAS_CLOUDFLARE['CF-14']({ estado: { fases: { custom } } }).estado;
  assert.equal(cf14(wp), 'feito');
  assert.equal(cf14([SKIP_TUDO, ...wp]), 'falta');
});

test('AT-004 CF-11 no Free: skip desligado não derruba; execute do gratuito com condição parcial não vale', () => {
  const estado = (managed) => ({ plano: 'free', fases: { managed }, gerenciados: { [ID_GRATUITO]: 'Cloudflare Free Managed Ruleset' } });
  const cf11 = (managed) => REGRAS_CLOUDFLARE['CF-11']({ estado: estado(managed) }).estado;
  assert.equal(cf11([{ ...SKIP_TUDO, ativa: false }]), 'feito');
  assert.equal(cf11([regra({ executa: ID_GRATUITO, expression: '(http.host eq "loja.example.com")' })]), 'falta');
});

import { test } from 'node:test';
import assert from 'node:assert/strict';
import { criarExecutorApi, criarBuscaDeFixture, validarRota, interpretarResposta } from '../../.agents/skills/sdd-seguranca-plataforma/scripts/lib/cloudflare/api.mjs';
import { executarDiagnosticoCloudflare, carregarCatalogoCloudflare } from '../../.agents/skills/sdd-seguranca-plataforma/scripts/diagnostico.mjs';
import { diagnosticarZona, copiarZona, itemCf, envelope, comFases, idFicticio, REGRA_WAF, REGRA_RATE_LIMIT, TOKEN_ISCA, ZONA, DATA_CF } from './apoio-cloudflare.mjs';

const BASE = await diagnosticarZona();

// Pontos que a base ganha com os itens dados (só os que estão feitos nela).
const pontosFeitos = (ids) => BASE.relatorio.itens.filter((i) => ids.includes(i.id) && i.valido && i.estado === 'feito').reduce((s, i) => s + i.peso, 0);

function confereNaoLido(relatorio, ids) {
  for (const id of ids) {
    const i = itemCf(relatorio, id);
    assert.equal(i.estado, 'nao_lido', `${id} devia ser nao_lido`);
  }
  assert.equal(relatorio.cobertura.lidos, BASE.relatorio.cobertura.lidos - ids.filter((id) => itemCf(BASE.relatorio, id).estado !== 'nao_lido').length);
  assert.ok(relatorio.pontos.feitos <= BASE.relatorio.pontos.feitos);
}

test('AT-004 configurações com 403: os itens que dependem delas ficam nao_lido, sem ponto e fora da cobertura', async () => {
  const ids = ['CF-01', 'CF-02a', 'CF-02b', 'CF-03', 'CF-05', 'CF-18', 'CF-21'];
  const { relatorio } = await diagnosticarZona({ fixture: { status: { settings: 403 } } });
  confereNaoLido(relatorio, ids);
  assert.ok(pontosFeitos(ids) > 0);
  assert.equal(relatorio.pontos.feitos, BASE.relatorio.pontos.feitos - pontosFeitos(ids));
});

test('AT-004 DNSSEC com 404 fica nao_lido', async () => {
  const { relatorio } = await diagnosticarZona({ fixture: { status: { dnssec: 404 } } });
  confereNaoLido(relatorio, ['CF-07']);
});

test('AT-004 success:false com resultado preenchido nunca vira dado bom', async () => {
  const resposta = { success: false, errors: [{ code: 1000 }], messages: [], result: { enabled: true } };
  const { relatorio } = await diagnosticarZona({ fixture: { alterar: { credenciais: resposta, aop: { ...resposta } } } });
  confereNaoLido(relatorio, ['CF-13', 'CF-22']);
  assert.equal(interpretarResposta(200, JSON.stringify(resposta)).ok, false);
});

test('AT-004 JSON inválido e formato inesperado ficam nao_lido', async () => {
  const { relatorio } = await diagnosticarZona({ fixture: { alterar: {
    'page-shield': 'isto não é JSON',
    dns: envelope({ registros: 'objeto no lugar da lista' }),
    membros: envelope([{ sem_status: true }]),
  } } });
  confereNaoLido(relatorio, ['CF-25', 'CF-06', 'CF-08', 'CF-09', 'AC-01']);
});

test('AT-004 fase de regras: sem conjunto da zona é falta; conjunto existe e a leitura falha é nao_lido', async () => {
  // A zona fictícia não tem conjunto da zona na fase de rate limit.
  assert.equal(itemCf(BASE.relatorio, 'CF-17').estado, 'falta');
  assert.ok(!BASE.espiao.chamadas.includes('fase-ratelimit'), 'fase sem conjunto não é chamada');
  const comConjunto = await diagnosticarZona({ fixture: { alterar: comFases({ 'fase-ratelimit': [REGRA_RATE_LIMIT] }) } });
  assert.equal(itemCf(comConjunto.relatorio, 'CF-17').estado, 'feito');
  assert.ok(comConjunto.espiao.chamadas.includes('fase-ratelimit'));
  const leituraFalhou = await diagnosticarZona({ fixture: { alterar: comFases({ 'fase-ratelimit': [REGRA_RATE_LIMIT] }), status: { 'fase-ratelimit': 404 } } });
  assert.equal(itemCf(leituraFalhou.relatorio, 'CF-17').estado, 'nao_lido');
  const listaFalhou = await diagnosticarZona({ fixture: { status: { rulesets: 403 } } });
  for (const id of ['CF-11', 'CF-12', 'CF-14', 'CF-17', 'CF-21']) {
    // CF-12 no Free é "seu plano não tem" sem precisar da leitura; o resto depende da lista de conjuntos.
    assert.equal(itemCf(listaFalhou.relatorio, id).estado, id === 'CF-12' ? 'plano_nao_tem' : 'nao_lido', id);
  }
});

test('AT-004 rota que estoura o prazo ou pede para esperar (429) fica nao_lido', async () => {
  const pasta = await copiarZona({ status: { alertas: 429 } });
  const buscar = criarBuscaDeFixture(pasta);
  const busca = (url, opcoes) => (validarRota('GET', url).chave === 'membros'
    ? new Promise((_, rejeitar) => opcoes.signal.addEventListener('abort', () => rejeitar(opcoes.signal.reason)))
    : buscar(url, opcoes));
  const executor = criarExecutorApi({ token: TOKEN_ISCA, fetch: busca, prazoMs: 50 });
  const catalogo = await carregarCatalogoCloudflare();
  const r = await executarDiagnosticoCloudflare({ tipo: 'cliente', zona: ZONA, data: DATA_CF }, { executor, catalogo, token: TOKEN_ISCA });
  assert.equal(itemCf(r.relatorio, 'AC-01').estado, 'nao_lido');
  assert.equal(itemCf(r.relatorio, 'CF-24').estado, 'nao_lido');
  assert.match(r.falhas.alertas, /esperar/);
  assert.match(r.falhas.membros, /não respondeu/);
});

test('AT-004 configurações sem a entrada ssl (ou always_use_https) ficam nao_lido, não falta', async () => {
  for (const ausente of ['ssl', 'always_use_https']) {
    const { relatorio } = await diagnosticarZona({ fixture: { alterar: { settings: (atual) => envelope(atual.result.filter((s) => s.id !== ausente)) } } });
    for (const id of ['CF-01', 'CF-02a']) assert.equal(itemCf(relatorio, id).estado, 'nao_lido', `${ausente}: ${id}`);
  }
});

test('AT-004 regra de rate limit sem expression é formato inesperado: CF-17 nao_lido, nunca feito', async () => {
  const { relatorio } = await diagnosticarZona({ fixture: { alterar: comFases({ 'fase-ratelimit': [{ id: idFicticio('a', 2), action: 'block' }] }) } });
  assert.equal(itemCf(relatorio, 'CF-17').estado, 'nao_lido');
});

test('AT-004 configuração com value ausente, null ou número fica nao_lido, não falta', async () => {
  for (const valor of [undefined, null, 42]) {
    const { relatorio } = await diagnosticarZona({ fixture: { alterar: { settings: (atual) => envelope(atual.result.map((s) => (s.id === 'ssl' ? { id: 'ssl', value: valor } : s))) } } });
    assert.equal(itemCf(relatorio, 'CF-01').estado, 'nao_lido', String(valor));
  }
});

test('AT-004 DNS com total_count maior que o lido e objeto com enabled fora de booleano ficam nao_lido', async () => {
  const dnsPelaMetade = await diagnosticarZona({ fixture: { alterar: { dns: (atual) => envelope(atual.result, { result_info: { total_count: atual.result.length + 30 } }) } } });
  assert.equal(itemCf(dnsPelaMetade.relatorio, 'CF-06').estado, 'nao_lido');
  const aopNulo = await diagnosticarZona({ fixture: { alterar: { aop: envelope({ enabled: null }) } } });
  assert.equal(itemCf(aopNulo.relatorio, 'CF-22').estado, 'nao_lido');
});

test('AT-004 regra com enabled fora de booleano ("false", null) não conta como ativa: CF-11 nao_lido', async () => {
  const comWaf = await diagnosticarZona({ fixture: { alterar: comFases({ 'fase-managed': [REGRA_WAF] }) } });
  assert.equal(itemCf(comWaf.relatorio, 'CF-11').estado, 'feito');
  for (const valor of ['false', null, 0]) {
    const { relatorio } = await diagnosticarZona({ fixture: { alterar: comFases({ 'fase-managed': [{ ...REGRA_WAF, enabled: valor }] }) } });
    assert.equal(itemCf(relatorio, 'CF-11').estado, 'nao_lido', JSON.stringify(valor));
  }
});

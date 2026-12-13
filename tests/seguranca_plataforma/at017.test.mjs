import { test } from 'node:test';
import assert from 'node:assert/strict';
import { criarExecutorApi, BASE, conferirDominio } from '../../.agents/skills/sdd-seguranca-plataforma/scripts/lib/cloudflare/api.mjs';
import { executarDiagnosticoCloudflare, carregarCatalogoCloudflare } from '../../.agents/skills/sdd-seguranca-plataforma/scripts/diagnostico.mjs';
import { escreverMarkdown } from '../../.agents/skills/sdd-seguranca-plataforma/scripts/lib/relatorio.mjs';
import { copiarZona, espiar, TOKEN_ISCA, ZONA, ZONA_ID, DATA_CF } from './apoio-cloudflare.mjs';

function executorComContador() {
  let chamadas = 0;
  const fetch = async () => { chamadas += 1; return { status: 200, text: async () => '{"success":true,"result":{}}' }; };
  return { executor: criarExecutorApi({ token: TOKEN_ISCA, fetch }), chamadas: () => chamadas };
}

test('AT-004 método diferente de GET é recusado sem abrir conexão', async () => {
  const { executor, chamadas } = executorComContador();
  for (const metodo of ['POST', 'PUT', 'PATCH', 'DELETE']) {
    const r = await executor.chamar(metodo, `${BASE}/zones/${ZONA_ID}/settings`);
    assert.equal(r.recusado, true, metodo);
  }
  assert.equal(chamadas(), 0);
  assert.equal(executor.recusas.length, 4);
  assert.match(executor.recusas[0].motivo, /GET/);
});

test('AT-004 host diferente, rota fora da lista e caminho com sobra são recusados', async () => {
  const { executor, chamadas } = executorComContador();
  const urls = [
    `${BASE.replace('api.cloudflare.com', 'api.cloudflare.com.example')}/zones/${ZONA_ID}/settings`,
    `https://example.com/client/v4/zones/${ZONA_ID}/settings`,
    `${BASE}/zones/${ZONA_ID}/purge_cache`,
    `${BASE}/zones/${ZONA_ID}/settings/../dns_records`,
    `${BASE}/zones/${ZONA_ID}/settings?x=1`,
    `${BASE}/user/tokens/verify#x`,
  ];
  for (const url of urls) assert.equal((await executor.chamar('GET', url)).recusado, true, url);
  assert.equal(chamadas(), 0);
  assert.equal(executor.recusas.length, urls.length);
});

test('AT-004 identificador fora do formato e domínio com barra são recusados', async () => {
  const { executor, chamadas } = executorComContador();
  assert.equal((await executor.ler('settings', { zona: '../accounts' })).recusado, true);
  assert.equal((await executor.ler('token-usuario', { token: 'ABC' })).recusado, true);
  assert.equal((await executor.ler('alertas', { conta: `${ZONA_ID}/x` })).recusado, true);
  assert.equal((await executor.ler('zona', { dominio: 'example.com/zones' })).recusado, true);
  assert.equal((await executor.ler('rota-inventada', {})).recusado, true);
  assert.throws(() => conferirDominio('https://example.com'));
  assert.equal(chamadas(), 0);
});

test('AT-004 a recusa vai para recusas[] do relatório e para a seção de comandos recusados, sem o token', async () => {
  const espiao = espiar(await copiarZona());
  const executor = criarExecutorApi({ token: TOKEN_ISCA, fetch: espiao.busca });
  await executor.chamar('POST', `${BASE}/zones/${ZONA_ID}/purge_cache`);
  const catalogo = await carregarCatalogoCloudflare();
  const r = await executarDiagnosticoCloudflare({ tipo: 'cliente', zona: ZONA, data: DATA_CF }, { executor, catalogo, token: TOKEN_ISCA });
  assert.equal(r.relatorio.recusas.length, 1);
  assert.match(r.relatorio.recusas[0].comando, /^POST /);
  assert.ok(!r.relatorio.recusas[0].comando.includes(ZONA_ID), 'ids não vão para o relatório');
  assert.ok(!r.relatorio.recusas[0].comando.includes(TOKEN_ISCA));
  assert.ok(!espiao.chamadas.includes('purge_cache'));
  assert.match(escreverMarkdown(r.relatorio, catalogo), /## Comandos recusados/);
  assert.match(r.resumo, /^RECUSADOS 1$/m);
});

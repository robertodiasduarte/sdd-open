import { test } from 'node:test';
import assert from 'node:assert/strict';
import { copiarFixture, diagnosticar, item } from './apoio.mjs';

// Base: portal-cliente, que tem VC-08 e VC-09 feitos; cada teste acrescenta ou troca variáveis numa cópia.
const PROJETO = 'portal-cliente';
const comVariaveis = (extras) => copiarFixture(PROJETO, { envs: (e) => ({ envs: [...e.envs, ...extras] }) });

test('AT-005 a base do portal-cliente tem VC-08 e VC-09 feitos', async () => {
  const { relatorio } = await diagnosticar(await copiarFixture(PROJETO), PROJETO);
  assert.equal(item(relatorio, 'VC-08').estado, 'feito');
  assert.equal(item(relatorio, 'VC-09').estado, 'feito');
});

for (const nome of ['NEXT_PUBLIC_PAGAMENTO_SECRET', 'VITE_SUPABASE_SERVICE_ROLE', 'PUBLIC_DB_PASSWORD', 'REACT_APP_ADMIN_TOKEN', 'EXPO_PUBLIC_PRIVATE_KEY']) {
  test(`AT-005 ${nome} reprova VC-09 e o nome aparece sem valor`, async () => {
    const pasta = await comVariaveis([{ key: nome, type: 'encrypted', target: ['production'] }]);
    const { relatorio, markdown } = await diagnosticar(pasta, PROJETO);
    const vc09 = item(relatorio, 'VC-09');
    assert.equal(vc09.estado, 'falta');
    assert.ok(vc09.nomes_da_conta.includes(nome));
    assert.match(markdown, new RegExp(nome));
  });
}

test('AT-005 PUBLISHABLE e ANON com prefixo público não reprovam VC-09', async () => {
  const pasta = await comVariaveis([
    { key: 'NEXT_PUBLIC_SUPABASE_ANON_KEY', type: 'plain', target: ['production'] },
    { key: 'VITE_SUPABASE_PUBLISHABLE_KEY', type: 'encrypted', target: ['production'] },
  ]);
  const { relatorio } = await diagnosticar(pasta, PROJETO);
  assert.equal(item(relatorio, 'VC-09').estado, 'feito');
});

test('AT-005 a checagem da Vercel (env-vars-exposed-web-app-fwk) também reprova VC-09', async () => {
  const pasta = await copiarFixture(PROJETO, { 'security-check': (s) => { s.report['env-vars-exposed-web-app-fwk'].violationsCount = 1; return s; } });
  const { relatorio } = await diagnosticar(pasta, PROJETO);
  assert.equal(item(relatorio, 'VC-09').estado, 'falta');
});

for (const nome of ['VITE_ANONYMIZER_SECRET', 'NEXT_PUBLIC_CANONICAL_TOKEN', 'NEXT_PUBLIC_ANON_SERVICE_ROLE_KEY']) {
  test(`AT-005 ${nome}: palavra pública dentro de outra palavra ou junto de segredo não isenta`, async () => {
    const pasta = await comVariaveis([{ key: nome, type: 'encrypted', target: ['production'] }]);
    const { relatorio } = await diagnosticar(pasta, PROJETO);
    assert.equal(item(relatorio, 'VC-09').estado, 'falta');
  });
}

test('AT-005 regra chamada "rateLimit" com ação de registro não conta como rate limit (VC-18)', async () => {
  const pasta = await copiarFixture(PROJETO, { rules: (r) => ({ ...r, rules: [{ name: 'rateLimit', action: { mitigate: { action: 'log' } } }] }) });
  const { relatorio } = await diagnosticar(pasta, PROJETO);
  assert.equal(item(relatorio, 'VC-18').estado, 'falta');
});

test('AT-005 VC-08: ANON como palavra inteira isenta; ANON dentro de outra palavra não isenta', async () => {
  const soCom = (envs) => copiarFixture(PROJETO, { envs: { envs } });
  const isenta = await diagnosticar(await soCom([{ key: 'SUPABASE_ANON_KEY', type: 'plain', target: ['production'] }]), PROJETO);
  assert.equal(item(isenta.relatorio, 'VC-08').estado, 'feito');
  const naoIsenta = await diagnosticar(await soCom([{ key: 'ANONYMIZER_SECRET', type: 'plain', target: ['production'] }]), PROJETO);
  assert.equal(item(naoIsenta.relatorio, 'VC-08').estado, 'falta');
});

test('AT-005 nome em letras misturadas (NEXT_PUBLIC_Secret_Key) também reprova VC-09', async () => {
  const pasta = await comVariaveis([{ key: 'NEXT_PUBLIC_Secret_Key', type: 'encrypted', target: ['production'] }]);
  const { relatorio } = await diagnosticar(pasta, PROJETO);
  assert.equal(item(relatorio, 'VC-09').estado, 'falta');
});

test('AT-005 regra de rate limit desativada (active=false) não conta para VC-18', async () => {
  const pasta = await copiarFixture(PROJETO, { rules: (r) => ({ ...r, rules: [{ name: 'login', active: false, action: { mitigate: { action: 'rate_limit' } } }] }) });
  const { relatorio } = await diagnosticar(pasta, PROJETO);
  assert.equal(item(relatorio, 'VC-18').estado, 'falta');
});

test('AT-005 regra deny com rateLimit null não conta como rate limit (VC-18)', async () => {
  const pasta = await copiarFixture(PROJETO, { rules: (r) => ({ ...r, rules: [{ name: 'bloqueio', action: { mitigate: { action: 'deny', rateLimit: null } } }] }) });
  const { relatorio } = await diagnosticar(pasta, PROJETO);
  assert.equal(item(relatorio, 'VC-18').estado, 'falta');
});

test('AT-005 checagem da Vercel acusa segredo mesmo com a leitura das variáveis falhando: VC-09 falta', async () => {
  const pasta = await copiarFixture(PROJETO, {
    envs: { __erro__: 'erro', mensagem: 'timeout' },
    'security-check': (s) => { s.report['env-vars-exposed-web-app-fwk'].violationsCount = 2; return s; },
  });
  const { relatorio } = await diagnosticar(pasta, PROJETO);
  assert.equal(item(relatorio, 'VC-09').estado, 'falta');
});

test('AT-005 nome de variável citado no VC-09 sai exato, mesmo com outro valor contido nele', async () => {
  const pasta = await copiarFixture(PROJETO, { envs: (e) => ({ envs: [...e.envs,
    { key: 'NEXT_PUBLIC_API_SECRET', type: 'plain', value: 'segredo-qualquer-123', target: ['production'] },
    { key: 'MODO', type: 'plain', value: 'API', target: ['production'] }] }) });
  const { relatorio } = await diagnosticar(pasta, PROJETO);
  assert.ok(item(relatorio, 'VC-09').nomes_da_conta.includes('NEXT_PUBLIC_API_SECRET'));
});

test('AT-005 site-publico: a variável pública com nome de segredo da fixture aparece citada no VC-09', async () => {
  const { relatorio } = await diagnosticar(await copiarFixture('site-publico'), 'site-publico');
  const vc09 = item(relatorio, 'VC-09');
  assert.equal(vc09.estado, 'falta');
  assert.deepEqual(vc09.nomes_da_conta, ['NEXT_PUBLIC_API_SECRET']);
});

import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFile } from 'node:fs/promises';
import { join } from 'node:path';
import { tmpdir } from 'node:os';
import { copiarFixture, rodarCli, SCOPE, DATA, TEAM_ID } from './apoio.mjs';
import { conferirSemSegredo, SegredoNaSaida } from '../../.agents/skills/sdd-seguranca-plataforma/scripts/lib/relatorio.mjs';

const PROJETO = 'portal-cliente';

// Valor copiado da conta é mascarado no nome: o diagnóstico sai, e o valor não aparece em lugar nenhum.
async function conferirMascarado(r, saida, valor) {
  assert.equal(r.codigo, 0, r.stderr);
  const json = await readFile(join(saida, 'relatorio.json'), 'utf8');
  const md = await readFile(join(saida, 'relatorio.md'), 'utf8');
  for (const texto of [r.stdout, r.stderr, json, md]) assert.ok(!texto.includes(valor));
  assert.ok(JSON.parse(json).itens.find((i) => i.id === 'VC-14').nomes_da_conta.some((n) => n.includes('***')));
}

const rodar = (pasta, saida, projeto = PROJETO) =>
  rodarCli(['--tipo', 'cliente', '--scope', SCOPE, '--projeto', projeto, '--fixture', pasta, '--data', DATA, '--saida', saida]);

// Iscas inventadas para o teste: valores que nunca foram segredo de ninguém.
const ISCAS = ['ISCA_ENCRYPTED_7f3a9c2e1b', 'ISCA_PLAIN_LEGADO_4d8e2a', 'ISCA_BYPASS_9b1c7e5f3a'];

test('AT-005 nenhuma das 3 iscas aparece no stdout, no relatorio.json nem no relatorio.md', async () => {
  const pasta = await copiarFixture(PROJETO, {
    envs: (e) => ({ envs: [
      ...e.envs,
      { key: 'PAGAMENTO_API_KEY', type: 'encrypted', target: ['production'], value: ISCAS[0] },
      { key: 'NEXT_PUBLIC_SUPABASE_URL', type: 'plain', target: ['production'], value: ISCAS[1] },
    ] }),
    protection: (p) => ({ ...p, protectionBypassSecrets: [{ secret: ISCAS[2], scope: 'automation-bypass', createdAt: 1 }] }),
    project: (p) => ({ ...p, protectionBypass: { [ISCAS[2]]: { scope: 'automation-bypass', createdAt: 1 } },
      env: [{ key: 'X', value: ISCAS[0] }] }),
  });
  const saida = join(tmpdir(), `seg-plat-saida-${process.pid}`);
  const r = rodar(pasta, saida);
  assert.equal(r.codigo, 0, r.stderr);
  const json = await readFile(join(saida, 'relatorio.json'), 'utf8');
  const md = await readFile(join(saida, 'relatorio.md'), 'utf8');
  for (const isca of ISCAS) {
    for (const [onde, texto] of [['stdout', r.stdout], ['json', json], ['md', md]]) assert.ok(!texto.includes(isca), `${isca} em ${onde}`);
  }
});

test('AT-005 a guarda final recusa texto com valor da lista negra ou padrão de segredo', () => {
  // Formatos montados por pedaços: o arquivo não guarda nada com cara de chave.
  const chaveSupabase = ['sb', 'secret', 'abcdefghijkl'].join('_');
  const jwt = ['eyJ', 'hbGciOiJIUzI1', '.', 'eyJ', 'zdWIiOiIxMjM0'].join('');
  assert.throws(() => conferirSemSegredo(`x ${ISCAS[0]} y`, new Set([ISCAS[0]])), SegredoNaSaida);
  assert.throws(() => conferirSemSegredo(`chave ${chaveSupabase}`, new Set()), SegredoNaSaida);
  assert.throws(() => conferirSemSegredo(`token ${jwt}`, new Set()), SegredoNaSaida);
  assert.doesNotThrow(() => conferirSemSegredo(`${TEAM_ID} NEXT_PUBLIC_SUPABASE_URL`, new Set()));
});

test('AT-005 segredo que chega por um campo copiado (nome de regra) é mascarado e não aparece', async () => {
  const pasta = await copiarFixture(PROJETO, {
    protection: (p) => ({ ...p, protectionBypassSecrets: [{ secret: ISCAS[2], scope: 'automation-bypass', createdAt: 1 }] }),
    rules: (r) => ({ ...r, rules: [{ name: `regra ${ISCAS[2]}`, action: { mitigate: { action: 'log' } } }] }),
  });
  const saida = join(tmpdir(), `seg-plat-guarda-${process.pid}`);
  await conferirMascarado(rodar(pasta, saida), saida, ISCAS[2]);
});

test('AT-005 valor curto e não secreto (plain "cliente", variável pública) não faz o programa parar', async () => {
  const pasta = await copiarFixture(PROJETO, { envs: (e) => ({ envs: [...e.envs,
    { key: 'MODO_DO_APP', type: 'plain', value: 'cliente', target: ['production'] },
    { key: 'NEXT_PUBLIC_SITE_URL', type: 'plain', value: 'https://portal-cliente.example', target: ['production'] }] }) });
  const r = rodar(pasta, join(tmpdir(), `seg-plat-curto-${process.pid}`));
  assert.equal(r.codigo, 0, r.stderr);
});

test('AT-005 valor curto de variável secreta copiado para o nome de uma regra é mascarado', async () => {
  const pasta = await copiarFixture(PROJETO, {
    envs: (e) => ({ envs: [...e.envs, { key: 'SENHA_ADMIN', type: 'plain', value: 'Xk7q2', target: ['production'] }] }),
    rules: (r) => ({ ...r, rules: [{ name: 'regra Xk7q2', action: { mitigate: { action: 'log' } } }] }),
  });
  const saida = join(tmpdir(), `seg-plat-curto-vaza-${process.pid}`);
  await conferirMascarado(rodar(pasta, saida), saida, 'Xk7q2');
});

test('AT-005 valor de variável pública com nome de segredo copiado para o nome de uma regra é mascarado', async () => {
  const valor = 'ISCA_PUBLICA_SECRETA_5e1a9';
  const pasta = await copiarFixture(PROJETO, {
    envs: (e) => ({ envs: [...e.envs, { key: 'NEXT_PUBLIC_PAGAMENTO_SECRET', type: 'plain', value: valor, target: ['production'] }] }),
    rules: (r) => ({ ...r, rules: [{ name: `regra ${valor}`, action: { mitigate: { action: 'log' } } }] }),
  });
  const saida = join(tmpdir(), `seg-plat-pub-${process.pid}`);
  await conferirMascarado(rodar(pasta, saida), saida, valor);
});

test('AT-005 variável cujo valor é o nome do app não impede o diagnóstico', async () => {
  const pasta = await copiarFixture('site-publico', { envs: (e) => ({ envs: [...e.envs,
    { key: 'APP_NAME', type: 'plain', value: 'site-publico', target: ['production'] },
    { key: 'TEAM_SLUG', type: 'plain', value: SCOPE, target: ['production'] }] }) });
  const r = rodar(pasta, join(tmpdir(), `seg-plat-nome-${process.pid}`), 'site-publico');
  assert.equal(r.codigo, 0, r.stderr);
});

test('AT-005 valor de 3 caracteres e de 2 caracteres de variável secreta não aparece no nome copiado', async () => {
  const pasta = await copiarFixture(PROJETO, {
    envs: (e) => ({ envs: [...e.envs,
      { key: 'DB_PASSWORD', type: 'plain', value: '7qX', target: ['production'] },
      { key: 'PIN_ADMIN', type: 'plain', value: 'Zq', target: ['production'] }] }),
    rules: (r) => ({ ...r, rules: [{ name: 'regra 7qX Zq', action: { mitigate: { action: 'log' } } }] }),
  });
  const saida = join(tmpdir(), `seg-plat-tres-${process.pid}`);
  await conferirMascarado(rodar(pasta, saida), saida, '7qX');
  const json = await readFile(join(saida, 'relatorio.json'), 'utf8');
  assert.ok(!/\bZq\b/.test(JSON.parse(json).itens.find((i) => i.id === 'VC-14').nomes_da_conta.join(' ')));
});

test('AT-005 valor de configuração comum (/api) repetido no nome de uma regra não trava o diagnóstico', async () => {
  const pasta = await copiarFixture(PROJETO, {
    envs: (e) => ({ envs: [...e.envs, { key: 'API_BASE_PATH', type: 'plain', value: '/api', target: ['production'] }] }),
    rules: (r) => ({ ...r, rules: [{ name: 'limite /api/login', action: { mitigate: { action: 'log' } } }] }),
  });
  const r = rodar(pasta, join(tmpdir(), `seg-plat-api-${process.pid}`));
  assert.equal(r.codigo, 0, r.stderr);
});

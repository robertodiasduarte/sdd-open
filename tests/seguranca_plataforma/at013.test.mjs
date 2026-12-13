import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readdir, mkdtemp, readFile } from 'node:fs/promises';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { ehLeitura } from '../../.agents/skills/sdd-seguranca-plataforma/scripts/lib/cloudflare/token.mjs';
import { rodarCli } from './apoio.mjs';
import {
  diagnosticarZona, copiarZona, rodarCliCloudflare, itemCf, envelope, idFicticio,
  FIXTURE_ZONA, TOKEN_ISCA, ZONA, CONTA_ID, DATA_CF, ARGS_DO_GABARITO,
} from './apoio-cloudflare.mjs';

const ID_TOKEN = idFicticio('c', 2);
const ID_GRUPO = idFicticio('f');
const comGrupo = (nome) => (atual) => {
  const r = structuredClone(atual.result);
  r.policies[0].permission_groups.push({ id: ID_GRUPO, name: nome });
  return envelope(r);
};

async function recusado(fixture) {
  const r = await diagnosticarZona({ fixture });
  assert.equal(r.codigo, 4, r.mensagem);
  assert.deepEqual(r.espiao.rotasDeConfiguracao(), [], 'nenhuma rota de configuração pode ser chamada');
  assert.equal(r.relatorio, undefined);
  return r;
}

test('AT-005 o valor do token não aparece em nenhuma saída do programa (stdout, stderr e arquivos gravados)', async () => {
  const saida = await mkdtemp(join(tmpdir(), 'seg-plat-cf-saida-'));
  const r = rodarCliCloudflare(['--saida', saida, ...ARGS_DO_GABARITO]);
  assert.equal(r.codigo, 0, r.stderr);
  const textos = [r.stdout, r.stderr];
  for (const arq of await readdir(saida)) textos.push(await readFile(join(saida, arq), 'utf8'));
  assert.ok(textos.length >= 4);
  for (const texto of textos) {
    for (const forma of [TOKEN_ISCA, TOKEN_ISCA.toLowerCase(), TOKEN_ISCA.toUpperCase()]) assert.ok(!texto.includes(forma), 'token na saída');
  }
});

test('AT-005 o token não é aceito por argumento de linha de comando: só a variável SEGURANCA_CF_TOKEN vale', async () => {
  const saida = await mkdtemp(join(tmpdir(), 'seg-plat-cf-saida-'));
  const base = ['--plataforma', 'cloudflare', '--tipo', 'cliente', '--zona', ZONA, '--fixture-cloudflare', FIXTURE_ZONA, '--data', DATA_CF, '--saida', saida];
  const semVariavel = { ...process.env };
  delete semVariavel.SEGURANCA_CF_TOKEN;
  for (const extra of [['--token', TOKEN_ISCA], [`--token=${TOKEN_ISCA}`], ['--cf-token', TOKEN_ISCA], ['--api-token', TOKEN_ISCA]]) {
    const r = rodarCli([...base, ...extra], semVariavel);
    assert.equal(r.codigo, 64, `${extra[0]}: ${r.stderr}`);
    assert.ok(!r.stdout.includes(TOKEN_ISCA) && !r.stderr.includes(TOKEN_ISCA), 'a recusa não repete o valor');
  }
  // Como argumento posicional também não vale: sem a variável, continua faltando o token.
  const posicional = rodarCli([...base, TOKEN_ISCA], semVariavel);
  assert.notEqual(posicional.codigo, 0);
  assert.ok(!posicional.stdout.includes(TOKEN_ISCA));
  assert.deepEqual(await readdir(saida), []);
});

test('AT-005 token ausente ou vazio: saída 3, os 4 passos e nada gravado', async () => {
  for (const opcoes of [{ semToken: true }, { token: '   ' }]) {
    const saida = await mkdtemp(join(tmpdir(), 'seg-plat-cf-saida-'));
    const r = rodarCliCloudflare(['--saida', saida], opcoes);
    assert.equal(r.codigo, 3);
    assert.match(r.stderr, /SEGURANCA_CF_TOKEN/);
    assert.match(r.stderr, /read -s/);
    assert.deepEqual(await readdir(saida), []);
  }
});

test('AT-005 token inativo: saída 4, nada lido', async () => {
  const r = await recusado({ alterar: { 'verify-usuario': envelope({ id: ID_TOKEN, status: 'disabled' }) } });
  assert.match(r.mensagem, /não está ativo/);
});

test('AT-005 grupo com escrita (DNS Write): saída 4 citando o grupo, nada lido', async () => {
  const r = await recusado({ alterar: { 'token-usuario': comGrupo('DNS Write') } });
  assert.match(r.mensagem, /DNS Write/);
});

test('AT-005 grupo ambíguo (Cache Purge): saída 4, nada lido', async () => {
  const r = await recusado({ alterar: { 'token-usuario': comGrupo('Cache Purge') } });
  assert.match(r.mensagem, /Cache Purge/);
});

test('AT-005 permissões que não dão para ler (403 ou formato inesperado): saída 4 pedindo Tokens de API: Ler', async () => {
  for (const fixture of [{ status: { 'token-usuario': 403 } }, { alterar: { 'token-usuario': envelope({ id: ID_TOKEN }) } }]) {
    const r = await recusado(fixture);
    assert.match(r.mensagem, /Tokens de API: Ler/);
  }
});

test('AT-005 grupo de permissão só é leitura com Read e sem palavra de escrita', () => {
  assert.equal(ehLeitura('Zone Settings Read'), true);
  assert.equal(ehLeitura('Domain Page Shield Read'), true);
  for (const nome of ['DNS Write', 'Zone Settings Edit', 'Cache Purge', 'Account API Tokens Revoke', 'Workers Scripts Run', 'Zero Trust Admin']) {
    assert.equal(ehLeitura(nome), false, nome);
  }
});

test('AT-005 pelo programa: token com escrita sai 4 e não grava nada', async () => {
  const pasta = await copiarZona({ alterar: { 'token-usuario': comGrupo('Zone Settings Write') } });
  const saida = await mkdtemp(join(tmpdir(), 'seg-plat-cf-saida-'));
  const r = rodarCliCloudflare(['--saida', saida], { pasta });
  assert.equal(r.codigo, 4);
  assert.match(r.stderr, /Zone Settings Write/);
  assert.ok(!r.stderr.includes(TOKEN_ISCA));
  assert.deepEqual(await readdir(saida), []);
});

test('AT-005 só leitura mas com grupo a mais, sem validade e todas as zonas: segue com um AVISO por caso', async () => {
  const r = await diagnosticarZona({ fixture: { alterar: {
    'verify-usuario': envelope({ id: ID_TOKEN, status: 'active' }),
    'token-usuario': (atual) => {
      const t = structuredClone(atual.result);
      t.policies[0].permission_groups.push({ id: ID_GRUPO, name: 'Zone DNS Settings Read' });
      t.policies[0].resources = { 'com.cloudflare.api.account.zone.*': '*' };
      return envelope(t);
    },
  } } });
  assert.equal(r.codigo, 0);
  const avisos = r.resumo.split('\n').filter((l) => l.startsWith('AVISO '));
  assert.equal(avisos.length, 3, avisos.join('\n'));
  assert.match(r.resumo, /AVISO lê mais do que preciso: Zone DNS Settings Read/);
  assert.match(r.resumo, /AVISO sem validade/);
  assert.match(r.resumo, /AVISO vale para todas as zonas/);
  assert.match(r.resumo, /^TOKEN conferido · dono usuario · sem validade$/m);
});

test('AT-005 lista de tokens do usuário sem leitura: AC-04 nao_lido, nunca feito', async () => {
  const comValidade = envelope([{ id: idFicticio('e'), name: 'x', status: 'active', expires_on: '2027-01-01T00:00:00Z', policies: [] }]);
  const r = await diagnosticarZona({ fixture: { status: { 'tokens-usuario': 403 }, alterar: { 'tokens-conta': comValidade } } });
  assert.equal(itemCf(r.relatorio, 'AC-04').estado, 'nao_lido');
  const semValidade = envelope([{ id: idFicticio('e'), name: 'x', status: 'active', policies: [] }]);
  const r2 = await diagnosticarZona({ fixture: { status: { 'tokens-usuario': 403 }, alterar: { 'tokens-conta': semValidade } } });
  assert.equal(itemCf(r2.relatorio, 'AC-04').estado, 'falta', 'falha provada numa lista vale mesmo sem a outra');
});

test('AT-005 token da conta: confere pelas rotas da conta e avisa que o AC-04 não vê os de usuário', async () => {
  const r = await diagnosticarZona({ fixture: {
    status: { 'verify-usuario': 401, 'tokens-usuario': 403 },
    alterar: {
      contas: envelope([{ id: CONTA_ID, name: 'Conta Exemplo' }]),
      'verify-conta': envelope({ id: ID_TOKEN, status: 'active', expires_on: '2026-12-20T00:00:00Z' }),
      'token-conta': JSON.parse(await readFile(join(FIXTURE_ZONA, 'token-usuario.json'), 'utf8')),
    },
  } });
  assert.equal(r.codigo, 0, r.mensagem);
  assert.match(r.resumo, /^TOKEN conferido · dono conta · até 20\/12\/2026$/m);
  assert.match(r.resumo, /AVISO token da conta/);
  assert.equal(itemCf(r.relatorio, 'AC-04').estado, 'nao_lido');
});

test('AT-005 política com effect fora de allow/deny ("Allow", "permit") e escrita dentro: saída 4, nada lido', async () => {
  for (const efeito of ['Allow', 'permit']) {
    const r = await recusado({ alterar: { 'token-usuario': (atual) => {
      const t = structuredClone(atual.result);
      t.policies.push({ id: idFicticio('c', 3), effect: efeito, resources: t.policies[0].resources,
        permission_groups: [{ id: idFicticio('d'), name: 'DNS Write' }] });
      return envelope(t);
    } } });
    assert.match(r.mensagem, /formato que não reconheço/, efeito);
  }
});

test('AT-005 lista de tokens ou de membros pela metade (total_count maior que o lido): AC-04 e AC-01 nao_lido, nunca feito', async () => {
  const pela = (n) => (atual) => envelope(atual.result, { result_info: { page: 1, per_page: 50, count: atual.result.length, total_count: n } });
  const tokens = await diagnosticarZona({ fixture: { alterar: { 'tokens-conta': pela(60) } } });
  assert.equal(itemCf(tokens.relatorio, 'AC-04').estado, 'nao_lido');
  const membros = await diagnosticarZona({ fixture: { alterar: { membros: pela(80) } } });
  assert.equal(itemCf(membros.relatorio, 'AC-01').estado, 'nao_lido');
  const completa = await diagnosticarZona({ fixture: { alterar: { membros: (atual) => envelope(atual.result, { result_info: { total_count: atual.result.length } }) } } });
  assert.equal(itemCf(completa.relatorio, 'AC-01').estado, 'feito', 'total_count igual ao lido continua valendo');
});

test('AT-005 a recusa do token nunca repete o valor dele, mesmo num nome vindo da API', async () => {
  const r = await recusado({ alterar: { 'token-usuario': comGrupo(`DNS Write ${TOKEN_ISCA}`) } });
  assert.ok(!r.mensagem.includes(TOKEN_ISCA));
  assert.match(r.mensagem, /DNS Write \*\*\*/);
});

test('AT-005 lista de políticas vazia ou só com deny: saída 4 por formato, nenhuma rota de configuração', async () => {
  const politicas = (lista) => (atual) => envelope({ ...structuredClone(atual.result), policies: lista });
  for (const lista of [[], [{ id: idFicticio('c', 3), effect: 'deny', resources: {}, permission_groups: [{ id: idFicticio('d'), name: 'DNS Write' }] }]]) {
    const r = await recusado({ alterar: { 'token-usuario': politicas(lista) } });
    assert.match(r.mensagem, /formato que não reconheço/);
  }
});

test('AT-005 lista em mais de uma página (total_pages > 1, sem total_count): AC-01 nao_lido', async () => {
  const { relatorio } = await diagnosticarZona({ fixture: { alterar: { membros: (atual) => envelope(atual.result, { result_info: { page: 1, per_page: 50, total_pages: 2 } }) } } });
  assert.equal(itemCf(relatorio, 'AC-01').estado, 'nao_lido');
});

test('AT-005 a recusa do token troca e-mail e IP vindos da API por ***', async () => {
  const r = await recusado({ alterar: { 'token-usuario': comGrupo('DNS Write isca.recusa@example.com 198.51.100.9') } });
  assert.ok(!r.mensagem.includes('isca.recusa@') && !r.mensagem.includes('198.51.100.9'), r.mensagem);
});

test('AT-005 subdomínio no lugar da zona: saída 4 pedindo o domínio principal, nada lido além da zona', async () => {
  const r = await diagnosticarZona({ zona: `app.${ZONA}` });
  assert.equal(r.codigo, 4);
  assert.match(r.mensagem, /domínio principal/);
  assert.deepEqual(r.espiao.rotasDeConfiguracao(), ['zona']);
});

test('AT-005 aviso do token com IPv6 no nome de um grupo: o endereço não sai no resumo', async () => {
  const r = await diagnosticarZona({ fixture: { alterar: { 'token-usuario': comGrupo('Zone Read 2001:db8:85a3::8a2e:370:7334') } } });
  assert.equal(r.codigo, 0);
  assert.match(r.resumo, /AVISO lê mais do que preciso: Zone Read \*\*\*/);
  assert.doesNotMatch(r.resumo, /2001:db8/);
});

test('AT-005 política nula na lista: recusa com saída 4, sem quebrar o programa', async () => {
  const r = await diagnosticarZona({ fixture: { alterar: { 'token-usuario': (atual) => {
    const t = structuredClone(atual.result);
    t.policies.unshift(null);
    return envelope(t);
  } } } });
  assert.equal(r.codigo, 4);
  assert.match(r.mensagem, /formato que não reconheço/);
});

test('AT-005 a API fora do ar (503, 429) na conferência do token: saída 2 pedindo para rodar de novo, sem culpar o token', async () => {
  for (const codigo of [503, 429]) {
    const r = await diagnosticarZona({ fixture: { status: { 'verify-usuario': codigo, contas: codigo } } });
    assert.equal(r.codigo, 2, `HTTP ${codigo}`);
    assert.match(r.mensagem, /Rode de novo/);
    assert.doesNotMatch(r.mensagem, /Não usei o token|crie um token novo/);
  }
});

test('AT-005 zona pausada ou pendente: saída 2 explicando que a Cloudflare não protege o site, sem nota', async () => {
  const mudar = (campos) => (atual) => envelope(atual.result.map((z) => ({ ...z, ...campos })));
  for (const campos of [{ paused: true }, { status: 'pending' }]) {
    const r = await diagnosticarZona({ fixture: { alterar: { zona: mudar(campos) } } });
    assert.equal(r.codigo, 2, JSON.stringify(campos));
    assert.match(r.mensagem, /não está protegendo/);
    assert.equal(r.relatorio, undefined);
  }
});

test('AT-005 aviso do token com IPv6 comprimido (::1, ::ffff:c000:221): o endereço não sai no resumo', async () => {
  for (const endereco of ['::1', '::ffff:c000:221']) {
    const r = await diagnosticarZona({ fixture: { alterar: { 'token-usuario': comGrupo(`Zone Read ${endereco}`) } } });
    assert.equal(r.codigo, 0);
    assert.ok(!r.resumo.includes(endereco), endereco);
  }
});

test('AT-005 expires_on fora do formato de data: a lista de tokens não foi lida, AC-04 nunca feito', async () => {
  for (const valor of [{}, 'amanhã', 42, '2027-01-01Tlixo', '2027-13-45T00:00:00Z']) {
    const r = await diagnosticarZona({ fixture: { alterar: {
      'tokens-usuario': (atual) => envelope(atual.result.map((x, i) => ({ ...x, expires_on: i === 0 ? valor : '2027-01-01T00:00:00Z' }))),
    } } });
    assert.equal(itemCf(r.relatorio, 'AC-04').estado, 'nao_lido', JSON.stringify(valor));
  }
});

test('AT-005 token ativo sem validade continua falta mesmo com outro de validade ilegível; inativo ilegível não conta', async () => {
  const lista = (itens) => ({ 'tokens-usuario': () => envelope(itens.map((x, i) => ({ id: idFicticio('d', i + 1), name: 'x', ...x }))) });
  const semValidade = await diagnosticarZona({ fixture: { alterar: lista([{ status: 'active' }, { status: 'active', expires_on: {} }]) } });
  assert.equal(itemCf(semValidade.relatorio, 'AC-04').estado, 'falta');
  const inativo = await diagnosticarZona({ fixture: { alterar: lista([{ status: 'active', expires_on: '2027-01-01T00:00:00Z' }, { status: 'disabled', expires_on: {} }]) } });
  assert.equal(itemCf(inativo.relatorio, 'AC-04').estado, 'feito');
});

test('AT-005 aviso do token com IPv6 que termina em :: (2001:db8::): o endereço não sai no resumo', async () => {
  const r = await diagnosticarZona({ fixture: { alterar: { 'token-usuario': comGrupo('Zone Read 2001:db8:: x') } } });
  assert.equal(r.codigo, 0);
  assert.ok(!r.resumo.includes('2001:db8'));
});

// Consertos da revisão externa do Build da F63 (rodada 2): cada prova falha no código anterior.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { mkdtemp, readdir } from 'node:fs/promises';
import { join } from 'node:path';
import { tmpdir } from 'node:os';
import { copiarFixture, rodarCli, SCOPE, DATA } from './apoio.mjs';
import { ZONA, envelope, diagnosticarZona, itemCf } from './apoio-cloudflare.mjs';
import { REGRAS_CLOUDFLARE } from '../../.agents/skills/sdd-seguranca-plataforma/scripts/lib/cloudflare/regras.mjs';
import { montarContexto } from '../../.agents/skills/sdd-seguranca-plataforma/scripts/diagnostico.mjs';
import { IPV6, trocarIPv6 } from '../../.agents/skills/sdd-seguranca-plataforma/scripts/lib/relatorio.mjs';

const rodarVercel = (pasta, saida) =>
  rodarCli(['--tipo', 'cliente', '--scope', SCOPE, '--projeto', 'portal-cliente', '--fixture', pasta, '--data', DATA, '--saida', saida]);
const comNomeDeRegra = (nome) => copiarFixture('portal-cliente', {
  rules: (r) => ({ ...r, rules: [{ name: nome, action: { mitigate: { action: 'log' } } }] }),
});

test('AT-005 IPv6 em forma curta (::1, 2001:db8::, ::ffff:IPv4) é achado; hora e nome com :: não são', () => {
  for (const ip of ['::1', '2001:db8::', 'libera 2001:db8::7.', '::ffff:192.0.2.1', '[2001:db8::5]:443']) assert.ok(IPV6.test(ip), ip);
  for (const nada of ['às 12:30:45', 'std::vector', 'a:b', 'build 10:20:30.']) assert.ok(!IPV6.test(nada), nada);
  assert.equal(trocarIPv6('origem 2001:db8:: e ::1.'), 'origem *** e ***.');
});

test('AT-005 Vercel: nome com IPv6 curto para o programa (1); nome com hora passa', async () => {
  for (const nome of ['libera 2001:db8::', 'libera ::1']) {
    const saida = await mkdtemp(join(tmpdir(), 'seg-plat-ipv6-'));
    const r = rodarVercel(await comNomeDeRegra(nome), saida);
    assert.equal(r.codigo, 1, `${nome}: ${r.stderr}`);
    assert.deepEqual(await readdir(saida), []);
  }
  const saida = await mkdtemp(join(tmpdir(), 'seg-plat-hora-'));
  const r = rodarVercel(await comNomeDeRegra('janela 12:30:45 a 13:00:00'), saida);
  assert.equal(r.codigo, 0, r.stderr);
});

test('AT-004 CF-06: o site num CNAME sem proxy acusa, salvo com origem gerenciada', async () => {
  const cnameSemProxy = (atual) => envelope(atual.result.map((r) => (r.type === 'CNAME' && r.name === `www.${ZONA}` ? { ...r, proxied: false } : r)));
  const propria = await diagnosticarZona({ fixture: { alterar: { dns: cnameSemProxy } } });
  const cf06 = itemCf(propria.relatorio, 'CF-06');
  assert.equal(cf06.estado, 'falta');
  assert.ok(cf06.nomes_da_conta.some((n) => n.includes(`www.${ZONA}`)));
  const gerenciada = await diagnosticarZona({ fixture: { alterar: { dns: cnameSemProxy } }, contexto: montarContexto({ origem: 'gerenciada' }) });
  assert.equal(itemCf(gerenciada.relatorio, 'CF-06').estado, 'feito');
});

const regra = (campos) => ({ ativa: true, action: 'rewrite', expression: 'true', descricao: '', executa: null, cabecalhos: null,
  desligaPorOverride: false, pulaORestoDaFase: false, ...campos });
const cabecalhos = (csp) => regra({ cabecalhos: {
  'content-security-policy': { operacao: 'set', valor: csp },
  'referrer-policy': { operacao: 'set', valor: 'same-origin' },
  'permissions-policy': { operacao: 'set', valor: 'camera=()' },
  'x-content-type-options': { operacao: 'set', valor: 'nosniff' },
} });

test('AT-004 CF-21: frame-ancestors com curinga ou sem valor não protege; com none ou self protege', () => {
  const cf21 = (csp) => REGRAS_CLOUDFLARE['CF-21']({ estado: { fases: { headers: [cabecalhos(csp)] }, settings: { nosniff: false } } }).estado;
  assert.equal(cf21("frame-ancestors 'none'"), 'feito');
  assert.equal(cf21("default-src 'self'; frame-ancestors 'self' https://painel.example.com"), 'feito');
  for (const solta of ['frame-ancestors *', 'frame-ancestors https://*.example.com', 'frame-ancestors https:', 'frame-ancestors ;', "script-src 'self'"]) {
    assert.equal(cf21(solta), 'falta', solta);
  }
});

test('AT-004 CF-14: condição a mais (IP, país) ou campo que não é o caminho não conta como bloqueio', () => {
  const custom = (xmlrpc) => [regra({ action: 'block', expression: xmlrpc }),
    regra({ action: 'managed_challenge', expression: '(http.request.uri.path eq "/wp-login.php")' }),
    regra({ action: 'block', expression: '(http.request.uri.path contains ".env" or http.request.uri.path contains "wp-config")' })];
  const cf14 = (xmlrpc) => REGRAS_CLOUDFLARE['CF-14']({ estado: { fases: { custom: custom(xmlrpc) } } }).estado;
  assert.equal(cf14('(http.request.uri.path eq "/xmlrpc.php")'), 'feito');
  assert.equal(cf14('(http.request.uri.path eq "/xmlrpc.php" and ip.src eq 192.0.2.1)'), 'falta');
  assert.equal(cf14('(http.request.uri.path eq "/xmlrpc.php" && ip.geoip.country eq "XX")'), 'falta');
  assert.equal(cf14('(http.user_agent contains "xmlrpc.php")'), 'falta');
});

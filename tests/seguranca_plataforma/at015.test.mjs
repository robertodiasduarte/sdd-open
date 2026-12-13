import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFile, readdir, mkdtemp } from 'node:fs/promises';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { lerDns } from '../../.agents/skills/sdd-seguranca-plataforma/scripts/lib/cloudflare/leitura.mjs';
import { SegredoNaSaida } from '../../.agents/skills/sdd-seguranca-plataforma/scripts/lib/relatorio.mjs';
import { diagnosticarZona, copiarZona, rodarCliCloudflare, itemCf, envelope, TOKEN_ISCA, ZONA } from './apoio-cloudflare.mjs';

// Iscas inventadas: e-mails só @example.com, IPs só das faixas de documentação.
const EMAIL_CRIADOR = 'isca.criador@example.com';
const EMAIL_MEMBRO = 'isca.membro@example.com';
const IP_ORIGEM = '203.0.113.77';
const IP_ORIGEM_6 = '2001:db8:85a3::8a2e:370:7334';
const DESTINO_DE_FORA = 'servico.example.com';

const comIscas = {
  'token-usuario': (atual) => envelope({ ...atual.result, creator_email_at_creation: EMAIL_CRIADOR, value: TOKEN_ISCA }),
  membros: (atual) => envelope(atual.result.map((m) => ({ ...m, email: EMAIL_MEMBRO, user: { ...m.user, email: EMAIL_MEMBRO } })), { result_info: atual.result_info }),
  dns: (atual) => envelope([
    ...atual.result.map((r) => (r.type === 'A' ? { ...r, content: IP_ORIGEM } : r)),
    { id: 'registro11', type: 'AAAA', name: `v6.${ZONA}`, content: IP_ORIGEM_6, proxied: true },
    { id: 'registro12', type: 'CNAME', name: `${TOKEN_ISCA.toLowerCase()}.${ZONA}`, content: DESTINO_DE_FORA, proxied: true },
  ]),
  alertas: (atual) => envelope(atual.result.map((a) => ({ ...a, name: `avise ${EMAIL_MEMBRO}` }))),
  'fase-custom': (atual) => envelope({ ...atual.result, rules: atual.result.rules.map((r, i) => (i === 0 ? { ...r, description: `bloquear ${IP_ORIGEM} ${TOKEN_ISCA}` } : r)) }),
};
const ISCAS = [TOKEN_ISCA, TOKEN_ISCA.toLowerCase(), EMAIL_CRIADOR, EMAIL_MEMBRO, IP_ORIGEM, IP_ORIGEM_6];

test('AT-005 nenhuma isca (token, e-mail de criador e de membro, IP) aparece no stdout, no JSON ou no Markdown', async () => {
  const pasta = await copiarZona({ alterar: comIscas });
  const saida = await mkdtemp(join(tmpdir(), 'seg-plat-cf-saida-'));
  const r = rodarCliCloudflare(['--saida', saida], { pasta });
  assert.equal(r.codigo, 0, r.stderr);
  const textos = [r.stdout, r.stderr];
  for (const arq of await readdir(saida)) textos.push(await readFile(join(saida, arq), 'utf8'));
  for (const texto of textos) for (const isca of ISCAS) assert.ok(!texto.includes(isca), `isca na saída: ${isca}`);
});

test('AT-005 o e-mail que já vem na fixture (membro e alerta) não sai em nenhum arquivo', async () => {
  const saida = await mkdtemp(join(tmpdir(), 'seg-plat-cf-saida-'));
  const r = rodarCliCloudflare(['--saida', saida]);
  assert.equal(r.codigo, 0, r.stderr);
  for (const arq of await readdir(saida)) assert.doesNotMatch(await readFile(join(saida, arq), 'utf8'), /@example\.com/);
  assert.doesNotMatch(r.stdout, /@example\.com|192\.0\.2\./);
});

test('AT-005 o token copiado num nome da zona vira *** (máscara de valor copiado)', async () => {
  const { relatorio, json } = await diagnosticarZona({ fixture: { alterar: comIscas } });
  assert.ok(itemCf(relatorio, 'CF-10').nomes_da_conta.some((n) => n.startsWith('***.')));
  assert.ok(!json.includes(TOKEN_ISCA.toLowerCase()) && !json.includes(TOKEN_ISCA));
});

test('AT-005 o conteúdo de todo registro A/AAAA entra na lista negra na leitura', () => {
  const listaNegra = new Set();
  lerDns([
    { type: 'A', name: 'a.zona.example', content: '198.51.100.9', proxied: true },
    { type: 'AAAA', name: 'b.zona.example', content: '2001:db8::1', proxied: false },
    { type: 'CNAME', name: 'c.zona.example', content: 'd.zona.example', proxied: true },
  ], listaNegra, 'zona.example');
  assert.deepEqual([...listaNegra].sort(), ['198.51.100.9', '2001:db8::1']);
});

test('AT-005 IP dentro de um nome copiado da zona para o programa (saída 1) e nada é gravado', async () => {
  const comIpNoNome = { dns: (atual) => envelope([...atual.result,
    { id: 'registro13', type: 'CNAME', name: `198.51.100.23.${ZONA}`, content: DESTINO_DE_FORA, proxied: true }]) };
  await assert.rejects(diagnosticarZona({ fixture: { alterar: comIpNoNome } }), SegredoNaSaida);
  const pasta = await copiarZona({ alterar: comIpNoNome });
  const saida = await mkdtemp(join(tmpdir(), 'seg-plat-cf-saida-'));
  const r = rodarCliCloudflare(['--saida', saida], { pasta });
  assert.equal(r.codigo, 1);
  assert.deepEqual(await readdir(saida), []);
  assert.ok(!r.stderr.includes('198.51.100.23'));
  assert.match(r.stderr, /Parei para não gravar um segredo/);
});

test('AT-005 e-mail que chegue a um nome copiado também para o programa', async () => {
  const comEmailNoNome = { dns: (atual) => envelope([...atual.result,
    { id: 'registro14', type: 'CNAME', name: `contato@${ZONA}`, content: DESTINO_DE_FORA, proxied: true }]) };
  await assert.rejects(diagnosticarZona({ fixture: { alterar: comEmailNoNome } }), SegredoNaSaida);
});

test('AT-005 mensagem de erro da API com token e e-mail não é copiada', async () => {
  const erro = JSON.stringify({ success: false, errors: [{ code: 9109, message: `token ${TOKEN_ISCA} de ${EMAIL_CRIADOR} inválido` }], result: null });
  const pasta = await copiarZona({ alterar: { settings: erro }, status: { settings: 403 } });
  const saida = await mkdtemp(join(tmpdir(), 'seg-plat-cf-saida-'));
  const r = rodarCliCloudflare(['--saida', saida], { pasta });
  assert.equal(r.codigo, 0, r.stderr);
  const json = await readFile(join(saida, 'relatorio-cloudflare.json'), 'utf8');
  for (const isca of [TOKEN_ISCA, EMAIL_CRIADOR]) assert.ok(!json.includes(isca) && !r.stdout.includes(isca));
});

// Apoio dos testes da Cloudflare: roda o diagnóstico sobre a zona fictícia escritorio-modelo.example, sem rede,
// com um espião de chamadas.
import { cp, mkdtemp, readFile, writeFile, rm } from 'node:fs/promises';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { criarExecutorApi, criarBuscaDeFixture, validarRota } from '../../.agents/skills/sdd-seguranca-plataforma/scripts/lib/cloudflare/api.mjs';
import { executarDiagnosticoCloudflare, carregarCatalogoCloudflare, montarContexto } from '../../.agents/skills/sdd-seguranca-plataforma/scripts/diagnostico.mjs';
import { FIXTURES, rodarCli } from './apoio.mjs';

export const ZONA = 'escritorio-modelo.example';
export const FIXTURE_ZONA = join(FIXTURES, 'escritorio-modelo');
export const DATA_CF = '2026-12-13';
// Ids no formato da fixture: uma letra repetida 28 vezes e 4 dígitos.
export const idFicticio = (letra, numero = 1) => `${letra.repeat(28)}${String(numero).padStart(4, '0')}`;
export const ZONA_ID = idFicticio('a');
export const CONTA_ID = idFicticio('b');
export const TOKEN_ID = idFicticio('c');
// Isca: tem o formato de um token e nunca pode aparecer na saída. Montada aqui para não existir inteira no arquivo.
export const TOKEN_ISCA = ['isca', 'TOKEN', 'inventado', '0000'].join('');
// Contexto do gabarito da zona: origem própria, cabeçalhos fora do código, site sem WordPress.
export const ARGS_DO_GABARITO = ['--origem', 'propria', '--wordpress', 'nao', '--cabecalhos-no-codigo', 'nao'];
export const CONTEXTO_DO_GABARITO = montarContexto({ origem: 'propria', cabecalhosNoCodigo: 'nao', wordpress: 'nao' });
// Rotas que só existem para conferir o token; o resto é leitura de configuração.
const ROTAS_DO_TOKEN = new Set(['verify-usuario', 'contas', 'verify-conta', 'token-usuario', 'token-conta']);

// Cópia descartável da fixture. alterar: { chave: objeto | texto | (atual) => objeto | null (apaga) }; status: { chave: 403 }.
export async function copiarZona({ alterar = {}, status = {} } = {}) {
  const pasta = await mkdtemp(join(tmpdir(), 'seg-plat-cf-'));
  await cp(FIXTURE_ZONA, pasta, { recursive: true });
  for (const [chave, mudar] of Object.entries(alterar)) {
    const caminho = join(pasta, `${chave}.json`);
    if (mudar === null) { await rm(caminho, { force: true }); continue; }
    let atual = null;
    try { atual = JSON.parse(await readFile(caminho, 'utf8')); } catch { /* arquivo novo */ }
    const novo = typeof mudar === 'function' ? mudar(atual) : mudar;
    await writeFile(caminho, typeof novo === 'string' ? novo : JSON.stringify(novo));
  }
  for (const [chave, codigo] of Object.entries(status)) await writeFile(join(pasta, `${chave}.status`), String(codigo));
  return pasta;
}

// Envelope da API em volta de um resultado.
export const envelope = (result, extra = {}) => ({ success: true, errors: [], messages: [], result, ...extra });

// A zona fictícia não tem conjunto da zona nas fases do WAF gerenciado e do rate limit. comFases cria, na cópia, o
// conjunto da zona de cada fase pedida (na lista de conjuntos) e as regras dela. fases: { 'fase-managed': [regras] }.
const FASE_DA_CHAVE = Object.freeze({
  'fase-managed': 'http_request_firewall_managed',
  'fase-custom': 'http_request_firewall_custom',
  'fase-ratelimit': 'http_ratelimit',
  'fase-headers': 'http_response_headers_transform',
});
export function comFases(fases) {
  const alterar = {
    rulesets: (atual) => {
      const lista = [...atual.result];
      for (const chave of Object.keys(fases)) {
        const fase = FASE_DA_CHAVE[chave];
        if (!lista.some((r) => r.kind === 'zone' && r.phase === fase)) lista.push({ id: `zona-${chave}`, name: 'default', kind: 'zone', phase: fase });
      }
      return envelope(lista);
    },
  };
  for (const [chave, regras] of Object.entries(fases)) alterar[chave] = envelope({ id: `zona-${chave}`, rules: regras });
  return alterar;
}
// Regra que roda o conjunto gerenciado gratuito da fixture (gerenciado01) para todo o site.
export const REGRA_WAF = Object.freeze({ id: 'regra-waf', action: 'execute', expression: 'true', enabled: true, action_parameters: { id: 'gerenciado01' } });
export const REGRA_RATE_LIMIT = Object.freeze({ id: 'regra-limite', action: 'block', expression: '(http.request.uri.path wildcard "/api/*")', enabled: true });

// Cabeçalhos da fixture mais o Permissions-Policy, que falta nela: com isto o CF-21 fica feito.
export const comCabecalhosCompletos = (atual) => envelope({ ...atual.result, rules: atual.result.rules.map((r, i) => (i === 0
  ? { ...r, action_parameters: { headers: { ...r.action_parameters.headers, 'Permissions-Policy': { operation: 'set', value: 'camera=(), microphone=()' } } } }
  : r)) });

// Busca de fixture com espião: guarda a chave de cada rota chamada.
export function espiar(pasta) {
  const buscar = criarBuscaDeFixture(pasta);
  const chamadas = [];
  const busca = async (url, opcoes) => {
    chamadas.push(validarRota(opcoes?.method ?? 'GET', url).chave ?? url);
    return buscar(url, opcoes);
  };
  return { busca, chamadas, rotasDeConfiguracao: () => chamadas.filter((c) => !ROTAS_DO_TOKEN.has(c)) };
}

// Chama executarDiagnosticoCloudflare direto. O contexto (sem_wordpress etc.) vai no campo contexto da entrada, como a
// CLI faz com montarContexto; sem ele, todos os itens valem.
export async function diagnosticarZona(opcoes = {}) {
  const { pasta = await copiarZona(opcoes.fixture), token = TOKEN_ISCA, fixture: _fixture, ...entrada } = opcoes;
  const espiao = espiar(pasta);
  const executor = criarExecutorApi({ token, fetch: espiao.busca });
  const catalogo = await carregarCatalogoCloudflare();
  const r = await executarDiagnosticoCloudflare({ tipo: 'cliente', zona: ZONA, data: DATA_CF, ...entrada }, { executor, catalogo, token });
  return { ...r, executor, catalogo, espiao, pasta };
}

export function rodarCliCloudflare(args, { token = TOKEN_ISCA, pasta = FIXTURE_ZONA, semToken = false } = {}) {
  const env = { ...process.env, SEGURANCA_CF_TOKEN: token };
  if (semToken) delete env.SEGURANCA_CF_TOKEN;
  return rodarCli(['--plataforma', 'cloudflare', '--tipo', 'cliente', '--zona', ZONA, '--fixture-cloudflare', pasta, '--data', DATA_CF, ...args], env);
}

export const itemCf = (relatorio, id) => relatorio.itens.find((i) => i.id === id);

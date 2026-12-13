// Executor da API da Cloudflare por lista fechada: só GET, só o host da API e só caminhos idênticos a um modelo.
// Nada é montado a partir de texto lido da conta; ids e domínio passam por regex antes de entrar na rota.
// O valor do token nunca entra na rota: vai só no cabeçalho Authorization.
import { readFile } from 'node:fs/promises';
import { join } from 'node:path';

export const BASE = 'https://api.cloudflare.com/client/v4';
const ORIGEM = 'https://api.cloudflare.com';
const ID = /^[0-9a-f]{32}$/;
const DOMINIO = /^(?!-)[a-z0-9-]{1,63}(\.[a-z0-9-]{1,63})+$/;
const PRAZO_MS = 15_000;
const LIMITE_RECUSA = 200;

const MODELOS = Object.freeze({
  'verify-usuario': '/user/tokens/verify',
  contas: '/accounts?per_page=5',
  'verify-conta': '/accounts/{conta}/tokens/verify',
  'token-usuario': '/user/tokens/{token}',  // sdd-seguranca: aceito S11 — molde de rota da API; {token} é o id do token, preenchido em tempo de execução, nunca um valor
  'token-conta': '/accounts/{conta}/tokens/{token}',  // sdd-seguranca: aceito S11 — molde de rota da API; {token} é o id do token, preenchido em tempo de execução, nunca um valor
  'tokens-usuario': '/user/tokens?per_page=50',
  'tokens-conta': '/accounts/{conta}/tokens?per_page=50',
  zona: '/zones?name={dominio}',
  settings: '/zones/{zona}/settings',
  dns: '/zones/{zona}/dns_records?per_page=500',
  dnssec: '/zones/{zona}/dnssec',
  rulesets: '/zones/{zona}/rulesets',
  'fase-managed': '/zones/{zona}/rulesets/phases/http_request_firewall_managed/entrypoint',
  'fase-custom': '/zones/{zona}/rulesets/phases/http_request_firewall_custom/entrypoint',
  'fase-ratelimit': '/zones/{zona}/rulesets/phases/http_ratelimit/entrypoint',
  'fase-headers': '/zones/{zona}/rulesets/phases/http_response_headers_transform/entrypoint',
  bots: '/zones/{zona}/bot_management',
  credenciais: '/zones/{zona}/leaked-credential-checks',
  aop: '/zones/{zona}/origin_tls_client_auth/settings',
  'page-shield': '/zones/{zona}/page_shield',
  alertas: '/accounts/{conta}/alerting/v3/policies',
  membros: '/accounts/{conta}/members?per_page=50',
  access: '/zones/{zona}/access/apps',
});

export const CHAVES = Object.freeze(Object.keys(MODELOS));

export function conferirDominio(dominio) {
  const d = String(dominio ?? '');
  if (!DOMINIO.test(d) || d.length > 253) throw new Error('domínio inválido');
  return d;
}

function conferirId(valor, nome) {
  if (!ID.test(String(valor ?? ''))) throw new Error(`${nome} inválido`);
  return valor;
}

export function montarRota(chave, { zona, conta, token, dominio } = {}) {
  const modelo = MODELOS[chave];
  if (!Object.hasOwn(MODELOS, chave)) throw new Error(`rota fora da lista fechada: ${chave}`);
  const valores = { zona, conta, token };
  const caminho = modelo
    .replace('{dominio}', () => conferirDominio(dominio))
    .replace(/\{(zona|conta|token)\}/g, (_, nome) => conferirId(valores[nome], nome));
  return `${BASE}${caminho}`;
}

const PARA_REGEX = { zona: '([0-9a-f]{32})', conta: '([0-9a-f]{32})', token: '([0-9a-f]{32})', dominio: '((?!-)[a-z0-9-]{1,63}(?:\\.[a-z0-9-]{1,63})+)' };  // sdd-seguranca: aceito S11 — expressão regular do formato de id, sem valor nenhum
const escapar = (s) => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
const REGEX_DOS_MODELOS = Object.entries(MODELOS).map(([chave, modelo]) => {
  const nomes = [...modelo.matchAll(/\{(\w+)\}/g)].map((m) => m[1]);
  const corpo = modelo.split(/\{\w+\}/).map(escapar).reduce((acc, parte, i) => acc + (i ? PARA_REGEX[nomes[i - 1]] : '') + parte, '');
  return { chave, nomes, regex: new RegExp(`^${corpo}$`) };
});

// Confere uma chamada já montada. A comparação é sobre o texto da URL, sem normalizar: "/../" ou "%2e" não casam
// com nenhum modelo e são recusados.
export function validarRota(metodo, url) {
  if (metodo !== 'GET') return { ok: false, motivo: 'método diferente de GET' };
  const texto = String(url ?? '');
  if (!texto.startsWith(`${ORIGEM}/`)) return { ok: false, motivo: 'host fora da lista (só api.cloudflare.com)' };
  if (!texto.startsWith(`${BASE}/`)) return { ok: false, motivo: 'rota fora da lista fechada' };
  const resto = texto.slice(BASE.length);
  for (const { chave, nomes, regex } of REGEX_DOS_MODELOS) {
    const m = regex.exec(resto);
    if (m) return { ok: true, chave, ids: Object.fromEntries(nomes.map((n, i) => [n, m[i + 1]])) };
  }
  return { ok: false, motivo: 'rota fora da lista fechada' };
}

// Texto da recusa para o relatório: sem ids (trocados por {id}) e curto.
const descreverRecusa = (metodo, url) => `${String(metodo).slice(0, 10)} ${String(url).replace(/[0-9a-f]{32}/g, '{id}')}`.slice(0, LIMITE_RECUSA);

const CODIGOS_DE_ESPERA = new Set([429]);

// Corpo da API: { success, errors, result }. 2xx com success=true é dado; o resto é leitura que falhou. A mensagem de
// erro da API não é copiada (pode trazer texto da conta): ficam o status e os códigos numéricos.
export function interpretarResposta(status, texto) {
  const codigos = (corpo) => (Array.isArray(corpo?.errors) ? corpo.errors.map((e) => Number(e?.code)).filter(Number.isFinite) : []);
  let corpo = null;
  try { corpo = JSON.parse(texto); } catch { corpo = undefined; }
  if (status < 200 || status > 299) {
    const espera = CODIGOS_DE_ESPERA.has(status);
    return { ok: false, status, erro: espera ? 'espera' : `http_${status}`, codigos: codigos(corpo),
      motivo: espera ? 'a Cloudflare pediu para esperar; rode de novo em 5 minutos' : `a API respondeu ${status}` };
  }
  if (corpo === undefined) return { ok: false, status, erro: 'json_invalido', codigos: [], motivo: 'a resposta não é JSON' };
  if (!corpo || corpo.success !== true) return { ok: false, status, erro: 'success_false', codigos: codigos(corpo), motivo: 'a API respondeu sem sucesso' };
  return { ok: true, status, dados: corpo.result, info: corpo.result_info ?? null };
}

export function criarExecutorApi({ token, fetch: buscar = globalThis.fetch, prazoMs = PRAZO_MS } = {}) {
  const recusas = [];
  const chamadas = [];
  return {
    async chamar(metodo, url) {
      const validacao = validarRota(metodo, url);
      if (!validacao.ok) {
        recusas.push({ comando: descreverRecusa(metodo, url), motivo: validacao.motivo });
        return { ok: false, recusado: true, motivo: validacao.motivo };
      }
      chamadas.push(validacao.chave);
      const inicio = Date.now();
      // Prazo com temporizador próprio, que segura o processo até a resposta ou o prazo: o de AbortSignal.timeout não
      // segura, e o Node pode encerrar no meio de uma leitura parada (visto no Windows), sem relatório e sem erro.
      const controle = new AbortController();
      const relogio = setTimeout(() => controle.abort(new DOMException('prazo', 'TimeoutError')), prazoMs);
      try {
        const resposta = await buscar(url, {
          method: metodo, redirect: 'error', signal: controle.signal,
          headers: { Authorization: `Bearer ${token}`, Accept: 'application/json' },
        });
        const r = interpretarResposta(resposta.status, await resposta.text());
        return { ...r, ms: Date.now() - inicio };
      } catch (erro) {
        const prazo = erro?.name === 'TimeoutError' || erro?.name === 'AbortError';
        return { ok: false, erro: prazo ? 'prazo' : 'rede', motivo: prazo ? `a API não respondeu em ${prazoMs / 1000} s` : 'falha de rede ao chamar a API', ms: Date.now() - inicio };
      } finally {
        clearTimeout(relogio);
      }
    },
    async ler(chave, ids) {
      let url;
      try { url = montarRota(chave, ids); }
      catch (erro) {
        recusas.push({ comando: String(chave).slice(0, 60), motivo: erro.message });
        return { ok: false, recusado: true, motivo: erro.message };
      }
      return this.chamar('GET', url);
    },
    recusas,
    chamadas,
  };
}

const SEM_RESPOSTA_GRAVADA = JSON.stringify({ success: false, errors: [{ code: 7003 }], messages: [], result: null });

// Busca de fixture (testes e --fixture-cloudflare): só responde a rota que passou na lista fechada, lendo
// <pasta>/<chave>.json; um <chave>.status opcional (ex.: 403) troca o código HTTP. Sem arquivo ⇒ 404.
export function criarBuscaDeFixture(pasta) {
  return async (url, opcoes = {}) => {
    const validacao = validarRota(opcoes.method ?? 'GET', url);
    if (!validacao.ok) throw new Error(`fixture chamada com rota recusada: ${validacao.motivo}`);
    const ler = (extensao) => readFile(join(pasta, `${validacao.chave}.${extensao}`), 'utf8').catch((erro) => {
      if (erro.code === 'ENOENT') return null;
      throw erro;
    });
    const [corpo, status] = await Promise.all([ler('json'), ler('status')]);
    const codigo = status === null ? (corpo === null ? 404 : 200) : Number(status.trim());
    return { status: codigo, text: async () => corpo ?? SEM_RESPOSTA_GRAVADA };
  };
}

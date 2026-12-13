// Executor da Vercel CLI por lista fechada: só roda vetores de argumentos idênticos a um modelo de leitura.
// Nada é montado a partir de texto lido da conta; scope, app e teamId vêm dos argumentos e passam por regex.
import { execFile } from 'node:child_process';
import { readFile } from 'node:fs/promises';
import { join } from 'node:path';

const NOME_VALIDO = /^[a-z0-9][a-z0-9._-]{0,99}$/;
const TEAM_ID_VALIDO = /^team_[A-Za-z0-9]{1,64}$/;
const LIMITE_MS = 30_000;
const LIMITE_SAIDA_BYTES = 20 * 1024 * 1024;

export const CHAVES_DE_LEITURA = Object.freeze([
  'versao', 'whoami', 'teams', 'protection', 'firewall', 'rules', 'security-check', 'vulns', 'envs', 'project',
]);

const PRECISA_APP = new Set(['protection', 'firewall', 'rules', 'security-check', 'envs', 'project']);

function conferirContexto(chave, { scope, app, teamId } = {}) {
  if (chave === 'versao') return;
  if (!NOME_VALIDO.test(scope ?? '')) throw new Error('scope inválido');
  if (PRECISA_APP.has(chave) && !NOME_VALIDO.test(app ?? '')) throw new Error('projeto inválido');
  if (chave === 'project' && !TEAM_ID_VALIDO.test(teamId ?? '')) throw new Error('teamId inválido');
}

export function montarComando(chave, ctx = {}) {
  conferirContexto(chave, ctx);
  const { scope, app, teamId } = ctx;
  const comScope = (...resto) => ['--scope', scope, ...resto];
  switch (chave) {
    case 'versao': return ['--version'];
    case 'whoami': return comScope('whoami');
    case 'teams': return comScope('teams', 'ls', '--format', 'json');
    case 'protection': return comScope('project', 'protection', 'status', app, '--json');
    case 'firewall': return comScope('firewall', 'status', '--project', app, '--json');
    case 'rules': return comScope('firewall', 'rules', 'list', '--project', app, '--json');
    case 'security-check': return comScope('security', 'check', '--json', '-p', app);
    case 'vulns': return comScope('security', 'vulnerabilities', 'list', '--json');
    case 'envs': return comScope('env', 'ls', '--json', '-p', app);
    case 'project': return comScope('api', `/v9/projects/${app}?teamId=${teamId}`, '-X', 'GET', '--raw');
    default: throw new Error(`chave fora da lista fechada: ${chave}`);
  }
}

const iguais = (a, b) => Array.isArray(a) && a.length === b.length && a.every((x, i) => x === b[i]);

export function chaveDoComando(args, ctx) {
  for (const chave of CHAVES_DE_LEITURA) {
    let modelo;
    try { modelo = montarComando(chave, ctx); } catch { continue; }
    if (iguais(args, modelo)) return chave;
  }
  return null;
}

export function validarComando(args, ctx) {
  return chaveDoComando(args, ctx)
    ? { ok: true }
    : { ok: false, motivo: 'fora da lista fechada de leitura' };
}

function extrairErro(texto) {
  const linhas = String(texto ?? '').trim().split('\n').reverse();
  for (const linha of linhas) {
    try {
      const j = JSON.parse(linha);
      if (j && (j.message || j.reason)) return { erro: j.reason ?? 'erro', mensagem: j.message ?? j.reason };
    } catch { /* linha não é JSON: segue procurando */ }
  }
  return { erro: 'erro', mensagem: linhas.find((l) => l.trim())?.slice(0, 200) ?? 'sem mensagem' };
}

export class RespostaDeErro extends Error {}

// A CLI pode sair 0 com um corpo de erro: isso é leitura que falhou, nunca dado bom.
function interpretar(chave, stdout) {
  if (chave === 'versao' || chave === 'whoami') return String(stdout).trim();
  const dados = JSON.parse(stdout);
  if (dados && !Array.isArray(dados) && (dados.error || dados.status === 'error')) {
    const e = typeof dados.error === 'object' && dados.error ? dados.error : dados;
    throw new RespostaDeErro(String(e.message ?? e.code ?? e.reason ?? 'erro na resposta'));
  }
  return dados;
}

// No Windows a CLI instalada pelo npm é vercel.cmd, que só roda pelo cmd.exe. Os argumentos já passaram pela lista
// fechada (letras, números, ponto, hífen, barra, ?, =), então não carregam metacaractere do cmd.
export function comandoDoSistema(binario, args, plataforma = process.platform) {
  return plataforma === 'win32'
    ? { arquivo: 'cmd.exe', argumentos: ['/d', '/s', '/c', `${binario}.cmd`, ...args] }
    : { arquivo: binario, argumentos: args };
}

function base({ recusas, chamadas, rodarPermitido }) {
  return {
    async rodar(args, ctx) {
      const validacao = validarComando(args, ctx);
      if (!validacao.ok) {
        recusas.push({ comando: Array.isArray(args) ? args.slice(0, 6).join(' ') : String(args), motivo: validacao.motivo });
        return { ok: false, recusado: true, motivo: validacao.motivo };
      }
      const chave = chaveDoComando(args, ctx);
      chamadas.push(chave);
      return rodarPermitido(chave, args);
    },
    async ler(chave, ctx) { return this.rodar(montarComando(chave, ctx), ctx); },
    recusas,
    chamadas,
  };
}

// A Vercel CLI não precisa do token da Cloudflare: ele nunca vai para o processo dela.
export function ambienteDaCli(ambiente = process.env) {
  const env = { ...ambiente, FORCE_COLOR: '0' };
  delete env.SEGURANCA_CF_TOKEN;
  return env;
}

export function criarExecutorCli({ binario = 'vercel', processo = execFile, plataforma = process.platform } = {}) {
  const recusas = [];
  const chamadas = [];
  const rodarPermitido = (chave, args) => new Promise((resolve) => {
    const inicio = Date.now();
    const { arquivo, argumentos } = comandoDoSistema(binario, args, plataforma);
    processo(arquivo, argumentos, { timeout: LIMITE_MS, maxBuffer: LIMITE_SAIDA_BYTES, env: ambienteDaCli() },
      (falha, stdout, stderr) => {
        const ms = Date.now() - inicio;
        if (falha) {
          if (falha.code === 'ENOENT') return resolve({ ok: false, ausente: true, motivo: 'Vercel CLI não encontrada', ms });
          const { erro, mensagem } = extrairErro(stderr || stdout);
          return resolve({ ok: false, erro, motivo: mensagem, ms });
        }
        try { resolve({ ok: true, dados: interpretar(chave, stdout), ms }); }
        catch (e) {
          if (e instanceof RespostaDeErro) resolve({ ok: false, erro: 'corpo_de_erro', motivo: e.message, ms });
          else resolve({ ok: false, erro: 'json_invalido', motivo: 'resposta da CLI não é JSON', ms });
        }
      });
  });
  return base({ recusas, chamadas, rodarPermitido });
}

// As amostras guardam as variáveis como variaveis.json (nome, tipo, alvos), sem o campo "key" da CLI.
async function lerVariaveisGravadas(pasta) {
  try {
    const gravado = JSON.parse(await readFile(join(pasta, 'variaveis.json'), 'utf8'));
    return { envs: gravado.variaveis.map((v) => ({ key: v.nome, type: v.tipo, target: v.alvos })) };
  } catch { return null; }
}

export function criarExecutorFixture(pasta) {
  const recusas = [];
  const chamadas = [];
  const rodarPermitido = async (chave) => {
    if (chave === 'versao') return { ok: true, dados: 'Vercel CLI 69.1.0 (fixture)', ms: 0 };
    let texto;
    try { texto = await readFile(join(pasta, `${chave}.json`), 'utf8'); }
    catch {
      if (chave === 'envs') {
        const variaveis = await lerVariaveisGravadas(pasta);
        if (variaveis) return { ok: true, dados: variaveis, ms: 0 };
      }
      return { ok: false, erro: 'sem_resposta', motivo: `sem resposta gravada para ${chave}`, ms: 0 };
    }
    let dados;
    try { dados = JSON.parse(texto); }
    catch { return { ok: false, erro: 'json_invalido', motivo: 'resposta gravada não é JSON', ms: 0 }; }
    if (dados && dados.__erro__) return { ok: false, erro: dados.__erro__, motivo: dados.mensagem ?? dados.__erro__, ms: 0 };
    try { return { ok: true, dados: interpretar(chave, texto), ms: 0 }; }
    catch (e) { return { ok: false, erro: 'corpo_de_erro', motivo: e.message, ms: 0 }; }
  };
  return base({ recusas, chamadas, rodarPermitido });
}

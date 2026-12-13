// Leituras da conta: cada resposta da CLI vira o mínimo que a avaliação usa. Valores de variável e segredos de
// bypass nunca são copiados; entram só na lista negra que a guarda final confere antes de gravar o relatório.

import { PREFIXOS_PUBLICOS, SEGREDO_NO_NAVEGADOR } from './estados.mjs';

const VULNS_DESLIGADO = /isn't enabled|not enabled/i;
const SEVERIDADES_GRAVES = new Set(['critical', 'high']);
const STATUS_RESOLVIDOS = new Set(['resolved', 'fixed', 'dismissed', 'closed']);

const TAMANHO_DE_SEGREDO_LONGO = 12;

export class FormatoInesperado extends Error {}

function exigir(condicao, onde) {
  if (!condicao) throw new FormatoInesperado(`resposta de ${onde} em formato inesperado`);
}

// Valor de variável pública não é segredo, salvo quando o nome diz que é (o caso do VC-09). Valor longo vai para a
// lista conferida na saída inteira (achou ⇒ para). Valor curto casaria com texto fixo do
// relatório ("cliente", "true"), então é mascarado no que foi copiado da conta (ver mascararValores) e nunca trava o
// diagnóstico por coincidência. Abaixo de 3 caracteres, só a palavra inteira é mascarada (DEFINE AT-006, piso de 3).
function guardarSegredo(cofre, valor, nomeDaVariavel = '', tipo = '') {
  if (typeof valor !== 'string' || valor.trim().length === 0) return;
  // O nome do app e do time já estão no relatório por definição; tratá-los como segredo impediria o diagnóstico.
  if (cofre.nomesConhecidos?.has(valor.trim().toLowerCase())) return;
  const nome = String(nomeDaVariavel).toUpperCase();
  if (PREFIXOS_PUBLICOS.some((p) => nome.startsWith(p)) && !SEGREDO_NO_NAVEGADOR.test(nome)) return;
  (valor.trim().length >= TAMANHO_DE_SEGREDO_LONGO ? cofre.longos : cofre.curtos).add(valor);
  // Variável cifrada ou sensível: o valor é segredo de verdade, mesmo curto (o nome que o contém é mascarado).
  if (tipo && tipo !== 'plain') cofre.sensiveis?.add(valor);
}

export function lerPlano(dados, scope) {
  const times = Array.isArray(dados?.teams) ? dados.teams : [];
  const time = times.find((t) => t.slug === scope) ?? null;
  if (!time || typeof time.plan !== 'string') return null;
  return { plano: time.plan.toLowerCase(), teamId: typeof time.id === 'string' ? time.id : null };
}

export function lerProtecao(dados, cofre) {
  exigir(dados && typeof dados.ssoProtection !== 'undefined', 'proteção');
  for (const s of dados?.protectionBypassSecrets ?? []) {
    for (const [k, v] of Object.entries(s ?? {})) if (k !== 'scope' && k !== 'createdAt') guardarSegredo(cofre, v);
  }
  return {
    deploymentType: dados?.ssoProtection?.deploymentType ?? null,
    gitForkProtection: dados?.gitForkProtection === true,
    bypassCount: (dados?.protectionBypassSecrets ?? []).length,
  };
}

export function lerFirewall(dados) {
  exigir(dados && typeof dados.botProtection === 'object' && typeof dados.aiBots === 'object' && typeof dados.owasp === 'object', 'firewall');
  return {
    botProtection: { enabled: dados?.botProtection?.enabled === true, action: dados?.botProtection?.action ?? null },
    aiBots: { enabled: dados?.aiBots?.enabled === true, action: dados?.aiBots?.action ?? null },
    owasp: { enabled: dados?.owasp?.enabled === true, requiresUpgrade: dados?.owasp?.requiresUpgrade === true },
    attackMode: dados?.attackMode?.enabled === true,
  };
}

export function lerRegras(dados) {
  exigir(Array.isArray(dados?.rules) && dados.rules.every((r) => r !== null && typeof r === 'object' && !Array.isArray(r)), 'regras do firewall');
  // Regra desativada no painel continua na lista, com active=false; ela não protege nada.
  const regras = dados.rules.filter((r) => r?.active !== false);
  // Rate limit é decidido só pela ação da regra; o nome é texto do aluno e não prova nada.
  const temRateLimit = (r) => {
    const m = r?.action?.mitigate ?? r?.action ?? {};
    return /^rate_?limit$/i.test(String(m?.action ?? '')) || (m?.rateLimit !== null && typeof m?.rateLimit === 'object');
  };
  // Alternativa do VC-07: regra que nega quem NÃO está na lista de IPs (condição de IP negada). Bloquear um IP
  // específico deixa todos os outros entrarem e não restringe o acesso.
  const condicoes = (r) => (Array.isArray(r?.conditionGroup) ? r.conditionGroup : []).flatMap((g) => (Array.isArray(g?.conditions) ? g.conditions : []));
  // Só conta a regra que vale para o app inteiro: todas as condições são de IP (sem rota, host ou método).
  const negaPorIp = (r) => /"deny"/i.test(JSON.stringify(r?.action ?? {}))
    && condicoes(r).length > 0
    && condicoes(r).every((c) => c?.type === 'ip_address')
    && condicoes(r).some((c) => c?.neg === true);
  return {
    total: regras.length,
    nomes: regras.map((r) => String(r?.name ?? r?.id ?? 'sem nome')),
    rateLimit: regras.some(temRateLimit),
    negaPorIp: regras.some(negaPorIp),
  };
}

export function lerChecagem(dados) {
  exigir(dados && typeof dados.report === 'object' && dados.report !== null, 'security check');
  const rel = dados.report;
  const violacoes = (nome) => (typeof rel[nome]?.violationsCount === 'number' ? rel[nome].violationsCount : null);
  return {
    semMfa: violacoes('members-no-mfa'),
    tokensSemValidade: violacoes('pats-no-expiration'),
    expostasNoNavegador: violacoes('env-vars-exposed-web-app-fwk'),
  };
}

export function lerVulnerabilidades(resposta) {
  if (!resposta.ok) {
    return VULNS_DESLIGADO.test(String(resposta.motivo ?? '')) ? { habilitado: false, graves: null } : null;
  }
  const lista = Array.isArray(resposta.dados) ? resposta.dados
    : Array.isArray(resposta.dados?.vulnerabilities) ? resposta.dados.vulnerabilities : null;
  if (lista === null) return null;
  if (!lista.every((v) => typeof v?.severity === 'string')) return null;
  const graves = lista.filter((v) => SEVERIDADES_GRAVES.has(String(v?.severity ?? '').toLowerCase())
    && !STATUS_RESOLVIDOS.has(String(v?.status ?? '').toLowerCase())).length;
  return { habilitado: true, graves };
}

export function lerVariaveis(dados, cofre) {
  exigir(Array.isArray(dados?.envs), 'variáveis');
  // Primeiro todo valor vai para o cofre; só depois a forma é conferida. Uma variável malformada no meio da lista
  // derruba a seção, mas nunca deixa sem máscara o valor das que vêm depois dela.
  for (const v of dados.envs) guardarSegredo(cofre, v?.value, v?.key, v?.type);
  return dados.envs.map((v) => {
    exigir(typeof v?.key === 'string' && typeof v?.type === 'string' && Array.isArray(v?.target), 'variáveis');
    return { key: String(v?.key ?? ''), type: String(v?.type ?? ''), target: Array.isArray(v?.target) ? v.target.map(String) : [] };
  });
}

export function lerProjeto(dados, cofre) {
  exigir(dados && typeof dados.protectedSourcemaps !== 'undefined', 'projeto');
  for (const v of dados?.env ?? []) guardarSegredo(cofre, v?.value, v?.key, v?.type);
  const bypass = dados?.protectionBypass && typeof dados.protectionBypass === 'object' ? dados.protectionBypass : {};
  for (const chave of Object.keys(bypass)) guardarSegredo(cofre, chave);
  const pwd = dados?.passwordProtection;
  return {
    protectedSourcemaps: dados?.protectedSourcemaps === true,
    optionsAllowlist: dados?.optionsAllowlist ?? null,
    passwordProtection: pwd && pwd.deploymentType ? pwd.deploymentType : null,
    trustedIps: dados?.trustedIps?.deploymentType ?? (dados?.trustedIps ? 'ligado' : null),
    bypassCount: Object.keys(bypass).length,
  };
}

const LEITORES = [
  ['protection', 'protecao', (r, ln) => lerProtecao(r.dados, ln)],
  ['firewall', 'firewall', (r) => lerFirewall(r.dados)],
  ['rules', 'regras', (r) => lerRegras(r.dados)],
  ['security-check', 'checagem', (r) => lerChecagem(r.dados)],
  ['envs', 'variaveis', (r, ln) => lerVariaveis(r.dados, ln)],
];

export async function lerConta(executor, { scope, app }) {
  const cofre = { longos: new Set(), curtos: new Set(), sensiveis: new Set(), nomesConhecidos: new Set([scope, app].map((n) => String(n).toLowerCase())) };
  const falhas = {};
  const comandos = [];
  const estado = { plano: null, protecao: null, firewall: null, regras: null, checagem: null, vulns: null, variaveis: null, projeto: null };
  const registrar = (chave, r) => {
    comandos.push({ chave, ok: r.ok, ms: r.ms ?? 0 });
    if (!r.ok) falhas[chave] = String(r.motivo ?? 'falhou').slice(0, 200);
  };

  const times = await executor.ler('teams', { scope });
  registrar('teams', times);
  const plano = times.ok ? lerPlano(times.dados, scope) : null;
  const scopeForaDosTimes = times.ok && !plano;
  if (scopeForaDosTimes) falhas.teams = 'o --scope não é o slug de nenhum time da conta';
  estado.plano = plano?.plano ?? null;

  for (const [chave, campo, ler] of LEITORES) {
    const r = await executor.ler(chave, { scope, app });
    registrar(chave, r);
    if (!r.ok) continue;
    try { estado[campo] = ler(r, cofre); }
    catch { falhas[chave] = 'resposta em formato inesperado'; }
  }

  const vulns = await executor.ler('vulns', { scope });
  registrar('vulns', vulns);
  estado.vulns = lerVulnerabilidades(vulns);

  if (plano?.teamId) {
    let projeto;
    try { projeto = await executor.ler('project', { scope, app, teamId: plano.teamId }); }
    catch (erro) { projeto = { ok: false, motivo: `não montei a leitura do projeto: ${erro.message}` }; }
    registrar('project', projeto);
    if (projeto.ok) {
      try { estado.projeto = lerProjeto(projeto.dados, cofre); }
      catch { falhas.project = 'resposta em formato inesperado'; }
    }
  } else {
    falhas.project = 'sem o id do time (a leitura do plano falhou)';
  }
  return { estado, falhas, comandos, scopeForaDosTimes, listaNegra: cofre.longos, listaCurta: cofre.curtos, sensiveis: cofre.sensiveis };
}

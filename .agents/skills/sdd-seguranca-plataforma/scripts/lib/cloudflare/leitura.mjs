// Leitura da zona e da conta da Cloudflare: cada resposta vira o mínimo que as regras usam. Endereço de registro A/AAAA,
// e-mail e o valor do token nunca são copiados; entram só na lista negra que a guarda final confere antes de gravar.

export class FormatoInesperado extends Error {}

const EMAIL = /[^\s@"'<>‹›:;,()]+@[^\s@"'<>‹›;,()]+\.[a-z]{2,}/gi;
const LIMITE_DE_REGISTROS = 500;
const NS_DA_CLOUDFLARE = /\.ns\.cloudflare\.com\.?$/i;
const ID = /^[0-9a-f]{32}$/;

function exigir(condicao, onde) {
  if (!condicao) throw new FormatoInesperado(`resposta de ${onde} em formato inesperado`);
}

// Todo e-mail que aparecer em qualquer resposta vai para a lista negra (membros, alertas, CAA, DMARC, dono da zona).
export function coletarEmails(valor, listaNegra) {
  if (typeof valor === 'string') { for (const m of valor.match(EMAIL) ?? []) listaNegra.add(m); return; }
  if (Array.isArray(valor)) { for (const v of valor) coletarEmails(v, listaNegra); return; }
  if (valor && typeof valor === 'object') for (const v of Object.values(valor)) coletarEmails(v, listaNegra);
}

const PLANOS = new Set(['free', 'pro', 'business', 'enterprise']);

// A zona do domínio pedido: id, conta e plano. Mais de uma zona com o mesmo nome, ou nenhuma, é formato inesperado.
export function lerZona(dados, dominio) {
  exigir(Array.isArray(dados), 'zona');
  const achadas = dados.filter((z) => z?.name === dominio);
  if (achadas.length === 0) return null;
  exigir(achadas.length === 1, 'zona');
  const z = achadas[0];
  exigir(ID.test(z.id ?? '') && ID.test(z.account?.id ?? ''), 'zona');
  const plano = String(z.plan?.legacy_id ?? '');
  return { id: z.id, conta: z.account.id, plano: PLANOS.has(plano) ? plano : 'desconhecido', status: String(z.status ?? ''),
    pausada: z.paused === true, protegendo: z.status === 'active' && z.paused !== true };
}

// Sem uma destas entradas o item que depende dela seria julgado sobre um valor que não veio: a leitura toda vira nao_lido.
const CONFIGURACOES_USADAS = ['ssl', 'always_use_https', 'automatic_https_rewrites', 'min_tls_version', 'tls_1_3', 'browser_check', 'security_header'];
const CONFIGURACOES_DE_OBJETO = new Set(['security_header']);
const valorComTipoCerto = (s) => (CONFIGURACOES_DE_OBJETO.has(s.id)
  ? s.value !== null && typeof s.value === 'object' && !Array.isArray(s.value)
  : typeof s.value === 'string' && s.value.length > 0);

export function lerSettings(dados) {
  exigir(Array.isArray(dados) && dados.every((s) => typeof s?.id === 'string'), 'configurações da zona');
  const presentes = new Set(dados.map((s) => s.id));
  exigir(CONFIGURACOES_USADAS.every((id) => presentes.has(id)), 'configurações da zona (entrada ausente)');
  exigir(dados.filter((s) => CONFIGURACOES_USADAS.includes(s.id)).every(valorComTipoCerto), 'configurações da zona (valor fora do formato)');
  const valor = Object.fromEntries(dados.map((s) => [s.id, s.value]));
  const hsts = valor.security_header?.strict_transport_security ?? {};
  return {
    ssl: valor.ssl ?? null,
    always_use_https: valor.always_use_https ?? null,
    automatic_https_rewrites: valor.automatic_https_rewrites ?? null,
    min_tls_version: valor.min_tls_version ?? null,
    tls_1_3: valor.tls_1_3 ?? null,
    browser_check: valor.browser_check ?? null,
    hsts: { enabled: hsts.enabled === true, max_age: Number(hsts.max_age ?? 0) },
    nosniff: hsts.nosniff === true,
  };
}

const semAspas = (texto) => String(texto ?? '').replace(/^"+|"+$/g, '').replace(/"\s*"/g, '').trim();
const dentroDaZona = (alvo, dominio) => {
  const a = String(alvo ?? '').toLowerCase().replace(/\.$/, '');
  return a === dominio || a.endsWith(`.${dominio}`);
};

export function lerDns(registros, listaNegra, dominio) {
  exigir(Array.isArray(registros) && registros.every((r) => typeof r?.type === 'string' && typeof r?.name === 'string'), 'registros DNS');
  const enderecos = registros.filter((r) => r.type === 'A' || r.type === 'AAAA');
  exigir(enderecos.every((r) => typeof r.content === 'string' && r.content.length > 0), 'registros DNS (A/AAAA sem conteúdo)');
  for (const r of enderecos) listaNegra.add(String(r.content));
  const comProxy = new Set(enderecos.filter((r) => r.proxied === true).map((r) => r.content));
  const doSite = (r) => r.name === dominio || r.name === `www.${dominio}`;
  // Exposto: sem proxy no mesmo endereço de um com proxy, ou o próprio site (domínio ou www) num A/AAAA sem proxy.
  const expostos = [...new Set(enderecos.filter((r) => !r.proxied && (comProxy.has(r.content) || doSite(r))).map((r) => r.name))];
  // O site (domínio ou www) num CNAME sem proxy não passa pela Cloudflare e mostra para onde aponta; quando a origem é
  // de uma plataforma (Vercel, Netlify), isso é o normal e a regra tira o caso pela declaração origem_gerenciada.
  const siteSemProxy = [...new Set(registros.filter((r) => r.type === 'CNAME' && r.proxied !== true && doSite(r)).map((r) => r.name))];
  const txt = registros.filter((r) => r.type === 'TXT');
  const spf = txt.some((r) => r.name === dominio && /^v=spf1\b.*[-~]all$/i.test(semAspas(r.content)));
  const dmarc = txt.some((r) => r.name === `_dmarc.${dominio}` && /\bp=(quarantine|reject)\b/i.test(semAspas(r.content)));
  const nsOrfaos = registros.filter((r) => r.type === 'NS' && r.name === dominio && !NS_DA_CLOUDFLARE.test(String(r.content ?? '')));
  const cnameParaFora = registros.filter((r) => r.type === 'CNAME' && r.proxied === true && !dentroDaZona(r.content, dominio));
  const candidatosOrfaos = [...new Set([...nsOrfaos.map((r) => `${r.name} (NS)`), ...cnameParaFora.map((r) => `${r.name} (CNAME)`)])];
  return {
    total: registros.length,
    expostos,
    siteSemProxy,
    caa: registros.filter((r) => r.type === 'CAA').length,
    spf,
    dmarc,
    candidatosOrfaos,
  };
}

export function lerDnssec(dados) {
  exigir(dados && typeof dados.status === 'string', 'DNSSEC');
  return { status: dados.status };
}

// A lista de conjuntos diz quais fases têm regra da zona (kind=zone) e o nome de cada conjunto gerenciado.
export function lerRulesets(dados) {
  exigir(Array.isArray(dados) && dados.every((r) => typeof r?.id === 'string' && typeof r?.kind === 'string'), 'conjuntos de regras');
  return {
    fasesComRegra: new Set(dados.filter((r) => r.kind === 'zone').map((r) => r.phase)),
    gerenciados: Object.fromEntries(dados.filter((r) => r.kind === 'managed').map((r) => [r.id, String(r.name ?? '')])),
  };
}

export function lerFase(dados) {
  exigir(dados && Array.isArray(dados.rules) && dados.rules.every((r) => r && typeof r === 'object' && typeof r.action === 'string'
    && typeof r.expression === 'string' && (r.enabled === undefined || typeof r.enabled === 'boolean')), 'regras da fase');
  return dados.rules.map((r) => ({
    ativa: r.enabled !== false,
    action: r.action,
    expression: r.expression,
    descricao: String(r.description ?? ''),
    executa: typeof r.action_parameters?.id === 'string' ? r.action_parameters.id : null,
    desligaPorOverride: r.action_parameters?.overrides?.enabled === false,
    pulaORestoDaFase: r.action === 'skip' && r.action_parameters?.ruleset === 'current',
    cabecalhos: r.action === 'rewrite' && r.action_parameters?.headers && typeof r.action_parameters.headers === 'object'
      ? Object.fromEntries(Object.entries(r.action_parameters.headers).map(([nome, h]) => [nome.toLowerCase(), { operacao: String(h?.operation ?? ''), valor: String(h?.value ?? '') }]))
      : null,
  }));
}

export function lerObjeto(dados, onde, campos) {
  exigir(dados && typeof dados === 'object' && !Array.isArray(dados) && campos.every((c) => typeof dados[c] === 'boolean'), onde);
  return Object.fromEntries(campos.map((c) => [c, dados[c]]));
}

// Free tem fight_mode; Pro+ tem sbfm_*; os dois podem faltar conforme o plano, mas a resposta tem de ser um objeto.
export function lerBots(dados) {
  exigir(dados && typeof dados === 'object' && !Array.isArray(dados), 'robôs');
  const texto = (v) => (typeof v === 'string' ? v : null);
  return {
    fight_mode: dados.fight_mode === true,
    sbfm_definitely_automated: texto(dados.sbfm_definitely_automated),
    ai_bots_protection: texto(dados.ai_bots_protection),
  };
}

export function lerAlertas(dados) {
  exigir(Array.isArray(dados) && dados.every((p) => typeof p?.alert_type === 'string'), 'notificações');
  return { tipos: [...new Set(dados.filter((p) => p.enabled === true).map((p) => p.alert_type))] };
}

// A lista fechada não pede página seguinte: total_count maior que o que veio é lista pela metade, nunca "feito".
export function exigirListaCompleta(r, onde) {
  const total = r.info?.total_count;
  exigir(Array.isArray(r.dados), onde);
  exigir(total === undefined || total === null || Number(total) <= r.dados.length, `${onde} (lista incompleta)`);
  exigir(!(Number(r.info?.total_pages) > 1), `${onde} (lista em mais de uma página)`);
}

export function lerMembros(dados) {
  exigir(Array.isArray(dados) && dados.every((m) => typeof m?.status === 'string'), 'membros');
  const aceitos = dados.filter((m) => m.status === 'accepted');
  return { total: aceitos.length, semMfa: aceitos.filter((m) => m.user?.two_factor_authentication_enabled !== true).length };
}

// expires_on: ausente/null (sem validade) ou data ISO; outro valor é formato que não reconheço, e a lista não foi lida.
// Data ISO completa e real (2027-13-45 não passa): o texto tem de voltar igual depois de lido como data.
const DATA_ISO = /^(\d{4}-\d{2}-\d{2})T\d{2}:\d{2}:\d{2}(?:\.\d+)?Z$/;
const dataIsoReal = (v) => {
  const m = DATA_ISO.exec(v);
  return Boolean(m) && !Number.isNaN(Date.parse(v)) && new Date(v).toISOString().slice(0, 10) === m[1];
};
const VALIDADE_ACEITA = (v) => v === undefined || v === null || (typeof v === 'string' && dataIsoReal(v));

// Só os tokens ativos contam. Um ativo sem validade é falha provada (falta) mesmo que outro venha ilegível;
// sem nenhum assim, um ativo com validade ilegível deixa a lista sem leitura (nao_lido, nunca feito).
export function lerTokens(dados) {
  exigir(Array.isArray(dados) && dados.every((t) => typeof t?.status === 'string'), 'lista de tokens');
  const ativos = dados.filter((t) => t.status === 'active');
  return { ativos: ativos.length, semValidade: ativos.filter((t) => t.expires_on === undefined || t.expires_on === null).length,
    ilegiveis: ativos.filter((t) => !VALIDADE_ACEITA(t.expires_on)).length };
}

const FASES = [
  ['fase-managed', 'managed', 'http_request_firewall_managed'],
  ['fase-custom', 'custom', 'http_request_firewall_custom'],
  ['fase-ratelimit', 'ratelimit', 'http_ratelimit'],
  ['fase-headers', 'headers', 'http_response_headers_transform'],
];

const OBJETOS = [
  ['credenciais', 'credenciais', 'credenciais vazadas', ['enabled']],
  ['aop', 'aop', 'trava de origem', ['enabled']],
  ['page-shield', 'pageShield', 'Page Shield', ['enabled']],
];

// zonaLida vem de lerZona (ids conferidos); a lista negra já tem o valor do token.
export async function lerZonaCloudflare(executor, { zona: zonaLida, dominio, tipo, listaNegra }) {
  const { id: zona, conta } = zonaLida;
  const falhas = {};
  const comandos = [];
  const estado = {
    settings: null, dns: null, dnssec: null, fases: { managed: null, custom: null, ratelimit: null, headers: null },
    plano: zonaLida.plano, gerenciados: {}, bots: null, credenciais: null, aop: null, pageShield: null, alertas: null, membros: null,
    tokens: { usuario: null, conta: null }, access: null,
  };
  const ler = async (chave, ids, guardar) => {
    const r = await executor.ler(chave, ids);
    comandos.push({ chave, ok: r.ok, ms: r.ms ?? 0 });
    if (!r.ok) { falhas[chave] = String(r.motivo ?? 'falhou').slice(0, 200); return; }
    coletarEmails(r.dados, listaNegra);
    try { guardar(r); }
    catch (erro) {
      if (!(erro instanceof FormatoInesperado)) throw erro;
      falhas[chave] = 'resposta em formato inesperado';
    }
  };
  if (!ID.test(zona ?? '') || !ID.test(conta ?? '')) throw new Error('zona ou conta sem id válido');

  await ler('settings', { zona }, (r) => { estado.settings = lerSettings(r.dados); });
  await ler('dns', { zona }, (r) => {
    const total = Number(r.info?.total_count ?? 0);
    if (total > LIMITE_DE_REGISTROS) throw new FormatoInesperado(`a zona tem mais de ${LIMITE_DE_REGISTROS} registros`);
    exigirListaCompleta(r, 'registros DNS');
    estado.dns = lerDns(r.dados, listaNegra, dominio);
  });
  await ler('dnssec', { zona }, (r) => { estado.dnssec = lerDnssec(r.dados); });
  let conjuntos = null;
  await ler('rulesets', { zona }, (r) => { conjuntos = lerRulesets(r.dados); });
  if (conjuntos) {
    estado.gerenciados = conjuntos.gerenciados;
    for (const [chave, campo, fase] of FASES) {
      // Fase sem conjunto da zona = nada configurado (a API responderia 404 code 10003); não é falha de leitura.
      if (!conjuntos.fasesComRegra.has(fase)) { estado.fases[campo] = []; continue; }
      await ler(chave, { zona }, (r) => { estado.fases[campo] = lerFase(r.dados); });
    }
  }
  await ler('bots', { zona }, (r) => { estado.bots = lerBots(r.dados); });
  for (const [chave, campo, onde, campos] of OBJETOS) await ler(chave, { zona }, (r) => { estado[campo] = lerObjeto(r.dados, onde, campos); });
  await ler('alertas', { conta }, (r) => { estado.alertas = lerAlertas(r.dados); });
  await ler('membros', { conta }, (r) => { exigirListaCompleta(r, 'membros'); estado.membros = lerMembros(r.dados); });
  await ler('tokens-usuario', {}, (r) => { exigirListaCompleta(r, 'tokens do usuário'); estado.tokens.usuario = lerTokens(r.dados); });
  await ler('tokens-conta', { conta }, (r) => { exigirListaCompleta(r, 'tokens da conta'); estado.tokens.conta = lerTokens(r.dados); });
  if (tipo === 'interno') {
    await ler('access', { zona }, (r) => {
      exigir(Array.isArray(r.dados), 'aplicativos do Access');
      // Só a aplicação self-hosted põe login na frente de um endereço do site; atalho (bookmark) e SaaS não protegem nada.
      estado.access = { apps: r.dados.filter((a) => a?.type === 'self_hosted' && typeof a?.domain === 'string' && a.domain).length };
    });
  }
  return { estado, falhas, comandos };
}
